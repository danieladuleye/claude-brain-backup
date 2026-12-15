"""Register a zoomed tutorial frame onto a millimetre canvas made by bp_canvas.py, then convert dots to mm.
Usage: canvas_reg.py CANVAS_raw.png a0 b1 res FRAME.png fx0,fy0,fx1,fy1 smin smax [dots.txt OUT.txt]
Canvas pixel (cx, cy) -> a = a0 + (cx + .5) * res, b = b1 - (cy + .5) * res.
Prints the registration and the frame px -> mm affine (a = (x - x0) * ka, b = (y - y0) * kb)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpcal
cv, a0, b1, res, fr, box, smin, smax = sys.argv[1], *map(float, sys.argv[2:5]), sys.argv[5], sys.argv[6], float(sys.argv[7]), float(sys.argv[8])
import cv2
h, w = cv2.imread(cv).shape[:2]
fbox = list(map(int, box.split(',')))
r = bpcal.register(cv, (0, 0, w, h), fr, fbox, smin, smax, 'none')
# frame -> canvas: cx = (x - fx0) / s + lx ; mm a = a0 + (cx + .5) * res
s = r['s']; ka = res / s; kb = -res / s
x0 = fbox[0] - (r['lx'] + .5) * s - a0 / res * s
y0 = fbox[1] - (r['ly'] + .5) * s + (b1 / res) * s
print('score', r['score'], 's', round(s, 4), f'x0 {x0:.2f} y0 {y0:.2f} ka {ka:.4f} kb {kb:.4f}')
if len(sys.argv) > 10:
    out = open(sys.argv[10], 'w')
    for l in open(sys.argv[9]):
        i, x, y, ar = l.split(); x, y = float(x), float(y)
        out.write(f'{i} {(x - x0) * ka:.1f} {(y - y0) * kb:.1f}\n')
    out.close(); print('wrote', sys.argv[10])
