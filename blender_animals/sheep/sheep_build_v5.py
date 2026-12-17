"""Sheep v1 - custom pack-style animal on the goat/llama construction. Loaded by install_sheep.py (exec into a namespace)."""
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
G = -2.0
WOOL = "#f0e5cc"; CAP = "#faf3e1"; PUFF = "#e9dcbf"; FACE = "#2f2a2a"; HOOF = "#4d4540"; EARIN = "#9a7470"; MOUTH = "#160f0f"
EYEW = "#f6f6f6"; PUPIL = "#120e0d"; NOSTRIL = "#1b1515"
def tuft(x0, x1, yc, zc, ry, rz, c=0.32):
    """octagonal wool puff (chamfered rectangle in Y-Z) extruded along X"""
    a, b = ry * c, rz * c
    return [(yc - ry + a, zc - rz), (yc + ry - a, zc - rz), (yc + ry, zc - rz + b), (yc + ry, zc + rz - b),
            (yc + ry - a, zc + rz), (yc - ry + a, zc + rz), (yc - ry, zc + rz - b), (yc - ry, zc - rz + b)], x0, x1
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

def build(coll, matrix, name):
    p = Pet()
    # --- legs (bottom first): black columns, top hidden inside the wool; knee knife ring for the joint
    LZ = {'f': (-1.12, -0.72), 'b': (0.86, 1.26)}
    for k, (z0, z1) in LZ.items():
        for s in (1, -1):
            p.box((s * 0.32, s * 0.72), (G + 0.17, -0.7), (z0, z1), FACE)
            p.knife(p.last, [((0, -1.4, 0), (0, 1, 0))], lambda c: FACE)
        # split hooves: two toes per foot, sticking forward a touch
        p.box((0.30, 0.505), (G, G + 0.19), (z0 - 0.09, z1 + 0.01), HOOF, mirror=True)
        p.box((0.525, 0.74), (G, G + 0.19), (z0 - 0.09, z1 + 0.01), HOOF, mirror=True)
    # --- wool: ONE mesh. subdivided box -> rounded superellipsoid barrel -> faceted puffs pushed out of the surface
    #     -> jagged hem round the belly. two tones by face height (cap lighter), no stacked slabs.
    import bmesh as _bm, random as _r
    from mathutils import Vector as _V
    R = _r.Random(7)
    for v in p.bm.verts: v.tag = True
    res = _bm.ops.create_cube(p.bm, size=2.0)
    cube_e = list({e for v in res["verts"] for e in v.link_edges})
    _bm.ops.subdivide_edges(p.bm, edges=cube_e, cuts=5, use_grid_fill=True)
    wverts = [v for v in p.bm.verts if not v.tag]
    for v in p.bm.verts: v.tag = False
    wf = list({f for v in wverts for f in v.link_faces})
    X0, Y0, Y1, Z0, Z1 = 1.04, -1.1, 0.95, -2.05, 1.72
    blobs = [(_V((R.uniform(-1, 1), R.uniform(-0.6, 1), R.uniform(-1, 1))).normalized(), R.uniform(0.28, 0.42)) for _ in range(30)]
    orig = {v: v.co.copy() for v in wverts}
    for v in wverts:
        u, w_, t = v.co.x, v.co.y, v.co.z                     # -1..1 cube coords
        r = (abs(u) ** 3.2 + abs(w_) ** 3.2 + abs(t) ** 3.2) ** (1 / 3.2)
        u, w_, t = u / r, w_ / r, t / r                       # superellipsoid: flat-ish sides, rounded corners
        n = _V((u, w_, t)).normalized()
        puff = sum(max(0.0, 1 - (n - c).length / rad) for c, rad in blobs)
        puff = min(puff, 1.0)
        front = max(0.0, -t - 0.55) / 0.45                    # front narrows into the neck collar
        sx = X0 * (1 - 0.28 * front); sy0, sy1 = Y0 + 0.5 * front, Y1 + 0.05 * front
        x = u * sx; y = (sy0 + sy1) / 2 + w_ * (sy1 - sy0) / 2; z = Z0 + (t + 1) / 2 * (Z1 - Z0)
        p_ = _V((x, y, z)); d = _V((u * 1.0, w_ * 0.8, t * 0.6)).normalized()
        v.co = p_ + d * (0.13 * puff)
    for v in wverts:                                          # jagged hem: every other column of the 2nd-lowest ring hangs down
        o = orig[v]
        if abs(o.y - (-1 + 1 / 3)) < 1e-3 and (abs(abs(o.x) - 1) < 1e-3 or abs(abs(o.z) - 1) < 1e-3):
            col = round((o.z + 1) * 3) if abs(abs(o.x) - 1) < 1e-3 else round((o.x + 1) * 3)
            if col % 2: v.co.y -= 0.2
        if abs(o.y + 1) < 1e-3: v.co.y = max(v.co.y, Y0 + 0.08) if abs(o.x) < 0.99 and abs(o.z) < 0.99 else v.co.y   # flat belly
    for f in wf: f.normal_update()
    p._tag([f for f in wf if f.calc_center_median().y > 0.5], CAP)
    p._tag([f for f in wf if f.calc_center_median().y <= 0.5], WOOL)
    # --- head (black), Roman-nose muzzle, jaw gap
    p.box((-0.53, 0.53), (0.3, 1.32), (-2.86, -1.86), FACE)
    p.hull(sym([(0.44, 1.18, -2.84), (0.44, 0.38, -2.84), (0.4, 1.04, -3.22), (0.35, 0.78, -3.48), (0.35, 0.38, -3.46)]), FACE)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    # lower jaw: runs back under the whole head (supported), mouth gap shows only under the muzzle
    p.hull(sym([(0.4, 0.06, -1.95), (0.4, 0.37, -1.95), (0.4, 0.06, -2.86), (0.4, 0.37, -2.86), (0.31, 0.12, -3.3), (0.31, 0.37, -3.42)]), FACE)
    for f in p.last:
        if f.normal.y > 0.8 and f.calc_center_median().z < -2.9: p._tag([f], MOUTH)
    p.box((0.11, 0.27), (0.58, 0.7), (-3.5, -3.45), NOSTRIL, mirror=True)
    # wool forelock on the crown, jagged top
    p.prism_x([(1.22, -2.8), (1.46, -2.78), (1.6, -2.55), (1.47, -2.42), (1.66, -2.2), (1.5, -2.06), (1.56, -1.9), (1.22, -1.84)], -0.47, 0.47, CAP)
    # eyes on the head sides: white plate + horizontal pupil (sheep)
    p.box((0.52, 0.6), (0.6, 1.06), (-2.78, -2.28), EYEW, mirror=True)
    p.box((0.58, 0.645), (0.72, 0.9), (-2.72, -2.34), PUPIL, mirror=True)
    # ears: flat sideways plates drooping ~15 deg, inner (front) face inset pink-grey
    for s in (1, -1):
        p.hull([(s * 0.48, 1.0, -2.24), (s * 0.48, 1.2, -2.24), (s * 0.48, 1.0, -2.06), (s * 0.48, 1.2, -2.06),
                (s * 1.2, 0.78, -2.28), (s * 1.2, 0.95, -2.28), (s * 1.2, 0.78, -2.14), (s * 1.2, 0.95, -2.14)], FACE)
        front = [f for f in p.last if f.normal.y < -0.6 or f.normal.z < -0.8]
        bottom = [f for f in p.last if f.normal.y < -0.6]
        if bottom: p.inset(bottom, 0.035, 0.015, EARIN, FACE)
    # tail: short wool stub
    p.box((-0.22, 0.22), (-0.2, 0.45), (1.55, 1.92), WOOL)
    return p.build(name, coll, matrix)

def pack_tone(ob):
    at = ob.data.attributes["partcol"]
    for poly in ob.data.polygons:
        n = poly.normal
        k = 1.0 + 0.07 * max(0.0, n.y) - 0.12 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.05 * abs(n.x)
        c = at.data[poly.index].color
        at.data[poly.index].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)

def paint(ob, name):
    pack_tone(ob)
    return uv_and_paint(ob, name, size=512, painted="flat", rim=True)
