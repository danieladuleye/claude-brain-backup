"""Read the plan outline (widest X per Y) of his object-mode mesh in a registered top-view frame.
The mesh is shaded grey (darker than the blueprint paper). For each frame row, the rightmost run of mesh pixels
left of x_max is the outline. Usage: py -3.14 -I plan_edge.py name x_min x_max y0 y1 step [thr]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, bpcal
n = sys.argv[1]; xa, xb, y0, y1, st = map(int, sys.argv[2:7]); thr = int(sys.argv[7]) if len(sys.argv) > 7 else 185
c = bpcal.load(); r = c['frames'][n]
F = cv2.imread(r['file'], cv2.IMREAD_GRAYSCALE)
F = cv2.GaussianBlur(F, (3, 3), 0)
for y in range(y0, y1, st):
    row = F[y, xa:xb]
    mesh = row < thr
    # rightmost x where at least 6 consecutive mesh pixels end
    best = None
    run = 0
    for i, m in enumerate(mesh):
        run = run + 1 if m else 0
        if run >= 6: best = i
    if best is None: continue
    x = xa + best
    X, Y = bpcal.frame_to_mm(c, n, 'top', x + 0.5, y)
    print(f'{Y:.0f} {X:.0f}  ({x},{y})')
