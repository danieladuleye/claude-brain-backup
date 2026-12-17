# Red panda RP2 - built from RP_DESIGN.md (cat head grammar on a bear-stocky body). exec into a namespace.
# Pack frame: local Y up, -Z forward, X sideways (left = -X). Ground Y = G.
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())

G = -1.55
RUST = "#b9481f"; RUSTD = "#7e2e16"; BUFF = "#e2a467"; FLANK = "#93361a"; WHITE = "#f6f0e6"; BLACK = "#2b2220"; PAW = "#1d1716"
NOSE = "#1a1414"; PUPIL = "#140f0e"; EARIN = "#efe0c8"; CHIN = "#e6ddd0"; EYEW = "#ffffff"
FZ = -1.95                                   # head front face
# tail spine (z, yc, half w, half h): 13 sections -> 12 rings; ring pairs share a bone (tail_1..tail_6)
_SP = [(0.85, 0.05, 0.26), (1.2, -0.02, 0.32), (1.6, -0.04, 0.38), (2.0, 0.02, 0.41), (2.4, 0.14, 0.41), (2.75, 0.32, 0.38), (3.02, 0.55, 0.30), (3.2, 0.8, 0.15)]
def _spine(u):                                  # u 0..1 along the tail, piecewise-linear
    x = u * (len(_SP) - 1); i = min(int(x), len(_SP) - 2); f = x - i; a, b = _SP[i], _SP[i + 1]
    return tuple(a[k] + (b[k] - a[k]) * f for k in range(3))
TAIL = [(_spine(i / 12)[0], _spine(i / 12)[1], _spine(i / 12)[2], _spine(i / 12)[2] * 0.97) for i in range(13)]
TCOL = [RUST, RUST, BUFF] * 3 + [RUST, RUSTD, RUSTD]
CUT = -1.0


def sym(pts):
    return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]


def sect(z, yc, hw, hh, c=0.3):
    a, b = hw * c, hh * c
    return [(hw, yc + hh - b, z), (hw - a, yc + hh, z), (-hw + a, yc + hh, z), (-hw, yc + hh - b, z),
            (-hw, yc - hh + b, z), (-hw + a, yc - hh, z), (hw - a, yc - hh, z), (hw, yc - hh + b, z)]


def build(coll, matrix, name):
    p = Pet()
    nv0 = len(p.bm.verts)
    # ---------- head: trapezoid box, no chamfers. rust top, white lower face by knife
    hz1 = -0.95
    p.hull(sym([(0.66, -0.3, FZ), (0.66, -0.3, hz1), (0.58, 0.82, FZ), (0.58, 0.82, hz1)]), RUST)
    p.knife(p.last, [((0, 0.28, 0), (0, 1, 0))], lambda c: WHITE if (c.y < 0.28 and c.z < -1.0) else RUST)
    for s in (1, -1):
        P = lambda q, z: [(s * x, y, z) for x, y in q]
        # eye: white plate, black pupil proud of it
        p.hull(P([(0.11, 0.28), (0.40, 0.29), (0.40, 0.61), (0.11, 0.60)], FZ + 0.01) + P([(0.11, 0.28), (0.40, 0.29), (0.40, 0.61), (0.11, 0.60)], FZ - 0.03), EYEW)
        p.hull(P([(0.16, 0.32), (0.35, 0.33), (0.35, 0.56), (0.16, 0.555)], FZ) + P([(0.16, 0.32), (0.35, 0.33), (0.35, 0.56), (0.16, 0.555)], FZ - 0.05), PUPIL)
        # white eyebrow spot
        p.hull(P([(0.14, 0.65), (0.37, 0.66), (0.34, 0.79), (0.17, 0.78)], FZ + 0.01) + P([(0.14, 0.65), (0.37, 0.66), (0.34, 0.79), (0.17, 0.78)], FZ - 0.015), WHITE)
        # rust tear streak: eye corner down beside the muzzle
        q = [(0.25, 0.285), (0.40, 0.285), (0.37, -0.02), (0.29, 0.0)]
        p.hull(P(q, FZ + 0.01) + P(q, FZ - 0.015), RUST)
        # cheek ruff: faceted white two-spike wedge flaring out of the lower head side
        p.hull([(s * 0.6, -0.3, -1.85), (s * 0.6, 0.24, -1.82), (s * 0.6, -0.3, -1.2), (s * 0.6, 0.18, -1.25),
                (s * 0.86, 0.02, -1.68), (s * 0.86, 0.0, -1.58), (s * 0.8, -0.33, -1.62), (s * 0.8, -0.35, -1.5)], WHITE)
    # ---------- muzzle, nose, mouth, chin (jaw)
    p.hull(sym([(0.30, -0.25, -1.9), (0.30, 0.22, -1.9), (0.22, -0.17, -2.36), (0.2, 0.14, -2.36)]), WHITE)
    p.hull([(x, y, z) for x, y in [(-0.11, 0.17), (0.11, 0.17), (0.06, 0.08), (-0.06, 0.08)] for z in (-2.39, -2.3)], NOSE)
    p.box((-0.014, 0.014), (-0.06, 0.08), (-2.38, -2.34), NOSE)
    p.box((-0.075, 0.075), (-0.08, -0.058), (-2.38, -2.34), NOSE)
    p.box((-0.19, 0.19), (-0.33, -0.2), (-2.28, -1.9), CHIN)
    # ---------- ears: big triangles, splayed + yawed, cream bowl with white rim
    a = math.radians(14)
    for s in (1, -1):
        bx, by, zc = s * 0.40, 0.70, -1.35
        def ep(u, v, z):
            x, y = bx + s * (u * math.cos(a) + v * math.sin(a)), by - u * math.sin(a) + v * math.cos(a)
            yw = s * math.radians(-12); dx, dz = x - bx, z - zc
            return (bx + dx * math.cos(yw) - dz * math.sin(yw), y, zc + dx * math.sin(yw) + dz * math.cos(yw))
        p.hull([ep(u, v, -1.2) for u, v in [(-0.31, 0.0), (0.31, 0.0), (0.02, 0.80)]] +
               [ep(u, v, -1.45) for u, v in [(-0.28, 0.06), (0.28, 0.06), (0.02, 0.72)]], RUST)
        front = [f for f in p.last if f.normal.z < -0.8]
        if front: p.inset(front, 0.07, 0.05, EARIN, WHITE)
    p.bm.verts.ensure_lookup_table()
    from mathutils import Vector as _V
    piv = _V((0, -0.1, -1.0)); HS = 1.17
    for v in list(p.bm.verts)[nv0:]: v.co = piv + (v.co - piv) * HS + _V((0, 0.06, 0))
    # ---------- body: low wide prism. black chest + belly
    prof = [(-0.25, -1.2), (0.2, -1.1), (0.34, -0.7), (0.42, 0.45), (0.3, 0.9), (0.0, 1.05), (-0.55, 1.0), (-0.85, 0.6), (-0.85, -0.8), (-0.6, -1.15)]
    p.prism_x(prof, -0.6, 0.6, RUST)
    seed = [f for f in p.bm.faces if abs(f.calc_center_median().x - 0.6) < 1e-3 and abs(f.normal.x - 1) < 1e-3]
    p.knife(seed, [((0, -0.5, 0), (0, 1, 0)), ((0, -0.22, 0), (0, 1, 0)), ((0, 0, -0.95), (0, 0, 1))],
            lambda c: BLACK if (c.y < -0.5 or (c.z < -0.95 and c.y < 0.0)) else (FLANK if c.y < -0.22 else RUST))
    # ---------- legs: short thick black columns, knee knife ring
    for s in (1, -1):
        # front leg: upper + lower blocks overlapping at the knee (rigid hinge, no stretched band)
        p.hull([(s * x, y, z) for x in (0.30, 0.62) for y, z in [(-0.3, -1.1), (-0.3, -0.56), (CUT - 0.06, -0.6), (CUT - 0.06, -1.07)]], BLACK)
        p.hull([(s * x, y, z) for x in (0.315, 0.605) for y, z in [(CUT + 0.06, -1.06), (CUT + 0.06, -0.605), (G + 0.17, -0.62), (G + 0.17, -1.05)]], BLACK)
        p.hull([(s * x, y, z) for x in (0.29, 0.66) for y, z in [(0.1, 0.36), (0.1, 1.0), (-0.72, 1.02), (-0.8, 0.52), (-0.4, 0.3)]], RUSTD)
        # shoulder / upper-arm panel: dark, tapering into the black foreleg
        p.hull([(s * x, y, z) for x in (0.5, 0.65) for y, z in [(0.12, -0.92), (0.12, -0.5), (-0.55, -0.56), (-0.85, -0.66), (-0.85, -1.04), (-0.4, -1.12)]], BLACK)
        p.hull([(s * x, y, z) for x in (0.31, 0.62) for y, z in [(-0.68, 0.46), (-0.68, 0.9), (CUT - 0.06, 0.89), (CUT - 0.06, 0.48)]], BLACK)
        p.hull([(s * x, y, z) for x in (0.325, 0.605) for y, z in [(CUT + 0.06, 0.49), (CUT + 0.06, 0.885), (G + 0.17, 0.88), (G + 0.17, 0.5)]], BLACK)
        # paws: palm slab + 3 split toes poking forward
        for z0, z1 in ((-1.06, -0.6), (0.47, 0.91)):
            p.box((s * 0.29, s * 0.63), (G, G + 0.17), (z0, z1), PAW)
            for x0, x1 in ((0.29, 0.395), (0.41, 0.51), (0.525, 0.63)):
                p.box((s * x0, s * x1), (G, G + 0.115), (z0 - 0.15, z0 - 0.005), PAW)
    # ---------- tail: 6 ringed segments, own islands; buff rings narrower so each ring steps
    for i, (s0, s1) in enumerate(zip(TAIL, TAIL[1:])):
        k = 0.92 if TCOL[i] == BUFF else 1.0
        A = (s0[0], s0[1], s0[2] * k, s0[3] * k); B = (s1[0], s1[1], s1[2] * k, s1[3] * k)
        p.hull(sect(*A) + sect(*B), TCOL[i])
    return p.build(name, coll, matrix)


def pack_tone(ob):
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.07 * max(0.0, n.y) - 0.10 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.04 * abs(n.x)
        c = at.data[poly.index].color
        at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)


def paint(ob, name):
    pack_tone(ob)
    img = uv_and_paint(ob, name, size=1024, painted="flat", rim=True)
    ob.data.materials[0].node_tree.nodes["Atlas"].interpolation = "Closest"
    return img


BONES = {
    "root": ((0, G, 0), (0, G + 1, 0), None),
    "body": ((0, -0.25, 0.9), (0, -0.25, -1.0), "root"),
    "neck": ((0, -0.1, -1.0), (0, 0.2, -1.3), "body"),
    "head": ((0, 0.2, -1.3), (0, 1.0, -1.3), "neck"),
    "jaw": ((0, -0.23, -2.0), (0, -0.23, -2.4), "head"),
    "ear_L": ((-0.47, 0.9, -1.41), (-0.7, 1.75, -1.41), "head"),
    "ear_R": ((0.47, 0.9, -1.41), (0.7, 1.75, -1.41), "head"),
    "fleg_L": ((-0.46, -0.35, -0.83), (-0.46, G, -0.83), "body"),
    "fleg_R": ((0.46, -0.35, -0.83), (0.46, G, -0.83), "body"),
    "bleg_L": ((-0.47, -0.2, 0.69), (-0.47, G, 0.69), "body"),
    "bleg_R": ((0.47, -0.2, 0.69), (0.47, G, 0.69), "body"),
}
for i in range(6):
    BONES["tail_%d" % (i + 1)] = ((0, TAIL[2 * i][1], TAIL[2 * i][0]), (0, TAIL[2 * i + 2][1], TAIL[2 * i + 2][0]), "body" if i == 0 else "tail_%d" % i)
CUTS = {"fleg": CUT, "bleg": CUT}
TMID = [TAIL[2 * i + 1][0] for i in range(6)]


def owner(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]
    side = "L" if c[0] < 0 else "R"
    if mx[1] < G + 0.25: return ("fleg_" if c[2] < 0 else "bleg_") + side
    if abs(c[0]) > 0.25 and ((mn[1] < -1.2 and mx[1] < 0.15) or (mx[1] < -0.2 and mn[1] < -0.9)):
        return ("fleg_" if c[2] < 0 else "bleg_") + side
    if abs(c[0]) > 0.25 and c[2] > 0.1 and mn[1] < -0.55 and mx[1] < 0.15 and mx[0] - mn[0] < 0.5:
        return "bleg_" + side
    if abs(c[0]) < 0.05 and mn[2] > 0.8 and mx[0] - mn[0] < 0.95:          # tail ring -> its pair's bone
        return "tail_%d" % (1 + min(range(12), key=lambda i: abs(TAIL[i][0] - mn[2])) // 2)
    if c[1] > 0.95 and mn[1] > 0.4: return "ear_" + side
    if c[2] < -1.8 and mx[1] < -0.15: return "jaw"
    if c[2] < -0.9 and mx[1] > -0.1: return "head"
    return "body"


def rigid_knees(me):
    """after build_quadruped: each leg block is 100% upper or lower bone by its centroid (rigid hinge, zero stretch)"""
    import bmesh
    pairs = [(u, u.replace("leg", "shin")) for u in ("fleg_L", "fleg_R", "bleg_L", "bleg_R")]
    bm = bmesh.new(); bm.from_mesh(me.data); dl = bm.verts.layers.deform.verify(); VG = me.vertex_groups
    for up, sh in pairs:
        gu, gs = VG[up].index, VG[sh].index; seen = set()
        for v in bm.verts:
            if v in seen or not (gu in v[dl] or gs in v[dl]): continue
            I = [v]; st = [v]; seen.add(v)
            while st:
                g = st.pop()
                for e in g.link_edges:
                    w = e.other_vert(g)
                    if w not in seen: seen.add(w); I.append(w); st.append(w)
            if any(len(x[dl]) and any(VG[k].name.startswith("paw_") for k in x[dl].keys()) for x in I): continue
            cy = sum(x.co.y for x in I) / len(I); tgt = gu if cy > CUT else gs
            for x in I:
                for k in (gu, gs):
                    if k in x[dl]: del x[dl][k]
                x[dl][tgt] = 1.0
    bm.to_mesh(me.data); bm.free(); me.data.update()
