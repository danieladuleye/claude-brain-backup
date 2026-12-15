"""Overlay registered frames on the master (red = master lines, green = frame lines), cropped to the frame's footprint."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, bpcal
E, out = sys.argv[1], sys.argv[2]; names = sys.argv[3:]
c = bpcal.load(); M = cv2.imread(os.path.join(E, 'bp/full_12.5.png')); m = bpcal.prep(M)
tiles = []
for n in names:
    r = c['frames'][n]; F = cv2.imread(os.path.join(E, r['file'])); f = bpcal.prep(F)
    # map master px -> frame px (affine) and sample the frame at 4x master resolution
    x0, y0 = bpcal.frame_to_master(r, r['fbox'][0], r['fbox'][1]); x1, y1 = bpcal.frame_to_master(r, r['fbox'][2], r['fbox'][3])
    xa, xb, ya, yb = min(x0, x1), max(x0, x1), min(y0, y1), max(y0, y1); S = 4
    W, H = int((xb - xa) * S), int((yb - ya) * S)
    gx, gy = np.meshgrid(xa + np.arange(W) / S, ya + np.arange(H) / S)
    p0 = np.array(bpcal.master_to_frame(r, xa, ya)); px = np.array(bpcal.master_to_frame(r, xa + 1, ya)) - p0; py = np.array(bpcal.master_to_frame(r, xa, ya + 1)) - p0
    fx = (p0[0] + px[0] * (gx - xa) + py[0] * (gy - ya)).astype(np.float32); fy = (p0[1] + px[1] * (gx - xa) + py[1] * (gy - ya)).astype(np.float32)
    fw = cv2.remap(f, fx, fy, cv2.INTER_LINEAR)
    mw = cv2.remap(m, gx.astype(np.float32), gy.astype(np.float32), cv2.INTER_LINEAR)
    vis = np.zeros((H, W, 3), np.float32); vis[..., 2] = mw / (mw.max() + 1e-6); vis[..., 1] = fw / (fw.max() + 1e-6)
    vis = np.clip(vis * 2.0 * 255, 0, 255).astype(np.uint8)
    sc = 700 / max(W, H); vis = cv2.resize(vis, (int(W * sc), int(H * sc)))
    cv2.putText(vis, f"{n} {r['score']}", (5, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
    tiles.append(vis)
h = max(t.shape[0] for t in tiles)
row = np.concatenate([np.pad(t, ((0, h - t.shape[0]), (0, 4), (0, 0))) for t in tiles], 1)
cv2.imwrite(out, row); print(out, row.shape)
