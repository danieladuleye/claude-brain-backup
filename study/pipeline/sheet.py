# frame sheet: sheet.py video out.jpg start_s end_s step_s [cols] [tile_w]
import sys, cv2, numpy as np
v, out, a, b, st = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
cols = int(sys.argv[6]) if len(sys.argv) > 6 else 6
tw = int(sys.argv[7]) if len(sys.argv) > 7 else 220
cap = cv2.VideoCapture(v); fps = cap.get(cv2.CAP_PROP_FPS) or 30
tiles = []; t = a
while t <= b + 1e-6:
    cap.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, fr = cap.read()
    if not ok: break
    h = int(fr.shape[0] * tw / fr.shape[1]); fr = cv2.resize(fr, (tw, h))
    cv2.putText(fr, f"{t:.2f}s", (4, 16), 0, 0.5, (0, 255, 255), 2); tiles.append(fr); t += st
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]
cv2.imwrite(out, np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
print(len(tiles), "tiles", fps, "fps", cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps, "s")
