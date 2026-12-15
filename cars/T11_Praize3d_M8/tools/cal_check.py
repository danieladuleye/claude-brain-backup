"""Check a manual frame calibration by painting the mm canvas lines (red) over the frame.
Usage: cal_check.py CANVAS_raw.png a0 b1 res FRAME.png x0 y0 ka kb OUT.png [dots.txt mm_out.txt]
Frame px -> mm: a = (x - x0) * ka, b = (y - y0) * kb."""
import sys
import numpy as np, cv2
cv = cv2.imread(sys.argv[1], cv2.IMREAD_GRAYSCALE).astype(np.float32)
a0, b1, res = map(float, sys.argv[2:5]); F = cv2.imread(sys.argv[5])
x0, y0, ka, kb = map(float, sys.argv[6:10]); out = sys.argv[10]
H, W = F.shape[:2]
X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
A = (X - x0) * ka; B = (Y - y0) * kb
cx = (A - a0) / res - .5; cy = (b1 - B) / res - .5
s = cv2.remap(cv, cx.astype(np.float32), cy.astype(np.float32), cv2.INTER_LINEAR, borderValue=235)
d = cv2.GaussianBlur(s, (0, 0), 6) - s  # dark lines
m = d > 18
o = F.copy(); o[m] = (0.4 * o[m] + 0.6 * np.array([0, 0, 255])).astype(np.uint8)
cv2.imwrite(out, o); print(out)
if len(sys.argv) > 12:
    with open(sys.argv[12], 'w') as f:
        for l in open(sys.argv[11]):
            i, x, y, ar = l.split(); x, y = float(x), float(y)
            f.write(f'{i} {(x - x0) * ka:.1f} {(y - y0) * kb:.1f}\n')
    print('wrote', sys.argv[12])
