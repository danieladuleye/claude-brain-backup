"""L10 - Grant Abbitt treasure chest (h_SkyfhyKek) modelled 1:1 in shape, then hand-painted with the L09 method.
Zones (material index while building): 0 wood (recessed panels), 1 iron (raised frame + walls), 2 gold (lock), 3 keyhole.
blender -b --factory-startup --python build_chest.py -- <outdir>"""
import bpy, bmesh, sys, os, math
import numpy as np
from mathutils import Matrix, Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
RES = 2048; rng = np.random.default_rng(10)
W, D = 1.25, 1.0                    # half width (X, scaled out slightly - step 1) and half depth
ZB, ZS, ZT = -1.0, 0.32, 1.42       # bottom, lid seam, lid top
BAND = 0.37                         # raised frame width
WOOD, IRON, GOLD, HOLE = 0, 1, 2, 3

def cut(bm, axis, vals):
    for v in vals:
        no = Vector((0, 0, 0)); no[axis] = 1; co = Vector((0, 0, 0)); co[axis] = v
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)
def box(x0, x1, y0, y1, z0, z1):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(x1 - x0, y1 - y0, z1 - z0), verts=bm.verts)
    bmesh.ops.translate(bm, vec=((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), verts=bm.verts)
    return bm
def recess(bm, faces, depth, mat_floor=WOOD, weld_y=None):
    """step 2: E, extrude the panel faces INWARD; floor = wood, new side walls = iron"""
    if not faces: return
    n = faces[0].normal.copy()
    res = bmesh.ops.extrude_face_region(bm, geom=faces)
    nv = [g for g in res['geom'] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, vec=-n * depth, verts=nv)
    old = {v for f in faces for v in f.verts}
    bmesh.ops.delete(bm, geom=faces, context='FACES_ONLY')
    if weld_y is not None:          # front/back edge: drop the strip onto the floor instead of a hidden coplanar wall
        tm = {}
        for v in old:
            if abs(abs(v.co.y) - weld_y) < 1e-4 and abs(abs(v.co.x) - (W - BAND)) > 1e-3:
                tgt = min(nv, key=lambda q: (q.co - (v.co - n * depth)).length)
                tm[v] = tgt
        bmesh.ops.weld_verts(bm, targetmap=tm)
        nv = [q for q in nv if q.is_valid]
    newf = [g for g in res['geom'] if isinstance(g, bmesh.types.BMFace) and g.is_valid]
    for f in newf:
        f.normal_update(); f.material_index = mat_floor if f.normal.dot(n) > 0.9 else IRON
    return newf
def faces_where(bm, nrm, test):
    return [f for f in bm.faces if f.normal.dot(Vector(nrm)) > 0.9 and test(f.calc_center_median())]

# ---------------- BASE (steps 1-2, 5, 7)
bm = box(-W, W, -D, D, ZB, ZS)
cut(bm, 0, (-(W - BAND), W - BAND)); cut(bm, 1, (-(D - BAND), D - BAND)); cut(bm, 2, (ZB + 0.30, ZS - 0.22))
for f in bm.faces: f.material_index = IRON
pz = lambda c: ZB + 0.30 < c.z < ZS - 0.22
for s in (-1, 1):
    recess(bm, faces_where(bm, (0, s, 0), lambda c: abs(c.x) < W - BAND and pz(c)), 0.17)      # front/back panel
    recess(bm, faces_where(bm, (s, 0, 0), lambda c: abs(c.y) < D - BAND and pz(c)), 0.15)      # side panels
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
for v in bm.verts:                  # step 5 "more of a ball": narrow bottom, widest just under the seam
    t = (v.co.z - ZB) / (ZS - ZB); s = 0.78 + 0.25 * math.sin(t * math.pi / 1.6)
    s *= 0.9 if v.co.z < ZB + 1e-3 else 1.0          # roll the bottom edge in
    v.co.x *= s; v.co.y *= s
base_bm = bm

# ---------------- LID (steps 3-4, 6, 8)
LZ0 = ZS - 0.05                     # lid bottom sinks into the base a touch (no coplanar faces)
bm = box(-W, W, -D, D, LZ0, ZT)
cut(bm, 0, (-(W - BAND), W - BAND)); cut(bm, 1, (-(D - BAND), D - BAND), ); cut(bm, 1, (-0.45, 0.45)); cut(bm, 0, (-(W - 0.12), W - 0.12, -(W - BAND - 0.03), W - BAND - 0.03)); cut(bm, 2, (ZS + 0.18, ZT - 0.30))
for f in bm.faces: f.material_index = IRON
lz = lambda c: ZS + 0.18 < c.z < ZT - 0.30
for s in (-1, 1):
    recess(bm, faces_where(bm, (0, s, 0), lambda c: abs(c.x) < W - BAND and lz(c)), 0.15)      # step 4 lid front panel
    recess(bm, faces_where(bm, (s, 0, 0), lambda c: abs(c.y) < D - BAND and lz(c)), 0.17)      # side window
for f in faces_where(bm, (0, 0, 1), lambda c: abs(c.x) < W - BAND - 0.03): f.material_index = WOOD   # step 3 indentation between end straps:
for v in bm.verts:                                                                                     # lower the middle top verts (GG slide)
    if abs(v.co.z - ZT) < 1e-4 and abs(v.co.x) < W - BAND - 0.01: v.co.z -= 0.16
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
H = lambda ay: np.interp(ay, [0, 0.45, D - BAND, D + 0.2], [ZT, ZT - 0.08, ZT - 0.3, ZT - 0.62])  # faceted arch (step 3)
for v in bm.verts:
    t = (v.co.z - LZ0) / (ZT - LZ0); top = H(abs(v.co.y))
    v.co.z = LZ0 + t * (top - LZ0)
    ax = abs(v.co.x)
    if ax > W - 1e-3: v.co.z -= 0.24 * t ** 3
    elif ax > W - 0.13: v.co.z -= 0.06 * t ** 3
    sx = 1.045 - 0.07 * t ** 1.5                               # step 8: lid a bit bigger than the base, tapering up
    v.co.x *= sx * (1.0 + 0.0 * t); v.co.y *= 1.05 - 0.05 * t
lid_bm = bm

# ---------------- LOCK (step 10)
fy = -D * 1.05                      # lid front plane
bm = box(-0.44, 0.44, fy - 0.26, fy + 0.3, ZS - 0.46, ZS + 0.44)
cut(bm, 2, (ZS + 0.02,))            # loop cut round the middle
for f in bm.faces: f.material_index = GOLD
back = [f for f in bm.faces if f.normal.y > 0.9]; bmesh.ops.delete(bm, geom=back, context='FACES')   # delete back face
for v in bm.verts:
    if v.co.z < ZS - 0.4: v.co.x *= 0.62; v.co.y += 0.05 if v.co.y < fy else 0     # taper the bottom
    if abs(v.co.z - (ZS + 0.02)) < 1e-4 and v.co.y < fy: v.co.y += 0.07             # middle section pulled back
bv = [e for e in bm.edges if not e.is_boundary]
bmesh.ops.bevel(bm, geom=bv, offset=0.05, segments=1, affect='EDGES', clamp_overlap=True)
front = max((f for f in bm.faces if f.normal.y < -0.9 and f.calc_center_median().z > ZS), key=lambda f: f.calc_area())
ins = bmesh.ops.inset_individual(bm, faces=[front], thickness=0.0, depth=0.0)
inner = front                       # inset returns the centre face as the original
cen = inner.calc_center_median()
# knife-style keyhole: tall zigzag hexagon
vs = sorted(inner.verts, key=lambda v: math.atan2(v.co.z - cen.z, v.co.x - cen.x))
shape = [(0.055, -0.12), (0.03, 0.12), (-0.03, 0.12), (-0.055, -0.12)]
for v, (dx, dz) in zip(vs, [(0.07, -0.17), (0.075, 0.14), (-0.06, 0.16), (-0.08, -0.15)]):
    v.co.x = cen.x + dx; v.co.z = cen.z - 0.02 + dz
inner.material_index = HOLE
r = bmesh.ops.extrude_face_region(bm, geom=[inner])
bmesh.ops.translate(bm, vec=(0, 0.09, 0), verts=[g for g in r['geom'] if isinstance(g, bmesh.types.BMVert)])
for g in r['geom']:
    if isinstance(g, bmesh.types.BMFace): g.material_index = HOLE
bmesh.ops.delete(bm, geom=[inner], context='FACES_ONLY')
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
lock_bm = bm

# ---------------- objects, bevel weights (step 9), apply, wobble + notches (steps 11-12)
mats = []
for nm in ('Wood', 'Iron', 'Gold', 'Hole'):
    m = bpy.data.materials.new('tmp_' + nm); mats.append(m)
def make(name, bm, bevel=0.0):
    bw = bm.edges.layers.float.new('bevel_weight_edge')
    for e in bm.edges:
        if len(e.link_faces) == 2:
            f1, f2 = e.link_faces
            if f1.material_index == IRON and f2.material_index == IRON and f1.normal.angle(f2.normal) > math.radians(35):
                convex = (f2.calc_center_median() - f1.calc_center_median()).dot(f1.normal) < 0
                if convex: e[bw] = 1.0
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    if bevel:
        md = ob.modifiers.new('Bevel', 'BEVEL'); md.width = bevel; md.limit_method = 'WEIGHT'; md.segments = 1; md.use_clamp_overlap = True
        bpy.context.view_layer.objects.active = ob; ob.select_set(True)
        bpy.ops.object.modifier_apply(modifier='Bevel'); ob.select_set(False)
    return ob
base = make('Chest_Base', base_bm, 0.045); lid = make('Chest_Lid', lid_bm, 0.045); lock = make('Chest_Lock', lock_bm)

blobs = [(Vector(rng.uniform(-1.4, 1.4, 3)), rng.uniform(0.35, 0.7), Vector(rng.normal(0, 1, 3)).normalized() * rng.uniform(0.05, 0.09)) for _ in range(34)]
def wobble(ob, amt=1.0):            # proportional-edit wobble, done after mirror+bevel are applied so it is asymmetric
    for v in ob.data.vertices:
        d = Vector()
        for c, rad, vec in blobs:
            w = math.exp(-((v.co - c).length / rad) ** 2); d += vec * w
        v.co += d * amt
def notches(ob, n, seed):           # step 12: V dink on random convex frame edges (bevel mid cut + slide = a pushed-in mid vertex)
    r_ = np.random.default_rng(seed)
    bm = bmesh.new(); bm.from_mesh(ob.data); bm.edges.ensure_lookup_table()
    cand = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_length() > 0.2 and
            all(f.material_index == IRON for f in e.link_faces) and e.link_faces[0].normal.angle(e.link_faces[1].normal) > math.radians(25)]
    pick = [cand[i] for i in r_.choice(len(cand), min(n, len(cand)), replace=False)]
    for e in pick:
        if not e.is_valid: continue
        nrm = (e.link_faces[0].normal + e.link_faces[1].normal).normalized()
        a0 = e.verts[0].co.copy()
        res = bmesh.ops.subdivide_edges(bm, edges=[e], cuts=3, use_grid_fill=False)
        new = [g for g in res['geom_inner'] if isinstance(g, bmesh.types.BMVert)]
        if len(new) == 3:
            new.sort(key=lambda v: (v.co - a0).length)
            new[1].co -= nrm * r_.uniform(0.03, 0.05)
    bmesh.ops.connect_verts_nonplanar(bm, faces=bm.faces[:], angle_limit=math.radians(8))
    bm.to_mesh(ob.data); bm.free()
wobble(base); wobble(lid); wobble(lock, 0.6)
notches(base, 12, 1); notches(lid, 10, 2)
lv = lock.data.vertices                                        # push lock verts slightly off-kilter
for v in lv: v.co += Vector(rng.normal(0, 0.006, 3))

def cleanup(ob):                     # QA: loose wire edges + hidden back-to-back face pairs (recess walls meeting the arch)
    bm = bmesh.new(); bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-4)
    bmesh.ops.delete(bm, geom=[e for e in bm.edges if not e.link_faces], context='EDGES')
    cen = {}; kill = set()
    for f in bm.faces:
        k = tuple(round(c, 3) for c in f.calc_center_median())
        if k in cen and cen[k].normal.dot(f.normal) < -0.95: kill |= {f, cen[k]}
        cen[k] = f
    bmesh.ops.delete(bm, geom=list(kill), context='FACES')
    bm.to_mesh(ob.data); bm.free(); return len(kill)
print('CLEANUP', [cleanup(o) for o in (base, lid, lock)])
lowz = min((o.matrix_world @ v.co).z for o in (base, lid, lock) for v in o.data.vertices)
for o in (base, lid, lock):           # rest on the ground plane, origin at the floor
    for v in o.data.vertices: v.co.z -= lowz
ZB, ZS, ZT = ZB - lowz, ZS - lowz, ZT - lowz
# ---------------- UV: all three unwrapped together into one texture
for ob in (base, lid, lock): ob.select_set(True)
bpy.context.view_layer.objects.active = base
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=math.radians(50), island_margin=0.004)
bpy.ops.uv.pack_islands(rotate=True, margin=0.006)
bpy.ops.object.mode_set(mode='OBJECT')

# ---------------- rasterise every texel -> 3D point, face normal, zone, edge distances
P = np.zeros((RES, RES, 3), np.float32); N = np.zeros((RES, RES, 3), np.float32); M = np.zeros((RES, RES), bool)
Z = np.full((RES, RES), -1, np.int8); EX = np.full((RES, RES), 9.0, np.float32); CC = np.full((RES, RES), 9.0, np.float32)
OB = np.zeros((RES, RES), np.int8)
def seg_dist(p, a, b):
    ab = b - a; t = np.clip(((p - a) @ ab) / max(ab @ ab, 1e-12), 0, 1)
    return np.linalg.norm(p - (a + t[..., None] * ab), axis=-1)
for oi, ob in enumerate((base, lid, lock)):
    me = ob.data; me.calc_loop_triangles(); uvl = me.uv_layers.active.data
    bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
    convex, concave = {}, {}
    for f in bm.faces:
        cv, cc = [], []
        for e in f.edges:
            if len(e.link_faces) != 2: cv.append(e); continue
            g = e.link_faces[0] if e.link_faces[1] == f else e.link_faces[1]
            if f.normal.angle(g.normal) < math.radians(28): continue
            (cv if (g.calc_center_median() - f.calc_center_median()).dot(f.normal) < 0 else cc).append(e)
        convex[f.index] = [(np.array(e.verts[0].co), np.array(e.verts[1].co)) for e in cv]
        concave[f.index] = [(np.array(e.verts[0].co), np.array(e.verts[1].co)) for e in cc]
    bm.free()
    for t in me.loop_triangles:
        uv = np.array([uvl[l].uv for l in t.loops]) * RES; co = np.array([me.vertices[v].co for v in t.vertices])
        x0, y0 = np.floor(uv.min(0)).astype(int) - 2; x1, y1 = np.ceil(uv.max(0)).astype(int) + 2
        xs, ys = np.meshgrid(np.arange(max(x0, 0), min(x1, RES)), np.arange(max(y0, 0), min(y1, RES)))
        if xs.size == 0: continue
        px = np.stack([xs + .5, ys + .5], -1); a, b, c_ = uv; v0, v1 = b - a, c_ - a; d = v0[0] * v1[1] - v1[0] * v0[1]
        if abs(d) < 1e-9: continue
        w = px - a; l1_ = (w[..., 0] * v1[1] - v1[0] * w[..., 1]) / d; l2_ = (v0[0] * w[..., 1] - w[..., 0] * v0[1]) / d; l0 = 1 - l1_ - l2_
        ins = (l0 >= -0.01) & (l1_ >= -0.01) & (l2_ >= -0.01)
        if not ins.any(): continue
        pos = (l0[..., None] * co[0] + l1_[..., None] * co[1] + l2_[..., None] * co[2])[ins]
        yy, xx = ys[ins], xs[ins]
        P[yy, xx] = pos; N[yy, xx] = np.array(t.normal); M[yy, xx] = True; Z[yy, xx] = me.polygons[t.polygon_index].material_index; OB[yy, xx] = oi
        ex = np.full(len(pos), 9.0); cc = np.full(len(pos), 9.0)
        for a_, b_ in convex[t.polygon_index]: ex = np.minimum(ex, seg_dist(pos, a_, b_))
        for a_, b_ in concave[t.polygon_index]: cc = np.minimum(cc, seg_dist(pos, a_, b_))
        EX[yy, xx] = ex; CC[yy, xx] = cc
x, y, z = P[..., 0], P[..., 1], P[..., 2]
nx, ny, nz = N[..., 0], N[..., 1], N[..., 2]

def hexc(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
def noise1(t, seed, n=64):
    tab = np.random.default_rng(seed).random(n + 1); t = np.mod(t, n); i = np.clip(np.floor(t).astype(int), 0, n - 1); f = np.clip(t - i, 0, 1); f = f * f * (3 - 2 * f)
    return tab[i] * (1 - f) + tab[i + 1] * f
def noise2(a, b, seed): return noise1(a + 7.1 * noise1(b * 1.3, seed + 1), seed) * 0.6 + noise1(b + 3.3 * noise1(a * 1.1, seed + 2), seed + 3) * 0.4
def mix(img, col, a): a = np.clip(a, 0, 1)[..., None]; return img * (1 - a) + col * a
def screen(img, col, a): a = np.clip(a, 0, 1)[..., None]; return img * (1 - a) + (1 - (1 - img) * (1 - col)) * a
def mult(img, col, a): a = np.clip(a, 0, 1)[..., None]; return img * (1 - a) + img * col * a

wood, iron, gold, hole = Z == WOOD, Z == IRON, Z == GOLD, Z == HOLE
img = np.zeros((RES, RES, 3), np.float32)
# ---- WOOD: planks run along X (along Y on the end panels); L09 order: base -> bands -> grain -> highlight -> edges -> multiply
side = np.abs(nx) > 0.6; top = nz > 0.6
u = np.where(side, y, x)                          # along the grain
v = np.where(top, y, z)                           # across the planks
PW = 0.205                                        # plank width
pid = np.floor(v / PW + 0.5 * side)
pf = np.mod(v / PW + 0.5 * side, 1.0)
img[:] = hexc('#8a5a2b')
tone = noise1(pid * 3.7 + OB * 11, 500)           # every plank a slightly different brown
for k, (h, s_) in enumerate([('#6e4321', 0.8), ('#a9733a', 0.7), ('#93602c', 0.6)]):
    img = mix(img, hexc(h), (np.abs(tone - k / 3) < 0.2) * s_ * wood)
band = noise1(pf * 4 + u * 0.8 + pid * 9 + noise1(u * 1.2 + pid, 41) * 2.0, 42) ** 2
img = mix(img, hexc('#a06c35'), band * 0.55 * wood)
g = pf * 5.5 + 0.9 * noise1(u * 1.4 + pid * 5, 55) + 0.3 * np.sin(u * 2.1 + pid)
fr = np.abs(np.mod(g, 1.0) - 0.5) * 2; lid_ = np.floor(g)
taper = np.clip(noise1(u * 1.1 + lid_ * 5.1 + pid * 2.3, 90) * 1.9 - 0.8, 0, 1); wd = 0.16 * taper
grain = np.clip((fr - (1 - wd)) / np.maximum(wd, 1e-4), 0, 1) * (taper > 0)
DARK = hexc('#3a1d08')
gap = np.clip(1 - np.minimum(pf, 1 - pf) / 0.07, 0, 1) ** 1.5           # plank gaps
img = mix(img, DARK, (grain * 0.75 + gap) * wood)
gap_hi = np.clip(1 - np.abs(pf - 0.11) / 0.05, 0, 1)                     # lit lip just above each gap
hl = np.clip(1 - np.abs(np.mod(g + 0.12, 1.0) - 0.5) * 2 - (1 - wd * 0.8), 0, 1) / np.maximum(wd * 0.8, 1e-4) * (taper > 0)
img = mix(img, hexc('#c49152'), (np.clip(hl, 0, 1) * 0.4 + gap_hi * 0.45) * wood)
# nail heads at plank ends near the frame
# ---- IRON: dark blue-grey, worn lighter on convex edges, darker in creases, rivets
img = np.where(iron[..., None], hexc('#4b5160'), img)
img = mix(img, hexc('#3a3f4c'), noise2(x * 3 + z, y * 3 - z, 700) * 0.7 * iron)
img = mix(img, hexc('#5d6575'), (noise2(x * 7, z * 7 + y, 710) > 0.62) * 0.5 * iron)
# ---- GOLD lock
img = np.where(gold[..., None], hexc('#d0901f'), img)
img = mix(img, hexc('#b97c1f'), noise2(x * 9, z * 9, 800) * 0.6 * gold)
img = np.where(hole[..., None], hexc('#1c0f06'), img)
# ---- edge wear: Screen light on convex edges, darken concave creases (hand-painted AO), per material
edge = np.clip(1 - EX / 0.05, 0, 1) ** 1.3 * np.clip(EX * 0 + 1, 0, 1)
img = screen(img, hexc('#b8c3d6'), edge * 0.75 * iron)
img = screen(img, hexc('#ffe27a'), np.clip(1 - EX / 0.022, 0, 1) * 0.8 * gold)
img = screen(img, hexc('#d9a463'), edge * 0.45 * wood)
crease = np.clip(1 - CC / 0.09, 0, 1) ** 1.2
img = mult(img, hexc('#2a1a10'), crease * 0.75 * (~hole))
# rivets on the frame: a dot grid at the band centres
riv = np.zeros_like(x)
for cx in (-(W - BAND / 2), (W - BAND / 2)):
    for cz in np.linspace(ZB + 0.18, ZS - 0.12, 4):
        rr = np.sqrt((np.abs(x) * 1.0 - abs(cx) * 0.95) ** 2 + (z - cz) ** 2)
        riv = np.maximum(riv, np.clip(1 - rr / 0.045, 0, 1) * (OB == 0) * (np.abs(ny) > 0.6))
for cy in (-0.55, 0.0, 0.55):                       # rivets down each lid end strap
    for sx in (-1, 1):
        rr = np.sqrt((y - cy) ** 2 + (x - sx * (W - BAND / 2) * 1.0) ** 2)
        riv = np.maximum(riv, np.clip(1 - rr / 0.05, 0, 1) * (OB == 1) * (nz > 0.5))
img = mix(img, hexc('#22252d'), (riv > 0.05) * iron)
img = screen(img, hexc('#c8d2e2'), (riv > 0.55) * 0.8 * iron)
# ---- value structure: top lit, bottom dark (Multiply), plus a cool-to-warm vertical gradient
up = np.clip((z - ZB) / (ZT - ZB), 0, 1)
img = mult(img, hexc('#4a3a40'), (1 - up) ** 1.6 * 0.55 + (nz < -0.6) * 0.5)
img = screen(img, hexc('#ffe2b0'), (top & (z > ZS)) * 0.12)
# dilate into gutters
filled = M.copy()
for _ in range(8):
    for dy_, dx_ in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        sh = np.roll(filled, (dy_, dx_), (0, 1)); src = np.roll(img, (dy_, dx_), (0, 1)); take = sh & ~filled
        img[take] = src[take]; filled |= take
im = bpy.data.images.new('L10 Chest Base Color', RES, RES, alpha=False)
im.pixels.foreach_set(np.concatenate([np.clip(img, 0, 1), np.ones((RES, RES, 1), np.float32)], -1).astype(np.float32).ravel())
im.filepath_raw = os.path.join(out, 'chest_basecolor.png'); im.file_format = 'PNG'; im.save(); im.pack()
# roughness by zone: gold/iron a little glossier than wood
mat = bpy.data.materials.new('L10 Chest'); mat.use_nodes = True; nt = mat.node_tree; bsdf = nt.nodes['Principled BSDF']
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = im; tex.location = (-400, 300); nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
bsdf.inputs['Roughness'].default_value = 0.82; bsdf.inputs['Specular IOR Level'].default_value = 0.18
for ob in (base, lid, lock):
    me = ob.data
    for p in me.polygons: p.material_index = 0
    me.materials.clear(); me.materials.append(mat)
    bpy.context.view_layer.objects.active = ob
    for o in (base, lid, lock): o.select_set(o == ob)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(30))
for m in mats: bpy.data.materials.remove(m)
# ---------------- render: soft studio, Standard so the paint reads 1:1
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes['Background']; bg.inputs['Color'].default_value = (0.35, 0.4, 0.5, 1); bg.inputs['Strength'].default_value = 0.55
sun = bpy.data.objects.new('Key', bpy.data.lights.new('Key', 'SUN')); sun.data.energy = 3.2; sun.data.angle = math.radians(20); sun.data.color = (1, 0.95, 0.86)
sun.rotation_euler = (math.radians(42), 0, math.radians(35)); sc.collection.objects.link(sun)
sc.view_settings.view_transform = 'Standard'; sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y = 1000, 760
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50
def shot(name, loc, tgt=(0, 0, 0.05)):
    loc = (loc[0], loc[1], loc[2] - lowz); tgt = (tgt[0], tgt[1], tgt[2] - lowz)
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
shot('front34', (5.6, -7.0, 3.9), (0, 0, 0.2)); shot('front', (0, -9.2, 1.8), (0, 0, 0.2)); shot('back34', (-5.8, 6.8, 3.7), (0, 0, 0.2))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'chest.blend'))
print('DONE', {o.name: len(o.data.polygons) for o in (base, lid, lock)})
