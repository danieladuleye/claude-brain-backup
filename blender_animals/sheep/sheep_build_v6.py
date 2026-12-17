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
    # --- wool: ONE dense mesh, smooth shaded. subdivided cube -> superellipsoid barrel -> soft cloud lumps pushed out
    #     along the normal -> scalloped hem hanging round the lower sides -> belly domed up inside the hem.
    #     colour per face: cap/wool by height, lump crests lighter, creases darker (painted, not geometry tricks)
    import bmesh as _bm, random as _r
    from mathutils import Vector as _V
    R = _r.Random(11)
    for v in p.bm.verts: v.tag = True
    res = _bm.ops.create_cube(p.bm, size=2.0)
    _bm.ops.subdivide_edges(p.bm, edges=list({e for v in res["verts"] for e in v.link_edges}), cuts=11, use_grid_fill=True)
    wverts = [v for v in p.bm.verts if not v.tag]
    for v in p.bm.verts: v.tag = False
    wf = list({f for v in wverts for f in v.link_faces})
    X0, Y0, Y1, Z0, Z1 = 1.0, -1.08, 0.92, -2.05, 1.72
    ss = lambda e0, e1, x: (lambda k: k * k * (3 - 2 * k))(min(1.0, max(0.0, (x - e0) / (e1 - e0))))
    blobs = []
    while len(blobs) < 46:
        c = _V((R.uniform(-1, 1), R.uniform(-0.75, 1), R.uniform(-1, 1)))
        if c.length > 0.2: blobs.append((c.normalized(), R.uniform(0.3, 0.46)))
    puffv = {}
    for v in wverts:
        u, w_, t = v.co.x, v.co.y, v.co.z
        r = (abs(u) ** 3.0 + abs(w_) ** 3.0 + abs(t) ** 3.0) ** (1 / 3.0)
        u, w_, t = u / r, w_ / r, t / r
        n = _V((u, w_, t)).normalized()
        puff = 0.0
        for c, rad in blobs:
            k = max(0.0, 1 - (n - c).length / rad); puff = max(puff, k * k * (3 - 2 * k))
        front = max(0.0, -t - 0.55) / 0.45
        sx = X0 * (1 - 0.26 * front); sy0, sy1 = Y0 + 0.45 * front, Y1 + 0.04 * front
        x = u * sx; y = (sy0 + sy1) / 2 + w_ * (sy1 - sy0) / 2; z = Z0 + (t + 1) / 2 * (Z1 - Z0)
        rim = math.hypot(u, t)                                    # 1 on the sides, 0 under the belly centre
        th = math.atan2(t * 1.6, u)                               # angle round the body (stretched: body is long)
        scal = (0.5 + 0.5 * math.cos(13 * th)) ** 1.4
        hang = 0.19 * scal * ss(0.55, 0.92, rim) * ss(-0.25, -0.7, w_)
        dome = 0.14 * ss(-0.75, -1.0, w_) * (1 - ss(0.3, 0.8, rim))
        low = ss(-0.2, -0.8, w_)                                   # lumps fade out on the underside
        d = _V((u, w_ * 0.85, t * 0.7)).normalized()
        v.co = _V((x, y - hang + dome, z)) + d * (0.12 * puff * (1 - 0.7 * low))
        puffv[v] = puff * (1 - 0.7 * low)
    for f in wf: f.smooth = True; f.normal_update()
    def mix(h, k):
        c = [int(h[i:i + 2], 16) for i in (1, 3, 5)]
        return "#%02x%02x%02x" % tuple(min(255, int(x * k)) for x in c)
    for f in wf:
        pv = sum(puffv[v] for v in f.verts) / len(f.verts)
        base = CAP if f.calc_center_median().y > 0.45 else WOOL
        p._tag([f], mix(base, 0.9 + 0.12 * pv))
    # --- head (black), Roman-nose muzzle, jaw gap
    p.box((-0.53, 0.53), (0.3, 1.32), (-2.86, -1.86), FACE)
    p.hull(sym([(0.44, 1.18, -2.84), (0.44, 0.38, -2.84), (0.4, 1.04, -3.22), (0.35, 0.78, -3.48), (0.35, 0.38, -3.46)]), FACE)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    # lower jaw: runs back under the whole head (supported), mouth gap shows only under the muzzle
    p.hull(sym([(0.4, 0.06, -1.95), (0.4, 0.37, -1.95), (0.4, 0.06, -2.86), (0.4, 0.37, -2.9), (0.31, 0.12, -3.3), (0.31, 0.325, -3.4)]), FACE)
    for f in p.last:
        if f.normal.y > 0.8 and f.calc_center_median().z < -2.9: p._tag([f], MOUTH)
    # mouth: thin dark slit between muzzle and chin, recessed (goat construction) - closed but reads as a mouth
    p.box((-0.3, 0.3), (0.3, 0.385), (-3.38, -2.92), MOUTH)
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

_rim_mask_flat = rim_mask
def rim_mask(ob, size, width):
    sm = [p.use_smooth for p in ob.data.polygons]
    if not any(sm): return _rim_mask_flat(ob, size, width)
    import numpy as _np
    full = _rim_mask_flat(ob, size, width)
    # rebuild with smooth faces masked out: bake which texels belong to smooth faces and zero the rim there
    me = ob.data; uv = me.uv_layers.active.data; m = _np.zeros((size, size), bool)
    for p in me.polygons:
        if not p.use_smooth: continue
        pts = _np.array([[uv[l].uv.x * size, uv[l].uv.y * size] for l in p.loop_indices])
        x0, y0 = _np.floor(pts.min(0)).astype(int); x1, y1 = _np.ceil(pts.max(0)).astype(int)
        m[max(y0 - 2, 0):min(y1 + 3, size), max(x0 - 2, 0):min(x1 + 3, size)] = True
    full[m] = 0.0
    return full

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
