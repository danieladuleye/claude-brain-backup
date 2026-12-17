"""Sheep v1 - custom pack-style animal on the goat/llama construction. Loaded by install_sheep.py (exec into a namespace)."""
import bpy, math
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
G = -2.0
import os as _os
VARIANT = _os.environ.get("SHEEP_WOOL", "G")
CREASE = "#e3d4b6"
WOOL = "#f0e5cc"; CAP = "#faf3e1"; PUFF = "#e9dcbf"; FACE = "#2f2a2a"; HOOF = "#4d4540"; EARIN = "#9a7470"; MOUTH = "#160f0f"
EYEW = "#f6f6f6"; PUPIL = "#120e0d"; NOSTRIL = "#1b1515"
def tuft(x0, x1, yc, zc, ry, rz, c=0.32):
    """octagonal wool puff (chamfered rectangle in Y-Z) extruded along X"""
    a, b = ry * c, rz * c
    return [(yc - ry + a, zc - rz), (yc + ry - a, zc - rz), (yc + ry, zc - rz + b), (yc + ry, zc + rz - b),
            (yc + ry - a, zc + rz), (yc - ry + a, zc + rz), (yc - ry, zc + rz - b), (yc - ry, zc - rz + b)], x0, x1
def sym(pts): return pts + [(-x, y, z) for x, y, z in pts if abs(x) > 1e-4]

# ---- wool: ONE watertight mesh = exact-boolean union of a few big chamfered solids, flat facets, zig-zag hem
def cbox(x0, x1, y0, y1, z0, z1, c=0.18, cy=None):
    """chamfered cuboid points (all 12 edges chamfered, goat-torso look)"""
    cy = c if cy is None else cy; P = []
    for X, sx in ((x0, 1), (x1, -1)):
        for Y, sy in ((y0, 1), (y1, -1)):
            for Z, sz in ((z0, 1), (z1, -1)):
                P += [(X + sx * c, Y + sy * cy, Z), (X + sx * c, Y, Z + sz * c), (X, Y + sy * cy, Z + sz * c)]
    return P

def hull_solid(pts):
    import bmesh as _bm
    bm = _bm.new(); vs = [bm.verts.new(q) for q in pts]
    r = _bm.ops.convex_hull(bm, input=vs)
    junk = list({v for v in r["geom_interior"] + r["geom_unused"] if isinstance(v, _bm.types.BMVert)})
    if junk: _bm.ops.delete(bm, geom=junk, context="VERTS")
    _bm.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm

def band_solid(a, z0, z1, k, ytop, ybot, teeth, depth, t=0.22, flare=0.06, seed=1):
    """closed skirt ring round a chamfered-rect footprint; bottom edge is a zig-zag (alternate verts drop)"""
    import bmesh as _bm, random as _r
    R = _r.Random(seed)
    def ring(a_, z0_, z1_, k_):
        c = [(a_ - k_, z1_), (a_, z1_ - k_), (a_, z0_ + k_), (a_ - k_, z0_), (-a_ + k_, z0_), (-a_, z0_ + k_), (-a_, z1_ - k_), (-a_ + k_, z1_)]
        L = [math.dist(c[i], c[(i + 1) % 8]) for i in range(8)]; tot = sum(L); out = []
        for j in range(teeth * 2):
            s = tot * j / (teeth * 2); i = 0
            while s > L[i]: s -= L[i]; i += 1
            f = s / L[i]; A, B = c[i], c[(i + 1) % 8]
            out.append((A[0] + (B[0] - A[0]) * f, A[1] + (B[1] - A[1]) * f))
        return out
    O = ring(a, z0, z1, k); I = ring(a - t, z0 + t, z1 - t, max(0.02, k - t * 0.4))
    bm = _bm.new(); n = len(O)
    drop = [(depth * R.uniform(0.75, 1.25) if j % 2 == 0 else 0.0) for j in range(n)]
    cx = 0.0; cz = (z0 + z1) / 2
    def push(p, d):
        dx, dz = p[0] - cx, p[1] - cz; L_ = math.hypot(dx, dz) or 1
        return (p[0] + dx / L_ * d, p[1] + dz / L_ * d)
    ot = [bm.verts.new((x, ytop, z)) for x, z in O]
    ob = [bm.verts.new((push(O[j], flare)[0], ybot - drop[j], push(O[j], flare)[1])) for j in range(n)]
    it = [bm.verts.new((x, ytop, z)) for x, z in I]
    ib = [bm.verts.new((I[j][0], ybot - drop[j] * 0.6 + 0.04, I[j][1])) for j in range(n)]
    for j in range(n):
        q = (j + 1) % n
        bm.faces.new((ot[j], ot[q], ob[q], ob[j])); bm.faces.new((it[q], it[j], ib[j], ib[q]))
        bm.faces.new((ot[q], ot[j], it[j], it[q])); bm.faces.new((ob[j], ob[q], ib[q], ib[j]))
    _bm.ops.triangulate(bm, faces=[f for f in bm.faces])   # bent quads -> planar facets
    _bm.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return bm

def union_into(p, solids, collar=True):
    solids = solids + ([] if not collar else [hull_solid(cbox(-0.64, 0.64, -0.45, 0.95, -2.02, -1.2, 0.22))])   # wool collar: overlaps the head back, no gap
    """exact boolean union of bmesh solids -> appended into the pet bmesh as ONE island; returns new faces"""
    import bmesh as _bm
    obs = []
    for i, s in enumerate(solids):
        me = bpy.data.meshes.new("_wu%d" % i); s.to_mesh(me); s.free()
        o = bpy.data.objects.new("_wu%d" % i, me); bpy.context.scene.collection.objects.link(o); obs.append(o)
    base = obs[0]
    for o in obs[1:]:
        m = base.modifiers.new("u", "BOOLEAN"); m.operation = "UNION"; m.solver = "MANIFOLD"; m.object = o
        o.hide_set(True)
    dg = bpy.context.evaluated_depsgraph_get(); ev = base.evaluated_get(dg)
    bm = _bm.new(); bm.from_mesh(ev.to_mesh()); ev.to_mesh_clear()
    _bm.ops.dissolve_limit(bm, angle_limit=math.radians(1.0), verts=bm.verts[:], edges=bm.edges[:])
    _bm.ops.remove_doubles(bm, verts=bm.verts[:], dist=0.004)
    for o in obs:
        me = o.data; bpy.data.objects.remove(o, do_unlink=True); bpy.data.meshes.remove(me)
    vm = {v: p.bm.verts.new(v.co) for v in bm.verts}; nf = []
    for f in bm.faces:
        try: nf.append(p.bm.faces.new([vm[v] for v in f.verts]))
        except ValueError: pass
    bm.free(); return nf

def tone_wool(p, faces, ycap):
    for f in faces:
        n = f.normal; c = f.calc_center_median()
        if n.y < -0.35: col = CREASE
        elif n.y > 0.55 and c.y > ycap: col = CAP
        else: col = WOOL
        p._tag([f], col)

def tier_solid(a, z0, z1, ytop, ybot, depth, pitch=0.36, t=0.2, flare=0.0):
    """square-cornered skirt tier: rectangular ring, corners are verts, zig-zag teeth at a fixed pitch (computed)"""
    import bmesh as _bm
    def ring(a_, z0_, z1_, ns=None):
        C = [(a_, z1_), (a_, z0_), (-a_, z0_), (-a_, z1_)]; out = []; cnt = []
        for i in range(4):
            A, B = C[i], C[(i + 1) % 4]; L = math.dist(A, B)
            n = ns[i] if ns else max(2, 2 * round(L / (2 * pitch)))   # even per edge -> every corner is a tooth tip
            cnt.append(n); out += [(A[0] + (B[0] - A[0]) * j / n, A[1] + (B[1] - A[1]) * j / n) for j in range(n)]
        return out, cnt
    O, cnt = ring(a, z0, z1); I, _ = ring(a - t, z0 + t, z1 - t, cnt); n = len(O)
    h = max(1e-3, ytop - ybot); ft = flare * (h + depth) / h      # tips lie on the SAME slanted side plane -> no pleats
    Ob, _ = ring(a + flare, z0 - flare, z1 + flare, cnt); Ot, _ = ring(a + ft, z0 - ft, z1 + ft, cnt)
    Ob = [Ot[j] if j % 2 == 0 else Ob[j] for j in range(len(Ob))]
    bm = _bm.new(); drop = [depth if j % 2 == 0 else 0.0 for j in range(n)]
    ot = [bm.verts.new((x, ytop, z)) for x, z in O]; ob = [bm.verts.new((Ob[j][0], ybot - drop[j], Ob[j][1])) for j in range(n)]
    it = [bm.verts.new((x, ytop, z)) for x, z in I]; ib = [bm.verts.new((I[j][0], ybot + 0.05, I[j][1])) for j in range(n)]
    for j in range(n):
        q = (j + 1) % n
        bm.faces.new((ot[j], ot[q], ob[q], ob[j])); bm.faces.new((it[q], it[j], ib[j], ib[q]))
        bm.faces.new((ot[q], ot[j], it[j], it[q])); bm.faces.new((ob[j], ob[q], ib[q], ib[j]))
    _bm.ops.triangulate(bm, faces=[f for f in bm.faces if f.normal.y < -0.3])     # only the hem undersides; side walls stay planar
    _bm.ops.recalc_face_normals(bm, faces=bm.faces[:]); return bm

def wool_tiers(p):
    """v14: crown slab + 3 parallel tiers, each 0.06 wider/longer, fixed drop H, same teeth pitch; square collar tier"""
    A0, Z0, Z1, TOP, H, D, STEP = 0.68, -1.48, 1.56, 0.52, 0.52, 0.2, 0.05
    box = lambda x, y, z: hull_solid([(i, j, k) for i in x for j in y for k in z])
    R = 0.0   # crown: ONE block with a gentle crisp ridge (hip-roof), no pads
    S = [hull_solid([(x, y, z) for x in (-A0, A0) for y in (-0.95, TOP) for z in (Z0, Z1)] +
                    [(x, TOP + R, z) for x in (-0.34, 0.34) for z in (Z0 + 0.3, Z1 - 0.3)])]
    for i in range(3):
        yt = TOP - i * H - (0.0 if i == 0 else 0.0)
        S.append(tier_solid(A0 - 0.04 + STEP * i, Z0 + 0.04 - STEP * i, Z1 - 0.04 + STEP * i, yt + (0.0 if i == 0 else 0.04), yt - H, D, flare=0.15))
    S.append(box((-0.5, 0.5), (0.0, 0.92), (-1.96, -1.3)))                         # square neck wool block
    S.append(tier_solid(0.5, -1.96, -1.3, 0.92, 0.6, D, pitch=0.26, t=0.16, flare=0.08))
    S.append(tier_solid(0.54, -2.02, -1.26, 0.62, 0.2, D, pitch=0.26, t=0.16, flare=0.08))   # two stacked neck tiers, llama style    # collar: same tier construction
    faces = union_into(p, S, collar=False); tone_wool(p, faces, TOP - 0.1)

def wool(p, v=None):
    v = v or VARIANT
    if v == "G": return wool_tiers(p)
    # body footprint: goat torso +15% -> x +-0.89, y -1.2..0.62, z -1.62..1.72
    if v == "A":   # big chunky clumps: core + 3 back clumps + 2 side bulges per side + zig-zag skirt
        S = [hull_solid(cbox(-0.8, 0.8, -1.05, 0.38, -1.55, 1.65, 0.24)),
             hull_solid(cbox(-0.62, 0.62, 0.0, 0.66, -1.5, -0.38, 0.2)),     # shoulder clump
             hull_solid(cbox(-0.68, 0.68, 0.0, 0.58, -0.55, 0.62, 0.2)),     # mid back
             hull_solid(cbox(-0.6, 0.6, 0.0, 0.62, 0.42, 1.62, 0.2)),        # rump clump
             hull_solid(cbox(-0.9, 0.9, -0.85, 0.15, -1.25, -0.15, 0.22)),   # front side bulge
             hull_solid(cbox(-0.92, 0.92, -0.9, 0.1, 0.25, 1.4, 0.22)),      # hind side bulge
             band_solid(0.86, -1.5, 1.6, 0.36, -0.55, -1.12, 13, 0.2, seed=3)]
        tone_wool(p, union_into(p, S), 0.45)
    elif v == "B": # coarse faceted hull of a rounded barrel, a few points pushed out as big tufts, + zig-zag skirt
        import random as _r
        R = _r.Random(7); P = []
        for i in range(7):
            z = -1.55 + 3.2 * i / 6
            for j in range(7):
                a = math.pi * (j / 6.0)
                x = 0.84 * math.cos(a); y = -0.3 + 0.88 * math.sin(a) * (0.92 if i in (0, 6) else 1)
                zz = z * (0.93 if j in (0, 6) else 1)
                k = 1.0 + (R.uniform(0.06, 0.14) if (i + j) % 2 == 0 else 0)
                P.append((x * k, -0.3 + (y + 0.3) * k, zz))
        P += [(x, -1.0, z) for x in (-0.82, 0.82) for z in (-1.45, 1.6)]
        S = [hull_solid(P), band_solid(0.86, -1.5, 1.62, 0.36, -0.55, -1.12, 13, 0.2, seed=3)]
        tone_wool(p, union_into(p, S), 0.4)
    elif v == "C": # llama tiers: core + wide cap slab with zig-zag hem + skirt + chest collar, fused
        S = [hull_solid(cbox(-0.78, 0.78, -1.0, 0.45, -1.55, 1.62, 0.22)),
             band_solid(0.88, -1.6, 1.7, 0.4, 0.6, 0.0, 12, 0.22, t=0.3, seed=5),
             hull_solid(cbox(-0.86, 0.86, 0.25, 0.64, -1.58, 1.68, 0.24, 0.16)),
             band_solid(0.86, -1.5, 1.6, 0.36, -0.5, -1.12, 13, 0.2, seed=3)]
        tone_wool(p, union_into(p, S), 0.45)
    elif v in ("D", "E", "F"): # C + rounded crown: big low back clumps break the table top, fewer bigger hem teeth
        cl = {"D": 0.14, "E": 0.2, "F": 0.2}[v]
        S = [hull_solid(cbox(-0.78, 0.78, -1.0, 0.42, -1.55, 1.62, 0.24)),
             band_solid(0.88, -1.6, 1.7, 0.42, 0.52, -0.05, 9 if v != "D" else 12, 0.26, t=0.3, seed=5),
             hull_solid(cbox(-0.84, 0.84, 0.2, 0.56, -1.58, 1.68, 0.3, 0.18)),
             hull_solid(cbox(-0.6, 0.6, 0.3, 0.56 + cl, -1.45, -0.35, 0.22, 0.14)),
             hull_solid(cbox(-0.64, 0.64, 0.3, 0.6 + cl, -0.5, 0.6, 0.22, 0.14)),
             hull_solid(cbox(-0.58, 0.58, 0.3, 0.54 + cl, 0.45, 1.55, 0.22, 0.14)),
             band_solid(0.86, -1.5, 1.6, 0.38, -0.5, -1.12, 11 if v != "D" else 13, 0.22, seed=3)]
        if v == "F":   # cheek flare: a short third tier hanging under the cap at the shoulders and hips only
            S.append(band_solid(0.9, -1.35, 1.45, 0.4, 0.05, -0.42, 10, 0.18, t=0.25, seed=9))
        tone_wool(p, union_into(p, S), 0.5)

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
    # --- wool: ONE dense mesh per wool mass (body, forelock, tail), smooth shaded, deformed into cloud lumps
    def woolblob(box, cuts, seed, nb, rad, amp, hem=0.0, dome=0.0, taper=0.0, capy=None):
        import bmesh as _bm, random as _r
        from mathutils import Vector as _V
        R = _r.Random(seed); (X0, X1), (Y0, Y1), (Z0, Z1) = box
        for v in p.bm.verts: v.tag = True
        res = _bm.ops.create_cube(p.bm, size=2.0)
        _bm.ops.subdivide_edges(p.bm, edges=list({e for v in res["verts"] for e in v.link_edges}), cuts=cuts, use_grid_fill=True)
        wv = [v for v in p.bm.verts if not v.tag]
        for v in p.bm.verts: v.tag = False
        wf = list({f for v in wv for f in v.link_faces})
        ss = lambda e0, e1, x: (lambda k: k * k * (3 - 2 * k))(min(1.0, max(0.0, (x - e0) / (e1 - e0))))
        blobs = []
        while len(blobs) < nb:
            c = _V((R.uniform(-1, 1), R.uniform(-0.8, 1), R.uniform(-1, 1)))
            if c.length > 0.25: blobs.append((c.normalized(), R.uniform(rad * 0.75, rad * 1.25)))
        for v in wv:
            u, w_, t = v.co.x, v.co.y, v.co.z
            r = (abs(u) ** 3.0 + abs(w_) ** 3.0 + abs(t) ** 3.0) ** (1 / 3.0)
            u, w_, t = u / r, w_ / r, t / r
            n = _V((u, w_, t)).normalized()
            puff = 0.0
            for c, rd in blobs:
                k = max(0.0, 1 - (n - c).length / rd); puff = max(puff, k * k * (3 - 2 * k))
            front = max(0.0, -t - 0.55) / 0.45 * taper
            cx, cy = (X0 + X1) / 2, (Y0 + Y1) / 2
            x = cx + u * (X1 - X0) / 2 * (1 - 0.26 * front)
            y = cy + 0.22 * front * (Y1 - Y0) / 2 + w_ * (Y1 - Y0) / 2 * (1 - 0.22 * front)
            z = Z0 + (t + 1) / 2 * (Z1 - Z0)
            rim = math.hypot(u, t)
            th = math.atan2(t * 1.6, u)
            hang = hem * (0.5 + 0.5 * math.cos(13 * th)) ** 1.4 * ss(0.55, 0.92, rim) * ss(-0.25, -0.7, w_)
            dm = dome * ss(-0.75, -1.0, w_) * (1 - ss(0.3, 0.8, rim))
            low = ss(-0.2, -0.8, w_) if hem else 0.0
            d = _V((u, w_ * 0.85, t * 0.7)).normalized()
            k = puff * (1 - 0.7 * low)
            v.co = _V((x, y - hang + dm, z)) + d * (amp * k)
            v[_pf] = k
        for f in wf: f.smooth = True
        cut = (Y0 + Y1) / 2 + 0.7 * (Y1 - Y0) / 2 if capy is None else capy
        for f in wf: p._tag([f], CAP if f.calc_center_median().y > cut else WOOL)
    wool(p)
    p.box((-0.36, 0.36), (0.0, 0.95), (-2.1, -1.3), FACE)     # neck core (hidden in collar; keeps head joined when it pitches)
    # crown tuft: camel/llama construction - one zig-zag prism, spikes leaning forward over the brow
    p.prism_x([(1.26, -1.9), (1.26, -2.8), (1.44, -2.94), (1.46, -2.76), (1.62, -2.74), (1.56, -2.56), (1.72, -2.48),
               (1.6, -2.32), (1.7, -2.18), (1.56, -2.06), (1.6, -1.92)], -0.38, 0.38, CAP)
    p.box((-0.17, 0.17), (-0.2, 0.22), (1.62, 1.98), WOOL)                    # tail stub
    # --- head (black), Roman-nose muzzle, jaw gap
    p.box((-0.53, 0.53), (0.3, 1.32), (-2.86, -1.86), FACE)
    p.hull(sym([(0.44, 1.18, -2.84), (0.44, 0.38, -2.84), (0.4, 1.04, -3.22), (0.35, 0.78, -3.48), (0.35, 0.38, -3.46)]), FACE)
    for f in p.last:
        if f.normal.y < -0.8: p._tag([f], MOUTH)
    # throat/under-jaw: belongs to the HEAD (static) so nothing hangs; only the chin in front of the hinge opens
    p.hull(sym([(0.4, 0.06, -1.95), (0.4, 0.37, -1.95), (0.4, 0.06, -2.88), (0.4, 0.37, -2.88)]), FACE)
    p.hull(sym([(0.38, 0.08, -2.84), (0.38, 0.355, -2.84), (0.31, 0.12, -3.3), (0.31, 0.345, -3.38)]), FACE)
    for f in p.last:
        if f.normal.y > 0.8: p._tag([f], MOUTH)
    # closed mouth: thin dark slit between muzzle and chin, goat style
    p.box((-0.33, 0.33), (0.335, 0.39), (-3.42, -2.95), MOUTH)
    p.box((0.11, 0.27), (0.58, 0.7), (-3.5, -3.45), NOSTRIL, mirror=True)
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

def corner_colours(ob):
    """FACE partcol -> CORNER partcol. flat blocks keep one colour per face; on smooth wool each corner takes its vertex's
    colour (average of the smooth faces round it, crest-lightened by the 'puff' value) so the tones blend, no checker."""
    me = ob.data; fa = me.attributes["partcol"]; pf = me.attributes.get("puff")
    fc = [tuple(fa.data[i].color) for i in range(len(me.polygons))]
    acc = {}
    for poly in me.polygons:
        if not poly.use_smooth: continue
        for vi in poly.vertices:
            a_ = acc.setdefault(vi, [0, 0, 0, 0]); c = fc[poly.index]
            a_[0] += c[0]; a_[1] += c[1]; a_[2] += c[2]; a_[3] += 1
    me.attributes.remove(fa)
    ca = me.attributes.new("partcol", "FLOAT_COLOR", "CORNER")
    for poly in me.polygons:
        n = poly.normal
        for li in poly.loop_indices:
            vi = me.loops[li].vertex_index
            if poly.use_smooth:
                a_ = acc[vi]; c = [a_[i] / a_[3] for i in range(3)]
                k = 0.88 + 0.16 * (pf.data[vi].value if pf else 0.5)          # lump crests catch light, creases sink
                vn = me.vertices[vi].normal
                k *= 1.0 + 0.06 * max(0.0, vn.y) - 0.14 * max(0.0, -vn.y)     # top lit, belly in shade
            else:
                c = fc[poly.index][:3]
                k = 1.0 + 0.07 * max(0.0, n.y) - 0.12 * max(0.0, -n.y) + 0.03 * max(0.0, -n.z) - 0.05 * abs(n.x)
            ca.data[li].color = (c[0] * k, c[1] * k, c[2] * k, 1.0)

def paint(ob, name):
    pack_tone(ob)
    return uv_and_paint(ob, name, size=1024, painted="flat", rim=True)
