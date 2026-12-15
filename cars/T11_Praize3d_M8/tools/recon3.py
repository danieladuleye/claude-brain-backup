"""Reconstruct an edit-mode mesh (verts + edges) from three calibrated ortho frames.
Verts: every (top,front,side) dot triple with consistent shared coordinates is a candidate; a greedy set cover
keeps the lowest-residual candidates until every dot is explained. Edges: a pair is joined when a dark line
runs between its projections in all three frames.
Usage: recon3.py EPDIR stage_cal.json top.png,top.txt front.png,front.txt side.png,side.txt OUT.json [tol]"""
import sys, os, json, itertools
import numpy as np, cv2
E = sys.argv[1]; cal = json.load(open(os.path.join(E, sys.argv[2])))
views = {}
for v, arg in zip(('top', 'front', 'side'), sys.argv[3:6]):
    png, txt = arg.split(',')
    img = cv2.imread(os.path.join(E, png), cv2.IMREAD_GRAYSCALE)
    pts = np.array([[float(t) for t in l.split()[1:3]] for l in open(os.path.join(E, txt))])
    views[v] = (img, pts)
out = sys.argv[6]; tol = float(sys.argv[7]) if len(sys.argv) > 7 else 7
def mm(v, x, y): c = cal[v]; return (x - c['x0']) * c['ka'], (y - c['y0']) * c['kb']
def px(v, a, b): c = cal[v]; return a / c['ka'] + c['x0'], b / c['kb'] + c['y0']
T = np.array([mm('top', *p) for p in views['top'][1]])    # X, Y
F = np.array([mm('front', *p) for p in views['front'][1]])  # X, Z
S = np.array([mm('side', *p) for p in views['side'][1]])   # Y, Z
cands = []
for i, (X, Y) in enumerate(T):
    if X < -15: continue
    for j, (Xf, Zf) in enumerate(F):
        if abs(Xf - X) > tol or Xf < -15: continue
        for k, (Ys, Zs) in enumerate(S):
            if abs(Ys - Y) > tol or abs(Zs - Zf) > tol: continue
            r = abs(Xf - X) + abs(Ys - Y) + abs(Zs - Zf)
            cands.append((r, i, j, k, ((X + Xf) / 2, (Y + Ys) / 2, (Zf + Zs) / 2)))
cands.sort()
used = {'t': set(), 'f': set(), 's': set()}; verts = []
# pass 1: candidates that explain at least one unexplained dot, lowest residual first
for r, i, j, k, p in cands:
    if i in used['t'] and j in used['f'] and k in used['s']: continue
    if any(np.linalg.norm(np.array(p) - np.array(q['p'])) < 4 for q in verts): continue
    verts.append(dict(p=[round(c, 1) for c in p], t=i, f=j, s=k, r=round(r, 1)))
    used['t'].add(i); used['f'].add(j); used['s'].add(k)
miss = {v: sorted(set(range(len(views[v][1]))) - used[v[0]]) for v in views}
def line_ok(v, a, b):
    img = views[v][0]; (x0, y0), (x1, y1) = a, b
    L = np.hypot(x1 - x0, y1 - y0)
    if L < 3: return True
    n = int(L); ts = np.linspace(0.15, 0.85, max(n // 2, 4))
    xs = (x0 + (x1 - x0) * ts).round().astype(int); ys = (y0 + (y1 - y0) * ts).round().astype(int)
    vals = []
    for x, y in zip(xs, ys):
        if 0 <= y < img.shape[0] - 1 and 0 <= x < img.shape[1] - 1: vals.append(img[y - 1:y + 2, x - 1:x + 2].min())
    return len(vals) > 0 and np.mean(np.array(vals) < 75) > 0.9
P = np.array([v['p'] for v in verts]); edges = []
proj = {'top': lambda p: px('top', p[0], p[1]), 'front': lambda p: px('front', p[0], p[2]), 'side': lambda p: px('side', p[1], p[2])}
for a, b in itertools.combinations(range(len(P)), 2):
    if np.linalg.norm(P[a] - P[b]) > 450: continue
    if all(line_ok(v, proj[v](P[a]), proj[v](P[b])) for v in ('top', 'front', 'side')): edges.append((a, b))
json.dump(dict(verts=verts, edges=edges, miss=miss, cands=len(cands)), open(out, 'w'))
print('cands', len(cands), 'verts', len(verts), 'edges', len(edges), 'missing dots', {k: len(v) for k, v in miss.items()})
