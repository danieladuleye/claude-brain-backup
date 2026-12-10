# dense.py video out start_s count step_frames x0 x1 y0 y1 [tile_w] [cols]
import sys, cv2, numpy as np
v, out = sys.argv[1], sys.argv[2]
st, n, sf = float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
x0, x1, y0, y1 = map(float, sys.argv[6:10])
tw = int(sys.argv[10]) if len(sys.argv) > 10 else 220
cols = int(sys.argv[11]) if len(sys.argv) > 11 else 8
cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS)
f0 = int(round(st * fps)); tiles = []
for i in range(n):
    cap.set(cv2.CAP_PROP_POS_FRAMES, f0 + i * sf); ok, f = cap.read()
    if not ok: break
    h, w = f.shape[:2]; f = f[int(h*y0):int(h*y1), int(w*x0):int(w*x1)]
    f = cv2.resize(f, (tw, int(tw * f.shape[0] / f.shape[1])))
    cv2.putText(f, f"+{i*sf}", (4, 18), 0, 0.55, (0, 255, 255), 2); tiles.append(f)
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out, np.vstack([np.hstack(tiles[k:k+cols]) for k in range(0, len(tiles), cols)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
