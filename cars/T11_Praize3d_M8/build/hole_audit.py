"""Hole audit for the study car: finds missing faces that the render-profile QA allows (open edges are legal there).
Per sheet: boundary loops, pinch points (a boundary vert on >2 boundary edges = two holes touching) and loops that
are not on the sheet's outer border. Every closed hole loop must be listed in INTENDED (a real opening that gets its
own part: gill, intakes, grille) or it is reported as a defect.
Run: py -3.14 -I hole_audit.py [EP]    exit code 1 when a defect is found."""
import os, sys
from collections import defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m8_all

# intended openings: (sheet, centre X, Y, Z within 60 mm) -> name
INTENDED = [('fender', 945, -980, 540, 'gill slot'), ('bumper', 700, -2320, 370, 'corner intake')]

def loops(s):
    cnt = defaultdict(int)
    for f in s.f:
        for i in range(len(f)):
            a, b = f[i], f[(i + 1) % len(f)]
            if a != b: cnt[tuple(sorted((a, b)))] += 1
    bd = [e for e, c in cnt.items() if c == 1]
    on_mirror = lambda e: abs(s.v[e[0]][0]) < 1 and abs(s.v[e[1]][0]) < 1
    bd = [e for e in bd if not on_mirror(e)]
    adj = defaultdict(list)
    for a, b in bd: adj[a].append(b); adj[b].append(a)
    pinch = [v for v, n in adj.items() if len(n) > 2]
    # island of each vert (faces sharing verts), so each island's own outer border is not taken for a hole
    parent = list(range(len(s.v)))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    for f in s.f:
        for v in f[1:]: parent[find(v)] = find(f[0])
    used, out = set(), []
    for a, b in bd:
        if (a, b) in used: continue
        loop, prev, cur = [a], a, b; used |= {(a, b), (b, a)}
        while cur != a:
            loop.append(cur)
            nxt = [x for x in adj[cur] if x != prev and (cur, x) not in used]
            if not nxt: break
            used |= {(cur, nxt[0]), (nxt[0], cur)}; prev, cur = cur, nxt[0]
        out.append((loop, cur == a, find(a)))
    return out, pinch

def main():
    ep = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    bad = 0
    for name, s in m8_all.build(ep).items():
        ls, pinch = loops(s)
        holes = []
        for isl in {i for _, _, i in ls}:
            mine = [(l, c) for l, c, i in ls if i == isl]
            closed = sorted([l for l, c in mine if c], key=len, reverse=True)
            # the island's outer border is an open chain when it touches the mirror plane, else its longest loop
            holes += closed if any(not c for l, c in mine) else closed[1:]
        for l in holes:
            c = [sum(s.v[i][k] for i in l) / len(l) for k in range(3)]
            hit = [n for sh, x, y, z, n in INTENDED if sh == name and abs(c[0] - x) < 60 and abs(c[1] - y) < 60 and abs(c[2] - z) < 60]
            tag = f'ok ({hit[0]})' if hit else 'DEFECT'
            if not hit: bad += 1
            print(f'{name:15s} hole {len(l):2d} verts centre {[round(v) for v in c]} {tag}')
        for v in pinch:
            print(f'{name:15s} pinch vert {[round(c) for c in s.v[v]]} DEFECT'); bad += 1
    print('defects:', bad)
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
