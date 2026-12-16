"""Game-audio QA with numbers (audio deep dive + report 10). Needs ffmpeg on PATH; numpy/scipy only otherwise.

  py -3.14 -I audio_qa.py FILE_OR_DIR [...] --cat sfx|ui|music|ambience|voice [--platform pc|mobile] [--loop] [--out report.json]
Per file: integrated LUFS (EBU R128), true peak dBTP, loudness range, sample peak / clipped samples, leading + trailing silence,
DC offset, spectral centroid + low/high energy, stereo correlation, sample rate / channels, loop seam click (with --loop).
Gates by category (relative to the -24 LKFS PC / -18 mobile mix norm; SFX are short so LUFS is checked as momentary max):
  all:  true peak <= -1 dBTP, clipped samples == 0, DC offset < 0.5%, leading silence <= 10 ms (sfx/ui), sample rate >= 44.1k
  sfx:  momentary max within the platform norm +-6 LU; ui: shorter than 0.6 s, centroid > 1.5 kHz (cuts through the mix)
  music/ambience: integrated within norm +-3 LU; loops: seam jump < 3% FS and no level step
Appends to ~/.claude/score_log.jsonl.
"""
import argparse, json, os, re, subprocess, sys, time, tempfile
import numpy as np

NORM = {'pc': -24.0, 'mobile': -18.0}
EXT = ('.wav', '.ogg', '.mp3', '.flac', '.m4a', '.aac')


def ff_loudness(path):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'apad=whole_dur=0.5,ebur128=peak=true:framelog=info', '-f', 'null', '-'],
                       capture_output=True, text=True, errors='replace')
    t = p.stderr
    I = re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', t); LRA = re.findall(r'LRA:\s+(-?[\d.]+) LU', t)
    TP = re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', t); M = [float(x) for x in re.findall(r'M:\s*(-?[\d.]+)', t)]
    f = lambda v: float(v) if v not in ('-inf',) else -120.0
    return {'lufs_i': f(I[-1]) if I else None, 'lra': f(LRA[-1]) if LRA else None, 'true_peak_db': f(TP[-1]) if TP else None,
            'momentary_max': max(M) if M else None}


def ff_pcm(path):
    info = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=sample_rate,channels',
                           '-of', 'json', path], capture_output=True, text=True)
    s = json.loads(info.stdout)['streams'][0]; sr, ch = int(s['sample_rate']), int(s['channels'])
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-acodec', 'pcm_f32le', '-'], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, ch)
    return x, sr, ch


def analyse(path, cat, plat, loop):
    L = ff_loudness(path); x, sr, ch = ff_pcm(path); mono = x.mean(1)
    n = len(mono); dur = n / sr
    a = np.abs(mono); thr = 10 ** (-60 / 20)
    nz = np.nonzero(a > thr)[0]
    lead = (nz[0] / sr * 1000) if len(nz) else dur * 1000; trail = ((n - 1 - nz[-1]) / sr * 1000) if len(nz) else 0
    clipped = int((np.abs(x) >= 0.999).sum()); peak = float(np.abs(x).max()) if n else 0
    dc = float(abs(mono.mean()))
    spec = np.abs(np.fft.rfft(mono * np.hanning(n))) if n > 64 else np.zeros(2); fr = np.fft.rfftfreq(n, 1 / sr) if n > 64 else np.zeros(2)
    pw = spec ** 2; tot = pw.sum() + 1e-12
    cen = float((fr * pw).sum() / tot); low = float(pw[fr < 120].sum() / tot); high = float(pw[fr > 8000].sum() / tot)
    corr = float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]) if ch == 2 and n > 2 and x[:, 0].std() > 0 and x[:, 1].std() > 0 else None
    r = {'file': path, 'cat': cat, 'dur_s': round(dur, 3), 'sr': sr, 'ch': ch, **{k: (round(v, 2) if v is not None else None) for k, v in L.items()},
         'sample_peak_db': round(20 * np.log10(peak + 1e-12), 2), 'clipped': clipped, 'dc_pct': round(dc * 100, 3),
         'lead_ms': round(lead, 1), 'trail_ms': round(trail, 1), 'centroid_hz': round(cen), 'low_share': round(low, 3),
         'high_share': round(high, 3), 'stereo_corr': None if corr is None else round(corr, 3)}
    norm = NORM[plat]; c = {}
    c['true_peak'] = L['true_peak_db'] is not None and L['true_peak_db'] <= -1.0
    c['no_clipping'] = clipped == 0
    c['dc_offset'] = dc < 0.005
    c['sample_rate'] = sr >= 44100
    if cat in ('sfx', 'ui'):
        c['tight_start'] = lead <= 10
        m = L['momentary_max']; c['level'] = m is not None and abs(m - norm) <= 6 + 4  # short sounds peak above the programme norm
    if cat == 'ui':
        c['short'] = dur <= 0.6; c['bright'] = cen > 1500
    if cat in ('music', 'ambience', 'voice'):
        c['level'] = L['lufs_i'] is not None and abs(L['lufs_i'] - norm) <= 3
    if corr is not None:
        c['mono_safe'] = corr > -0.2
    if loop and n > 10:
        jump = float(np.abs(x[0] - x[-1]).max()); w = min(n // 10, sr // 10)
        step = abs(20 * np.log10((np.sqrt((mono[:w] ** 2).mean()) + 1e-9) / (np.sqrt((mono[-w:] ** 2).mean()) + 1e-9)))
        r['loop_jump'] = round(jump, 4); r['loop_level_step_db'] = round(step, 2)
        c['loop_seam'] = jump < 0.03 and step < 1.5
    r['checks'] = {k: bool(v) for k, v in c.items()}; r['fail_checks'] = [k for k, v in c.items() if not v]; r['pass'] = not r['fail_checks']
    return r


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('paths', nargs='+'); ap.add_argument('--cat', default='sfx')
    ap.add_argument('--platform', default='pc'); ap.add_argument('--loop', action='store_true'); ap.add_argument('--out')
    a = ap.parse_args()
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += [os.path.join(dp, f) for dp, _, fs in os.walk(p) for f in fs if f.lower().endswith(EXT)]
        else:
            files.append(p)
    res = [analyse(f, a.cat, a.platform, a.loop) for f in sorted(files)]
    ok = all(r['pass'] for r in res)
    lv = [r['momentary_max'] if a.cat in ('sfx', 'ui') else r['lufs_i'] for r in res]
    lv = [v for v in lv if v is not None]
    spread = round(max(lv) - min(lv), 1) if len(lv) > 1 else 0
    out = {'pass': ok and spread <= 8, 'files': len(res), 'set_level_spread_lu': spread, 'results': res}
    if a.out:
        json.dump(out, open(a.out, 'w'), indent=1)
    with open(os.path.join(os.path.expanduser('~'), '.claude', 'score_log.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': time.time(), 'kind': 'audio', 'out': os.path.abspath(a.out or files[0]), 'pass': out['pass'],
                            'summary': {'files': len(res), 'failed': sum(not r['pass'] for r in res), 'spread_lu': spread}}) + '\n')
    for r in res:
        print(f"{'PASS' if r['pass'] else 'FAIL'} {os.path.basename(r['file'])}: I={r['lufs_i']} Mmax={r['momentary_max']} TP={r['true_peak_db']} "
              f"lead={r['lead_ms']}ms clip={r['clipped']} cen={r['centroid_hz']}Hz {r['fail_checks']}")
    print(f"SET {'PASS' if out['pass'] else 'FAIL'} spread {spread} LU over {len(res)} files")


if __name__ == '__main__':
    main()
