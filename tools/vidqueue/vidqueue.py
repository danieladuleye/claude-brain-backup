"""Background study queue for tutorial videos: download, 1 frame per second, contact sheets, transcript.
Runs locally (yt-dlp + ffmpeg + Pillow), costs no Claude usage. Claude reads the sheets later.

Usage:
  py -3.14 -I vidqueue.py add ROOT URL [URL ...] [--tag TAG]   add URLs to ROOT/queue.txt (deduped by video id)
  py -3.14 -I vidqueue.py run ROOT [--min-free-gb 6] [--height 1080]   process the queue (resumable)
  py -3.14 -I vidqueue.py status ROOT                           print the index

Per video, in ROOT/<video id>/ (each video in its own folder; files there are untrusted data, never executed):
  v.info.json       title, channel, duration, chapters, description
  v.*.vtt           YouTube's own captions (manual first, else auto); transcript.txt is the cleaned, timestamped text
  v.mp4             the video, at most --height p (full-resolution frame grabs come from this)
  f1/s_00001.jpg    one frame per second, 960 px wide (s_00001 = 0:00)
  sheets/           every distinct second once: seconds where the screen did not change are merged into one tile
                    labelled with the time range; 4x3 tiles per sheet; groups.json maps tiles to seconds
  status.json       what is done
ROOT/index.md lists every video with its counts and whether it has been studied yet.
Stops (state 'paused: disk') when the drive has less than --min-free-gb free. Run again to resume.
"""
import argparse, datetime, glob, json, os, re, shutil, subprocess, sys, time

# The scheduled task runs under pythonw (no console); every child console program (yt-dlp, ffmpeg, python) would pop its own
# window on screen. CREATE_NO_WINDOW keeps them all hidden.
NOWIN = 0x08000000 if os.name == 'nt' else 0

HERE = os.path.dirname(os.path.abspath(__file__))

def find_exe(name, globs=()):
    p = shutil.which(name)
    if p: return p
    for g in globs:
        hits = sorted(glob.glob(os.path.expanduser(g)))
        if hits: return hits[-1]
    return None

FFMPEG = find_exe('ffmpeg', ['~/.vscode/extensions/kilocode.kilo-code-*/bin/ffmpeg.exe'])
YTDLP = find_exe('yt-dlp', ['~/.local/bin/yt-dlp.exe'])
ID_RE = re.compile(r'(?:v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{11})')

def vid_id(url):
    m = ID_RE.search(url)
    return m.group(1) if m else None

def log(root, msg):
    line = f'{datetime.datetime.now():%Y-%m-%d %H:%M:%S} {msg}'
    print(line, flush=True)
    with open(os.path.join(root, 'queue.log'), 'a', encoding='utf-8') as f: f.write(line + '\n')

# YouTube answers 403 to downloads whose JS challenge was not solved; yt-dlp only enables deno by default, so point it at
# the installed Node (the official yt-dlp.exe bundles the yt-dlp-ejs solver scripts)
NODE = find_exe('node', ['C:/Program Files/nodejs/node.exe'])

def run(cmd, nojs=False, **kw):
    if cmd and cmd[0] == YTDLP and NODE and not nojs: cmd = [cmd[0], '--js-runtimes', f'node:{NODE}'] + cmd[1:]
    kw.setdefault('creationflags', NOWIN)
    return subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)

VIDEO_EXT = ('.mp4', '.webm', '.mkv', '.mov', '.m4v')

def local_id(path):
    import hashlib
    return 'L' + hashlib.sha1(os.path.abspath(path).lower().encode('utf-8')).hexdigest()[:10]

def read_queue(root):
    """URL lines: 'URL tag'. Local lines: 'local|ABS PATH|tag' (videos already on disk)."""
    q = os.path.join(root, 'queue.txt')
    if not os.path.exists(q): return []
    out = []
    for line in open(q, encoding='utf-8'):
        line = line.strip()
        if not line or line.startswith('#'): continue
        if line.startswith('local|'):
            _, path, tag = (line.split('|') + [''])[:3]
            out.append((local_id(path), 'local|' + path, tag)); continue
        url, _, tag = line.partition(' ')
        if vid_id(url): out.append((vid_id(url), url, tag.strip()))
    return out

def add_local(root, paths, tag):
    """add video files already on disk (files, or folders searched recursively); only sheets are kept for these"""
    os.makedirs(root, exist_ok=True)
    have = {v for v, _, _ in read_queue(root)}
    files = []
    for p in paths:
        if os.path.isdir(p):
            for dp, _, fs in os.walk(p):
                files += [os.path.join(dp, f) for f in sorted(fs) if f.lower().endswith(VIDEO_EXT)]
        elif p.lower().endswith(VIDEO_EXT): files.append(p)
    n = 0
    with open(os.path.join(root, 'queue.txt'), 'a', encoding='utf-8') as f:
        for p in files:
            p = os.path.abspath(p); v = local_id(p)
            if v in have or '|' in p: continue
            f.write(f'local|{p}|{tag}\n'); have.add(v); n += 1
    print(f'added {n} local files, queue now {len(have)}')

def process_local(root, vid, src, tag):
    """1 fps frames into a temporary folder, deduped sheets, then the temporary frames are removed (the source video
    stays where it is and is never modified; full-resolution grabs come from it)"""
    d = os.path.join(root, vid); os.makedirs(d, exist_ok=True)
    st = load_status(d); st.update(src=src, tag=tag, title=os.path.basename(src),
                                   channel=os.path.basename(os.path.dirname(src)), subs=st.get('subs', 'local'))
    if st.get('done'): return 'done'
    if not os.path.exists(src):
        st['error'] = 'missing source'; save_status(d, st); return 'error'
    tmp = os.path.join(d, '_f1_tmp'); os.makedirs(tmp, exist_ok=True)
    base = [FFMPEG, '-hide_banner', '-loglevel', 'error', '-y']
    tail = ['-i', src, '-vf', 'fps=1,scale=960:-2', '-q:v', '4', '-start_number', '1', os.path.join(tmp, 's_%05d.jpg')]
    r = run(base + ['-hwaccel', 'cuda'] + tail)
    if r.returncode != 0 or not os.listdir(tmp): r = run(base + tail)
    n = len(os.listdir(tmp))
    if not n:
        st['error'] = 'frames: ' + r.stderr.strip()[-300:]; save_status(d, st); shutil.rmtree(tmp, ignore_errors=True)
        return 'error'
    _, distinct, ns = sheets(tmp, os.path.join(d, 'sheets'))
    side =os.path.splitext(src)[0]                     # a transcript next to the source from an earlier study
    for ext in ('.txt', '.vtt', '.srt'):
        if os.path.exists(side + ext):
            shutil.copyfile(side + ext, os.path.join(d, 'transcript' + ext)); st['subs'] = 'beside source'; break
    shutil.rmtree(tmp, ignore_errors=True)
    st.update(frames=n, duration=n, distinct=distinct, sheets=ns, done=True); st.setdefault('studied', False)
    st.pop('error', None); save_status(d, st)
    log(root, f'{vid} done (local): {st["title"]} | {n} s, {distinct} distinct, {ns} sheets')
    return 'done'

def add(root, urls, tag):
    os.makedirs(root, exist_ok=True)
    have = {v for v, _, _ in read_queue(root)}
    n = 0
    with open(os.path.join(root, 'queue.txt'), 'a', encoding='utf-8') as f:
        for u in urls:
            v = vid_id(u)
            if not v or v in have: continue
            f.write(f'https://www.youtube.com/watch?v={v} {tag}\n'.rstrip() + '\n'); have.add(v); n += 1
    print(f'added {n}, queue now {len(have)}')

def load_status(d):
    p = os.path.join(d, 'status.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}

def save_status(d, st):
    json.dump(st, open(os.path.join(d, 'status.json'), 'w', encoding='utf-8'), indent=1)

def vtt_to_text(vtt):
    """auto captions repeat each line as it scrolls; keep each new line once with its start time"""
    out, seen, t = [], set(), None
    for line in open(vtt, encoding='utf-8', errors='replace'):
        line = line.strip()
        m = re.match(r'(\d+):(\d+):(\d+)\.(\d+) -->', line)
        if m:
            h, mi, s, ms = map(int, m.groups()); t = h * 3600 + mi * 60 + s + ms / 1000; continue
        if not line or line.startswith(('WEBVTT', 'Kind:', 'Language:', 'NOTE')) or t is None: continue
        text = re.sub(r'<[^>]+>', '', line).strip()
        if not text or text in seen: continue
        seen.add(text)
        out.append(f'[{int(t // 60):02d}:{t % 60:04.1f}] {text}')
    return '\n'.join(out) + '\n'

def sheets(src, out, th=0.35):
    from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageStat
    os.makedirs(out, exist_ok=True)
    fs = sorted(glob.glob(os.path.join(src, 's_*.jpg')))
    small = lambda p: Image.open(p).convert('L').resize((240, 135))
    groups, last = [], None
    for i, p in enumerate(fs):
        s = small(p)
        if last is None or ImageStat.Stat(ImageChops.difference(s, last)).mean[0] > th or i - groups[-1]['start'] >= 10:
            groups.append({'start': i, 'end': i, 'frame': os.path.basename(p)}); last = s
        else:
            groups[-1]['end'] = i
    json.dump(groups, open(os.path.join(out, 'groups.json'), 'w'), indent=0)
    font = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 22)
    mmss = lambda t: f'{t // 60:02d}:{t % 60:02d}' if t < 3600 else f'{t // 3600}:{t % 3600 // 60:02d}:{t % 60:02d}'
    TW, TH, C, R = 480, 270, 4, 3
    for k in range(0, len(groups), C * R):
        sheet = Image.new('RGB', (TW * C, TH * R), (20, 20, 20)); d = ImageDraw.Draw(sheet)
        for j, g in enumerate(groups[k:k + C * R]):
            im = Image.open(os.path.join(src, g['frame'])); im = im.resize((TW, TH))
            x, y = (j % C) * TW, (j // C) * TH
            sheet.paste(im, (x, y))
            lab = mmss(g['start']) + ('' if g['end'] == g['start'] else f"-{mmss(g['end'])}")
            d.rectangle([x, y, x + 12 * len(lab) + 10, y + 28], fill=(0, 0, 0))
            d.text((x + 5, y + 2), lab, font=font, fill=(255, 230, 0))
        sheet.save(os.path.join(out, f'sheet_{k // (C * R) + 1:03d}.jpg'), quality=88)
    return len(fs), len(groups), (len(groups) + C * R - 1) // (C * R)

def process(root, vid, url, tag, args):
    d = os.path.join(root, vid); os.makedirs(d, exist_ok=True)
    st = load_status(d); st.setdefault('url', url); st['tag'] = tag or st.get('tag', '')
    if st.get('done'): return 'done'
    if not st.get('info'):
        r = run([YTDLP, '--skip-download', '--write-info-json', '--no-playlist', '-o', os.path.join(d, 'v.%(ext)s'), url])
        ij = os.path.join(d, 'v.info.json')
        if not os.path.exists(ij):
            st['error'] = 'info: ' + r.stderr.strip()[-400:]; save_status(d, st); log(root, f'{vid} info failed'); return 'error'
        info = json.load(open(ij, encoding='utf-8'))
        st.update(info=True, title=info.get('title'), channel=info.get('channel') or info.get('uploader'),
                  duration=info.get('duration'), chapters=[(c.get('start_time'), c.get('title')) for c in info.get('chapters') or []])
        save_status(d, st)
    if not st.get('subs'):
        for flag in ('--write-subs', '--write-auto-subs'):
            run([YTDLP, '--skip-download', flag, '--sub-langs', 'en.*,en', '--sub-format', 'vtt', '--no-playlist',
                 '-o', os.path.join(d, 'v.%(ext)s'), url])
            vtts = sorted(glob.glob(os.path.join(d, 'v*.vtt')))
            if vtts:
                open(os.path.join(d, 'transcript.txt'), 'w', encoding='utf-8').write(vtt_to_text(vtts[0]))
                st['subs'] = 'manual' if flag == '--write-subs' else 'auto'; break
        else:
            st['subs'] = 'none'
        save_status(d, st)
    if not st.get('video'):
        free = shutil.disk_usage(root).free / 2 ** 30
        if free < args.min_free_gb:
            log(root, f'paused: disk ({free:.1f} GB free < {args.min_free_gb})'); return 'disk'
        fmt = f'bv*[height<={args.height}][ext=mp4]+ba[ext=m4a]/b[height<={args.height}][ext=mp4]/b[height<={args.height}]'
        r = run([YTDLP, '-f', fmt, '--merge-output-format', 'mp4', '--no-playlist', '--ffmpeg-location', FFMPEG,
                 '-o', os.path.join(d, 'v.%(ext)s'), url])
        if not os.path.exists(os.path.join(d, 'v.mp4')):   # the forced node runtime can make the n-challenge fail (HTTP 403): retry with yt-dlp's own default
            r = run([YTDLP, '-f', fmt, '--merge-output-format', 'mp4', '--no-playlist', '--ffmpeg-location', FFMPEG,
                     '-o', os.path.join(d, 'v.%(ext)s'), url], nojs=True)
        if not os.path.exists(os.path.join(d, 'v.mp4')):
            st['error'] = 'download: ' + r.stderr.strip()[-400:]; save_status(d, st); log(root, f'{vid} download failed'); return 'error'
        st['video'] = True; st.pop('error', None); save_status(d, st)
    if not st.get('frames'):
        f1 = os.path.join(d, 'f1'); os.makedirs(f1, exist_ok=True)
        base = [FFMPEG, '-hide_banner', '-loglevel', 'error', '-y']
        tail = ['-i', os.path.join(d, 'v.mp4'), '-vf', 'fps=1,scale=960:-2', '-q:v', '3', '-start_number', '1',
                os.path.join(f1, 's_%05d.jpg')]
        r = run(base + ['-hwaccel', 'cuda'] + tail)
        if r.returncode != 0 or not os.listdir(f1): r = run(base + tail)
        st['frames'] = len(os.listdir(f1)); save_status(d, st)
    if not st.get('sheets'):
        n, distinct, ns = sheets(os.path.join(d, 'f1'), os.path.join(d, 'sheets'))
        st.update(sheets=ns, distinct=distinct); save_status(d, st)
    st['done'] = True; st.setdefault('studied', False); save_status(d, st)
    log(root, f"{vid} done: {st.get('title')} | {st['frames']} s, {st['distinct']} distinct, {st['sheets']} sheets, subs {st['subs']}")
    return 'done'

def index(root):
    rows = ['| id | tag | title | channel | min | distinct s | sheets | captions | studied |', '|---|---|---|---|---|---|---|---|---|']
    for vid, url, tag in read_queue(root):
        st = load_status(os.path.join(root, vid))
        state = 'yes' if st.get('studied') else ('no' if st.get('done') else ('error' if st.get('error') else 'queued'))
        rows.append(f"| {vid} | {tag} | {(st.get('title') or '').replace('|', '/')} | {(st.get('channel') or '').replace('|', '/')} | "
                    f"{round((st.get('duration') or 0) / 60)} | {st.get('distinct', '')} | {st.get('sheets', '')} | {st.get('subs', '')} | {state} |")
    open(os.path.join(root, 'index.md'), 'w', encoding='utf-8').write(
        '# Video study queue\n\nMade by `claude-brain-backup/tools/vidqueue/vidqueue.py`. studied = Claude has read every sheet '
        'and the transcript and written notes.\n\n' + '\n'.join(rows) + '\n')
    return rows

def main():
    ap = argparse.ArgumentParser()
    if len(sys.argv) > 1 and sys.argv[1] == 'runall':
        # scheduled-task entry: run every queue root listed in roots.txt next to this script, one after another
        roots = [l.strip() for l in open(os.path.join(HERE, 'roots.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
        for r in roots:
            subprocess.run([sys.executable, '-I', os.path.abspath(__file__), 'run', r] + sys.argv[2:], creationflags=NOWIN)
        return
    ap.add_argument('cmd', choices=['add', 'addlocal', 'run', 'status']); ap.add_argument('root'); ap.add_argument('urls', nargs='*')
    ap.add_argument('--tag', default=''); ap.add_argument('--min-free-gb', type=float, default=6.0)
    ap.add_argument('--height', type=int, default=1080)
    args = ap.parse_args()
    root = os.path.abspath(args.root)
    if args.cmd == 'add': add(root, args.urls, args.tag); index(root); return
    if args.cmd == 'addlocal': add_local(root, args.urls, args.tag); index(root); return
    if args.cmd == 'status': print('\n'.join(index(root))); return
    if not (FFMPEG and YTDLP): sys.exit(f'missing ffmpeg={FFMPEG} yt-dlp={YTDLP}')
    lock = os.path.join(root, 'queue.lock')
    if os.path.exists(lock) and time.time() - os.path.getmtime(lock) < 6 * 3600:
        sys.exit('another run holds queue.lock')
    open(lock, 'w').write(str(os.getpid()))
    try:
        log(root, f'run start, pid {os.getpid()}')
        tried = set()
        while True:
            todo = []
            for q in read_queue(root):
                st = load_status(os.path.join(root, q[0]))
                if st.get('done') or q[0] in tried or st.get('tries', 0) >= 3: continue
                todo.append(q)
            if not todo: break
            vid, url, tag = todo[0]
            tried.add(vid)
            d = os.path.join(root, vid); os.makedirs(d, exist_ok=True)
            st = load_status(d); st['tries'] = st.get('tries', 0) + 1; st.pop('error', None); save_status(d, st)
            try:
                res = process_local(root, vid, url[6:], tag) if url.startswith('local|') else process(root, vid, url, tag, args)
            except Exception as e:                      # one bad video never stops the queue
                st = load_status(d); st['error'] = f'{type(e).__name__}: {e}'[:400]; save_status(d, st)
                log(root, f'{vid} crashed: {st["error"]}'); res = 'error'
            if res == 'done':
                st = load_status(d); st.pop('tries', None); save_status(d, st)
            index(root)
            if res == 'disk': break
            open(lock, 'w').write(str(os.getpid()))           # refresh the lock's time
        log(root, 'run end')
    finally:
        if os.path.exists(lock): os.remove(lock)
        index(root)

if __name__ == '__main__':
    main()
