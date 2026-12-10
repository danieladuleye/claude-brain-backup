# quick contact-sheet preview of stickman2 poses without Krita: preview.py out.jpg start end step
import sys, cv2, numpy as np
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
import stickman2 as S
out, a, b, st = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
tiles = []
for f in range(a, b + 1, st):
    img = np.full((480, 560, 3), (230, 239, 244), np.uint8)
    cv2.line(img, (0, S.G), (560, S.G), (58, 74, 90), 2)
    p = S.pose(f)
    def pl(base, k, col):
        (a1, b1) = p[k]; pts = np.array([base, a1, b1], np.int32)
        cv2.polylines(img, [pts], False, col, 6, cv2.LINE_AA)
    pl(p['hip'], 'leg_f', (150, 138, 138)); pl(p['sh'], 'arm_f', (150, 138, 138))
    cv2.polylines(img, [np.array([p['hip'], p['sh'], p['neck']], np.int32)], False, (36, 29, 29), 7, cv2.LINE_AA)
    cv2.circle(img, tuple(int(v) for v in p['head']), S.HEAD, (36, 29, 29), 5, cv2.LINE_AA)
    pl(p['hip'], 'leg_n', (36, 29, 29)); pl(p['sh'], 'arm_n', (36, 29, 29))
    cv2.putText(img, str(f), (8, 28), 0, 0.9, (0, 0, 200), 2)
    tiles.append(cv2.resize(img, (224, 192)))
cols = 8
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]))
