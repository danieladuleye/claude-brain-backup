# peek.py <video_dir> [maxchars] -- compact transcript (timestamps every ~30s) + length, for planning the frame-by-frame pass
import sys, os, re, json, glob
d = sys.argv[1]; mx = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
m = os.path.join(d, 'metrics.json')
if os.path.exists(m): print('length_s', json.load(open(m, encoding='utf-8')).get('length_s'))
t = None
for n in ('transcript.txt', 'transcript-clean.txt'):
    p = os.path.join(d, n)
    if os.path.exists(p): t = open(p, encoding='utf-8', errors='ignore').read(); break
if not t: print('NO TRANSCRIPT'); sys.exit()
out, last = [], -99
for line in t.splitlines():
    mm = re.match(r'\[(\d+):(\d+)\.\d\]\s*(.*)', line)
    if mm:
        s = int(mm.group(1)) * 60 + int(mm.group(2))
        if s - last >= 30: out.append(f'\n[{s//60}:{s%60:02d}] '); last = s
        out.append(mm.group(3) + ' ')
    else: out.append(line + ' ')
txt = ''.join(out)
print(txt[:mx] + (' ...[cut]' if len(txt) > mx else ''))
