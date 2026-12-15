"""Resample calibrated frames into a millimetre canvas for one view, optionally with a labelled mm grid.
Usage: bp_canvas.py EPDIR VIEW a0 a1 b0 b1 res OUT.png frame1,frame2,... [grid_mm label_mm]
Canvas: horizontal = a (side: Y, top: Y, front: X); vertical = b pointing UP (side/front: Z, top: X).
Frames listed later paint over earlier ones."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, bpcal
E, view = sys.argv[1], sys.argv[2]
a0, a1, b0, b1, res = map(float, sys.argv[3:8]); out = sys.argv[8]; names = sys.argv[9].split(',')
grid = float(sys.argv[10]) if len(sys.argv) > 10 else 0; lab = float(sys.argv[11]) if len(sys.argv) > 11 else 0
c = bpcal.load()
W, H = int((a1 - a0) / res), int((b1 - b0) / res)
A, B = np.meshgrid(a0 + (np.arange(W) + .5) * res, b1 - (np.arange(H) + .5) * res)
canvas = np.full((H, W), 235, np.float32)
# top view: canvas (a=Y, b=X) but calibration gives (X, Y)
for n in names:
    fr = c['frames'].get(n) or {}
    f = cv2.imread(os.path.join(E, fr.get('file') or c['files'][n]), cv2.IMREAD_GRAYSCALE).astype(np.float32)
    def tomm(x, y):
        p, q = bpcal.frame_to_mm(c, n, view, x, y)
        return (q, p) if view == 'top' else (p, q)
    # affine: build from 3 points
    o = np.array(tomm(0, 0)); ex = np.array(tomm(1, 0)) - o; ey = np.array(tomm(0, 1)) - o
    Minv = np.linalg.inv(np.stack([ex, ey], 1))
    d = np.stack([A - o[0], B - o[1]], -1) @ Minv.T
    fx, fy = d[..., 0].astype(np.float32), d[..., 1].astype(np.float32)
    box = (fr.get('fbox') or c['fbox'][n])
    ok = (fx >= box[0]) & (fx < box[2] - 1) & (fy >= box[1]) & (fy < box[3] - 1)
    s = cv2.remap(f, fx, fy, cv2.INTER_LINEAR)
    canvas[ok] = s[ok]
img = cv2.cvtColor(np.clip(canvas, 0, 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)
cv2.imwrite(out.replace('.png', '_raw.png'), img)
if grid:
    for v in np.arange(np.ceil(a0 / grid) * grid, a1, grid):
        x = int((v - a0) / res); major = lab and abs(v / lab - round(v / lab)) < 1e-6
        cv2.line(img, (x, 0), (x, H), (0, 0, 255) if major else (180, 180, 255), 1)
        if major: cv2.putText(img, str(int(v)), (x + 2, 12), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 0, 200), 1)
    for v in np.arange(np.ceil(b0 / grid) * grid, b1, grid):
        y = int((b1 - v) / res); major = lab and abs(v / lab - round(v / lab)) < 1e-6
        cv2.line(img, (0, y), (W, y), (255, 0, 0) if major else (255, 190, 190), 1)
        if major: cv2.putText(img, str(int(v)), (2, y - 2), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (200, 0, 0), 1)
cv2.imwrite(out, img); print(out, W, H)
