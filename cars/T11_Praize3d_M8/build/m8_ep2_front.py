"""Praize3d M8 study, episode 2 front details (study only, never shipped).
His bumper at 1:07-1:57 of episode 2 (Plane.001, frames f_68.5-f_127.5, sheet 02_ext2/full/grille_sheet.jpg) has a
kidney grille: a thick surround that turns into the opening, and 7 vertical slats per kidney, each a ridge
(two faces meeting at a crest, which reads as the double slat). The other openings stay open in his file; here every
opening gets a dark recess behind it (walls into the car + a back) so nothing reads as see-through: the car_18 rule
(each opening is filled by its own part), see NOTES.md "Episode 2 fixes".

Rims are found on the built panels, not retyped: rim() walks the open (boundary) edges of all panels between anchor
points, so the parts sit exactly on the holes' edges and follow any change to the panels.
"""
import math
from collections import defaultdict, deque
from m8_body import Sheet
from m8_bumper import face

def boundary_graph(P, skip=()):
    R = lambda p: tuple(round(c, 1) for c in p)
    cnt, pos = defaultdict(int), {}
    for n, s in P.items():
        if n in skip: continue
        for f in s.f:
            for i in range(len(f)):
                a, b = R(s.v[f[i]]), R(s.v[f[(i + 1) % len(f)]])
                if a != b: cnt[tuple(sorted((a, b)))] += 1
    adj = defaultdict(set)
    for (a, b), c in cnt.items():
        if c == 1 and not (abs(a[0]) < 0.5 and abs(b[0]) < 0.5):      # mirror-plane edges are not openings
            adj[a].add(b); adj[b].add(a)
    return adj

def snap(adj, p):
    return min(adj, key=lambda q: sum((q[k] - p[k]) ** 2 for k in range(3)))

def path(adj, a, b):
    prev, dq = {a: None}, deque([a])
    while dq:
        u = dq.popleft()
        if u == b: break
        for w in adj[u]:
            if w not in prev: prev[w] = u; dq.append(w)
    out, u = [], b
    while u is not None: out.append(u); u = prev[u]
    return out[::-1]

def rim(adj, anchors, closed):
    pts = [snap(adj, a) for a in anchors]
    out = []
    for a, b in zip(pts, pts[1:]): out += path(adj, a, b)[:-1]
    if closed: out += path(adj, pts[-1], pts[0])[:-1]
    else: out.append(pts[-1])
    return out

def add3(a, b, t=1.0): return tuple(a[k] + b[k] * t for k in range(3))

def recess(s, loop, d, depth, shrink, tag, open_mirror=False):
    """walls from the rim into the car along d, then a back (fan). open_mirror: loop starts and ends on X=0"""
    n = len(loop)
    c = [sum(p[k] for p in loop) / n for k in range(3)]
    rim_i = [s.add(p, (tag, 'r', i)) for i, p in enumerate(loop)]
    back = []
    for i, p in enumerate(loop):
        q = add3(p, d, depth)
        q = [q[k] + (c[k] - p[k]) * shrink if d[k] == 0 else q[k] for k in range(3)]
        if open_mirror and abs(p[0]) < 0.5: q[0] = 0.0
        back.append(s.add(tuple(q), (tag, 'b', i)))
    m = n - 1 if open_mirror else n
    for i in range(m):
        j = (i + 1) % n; s.f.append((rim_i[i], rim_i[j], back[j], back[i]))
    cb = [sum(s.v[i][k] for i in back) / n for k in range(3)]
    if open_mirror: cb[0] = 0.0
    ci = s.add(tuple(cb), (tag, 'c'))
    for i in range(m):
        j = (i + 1) % n; s.f.append((back[i], back[j], ci))
    return rim_i, back

def kidney(loop, divider=28.0, lip=26.0, depth=60.0, n_slats=7):
    """surround: rim -> inner ring (lip mm in, 10 mm back), divider strip at the centre line, tunnel, back, slats"""
    s = Sheet()
    n = len(loop)
    cx = sum(p[0] for p in loop) / n; cz = sum(p[2] for p in loop) / n
    inner = []
    for i, p in enumerate(loop):
        if abs(p[0]) < 0.5:
            dz = cz - p[2]; q = (divider, p[1] + 10, p[2] + math.copysign(lip, dz))
        else:
            vx, vz = cx - p[0], cz - p[2]; L = math.hypot(vx, vz)
            q = (p[0] + vx / L * lip, p[1] + 10, p[2] + vz / L * lip)
        inner.append(q)
    r = [s.add(p, ('kr', i)) for i, p in enumerate(loop)]
    ii = [s.add(p, ('ki', i)) for i, p in enumerate(inner)]
    for i in range(n - 1): s.f.append((r[i], r[i + 1], ii[i + 1], ii[i]))
    s.f.append((r[-1], r[0], ii[0], ii[-1]))                      # divider face between the kidneys (X 0..28)
    s.mark(ii + [ii[0]]); s.mark(r)                               # crisp surround edges (his Mark Sharp at 1:57)
    # tunnel straight back (no shrink, so slat ends sit on its walls) and the back
    bk = [s.add((p[0], p[1] + depth, p[2]), ('kb', i)) for i, p in enumerate(inner)]
    for i in range(n): j = (i + 1) % n; s.f.append((ii[i], ii[j], bk[j], bk[i]))
    cb = tuple(sum(s.v[i][k] for i in bk) / n for k in range(3)); c = s.add(cb, ('kc',))
    for i in range(n): j = (i + 1) % n; s.f.append((bk[i], bk[j], c))
    # slats: vertical ridges 30 mm behind the inner ring, from the tunnel's top wall to its bottom wall
    xs = [p[0] for p in inner]
    x0, x1 = divider + 28, max(xs) - 34
    for k in range(n_slats):
        x = x0 + (x1 - x0) * k / (n_slats - 1)
        hits = []
        for i in range(n):
            a, b = inner[i], inner[(i + 1) % n]
            if (a[0] - x) * (b[0] - x) <= 0 and a[0] != b[0]:
                t = (x - a[0]) / (b[0] - a[0]); hits.append(tuple(a[q] + (b[q] - a[q]) * t for q in range(3)))
        if len(hits) < 2: continue
        top, bot = max(hits, key=lambda h: h[2]), min(hits, key=lambda h: h[2])
        rows = []
        for t in (0.0, 0.5, 1.0):
            y = top[1] + (bot[1] - top[1]) * t + 30 - (8 if t == 0.5 else 0)   # crest bows forward at mid height
            z = top[2] + (bot[2] - top[2]) * t
            rows.append([s.add((x - 9, y + 8, z), ('sl', k, t, 0)), s.add((x, y, z), ('sl', k, t, 1)),
                         s.add((x + 9, y + 8, z), ('sl', k, t, 2))])
        ids = s.grid([[s.v[i] for i in row] for row in rows], ('slat', k))
        s.mark([row[1] for row in ids])
    return s

def build(P):
    adj = boundary_graph(P, skip=('gill_vent',))
    out = {}
    # kidney: hood nose edge (centre -> nose corner), cheek inner column, grille lip back to the centre line
    k_rim = rim(adj, [(0, -2372, 712), (458, -2339, 680), (444, -2403, 590), (0, -2488, 488)], closed=False)
    out['kidney_grille'] = kidney([tuple(map(float, p)) for p in k_rim])
    # headlight: fender's lower front edge round to the bumper's headlight row
    h_rim = rim(adj, [(458, -2339, 680), (470, -2345, 676), (850, -2021, 759), (925, -2150, 625)], closed=True)
    hs = Sheet(); recess(hs, [tuple(map(float, p)) for p in h_rim], (0, 1, 0), 70, 0.15, 'hl')
    out['headlight_recess'] = hs
    # intakes: the corner intake (closed, in the bumper) and the centre intake (open at the centre line)
    ds = Sheet()
    c_rim = rim(adj, [face(500, 444, 22), face(812, 480, 10), face(842, 285, 10), face(567, 282, 30)], closed=True)
    recess(ds, [tuple(map(float, p)) for p in c_rim], (0, 1, 0), 120, 0.2, 'ci')
    m_rim = rim(adj, [face(0, 471), face(375, 470, 8), face(458, 258, 22), face(0, 231)], closed=False)
    recess(ds, [tuple(map(float, p)) for p in m_rim], (0, 1, 0), 120, 0.15, 'mi', open_mirror=True)
    out['intake_ducts'] = ds
    return out
