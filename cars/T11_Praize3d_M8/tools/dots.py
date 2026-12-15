"""Find Blender edit-mode vertex dots in a frame and number them on an image.
Usage: dots.py FRAME.png x0 y0 x1 y1 OUT.png [thr] [minarea] -> prints id x y"""
import sys, numpy as np, cv2
a = sys.argv; img = cv2.imread(a[1]); x0, y0, x1, y1 = map(int, a[2:6]); out = a[6]
thr = int(a[7]) if len(a) > 7 else 70; mina = int(a[8]) if len(a) > 8 else 10
g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)[y0:y1, x0:x1]
dark = (g < thr).astype(np.uint8)
# remove thin lines: opening with a 3x3 keeps blobs >= 3px thick
blob = cv2.morphologyEx(dark, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(blob)
pts = [(cen[i][0] + x0, cen[i][1] + y0, st[i][4]) for i in range(1, n) if mina <= st[i][4] <= 80]
vis = img.copy()
for i, (x, y, ar) in enumerate(pts):
    cv2.circle(vis, (int(x), int(y)), 5, (0, 0, 255), 1)
    cv2.putText(vis, str(i), (int(x) + 4, int(y) - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.35, (0, 0, 255), 1)
cv2.imwrite(out, vis[y0:y1, x0:x1])
for i, (x, y, ar) in enumerate(pts): print(i, round(x, 1), round(y, 1), ar)
