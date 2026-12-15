# 1970 Plymouth Hemi 'Cuda, v2: ONE connected body mesh measured off the-blueprints.com sheet used in
# Seven gray Cubes' OWN6huwRFro (see ref/*_grid.png). Same topology idea as the tutorial: a cube with loop cuts,
# mirrored on X, the greenhouse rising out of the same quads, arches cut into the skin with tubs pushed in,
# grille/tail recesses inset into the end caps, bumpers extruded from the body, windows inset into the body.
# Parts (wheels, grille insert, tail lights) come from parts/*.py and are mounted on the surfaces this body provides.
# usage: blender -b --factory-startup --python build_cuda_v2.py -- OUTDIR [nobp]
import bpy, bmesh, math, sys, os, importlib.util
from mathutils import Vector
args = sys.argv[sys.argv.index("--") + 1:]
OUT = args[0]; os.makedirs(OUT, exist_ok=True)
SUBD = 'flat' not in args
HERE = os.path.dirname(os.path.abspath(__file__))
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)

def interp(tab, y):
    if y <= tab[0][0]: return tab[0][1]
    for (a, va), (b, vb) in zip(tab, tab[1:]):
        if y <= b: t = (y - a) / (b - a); return va + (vb - va) * t
    return tab[-1][1]

# ---------------- measurements (metres; front = -Y, ground z = 0, x >= 0 half) ----------------
YF, YT = -2.215, 2.485                       # nose face plane, tail face plane
Y = [YF, -2.17, -2.00, -1.846, -1.70, -1.55, -1.396, -1.24, -1.09, -0.946, -0.75, -0.52, -0.33, -0.14,
     0.25, 0.62, 0.80, 0.97, 1.12, 1.27, 1.42, 1.57, 1.72, 1.87, 2.05, 2.25, 2.40, YT]
NS = len(Y)
HOOD_C = [(YF, .905), (-2.17, .925), (-2.00, .96), (-1.71, 1.0), (-1.40, 1.035), (-1.08, 1.06), (-0.75, 1.07), (-0.52, 1.06)]
DECK_C = [(1.72, 1.075), (2.05, 1.062), (2.25, 1.05), (2.40, .955), (YT, .87)]
PEAK = [(YF, .895), (-2.17, .905), (-2.0, .925), (-1.5, .955), (-1.0, .962), (-0.52, .975), (0.0, .98), (0.62, .99),
        (0.97, 1.0), (1.27, 1.02), (1.57, 1.04), (2.25, 1.045), (2.40, .95), (YT, .865)]
XS = [(YF, .885), (-2.17, .905), (-2.0, .925), (-1.4, .94), (-0.5, .93), (0.62, .93), (1.12, .95), (1.42, .965), (2.05, .96), (2.40, .945), (YT, .93)]
ZK = [(YF, .69), (-2.17, .71), (-2.0, .735), (0.2, .735), (0.97, .755), (2.25, .755), (2.40, .70), (YT, .665)]
ZA = [(YF, .54), (-2.17, .56), (-2.0, .58), (2.25, .58), (2.40, .545), (YT, .525)]
ZL = [(YF, .47), (-2.17, .46), (-2.0, .45), (2.25, .45), (YT, .45)]
ZR = [(YF, .35), (-2.17, .345), (-2.0, .33), (-1.85, .30), (-1.0, .27), (0.0, .26), (0.97, .27), (1.87, .33), (2.05, .37), (2.25, .40), (2.40, .41), (YT, .415)]
# greenhouse columns C, M1, M2, E as (x, z) per cabin station (read off the side/rear/front grids)
CAB = {-0.52: [(0, 1.06), (.30, 1.055), (.52, 1.04), (.70, 1.01)],
       -0.33: [(0, 1.215), (.29, 1.21), (.50, 1.195), (.68, 1.14)],
       -0.14: [(0, 1.355), (.28, 1.35), (.48, 1.335), (.63, 1.30)],
       0.25: [(0, 1.41), (.28, 1.405), (.48, 1.39), (.635, 1.355)],
       0.62: [(0, 1.42), (.28, 1.415), (.48, 1.40), (.64, 1.36)],
       0.80: [(0, 1.415), (.28, 1.41), (.485, 1.395), (.645, 1.355)],
       0.97: [(0, 1.415), (.28, 1.41), (.49, 1.395), (.65, 1.35)],
       1.12: [(0, 1.375), (.29, 1.37), (.52, 1.355), (.67, 1.30)],
       1.27: [(0, 1.30), (.30, 1.295), (.56, 1.275), (.72, 1.205)],
       1.42: [(0, 1.20), (.31, 1.195), (.60, 1.18), (.76, 1.125)],
       1.57: [(0, 1.11), (.32, 1.105), (.64, 1.09), (.79, 1.065)]}
ARCH = [(-1.396, -1.846, -0.946, .395), (1.42, 0.97, 1.87, .41)]   # (axle y, first station, last station, ellipse height)
ARCH_ZC, ARCH_END_A, ARCH_END_L = .30, .40, .335
# ring columns
C, M1, M2, E, B, S, K, A, L, R, U3, U2, U1, UC = range(14)

def ring(y):
    xs = interp(XS, y); pk = interp(PEAK, y)
    if y in CAB:
        top = CAB[y]
    else:
        if y < -0.52: zc = interp(HOOD_C, y); ex = .66 if y <= -2.17 else .70; ez = max(pk + .01, zc - .035)
        else: zc = interp(DECK_C, y); ex = .66 if y >= 2.40 else .68; ez = zc - .012
        top = [(0, zc), (.30, zc - .006), (.52, zc - .018), (ex, ez)]
    pts = [(x, z) for x, z in top]
    pts += [(xs - .075, pk), (xs - .012, pk - .05), (xs + .008, interp(ZK, y)), (xs - .008, interp(ZA, y)),
            (xs - .015, interp(ZL, y)), (xs - .04, interp(ZR, y))]
    zr = interp(ZR, y); zu = max(zr - .03, .24)
    pts += [(.60, zu), (.40, zu), (.20, zu), (0, zu)]
    if y in (YF, YT):                     # end caps: rows line up with the fascia (grille/tail panel) before inset
        pts[S] = (xs - .005, .83 if y == YF else .805)
    return [Vector((x, y, z)) for x, z in pts]

bm = bmesh.new()
V = [[bm.verts.new(p) for p in ring(y)] for y in Y]
for j in (R, U3, U2, U1, UC):
    V[0][j].co.y += .07; V[-1][j].co.y -= .12          # valances slope back under the bumpers (blueprint side view)
for j in (R, U3): V[0][j].co.x -= .06; V[-1][j].co.x -= .05
# arches: A row onto a flattened ellipse, ends become the arch's vertical legs
arch_span = []
for ya, y0, y1, bh in ARCH:
    i0, i1 = Y.index(y0), Y.index(y1); arch_span.append((i0, i1))
    a = (y1 - y0) / 2
    for i in range(i0, i1 + 1):
        t = (Y[i] - ya) / a
        if i in (i0, i1): V[i][A].co.z = ARCH_END_A; V[i][L].co.z = ARCH_END_L
        else: V[i][A].co.z = ARCH_ZC + bh * math.sqrt(max(0, 1 - t * t))
F = {}
for i in range(NS - 1):
    for j in range(13):
        F[(i, j)] = bm.faces.new([V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1]])

def cap(i, flip):
    """grid-fill an end cap: rows = top rail C..B, then S,K,A,L heights, bottom rail UC..U3,R."""
    rv = V[i]; yy = Y[i]
    top = [rv[C], rv[M1], rv[M2], rv[E], rv[B]]; bot = [rv[UC], rv[U1], rv[U2], rv[U3], rv[R]]
    rows = [top]
    for k, sv in enumerate([rv[S], rv[K], rv[A], rv[L]]):
        f = (k + 1) / 5
        row = [bm.verts.new(Vector((top[c].co.x + (bot[c].co.x - top[c].co.x) * f, yy, sv.co.z))) for c in range(4)]
        rows.append(row + [sv])
    rows.append(bot)
    G = {}
    for r in range(5):
        for c in range(4):
            q = [rows[r][c], rows[r][c + 1], rows[r + 1][c + 1], rows[r + 1][c]]
            G[(r, c)] = bm.faces.new(q[::-1] if flip else q)
    return G
GF = cap(0, False); GT = cap(NS - 1, True)

bm.normal_update()
bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))

# ---------------- materials ----------------
def mat(name, hexc, rough=.4, metal=0., emit=0.):
    h = hexc.lstrip("#"); c = [int(h[k:k + 2], 16) / 255 for k in (0, 2, 4)]
    c = tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c)
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*c, 1); b.inputs["Emission Strength"].default_value = emit
    return m
M = {"paint": mat("Paint", "#7d9f86", .32), "black": mat("Vinyl", "#151617", .55), "chrome": mat("Chrome", "#d4d7dc", .12, 1.),
     "glass": mat("Glass", "#1f2a33", .05), "lamp": mat("Lamp", "#f2f4f0", .1, 0, 1.5), "red": mat("Red", "#b51d18", .25, 0, .4),
     "amber": mat("Amber", "#e08a1e", .3, 0, .3), "rubber": mat("Rubber", "#1b1b1c", .85), "rim": mat("Rim", "#a9adb3", .3, .8),
     "white": mat("White", "#ececec", .4), "dark": mat("Dark", "#0b0b0c", .7)}
MI = {k: n for n, k in enumerate(M)}
for f in bm.faces: f.material_index = MI["paint"]
for (i, j), f in F.items():
    if j >= R: f.material_index = MI["dark"]             # underbody

def faces_where(cond): return [f for (i, j), f in F.items() if f.is_valid and cond(i, j)]
iy = {y: n for n, y in enumerate(Y)}
# ---------------- arches: open the skin, push a tub in to x = 0.60 ----------------
for i0, i1 in arch_span:
    kill = [F[(i, j)] for i in range(i0, i1) for j in (A, L, R)]
    bmesh.ops.delete(bm, geom=kill, context="FACES")
    for i in range(i0 + 1, i1):
        for j in (L, R):
            if V[i][j].is_valid and not V[i][j].link_faces: bm.verts.remove(V[i][j])
    T = {}
    def tv(v): return bm.verts.new(Vector((.60, v.co.y, v.co.z)))
    for i in range(i0, i1 + 1): T[(i, A)] = tv(V[i][A])
    for i in (i0, i1): T[(i, L)] = tv(V[i][L])
    lip = []
    for i in range(i0, i1): lip.append(bm.faces.new([V[i][A], T[(i, A)], T[(i + 1, A)], V[i + 1][A]]))
    for i, s in ((i0, 1), (i1, -1)):
        q1 = [V[i][L], T[(i, L)], T[(i, A)], V[i][A]]; q2 = [V[i][R], V[i][U3], T[(i, L)], V[i][L]]
        lip.append(bm.faces.new(q1 if s > 0 else q1[::-1])); lip.append(bm.faces.new(q2 if s > 0 else q2[::-1]))
    wall = [V[i0][U3], T[(i0, L)]] + [T[(i, A)] for i in range(i0, i1 + 1)] + [T[(i1, L)]] + [V[i][U3] for i in range(i1, i0, -1)]
    lip.append(bm.faces.new(wall))
    for f in lip: f.material_index = MI["dark"]
    # the first lip row (the visible arch flange) stays body colour
    for i in range(i0, i1): lip[i - i0].material_index = MI["paint"]

bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))

def push(faces, d, keep_x0=True):
    """manual region extrude: copy the region onto new verts moved along the face normals (corner verts move d along
    each distinct normal), build walls on the region boundary (none on the mirror plane), delete the originals."""
    faces = [f for f in faces if f.is_valid]
    fs = set(faces); vs = {v for f in faces for v in f.verts}
    ns = {v: [] for v in vs}
    for f in faces:
        for v in f.verts:
            if all(f.normal.dot(m) < .98 for m in ns[v]): ns[v].append(f.normal.copy())
    nv = {}
    for v in vs:
        off = Vector()
        for n in ns[v]: off += n
        if len(ns[v]) == 2: off /= (1 + ns[v][0].dot(ns[v][1]))
        elif len(ns[v]) > 2: off.normalize()
        co = v.co + off * d
        if keep_x0 and abs(v.co.x) < 1e-4: co.x = 0
        nv[v] = bm.verts.new(co)
    new = []
    for f in faces:
        nf = bm.faces.new([nv[v] for v in f.verts]); nf.material_index = f.material_index; new.append(nf)
        for l in f.loops:
            e = l.edge; other = [g for g in e.link_faces if g in fs]
            if len(other) == 1 and not (abs(l.vert.co.x) < 1e-4 and abs(l.link_loop_next.vert.co.x) < 1e-4):
                a_, b_ = l.vert, l.link_loop_next.vert
                w = bm.faces.new([b_, a_, nv[a_], nv[b_]]); w.material_index = f.material_index
    bmesh.ops.delete(bm, geom=faces, context="FACES_ONLY")
    faces[:] = new
    return new

def inset(faces, t, depth=0., mat_ring=None, mat_in=None):
    r = bmesh.ops.inset_region(bm, faces=faces, thickness=t, depth=depth, use_boundary=False, use_even_offset=True)
    if mat_ring:
        for f in r["faces"]: f.material_index = MI[mat_ring]
    if mat_in:
        for f in faces: f.material_index = MI[mat_in]
    return r

# ---------------- front fascia ----------------
grille = [GF[(r, c)] for r in (1, 2) for c in range(4)]
inset(grille, .045, mat_ring='chrome')
for v in {v for f in grille for v in f.verts}: v.co.y = YF + .04          # recess back plane y = -2.175
for f in grille: f.material_index = MI["black"]
bumper_f = [GF[(3, c)] for c in range(4)] + [F[(0, A)]]
for f in bumper_f: f.material_index = MI["chrome"]
bumper_f = push(bumper_f, .035)
val = [GF[(4, c)] for c in range(3)]
inset(val, .03); [setattr(f, "material_index", MI["black"]) for f in val]
for v in {v for f in val for v in f.verts}: v.co.y += .03
# ---------------- tail ----------------
tailp = [GT[(r, c)] for r in (1, 2) for c in range(4)]
inset(tailp, .03, mat_ring='chrome')
for v in {v for f in tailp for v in f.verts}: v.co.y = YT - .03          # back plane y = 2.455
for f in tailp: f.material_index = MI["black"]
rb = [GT[(3, c)] for c in range(4)] + [F[(NS - 2, A)]]
for f in rb: f.material_index = MI["chrome"]
rb = push(rb, .04)
# ---------------- greenhouse glass + roof ----------------
cab0, cab1 = iy[-0.52], iy[1.57]
ws = [F[(i, j)] for i in (iy[-0.52], iy[-0.33]) for j in (C, M1, M2)]
side = [F[(i, E)] for i in range(iy[-0.52], iy[0.97])]
rear = [F[(i, j)] for i in (iy[1.12], iy[1.27], iy[1.42]) for j in (C, M1)]
roof = [F[(i, j)] for i in range(iy[-0.14], iy[1.12]) for j in (C, M1, M2)]
sail = [F[(i, E)] for i in range(iy[0.97], iy[1.57])] + [F[(i, M2)] for i in (iy[1.12], iy[1.27], iy[1.42])]
for f in roof + sail: f.material_index = MI["black"]
for grp in (ws, side, rear):
    for f in grp: f.material_index = MI["glass"]
    inset(grp, .035, -.012, mat_ring="chrome")
# ---------------- hood power bulge (the shaker scoop itself is a separate part poking through) ----------------
for i in range(iy[-1.70], iy[-0.75] + 1):
    w = math.sin(math.pi * (Y[i] - (-1.70)) / ((-0.75) - (-1.70)))
    V[i][C].co.z += .025 * w; V[i][M1].co.z += .012 * w
# ---------------- door shut lines: bevel the ring edges B..R at the two door stations, sink them ----------------
for ys in (-0.52, 0.80):
    i = iy[ys]
    eds = [e for e in bm.edges if all(abs(v.co.y - ys) < 1e-4 for v in e.verts) and all(v.co.x > .70 for v in e.verts)
           and all(.27 < v.co.z < 1.06 for v in e.verts)]
    r = bmesh.ops.bevel(bm, geom=eds, offset=.006, segments=1, affect="EDGES", clamp_overlap=True)
    for f in r["faces"]:
        f.material_index = MI["dark"]
        for v in f.verts: v.co.x -= .004

def groove(eds, sink):
    r = bmesh.ops.bevel(bm, geom=[e for e in eds if e and e.is_valid], offset=.005, segments=1, affect="EDGES", clamp_overlap=True)
    for f in r["faces"]:
        f.material_index = MI["dark"]
        for v in f.verts: v.co += sink
def E_(a, b): return bm.edges.get([a, b]) if a.is_valid and b.is_valid else None
groove([E_(V[i][E], V[i + 1][E]) for i in range(1, iy[-0.52])], Vector((0, 0, -.004)))
groove([E_(V[i][E], V[i + 1][E]) for i in range(iy[1.72], iy[2.40])] + [E_(V[iy[1.72]][j], V[iy[1.72]][j + 1]) for j in (C, M1, M2)], Vector((0, 0, -.004)))
for i in range(NS - 1):
    for j in (K, B):
        e = E_(V[i][j], V[i + 1][j])
        if e: e.smooth = False
for v in bm.verts:
    if abs(v.co.x) < .003: v.co.x = 0                                   # weld cleanly on the mirror plane
bmesh.ops.remove_doubles(bm, verts=list(bm.verts), dist=1e-5)
bm.normal_update(); bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
me = bpy.data.meshes.new("Body"); bm.to_mesh(me); bm.free()
body = bpy.data.objects.new("Body", me); bpy.context.scene.collection.objects.link(body)
for m in M.values(): me.materials.append(m)
mm = body.modifiers.new("Mirror", "MIRROR"); mm.use_clip = True; mm.use_mirror_merge = True; mm.merge_threshold = 1e-4
for p in me.polygons: p.use_smooth = True
# crease every feature edge so the Subsurf keeps panel lines, glass, arches and caps crisp while panels go smooth
cr = me.attributes.get("crease_edge") or me.attributes.new("crease_edge", "FLOAT", "EDGE")
ef = {}
for poly in me.polygons:
    for k in poly.edge_keys: ef.setdefault(k, []).append(poly)
nc = 0
for e in me.edges:
    fl = ef.get(e.key, [])
    hard = len(fl) != 2 or fl[0].material_index != fl[1].material_index or e.use_edge_sharp
    if len(fl) == 2 and not hard: hard = fl[0].normal.dot(fl[1].normal) < math.cos(math.radians(40))
    if hard: cr.data[e.index].value = 1.0; nc += 1
print("CREASED", nc, "of", len(me.edges))
if SUBD:
    sd = body.modifiers.new("Subsurf", "SUBSURF"); sd.levels = 1; sd.render_levels = 2; sd.use_limit_surface = False
bpy.context.view_layer.objects.active = body; body.select_set(True)
bpy.ops.object.shade_auto_smooth(angle=math.radians(40))

# ---------------- small parts I own: mirrors, door handles, side markers, parking lamps ----------------
def box(name, c, s, mk, rot=0.):
    bmx = bmesh.new(); bmesh.ops.create_cube(bmx, size=1)
    for v in bmx.verts: v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2]))
    if rot: bmesh.ops.rotate(bmx, verts=bmx.verts, cent=(0, 0, 0), matrix=__import__("mathutils").Matrix.Rotation(rot, 3, "Z"))
    for v in bmx.verts: v.co += Vector(c)
    m2 = bpy.data.meshes.new(name); bmx.to_mesh(m2); bmx.free()
    o = bpy.data.objects.new(name, m2); bpy.context.scene.collection.objects.link(o); m2.materials.append(M[mk]); return o
def rod(name, p0, p1, r, seg, mk, r2=None):
    from mathutils import Matrix
    bmx = bmesh.new(); d = (p1 - p0); L_ = d.length
    bmesh.ops.create_cone(bmx, cap_ends=True, segments=seg, radius1=r, radius2=r2 or r, depth=L_)
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())
    bmesh.ops.transform(bmx, verts=bmx.verts, matrix=Matrix.Translation((p0 + p1) / 2) @ q.to_matrix().to_4x4())
    m2 = bpy.data.meshes.new(name); bmx.to_mesh(m2); bmx.free()
    o = bpy.data.objects.new(name, m2); bpy.context.scene.collection.objects.link(o); m2.materials.append(M[mk]); return o
dg = bpy.context.evaluated_depsgraph_get(); bev = body.evaluated_get(dg)
def surf(p, d):
    ok, loc, n, _ = bev.ray_cast(Vector(p) - Vector(d) * .5, Vector(d)); return (loc, n) if ok else (None, None)
small = []
for sx in (1, -1):
    loc, n = surf((sx * .87, -0.40, 2.0), (0, 0, -1))
    if loc is not None:
        base = loc - Vector((0, 0, .006)); head = loc + Vector((sx * .07, .01, .085))
        small.append(rod("MirrorBase", base - Vector((0, .03, 0)), base + Vector((0, .03, 0)), .022, 8, "chrome"))
        small.append(rod("MirrorStalk", base, head, .011, 6, "chrome"))
        small.append(rod("MirrorHead", head + Vector((0, -.035, 0)), head + Vector((0, .02, 0)), .05, 10, "chrome", r2=.045))
    for yy, zz, mk in ((0.60, .885, "chrome"), (-2.06, .64, "amber"), (2.30, .66, "red")):
        loc, n = surf((sx * 1.2, yy, zz), (-sx, 0, 0))
        if loc is not None:
            w = .11 if mk == "chrome" else .09
            small.append(box("Detail", (loc.x + sx * .004, yy, zz), (.012, w, .03), mk))
def hood_z(x, y):
    loc, n = surf((x, y, 3.0), (0, 0, -1)); return loc.z if loc is not None else None
# shaker: a rounded black mound through the hood, open mouths facing forward
bmx = bmesh.new(); prof = []
for k in range(16):
    t = 2 * math.pi * k / 16; prof.append((.25 * math.cos(t), .27 * math.sin(t)))
ring0 = []; ring1 = []
yc = -1.22
zb = min(hood_z(x, yc + y) or 1.0 for x, y in prof) - .01
for x, y in prof:
    ring0.append(bmx.verts.new((x, yc + y, zb)))
    ring1.append(bmx.verts.new((x * .9, yc + y * .92, (hood_z(x, yc + y) or 1.0) + .065 - .02 * (y + .27) / .54)))
for k in range(16):
    bmx.faces.new([ring0[k], ring0[(k + 1) % 16], ring1[(k + 1) % 16], ring1[k]])
bmx.faces.new(ring1)
m2 = bpy.data.meshes.new("Shaker"); bmx.to_mesh(m2); bmx.free()
sh = bpy.data.objects.new("Shaker", m2); bpy.context.scene.collection.objects.link(sh); m2.materials.append(M["black"]); small.append(sh)
for p in m2.polygons: p.use_smooth = True
for sx in (1, -1):      # the two mouths
    small.append(box("ShakerMouth", (sx * .11, yc - .245, (hood_z(sx * .11, yc - .2) or 1.0) + .035), (.16, .02, .035), "dark"))
# rear wing on two posts (tutorial part 5), posts sink 1 cm into the deck
for sx in (1, -1):
    zd = hood_z(sx * .55, 2.30) or 1.05
    small.append(box("WingPost", (sx * .55, 2.30, zd + .035), (.04, .09, .09), "black"))
bmx = bmesh.new(); zw = (hood_z(.55, 2.30) or 1.05) + .08
pts = [(-.82, .03), (-.70, 0), (.70, 0), (.82, .03)]
top = []; bot = []
for x, dz in pts:
    for yy in (2.24, 2.40):
        top.append(bmx.verts.new((x, yy, zw + .012 + dz))); bot.append(bmx.verts.new((x, yy, zw - .012 + dz)))
def Q(a, b, c, d): bmx.faces.new([a, b, c, d])
for k in range(3):
    a0, a1, b0, b1 = 2 * k, 2 * k + 1, 2 * k + 2, 2 * k + 3
    Q(top[a0], top[b0], top[b1], top[a1]); Q(bot[a0], bot[a1], bot[b1], bot[b0])
    Q(top[a0], bot[a0], bot[b0], top[b0]); Q(top[a1], top[b1], bot[b1], bot[a1])
Q(top[0], top[1], bot[1], bot[0]); Q(top[6], bot[6], bot[7], top[7])
m2 = bpy.data.meshes.new("Wing"); bmx.to_mesh(m2); bmx.free()
wg = bpy.data.objects.new("Wing", m2); bpy.context.scene.collection.objects.link(wg); m2.materials.append(M["black"]); small.append(wg)
for sx in (1, -1):
    bmx = bmesh.new(); bmesh.ops.create_cone(bmx, cap_ends=True, segments=12, radius1=.042, radius2=.042, depth=.02)
    bmesh.ops.rotate(bmx, verts=bmx.verts, cent=(0, 0, 0), matrix=__import__("mathutils").Matrix.Rotation(math.pi / 2, 3, "X"))
    for v in bmx.verts: v.co += Vector((sx * .33, YF + .03 - .01, .39))
    m2 = bpy.data.meshes.new("Park"); bmx.to_mesh(m2); bmx.free()
    o = bpy.data.objects.new("ParkLamp", m2); bpy.context.scene.collection.objects.link(o); m2.materials.append(M["lamp"]); small.append(o)

# ---------------- parts from the agents ----------------
parts = []
for nm in ("wheels", "grille", "tail"):
    p = os.path.join(HERE, "parts", nm + ".py")
    if os.path.exists(p):
        spec = importlib.util.spec_from_file_location(nm, p); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
        try: parts += mod.build(M, bpy.context.scene.collection) or []
        except Exception as ex: print("PART FAIL", nm, ex)

# ---------------- stats ----------------
dg = bpy.context.evaluated_depsgraph_get()
tot = 0
for o in bpy.context.scene.objects:
    if o.type == "MESH":
        e = o.evaluated_get(dg); m = e.to_mesh(); tot += sum(len(p.vertices) - 2 for p in m.polygons); e.to_mesh_clear()
eb = body.evaluated_get(dg).to_mesh()
import collections
edge_faces = collections.Counter()
for p in eb.polygons:
    for k in p.edge_keys: edge_faces[k] += 1
print("STATS body tris", sum(len(p.vertices) - 2 for p in eb.polygons), "total tris", tot,
      "open edges", sum(1 for v in edge_faces.values() if v == 1), "nonmanifold>2", sum(1 for v in edge_faces.values() if v > 2))
bad = [k for k, v in edge_faces.items() if v != 2]
for k in bad[:30]:
    a, b = eb.vertices[k[0]].co, eb.vertices[k[1]].co; print("EDGE", edge_faces[k], tuple(round(c, 3) for c in a), tuple(round(c, 3) for c in b))
body.evaluated_get(dg).to_mesh_clear()

# ---------------- render ----------------
sc_ = bpy.context.scene; sc_.render.engine = "BLENDER_EEVEE"; sc_.render.resolution_x = 1280; sc_.render.resolution_y = 760
sc_.view_settings.view_transform = "AgX"
w = bpy.data.worlds.new("W"); sc_.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.78, .8, .83, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = .8
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), math.radians(10), math.radians(-35))); bpy.context.object.data.energy = 3.2
bpy.ops.object.light_add(type="AREA", location=(0, 0, 5)); bpy.context.object.data.energy = 600; bpy.context.object.data.size = 8
bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(mat("Floor", "#d9dadd", .18))
for k, (lx, ly) in enumerate(((-4, -3), (4, 3), (0, -6))):
    bpy.ops.object.light_add(type="AREA", location=(lx, ly, 3.5)); L_ = bpy.context.object; L_.data.energy = 450; L_.data.size = 3
    L_.rotation_euler = (Vector((0, 0, .6)) - L_.location).to_track_quat("-Z", "Y").to_euler()
cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc_.collection.objects.link(co); sc_.camera = co
def shot(name, loc, tgt, lens=50, ortho=None):
    cam.type = "ORTHO" if ortho else "PERSP"
    if ortho: cam.ortho_scale = ortho
    cam.lens = lens; co.location = Vector(loc); co.rotation_euler = (Vector(tgt) - co.location).to_track_quat("-Z", "Y").to_euler()
    sc_.render.filepath = os.path.join(OUT, name + ".png"); bpy.ops.render.render(write_still=True)
shot("q_front", (4.6, -5.6, 2.0), (0, -0.3, .6))
shot("q_rear", (-4.6, 5.4, 2.1), (0, 0.3, .6))
shot("side", (9.5, 0, .75), (0, 0, .75), 60)
shot("front", (0, -9, .8), (0, 0, .7), 60)
shot("rear", (0, 9, .8), (0, 0, .7), 60)
shot("top", (0, 0, 10), (0, 0.0001, 0), 45)
# blueprint-matched orthos for overlay (side: 230.3 px/m, camera on -X so the front is on the right like the sheet)
sc_.render.resolution_x = 1136; sc_.render.resolution_y = 350; sc_.render.film_transparent = True
shot("bp_side", (-9, .1357, .7295), (0, .1357, .7295), ortho=1136 / 230.3)
sc_.render.resolution_x = 470; sc_.render.resolution_y = 345
shot("bp_front", (-0.0, -9, (331 - 172.5) / 230.3), (0, 0, (331 - 172.5) / 230.3), ortho=470 / 230.3)
sc_.render.film_transparent = False
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "cuda_v2.blend"))
