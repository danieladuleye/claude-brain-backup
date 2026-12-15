"""Draw a pure-python mesh (mm) over his calibrated frames: my edges red, my verts cyan.
Usage: overlay.py EPDIR module OUT.png view:frame.png:x0:y0:ka:kb[:crop x0,y0,x1,y1] ...
 view = top (a=X, b=Y) | front (a=X, b=Z) | side (a=Y, b=Z);  px = a/ka + x0, py = b/kb + y0"""
import sys, os, importlib.util
import numpy as np, cv2
E, mod, out = sys.argv[1], sys.argv[2], sys.argv[3]
spec = importlib.util.spec_from_file_location('m', mod); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
P = m.build()
cols = [(0, 0, 255), (0, 140, 255), (255, 0, 255), (0, 200, 0), (255, 120, 0), (0, 255, 255)]
tiles = []
for spec_ in sys.argv[4:]:
    parts = spec_.split(':'); view, fr = parts[0], parts[1]; x0, y0, ka, kb = map(float, parts[2:6])
    crop = list(map(int, parts[6].split(','))) if len(parts) > 6 else None
    img = cv2.imread(os.path.join(E, fr))
    def pr(p):
        a, b = {'top': (p[0], p[1]), 'front': (p[0], p[2]), 'side': (p[1], p[2])}[view]
        return int(round(a / ka + x0)), int(round(b / kb + y0))
    for k, (name, sh) in enumerate(P.items()):
        c = cols[k % len(cols)]
        for f in sh.f:
            for i in range(len(f)):
                cv2.line(img, pr(sh.v[f[i]]), pr(sh.v[f[(i + 1) % len(f)]]), c, 1, cv2.LINE_AA)
        for p in sh.v: cv2.circle(img, pr(p), 2, (255, 255, 0), -1)
    if crop: img = img[crop[1]:crop[3], crop[0]:crop[2]]
    tiles.append(img)
h = max(t.shape[0] for t in tiles)
row = np.concatenate([np.pad(t, ((0, h - t.shape[0]), (0, 6), (0, 0))) for t in tiles], 1)
cv2.imwrite(out, row); print(out, row.shape)
