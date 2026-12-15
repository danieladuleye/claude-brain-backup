import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpcal
E = sys.argv[1]
c = bpcal.load()
M = os.path.join(E, 'bp/full_12.5.png'); MB = (180, 245, 1195, 810)
jobs = [  # name, file, viewport box, smin, smax, op
    ('side1494', 'cand/F_1494.5.png', (0, 300, 1490, 960), 1.5, 3.5, 'none'),
    ('side37', 'bp/full_37.5.png', (0, 125, 1490, 960), 2.0, 5.0, 'none'),
    ('side1839', 'cand/F_1839.5.png', (0, 70, 1490, 960), 3.0, 8.0, 'none'),
    ('front48', 'bp/full_48.5.png', (0, 190, 1050, 960), 1.8, 5.0, 'flip'),
    ('front1594', 'bp/full_1594.5.png', (0, 90, 875, 960), 2.5, 6.0, 'flip'),
    ('top104', 'bp/full_104.5.png', (0, 60, 875, 960), 1.2, 3.5, 'cw'),
    ('top636', 'bp/full_636.5.png', (0, 40, 1120, 960), 2.0, 6.0, 'cw'),
    ('top1598', 'bp/full_1598.5.png', (0, 90, 855, 960), 2.5, 6.0, 'cw'),
    ('top1441', 'cand/F_1441.5.png', (0, 40, 840, 960), 2.5, 7.0, 'cw'),
    ('front1494', 'cand/F_1494.5.png', (0, 300, 330, 960), 1.5, 3.5, 'none'),
]
only = sys.argv[2:] 
for n, f, box, a, b, op in jobs:
    if only and n not in only: continue
    best = None
    for o in ([op] if op != '?' else ['none', 'flip', 'cw', 'ccw', 'cwflip', 'ccwflip']):
        r = bpcal.register(M, MB, os.path.join(E, f), box, a, b, o); r['file'] = f
        if not best or r['score'] > best['score']: best = r
    c['frames'][n] = best
    print(n, best['score'], round(best['s'], 3), best['op'], best['lx'], best['ly'])
bpcal.save(c)
