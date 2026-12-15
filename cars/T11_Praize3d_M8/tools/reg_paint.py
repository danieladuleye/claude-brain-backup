"""Paint the master blueprint's dark lines (red) over a registered frame, to check a registration by eye.
Usage: py -3.14 -I reg_paint.py EP1DIR name OUT.png [x0,y0,x1,y1 crop]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, bpcal
E1, n, out = sys.argv[1], sys.argv[2], sys.argv[3]
c = bpcal.load(); r = c['frames'][n]
M = cv2.imread(os.path.join(E1, 'bp/full_12.5.png'), cv2.IMREAD_GRAYSCALE).astype(np.float32)
F = cv2.imread(r['file'] if os.path.isabs(r['file']) else os.path.join(E1, r['file']))
H, W = F.shape[:2]
o = np.array(bpcal.frame_to_master(r, 0, 0)); ex = np.array(bpcal.frame_to_master(r, 1, 0)) - o
ey = np.array(bpcal.frame_to_master(r, 0, 1)) - o
X, Y = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
mx = (o[0] + X * ex[0] + Y * ey[0]).astype(np.float32); my = (o[1] + X * ex[1] + Y * ey[1]).astype(np.float32)
s = cv2.remap(M, mx, my, cv2.INTER_LINEAR, borderValue=255)
d = cv2.GaussianBlur(s, (0, 0), 4) - s
m = d > 14
x0, y0, x1, y1 = r['fbox']; inbox = np.zeros_like(m); inbox[y0:y1, x0:x1] = True; m &= inbox
img = F.copy(); img[m] = (0.35 * img[m] + 0.65 * np.array([0, 0, 255])).astype(np.uint8)
if len(sys.argv) > 4:
    a, b, cc, dd = map(int, sys.argv[4].split(',')); img = img[b:dd, a:cc]
cv2.imwrite(out, img); print(out)
