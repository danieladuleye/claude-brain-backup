"""Register episode 2 frames to the master blueprint sheet (full_12.5.png) and store them in bp_cal.json.
Usage: py -3.14 -I reg_ep2.py EP1DIR EP2DIR name=file:x0,y0,x1,y1:smin:smax:op [...]
Also stores the master itself as frame 'master' (identity), so bp_canvas.py can paint the whole sheet."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpcal
E1, E2 = sys.argv[1], sys.argv[2]
c = bpcal.load()
M = os.path.join(E1, 'bp/full_12.5.png'); MB = (180, 245, 1195, 810)
c['frames']['master'] = dict(score=1.0, s=1.0, op='none', lx=0, ly=0, fbox=[0, 0, 1920, 1080], mbox=[0, 0, 1920, 1080],
                             file='bp/full_12.5.png')
for job in sys.argv[3:]:
    name, rest = job.split('=', 1)
    f, box, a, b, op = rest.split(':')
    box = tuple(map(int, box.split(',')))
    path = os.path.join(E2, 'full', f)
    r = bpcal.register(M, MB, path, box, float(a), float(b), op)
    r['file'] = path
    c['frames'][name] = r
    print(name, r['score'], round(r['s'], 3), r['op'], r['lx'], r['ly'])
bpcal.save(c)
