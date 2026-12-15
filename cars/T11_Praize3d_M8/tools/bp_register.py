"""Register a zoomed viewport frame onto the master blueprint frame (similarity: scale + shift, optional mirror).
Usage: bp_register.py MASTER.png mx0 my0 mx1 my1 FRAME.png fx0 fy0 fx1 fy1 smin smax [flip] [out_overlay.png]
Prints JSON: master_px = frame_px / s + (tx, ty)   (if flip: frame x is mirrored inside its box first)."""
import sys, json
import numpy as np, cv2

def prep(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    # line drawing: dark lines on light paper -> local darkness
    bg = cv2.GaussianBlur(g, (0, 0), 6)
    d = np.clip(bg - g, 0, None)
    return cv2.GaussianBlur(d, (0, 0), 1.0)

a = sys.argv
M = cv2.imread(a[1]); mx0, my0, mx1, my1 = map(int, a[2:6])
F = cv2.imread(a[6]); fx0, fy0, fx1, fy1 = map(int, a[7:11])
smin, smax = float(a[11]), float(a[12])
flip = len(a) > 13 and a[13] == 'flip'
out = a[14] if len(a) > 14 else None
m = prep(M[my0:my1, mx0:mx1])
fr = F[fy0:fy1, fx0:fx1]
if flip: fr = fr[:, ::-1]
f = prep(fr)

def score(s):
    w, h = int(round(f.shape[1] / s)), int(round(f.shape[0] / s))
    if w >= m.shape[1] or h >= m.shape[0] or w < 20 or h < 20: return -1, None
    t = cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA)
    r = cv2.matchTemplate(m, t, cv2.TM_CCOEFF_NORMED)
    _, mv, _, ml = cv2.minMaxLoc(r)
    return mv, ml

best = (-1, None, None)
for s in np.arange(smin, smax, 0.02):
    v, l = score(s)
    if v > best[0]: best = (v, s, l)
s0 = best[1]
for s in np.arange(s0 - 0.03, s0 + 0.03, 0.002):
    v, l = score(s)
    if v > best[0]: best = (v, s, l)
v, s, (lx, ly) = best
# frame px (x,y) in its box -> template px (x/s, y/s) -> master crop px + (lx,ly) -> master px + (mx0,my0)
res = dict(score=round(float(v), 4), s=float(s), flip=flip,
           tx=float(lx + mx0 - (fx0 / s if not flip else 0)), ty=float(ly + my0 - fy0 / s),
           box=[fx0, fy0, fx1, fy1], loc=[int(lx), int(ly)], mbox=[mx0, my0, mx1, my1])
print(json.dumps(res))
if out:
    w, h = int(round(f.shape[1] / s)), int(round(f.shape[0] / s))
    t = cv2.resize(f, (w, h))
    mm = m.copy(); vis = np.zeros((m.shape[0], m.shape[1], 3), np.float32)
    vis[..., 2] = mm / (mm.max() + 1e-6)
    vis[ly:ly + h, lx:lx + w, 1] = t / (t.max() + 1e-6)
    cv2.imwrite(out, np.clip(vis * 255 * 1.5, 0, 255).astype(np.uint8))
