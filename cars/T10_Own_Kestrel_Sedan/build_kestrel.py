# Kestrel: our own 4-door sport sedan for Roblox, built the way the Studio lot cars are built
# (colour-role meshes, real panel gaps, dark near-black glass, tyres filling the arches, a full interior).
# Units: 1 Blender unit = 1 stud. Built nose +X, Z up; export rotates nose to Blender -Y (Roblox front).
# Run: blender -b --factory-startup --python build_kestrel.py -- OUT_DIR
import bpy, bmesh, math, os, sys, json
from mathutils import Vector, Matrix

A = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["."]
OUT = A[0]; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.unit_settings.system = "NONE"

# ---------------------------------------------------------------- dimensions (from the lot's proportion bands)
L = 18.5; HALF = L / 2                 # length
D = 2.72; R = D / 2                    # wheel diameter 0.147 L
XF, XR = 5.35, -5.5                    # axles: wheelbase 10.85 = 0.587 L, overhangs 0.211 / 0.205 L
TYRE_W = 1.16; WY = 3.28              # tyre width 0.43 D, wheel centre y (tyre face at y 3.86)
ARCH_R = 1.53                          # 0.17 top gap: tyre fills the arch

def pw(pts, x):
    if x <= pts[0][0]: return pts[0][1]
    for (x0, v0), (x1, v1) in zip(pts, pts[1:]):
        if x <= x1: return v0 + (v1 - v0) * (x - x0) / (x1 - x0)
    return pts[-1][1]

ZS = [(-9.25, 2.72), (-9.08, 3.0), (-8.6, 3.14), (-5.2, 3.2), (-1.0, 3.17), (3.0, 3.06), (5.5, 2.85), (7.6, 2.55), (8.5, 2.3), (9.0, 2.06), (9.25, 1.86)]
ZB = [(-9.25, 1.0), (-8.9, 0.7), (-8.2, 0.56), (7.9, 0.55), (8.9, 0.68), (9.25, 0.95)]
WW = [(-9.25, 3.4), (-9.08, 3.7), (-8.6, 3.9), (-7.4, 4.0), (6.8, 4.0), (8.0, 3.85), (8.7, 3.55), (9.1, 3.2), (9.25, 2.95)]
CR = [(-9.25, 0.04), (-8.6, 0.12), (-4.6, 0.12), (3.0, 0.16), (8.5, 0.15), (9.25, 0.07)]
ZT = [(-6.0, 3.26), (-5.3, 3.56), (-4.4, 3.98), (-3.3, 4.5), (-2.2, 4.86), (-1.0, 5.04), (0.4, 4.98), (1.4, 4.72), (2.2, 4.3), (3.0, 3.75), (3.8, 3.08)]
zs = lambda x: pw(ZS, x); zb = lambda x: pw(ZB, x); ww = lambda x: pw(WW, x); cr = lambda x: pw(CR, x); zt = lambda x: pw(ZT, x)
X_WS0, X_BL0 = 3.8, -6.0              # windshield base, backlight base
gbelt = lambda x: 0.9 * ww(x) - 0.06  # greenhouse half width at the belt
gtop = lambda x: gbelt(x) - 1.0        # tumblehome

def lb_half(x, d=0.0):
    """lower-body half section, bottom centre to top centre, y>=0 (inset by d)."""
    w = ww(x) - d; b = zb(x) + d; s = zs(x) - d; c = cr(x); h = s - b
    return [(0, b), (0.85 * w, b), (0.955 * w, b + 0.2), (w, b + 0.42 * h), (0.985 * w, b + 0.68 * h),
            (0.95 * w, s - 0.14), (0.9 * w, s), (0.5 * w, s + 0.8 * c), (0, s + c)]

def gh_half(x, d=0.0):
    s = zs(x); t = zt(x) - d; gb = gbelt(x) - d; gt = gtop(x) - d; h = t - s
    z2 = s + (h - 0.25 if h > 0.5 else 0.5 * max(h, 0.04)); z3 = max(z2 + 0.01, t - 0.05)
    return [(0, s - 0.45), (gb - 0.1, s - 0.45), (gb, s - 0.05), (gt, z2), (0.6 * gt, z3), (0, max(t, z3 + 0.005))]

def ring(half):
    """mirror a half section (bottom centre ... top centre) into a closed ring of (y, z)."""
    right = [(y, z) for y, z in half]
    left = [(-y, z) for y, z in half[1:-1]][::-1]
    return right + left

def hw(x, z):
    """outer half width of the body at height z (lower body below the belt, greenhouse above)."""
    lb = lb_half(x)[1:7]
    if z <= zs(x):
        for (y0, z0), (y1, z1) in zip(lb, lb[1:]):
            if z <= z1: return y0 + (y1 - y0) * (z - z0) / max(z1 - z0, 1e-6)
        return lb[-1][0]
    if X_BL0 <= x <= X_WS0:
        g = gh_half(x)[2:]
        for (y0, z0), (y1, z1) in zip(g, g[1:]):
            if z <= z1: return y0 + (y1 - y0) * (z - z0) / max(z1 - z0, 1e-6)
    return 0.0

# ---------------------------------------------------------------- materials
MATS = {}
def mat(name, col, metal=0.0, rough=0.5, alpha=1.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough; b.inputs["Alpha"].default_value = alpha
    if emit: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    if alpha < 1: m.surface_render_method = "BLENDED"
    m.diffuse_color = (*col, alpha); MATS[name] = m; return m
mat("Paint", (0.012, 0.13, 0.17), metal=0.35, rough=0.28)
mat("TrimBlack", (0.012, 0.012, 0.013), rough=0.55)
mat("Glass", (0.004, 0.006, 0.008), rough=0.05, alpha=0.62)
mat("InteriorShell", (0.03, 0.03, 0.033), rough=0.8)
mat("InteriorTrim", (0.05, 0.05, 0.055), rough=0.6)
mat("SeatMain", (0.022, 0.022, 0.024), rough=0.75)
mat("SeatInsert", (0.30, 0.15, 0.06), rough=0.7)
mat("Tyre", (0.018, 0.018, 0.018), rough=0.9)
mat("Rim", (0.6, 0.61, 0.63), metal=0.85, rough=0.3)
mat("Chrome", (0.75, 0.75, 0.78), metal=1.0, rough=0.15)
mat("Caliper", (0.55, 0.04, 0.02), rough=0.4)
mat("Brake", (0.28, 0.28, 0.29), metal=0.7, rough=0.4)
mat("LightHead", (0.9, 0.93, 1.0), rough=0.1, emit=0.6)
mat("LightTail", (0.65, 0.0, 0.0), rough=0.1, emit=1.0)
mat("LightAmber", (1.0, 0.33, 0.0), rough=0.1, emit=0.6)
mat("Plate", (0.82, 0.82, 0.78), rough=0.5)
mat("Gauge", (0.5, 0.75, 1.0), rough=0.3, emit=0.7)

def link(ob, coll=None):
    (coll or sc.collection).objects.link(ob); return ob

def bm_to_obj(bm, name, m, coll=None):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    me.materials.append(MATS[m] if isinstance(m, str) else m)
    return link(bpy.data.objects.new(name, me), coll)

def loft(name, xs, ring_of_x, m, coll=None):
    bm = bmesh.new(); rings = []
    for x in xs:
        rings.append([bm.verts.new((x, y, z)) for y, z in ring(ring_of_x(x))])
    n = len(rings[0])
    for r0, r1 in zip(rings, rings[1:]):
        for j in range(n):
            bm.faces.new((r0[j], r0[(j + 1) % n], r1[(j + 1) % n], r1[j]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    return bm_to_obj(bm, name, m, coll)

def prism(name, poly, axis, a0, a1, m, coll=None):
    """closed prism: poly is 2D in the plane normal to axis ('y': (x,z), 'z': (x,y), 'x': (y,z)); extruded a0..a1."""
    bm = bmesh.new()
    def P(u, v, a):
        return {"y": (u, a, v), "z": (u, v, a), "x": (a, u, v)}[axis]
    lo = [bm.verts.new(P(u, v, a0)) for u, v in poly]; hi = [bm.verts.new(P(u, v, a1)) for u, v in poly]
    n = len(poly)
    bm.faces.new(lo); bm.faces.new(hi[::-1])
    for j in range(n): bm.faces.new((lo[j], lo[(j + 1) % n], hi[(j + 1) % n], hi[j]))
    return bm_to_obj(bm, name, m, coll)

def box(name, x0, x1, y0, y1, z0, z1, m, coll=None):
    return prism(name, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], "z", z0, z1, m, coll)

def mirror_y(ob):
    """add the -y twin of an object (new mesh, faces flipped back by recalc)."""
    me = ob.data.copy(); bm = bmesh.new(); bm.from_mesh(me)
    for v in bm.verts: v.co.y = -v.co.y
    bmesh.ops.reverse_faces(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    nm = ob.name + "_M"; o = bpy.data.objects.new(nm, me); o.location = (ob.location.x, -ob.location.y, ob.location.z)
    for c in ob.users_collection: c.objects.link(o)
    return o

def apply_bool(target, operand, op="DIFFERENCE"):
    md = target.modifiers.new("b", "BOOLEAN"); md.operation = op; md.solver = "EXACT"
    if isinstance(operand, bpy.types.Collection): md.operand_type = "COLLECTION"; md.collection = operand
    else: md.object = operand
    md.material_mode = "TRANSFER"
    bpy.context.view_layer.objects.active = target
    bpy.ops.object.modifier_apply(modifier=md.name)

def new_coll(name, hide=True):
    c = bpy.data.collections.new(name); sc.collection.children.link(c)
    if hide: bpy.context.view_layer.layer_collection.children[name].exclude = True
    return c

def delete(obs):
    for o in obs: bpy.data.objects.remove(o, do_unlink=True)

# ---------------------------------------------------------------- body shell
lb_x = [-9.25, -9.15, -9.0, -8.8, -8.5, -8.1] + [round(-7.5 + 0.75 * i, 3) for i in range(21)] + [8.1, 8.5, 8.8, 9.0, 9.15, 9.25]
gh_x = [3.8, 3.5, 3.2, 2.8, 2.4, 2.0, 1.6, 1.2, 0.8, 0.4, 0.0, -0.6, -1.2, -1.8, -2.3, -2.8, -3.3, -3.8, -4.4, -4.9, -5.3, -5.6, -5.85, -6.0]
body = loft("Body", lb_x, lambda x: lb_half(x), "Paint")
gh = loft("Greenhouse", gh_x, lambda x: gh_half(x), "Paint")
apply_bool(body, gh, "UNION"); delete([gh])

cut = new_coll("Cutters")
CUTS = []
def C(ob): CUTS.append(ob); return ob

# wheel arches (black liners), only through the outer part of the body so the middle stays solid
for x in (XF, XR):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=ARCH_R, radius2=ARCH_R, depth=4.0)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, "X"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(x, 2.3 + 2.0, R))
    a = C(bm_to_obj(bm, "ArchCut", "TrimBlack", cut)); C(mirror_y(a))

# cabin: hollow following the outer surface 0.3 in, floor at 0.95, parcel shelf step behind the rear seat
def cabin_half(x):
    f = 0.95 if x > -3.62 else (2.55 if x > -4.47 else 2.95)
    t = max(zt(x) - 0.2, f + 0.6)
    zz = [f + (t - f) * k for k in (0.0, 0.08, 0.35, 0.6, 0.82)] + [t - 0.25]
    pts = [(0, f)] + [(max(0.3, hw(x, z) - 0.3), z) for z in zz[:-1]]
    pts += [(max(0.3, hw(x, zz[-1]) - 0.3), max(zz[-1], pts[-1][1] + 0.02)), (0, t)]
    return pts
cab_x = [3.4, 3.1, 2.75, 2.6, 2.2, 1.8, 1.4, 1.0, 0.6, 0.0, -0.6, -1.2, -1.8, -2.3, -2.7, -3.1, -3.5, -3.6, -3.64, -3.8, -4.1, -4.44, -4.5, -4.9, -5.3]
C(loft("CabinCut", cab_x, cabin_half, "InteriorShell", cut))
C(box("FootwellCut", 3.0, 3.72, -2.55, 2.55, 0.95, 2.15, "InteriorShell", cut))

# side windows (two per side, B pillar between), cut through the greenhouse wall only
def x_on_ramp(z, front=True):
    pts = [(v, x) for x, v in (ZT[-5:] if front else ZT[:5])]
    pts.sort(); return pw(pts, z)
def win_poly(x0, x1, front_ramp=None, rear_ramp=None):
    zbelt = lambda x: zs(x) + 0.13
    top = lambda x: zt(x) - 0.42
    xs = [x0 + (x1 - x0) * k / 6 for k in range(7)]
    return xs, zbelt, top
# front window: front edge parallel to the windshield, 0.5 behind it
def side_window(name, xa, xb, ramp_front, ramp_back):
    zt_hi = 4.68; pts = []
    if ramp_front:   # slanted front edge from the belt up to the roof line
        for k in range(5):
            z = zs(3.2) + 0.13 + (zt_hi - 0.23 - zs(3.2) - 0.13) * k / 4
            pts.append((x_on_ramp(z, True) - 0.5, z))
        xs0 = pts[-1][0]
    else:
        pts.append((xa, zs(xa) + 0.13)); xs0 = xa; pts.append((xa, zt(xa) - 0.42))
    xend = xb if not ramp_back else None
    if ramp_back:
        top_pts = []; zb_ = zs(-4.0) + 0.13
        back = []
        for k in range(5):
            z = zb_ + (zt_hi - 0.23 - zb_) * k / 4
            back.append((x_on_ramp(z, False) + 0.6, z))
        xe = back[-1][0]
        for k in range(1, 6): xx = xs0 + (xe - xs0) * k / 6; pts.append((xx, zt(xx) - 0.42))
        pts += back[::-1]
    else:
        for k in range(1, 6): xx = xs0 + (xb - xs0) * k / 6; pts.append((xx, zt(xx) - 0.42))
        pts += [(xb, zt(xb) - 0.42), (xb, zs(xb) + 0.13)]
    # bottom edge back to the start along the belt
    xl = pts[-1][0]; x0 = pts[0][0]
    for k in range(1, 5): xx = xl + (x0 - xl) * k / 5; pts.append((xx, zs(xx) + 0.13))
    # clean near-duplicates
    out = []
    for p in pts:
        if not out or (abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1])) > 0.02: out.append(p)
    return out
WIN = {"WinFront": side_window("WinFront", None, -0.75, True, False),
       "WinRear": side_window("WinRear", -1.15, None, False, True)}
WINCUT = {}
for nm, poly in WIN.items():
    a = C(prism(nm + "Cut", poly, "y", 2.3, 6.0, "TrimBlack", cut)); WINCUT[nm] = [a, C(mirror_y(a))]
ws = C(prism("WindshieldCut", [(3.4, -(gtop(3.4) - 0.36)), (3.4, gtop(3.4) - 0.36), (1.1, gtop(1.1) - 0.32), (1.1, -(gtop(1.1) - 0.32))],
             "z", 3.25, 6.5, "TrimBlack", cut))
bl = C(prism("BacklightCut", [(-3.2, -(gtop(-3.2) - 0.45)), (-3.2, gtop(-3.2) - 0.45), (-5.45, gtop(-5.45) - 0.48), (-5.45, -(gtop(-5.45) - 0.48))],
             "z", 3.35, 6.5, "TrimBlack", cut))
WINCUT["Windshield"] = [ws]; WINCUT["Backlight"] = [bl]

# lights: recesses that the lenses then fill
LIGHTS = {}
hl = C(prism("HeadCut", [(9.45, 1.58), (9.45, 1.86), (8.35, 2.36), (7.95, 2.38), (8.55, 1.9)], "y", 2.15, 5.0, "TrimBlack", cut))
LIGHTS["HeadLight"] = ("LightHead", [hl, C(mirror_y(hl))])
tl = C(prism("TailCut", [(-9.45, 2.56), (-9.45, 2.96), (-8.55, 3.1), (-8.28, 2.98), (-8.75, 2.6)], "y", 1.6, 5.0, "TrimBlack", cut))
bar = C(box("TailBarCut", -9.45, -8.95, -1.58, 1.58, 2.74, 2.86, "TrimBlack", cut))
LIGHTS["TailLight"] = ("LightTail", [tl, C(mirror_y(tl)), bar])
am = C(prism("AmberCut", [(9.45, 1.45), (9.45, 1.53), (8.6, 1.78), (8.6, 1.68)], "y", 2.9, 5.0, "TrimBlack", cut))
LIGHTS["Indicator"] = ("LightAmber", [am, C(mirror_y(am))])
# grille, lower intakes, diffuser, rear plate recess
C(box("GrilleCut", 8.75, 9.6, -2.1, 2.1, 0.92, 1.42, "TrimBlack", cut))
li = C(box("IntakeCut", 8.9, 9.6, 2.35, 3.1, 0.82, 1.22, "TrimBlack", cut)); C(mirror_y(li))
C(box("DiffuserCut", -9.6, -8.85, -2.7, 2.7, 0.7, 1.12, "TrimBlack", cut))
C(box("PlateCut", -9.6, -9.13, -1.05, 1.05, 1.72, 2.34, "TrimBlack", cut))

# panel gaps: thin black grooves (width G) cut 0.4+ deep
G = 0.05
def groove_side(name, pl, y0=3.5, y1=6.0):
    for i, (p, q) in enumerate(zip(pl, pl[1:])):
        p = Vector(p); q = Vector(q); t = (q - p).normalized(); n = Vector((-t.y, t.x)) * G / 2; e = t * G / 2
        poly = [tuple(p - e - n), tuple(q + e - n), tuple(q + e + n), tuple(p - e + n)]
        a = C(prism(f"{name}{i}", poly, "y", y0, y1, "TrimBlack", cut)); C(mirror_y(a))
def groove_top(name, pl, depth=0.16, mirror=True):
    for i, (p, q) in enumerate(zip(pl, pl[1:])):
        p = Vector(p); q = Vector(q); t = (q - p).normalized(); n = Vector((-t.y, t.x)) * G / 2; e = t * G / 2
        poly = [tuple(p - e - n), tuple(q + e - n), tuple(q + e + n), tuple(p - e + n)]
        z0 = min(zs(p.x), zs(q.x)) - depth
        a = C(prism(f"{name}{i}", poly, "z", z0, 7.0, "TrimBlack", cut))
        if mirror: C(mirror_y(a))
groove_side("GapDoorF", [(3.85, 0.45), (3.85, zs(3.85) + 0.3)])
groove_side("GapDoorB", [(-0.95, 0.45), (-0.95, zs(-0.95) + 0.13)])
groove_side("GapDoorR", [(-3.72, 0.45), (-3.72, zs(-3.72) + 0.3)])
groove_side("GapSill", [(3.9, 0.98), (-3.77, 0.98)])
groove_side("GapBumperF", [(7.35, 0.4), (7.35, 1.6), (9.6, 1.6)])
groove_side("GapBumperR", [(-7.45, 0.4), (-7.45, 2.27), (-9.6, 2.27)])
C(box("GapBumperFFace", 9.0, 9.6, -3.6, 3.6, 1.575, 1.625, "TrimBlack", cut))
C(box("GapBumperRFace", -9.6, -9.0, -3.6, 3.6, 2.245, 2.295, "TrimBlack", cut))
hood = [(x, 0.82 * ww(x)) for x in (9.4, 9.0, 8.4, 7.5, 6.0, 4.05)]
groove_top("GapHood", hood); groove_top("GapCowl", [(4.05, -0.82 * ww(4.05)), (4.05, 0.82 * ww(4.05))], mirror=False)
trunk = [(x, 0.83 * ww(x)) for x in (-6.2, -7.5, -8.5, -9.0, -9.4)]
groove_top("GapTrunk", trunk); groove_top("GapDeck", [(-6.2, -0.83 * ww(-6.2)), (-6.2, 0.83 * ww(-6.2))], mirror=False)
C(box("GapTrunkFace", -9.6, -9.05, -2.95, 2.95, 2.47, 2.52, "TrimBlack", cut))

apply_bool(body, cut, "DIFFERENCE")

# ---------------------------------------------------------------- glass and lenses: the cutter volume inside a thin skin
# glass/lens = cutter volume, kept between two inset copies of the outer surface (two plain booleans; a thin
# pre-built skin solid made EXACT drop whole pieces)
G_OUT = loft("gs_o", gh_x, lambda x: gh_half(x, 0.06), "Glass"); G_IN = loft("gs_i", gh_x, lambda x: gh_half(x, 0.12), "Glass")
L_OUT = loft("ls_o", lb_x, lambda x: lb_half(x, 0.07), "Glass"); L_IN = loft("ls_i", lb_x, lambda x: lb_half(x, 0.16), "Glass")
pieces = []
def fill(name, cutters, outer, inner, m):
    for i, c in enumerate(cutters):
        o = bpy.data.objects.new(f"{name}_{i}", c.data.copy()); link(o)
        o.data.materials.clear(); o.data.materials.append(MATS[m])
        vs = [v.co for v in o.data.vertices]                   # shrink 0.014 per side so glass edges do not sit on the reveal walls
        lo = [min(v[k] for v in vs) for k in range(3)]; hi = [max(v[k] for v in vs) for k in range(3)]
        for v in o.data.vertices:
            for k in range(3):
                e = hi[k] - lo[k]; cen = (hi[k] + lo[k]) / 2
                if e > 0.2: v.co[k] = cen + (v.co[k] - cen) * (e - 0.028) / e
        for ob_, op in ((outer, "INTERSECT"), (inner, "DIFFERENCE")):
            t = bpy.data.objects.new("tmp", ob_.data.copy()); link(t)
            t.data.materials.clear(); t.data.materials.append(MATS[m])
            apply_bool(o, t, op); delete([t])
        print("FILL", o.name, len(o.data.polygons)); pieces.append(o)
for nm, cs in WINCUT.items(): fill(nm, cs, G_OUT, G_IN, "Glass")
for nm, (m, cs) in LIGHTS.items(): fill(nm, cs, L_OUT, L_IN, m)
delete([G_OUT, G_IN, L_OUT, L_IN])
delete(list(cut.objects)); bpy.data.collections.remove(cut)

# ---------------------------------------------------------------- split the body by colour role
bpy.ops.object.select_all(action="DESELECT"); body.select_set(True); bpy.context.view_layer.objects.active = body
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.separate(type="MATERIAL"); bpy.ops.object.mode_set(mode="OBJECT")
for o in list(sc.objects):
    if o.name.startswith("Body") and o.type == "MESH": o.name = "Body_" + o.data.materials[0].name; o.data.name = o.name

# ---------------------------------------------------------------- small exterior parts
# belt mouldings, B pillar appliques, mirrors, handles, grille slats, plate, exhausts, arch trims
def strip(name, xs, zf, wid, thick, m, out=0.012):
    bm = bmesh.new(); rings = []
    for x in xs:
        z = zf(x); y = hw(x, z) + out
        rings.append([bm.verts.new(p) for p in ((x, y - thick, z - wid / 2), (x, y, z - wid / 2), (x, y, z + wid / 2), (x, y - thick, z + wid / 2))])
    for r0, r1 in zip(rings, rings[1:]):
        for j in range(4): bm.faces.new((r0[j], r0[(j + 1) % 4], r1[(j + 1) % 4], r1[j]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    o = bm_to_obj(bm, name, m); mirror_y(o); return o
strip("BeltMoulding", [3.4 - k * 0.5 for k in range(19)] + [-5.7], lambda x: zs(x) + 0.065, 0.1, 0.08, "TrimBlack")
def bpillar():
    bm = bmesh.new(); quad = []
    for x, z in ((-0.72, zs(-0.72) + 0.12), (-1.18, zs(-1.18) + 0.12), (-1.18, zt(-1.18) - 0.36), (-0.72, zt(-0.72) - 0.36)):
        quad.append((x, z))
    vs_o = [bm.verts.new((x, hw(x, z) + 0.015, z)) for x, z in quad]
    vs_i = [bm.verts.new((x, hw(x, z) - 0.06, z)) for x, z in quad]
    bm.faces.new(vs_o[::-1]); bm.faces.new(vs_i)
    for j in range(4): bm.faces.new((vs_o[j], vs_o[(j + 1) % 4], vs_i[(j + 1) % 4], vs_i[j]))
    o = bm_to_obj(bm, "BPillar", "TrimBlack"); mirror_y(o)
bpillar()
mir = prism("Mirror", [(3.75, 3.2), (3.45, 3.2), (3.4, 3.62), (3.55, 3.62)], "z", 2.92, 3.08, "TrimBlack")
mir2 = prism("MirrorCap", [(3.25, 3.55), (3.7, 3.55), (3.7, 4.12), (3.4, 4.12)], "z", 2.98, 3.36, "Paint")
mg = prism("MirrorGlass", [(3.23, 3.6), (3.26, 3.6), (3.26, 4.08), (3.23, 4.08)], "z", 3.02, 3.32, "Chrome")
for o in (mir, mir2, mg): mirror_y(o)
for i, x in enumerate((2.7, -1.85)):
    h = box(f"Handle{i}", x - 0.22, x + 0.22, hw(x, 2.7) - 0.04, hw(x, 2.7) + 0.035, 2.64, 2.76, "TrimBlack"); mirror_y(h)
for i in range(3):
    z = 1.0 + i * 0.13; box(f"GrilleSlat{i}", 8.8, 9.05, -2.05, 2.05, z, z + 0.05, "Rim")
box("GrilleBack", 8.62, 8.8, -2.15, 2.15, 0.88, 1.46, "TrimBlack")
box("Plate", -9.2, -9.12, -0.95, 0.95, 1.79, 2.27, "Plate")
for y in (-1.9, 1.9):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.17, radius2=0.17, depth=0.7)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, "Y"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(-9.0, y, 0.92)); bm_to_obj(bm, f"Exhaust{y:+.0f}", "Chrome")
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=0.12, radius2=0.12, depth=0.1)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, "Y"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(-9.33, y, 0.92)); bm_to_obj(bm, f"ExhaustHole{y:+.0f}", "TrimBlack")
box("Splitter", 8.2, 9.5, -3.4, 3.4, 0.55, 0.7, "TrimBlack")
box("SideSkirtL", -3.9, 3.72, 3.35, 3.97, 0.5, 0.7, "TrimBlack"); box("SideSkirtR", -3.9, 3.72, -3.97, -3.35, 0.5, 0.7, "TrimBlack")
box("Spoiler", -9.05, -8.55, -2.9, 2.9, zs(-8.8) + cr(-8.8) - 0.02, zs(-8.8) + cr(-8.8) + 0.1, "TrimBlack")
box("Underbody", -8.3, 8.1, -2.5, 2.5, 0.45, 0.56, "TrimBlack")

# ---------------------------------------------------------------- wheels (own 5 twin-spoke design), origin at the hub
def lathe(bm, prof, seg, y_sign=1):
    """revolve a closed (r, y) profile around the Y axis."""
    rings = []
    for k in range(seg):
        a = 2 * math.pi * k / seg
        rings.append([bm.verts.new((r * math.cos(a), y * y_sign, r * math.sin(a))) for r, y in prof])
    n = len(prof)
    for k in range(seg):
        r0, r1 = rings[k], rings[(k + 1) % seg]
        for j in range(n): bm.faces.new((r0[j], r0[(j + 1) % n], r1[(j + 1) % n], r1[j]))
TYRE = [(1.05, -0.56), (1.24, -0.58), (1.32, -0.53), (R, -0.36), (R, 0.36), (1.32, 0.53), (1.24, 0.58), (1.05, 0.56)]
RIMP = [(1.06, -0.55), (1.06, 0.55), (0.99, 0.55), (0.97, 0.36), (0.98, -0.5), (0.98, -0.55)]
def wheel(tag, x, side):
    hub = Vector((x, side * WY, R))
    bm = bmesh.new(); lathe(bm, TYRE, 28, side); t = bm_to_obj(bm, f"Wheel{tag}_Tyre", "Tyre")
    bm = bmesh.new(); lathe(bm, RIMP, 28, side)
    for k in range(5):                                      # twin spokes
        for off in (-0.13, 0.13):
            a = 2 * math.pi * k / 5 + off
            c, s = math.cos(a), math.sin(a)
            pts = [(0.25, -0.06), (0.99, -0.045), (0.99, 0.045), (0.25, 0.06)]
            vs = []
            for yy in ((0.28, 0.42) if off > 0 else (0.285, 0.412)):
                for r, w in pts:
                    vs.append(bm.verts.new((r * c - w * s, yy * side, r * s + w * c)))
            lo, hi = vs[:4], vs[4:]
            bm.faces.new(lo); bm.faces.new(hi[::-1])
            for j in range(4): bm.faces.new((lo[j], lo[(j + 1) % 4], hi[(j + 1) % 4], hi[j]))
    hubm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=0.3, radius2=0.24, depth=0.3,
                          matrix=Matrix.Translation((0, 0.32 * side, 0)) @ Matrix.Rotation(math.radians(-90 * side), 4, "X"))
    rm = bm_to_obj(bm, f"Wheel{tag}_Rim", "Rim")
    for o in (t, rm):
        o.location = hub
    # brake disc + caliper stay on the body (they do not spin)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.78, radius2=0.78, depth=0.1,
                                            matrix=Matrix.Translation((x, side * (WY + 0.05), R)) @ Matrix.Rotation(math.radians(90), 4, "X"))
    bm_to_obj(bm, f"Brake{tag}_Disc", "Brake")
    cal = box(f"Brake{tag}_Caliper", -0.28, 0.28, -0.12, 0.12, -0.2, 0.2, "Caliper")
    cal.location = (x - (0.62 if x > 0 else -0.62), side * (WY + 0.08), R + 0.25)
    return t, rm
WHEELS = {}
for tag, x, side in (("FL", XF, 1), ("FR", XF, -1), ("RL", XR, 1), ("RR", XR, -1)): WHEELS[tag] = wheel(tag, x, side)

# ---------------------------------------------------------------- interior (driver on +y, left-hand drive)
DRV_Y = 1.45
prism("Dash", [(3.6, 1.7), (2.85, 1.7), (2.6, 2.3), (2.7, 2.82), (3.1, 3.02), (3.6, 2.98)], "y", -3.35, 3.35, "InteriorTrim")
box("DashTop", 2.7, 3.45, -3.3, 3.3, 2.95, 3.05, "InteriorShell")
box("ClusterHood", 2.65, 3.15, DRV_Y - 0.6, DRV_Y + 0.6, 2.9, 3.25, "InteriorShell")
box("Gauges", 2.7, 2.86, DRV_Y - 0.5, DRV_Y + 0.5, 2.7, 2.95, "Gauge")
box("Screen", 2.6, 2.75, -0.55, 0.55, 2.45, 2.8, "Glass")
box("CentreStack", 2.45, 2.9, -0.42, 0.42, 0.95, 2.4, "InteriorTrim")
box("Console", -0.9, 2.5, -0.38, 0.38, 0.95, 1.72, "InteriorTrim")
box("Armrest", -0.95, -0.15, -0.4, 0.4, 1.72, 1.9, "SeatMain")
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.06, radius2=0.06, depth=0.4, matrix=Matrix.Translation((1.35, 0, 1.92)))
bmesh.ops.create_uvsphere(bm, u_segments=8, v_segments=6, radius=0.13, matrix=Matrix.Translation((1.35, 0, 2.15)))
bm_to_obj(bm, "Shifter", "Chrome")
for i, dz in enumerate((0.0, 0.0, 0.0)):
    y = DRV_Y - 0.45 + i * 0.4; box(f"Pedal{i}", 3.2, 3.26, y - 0.1, y + 0.1, 1.15, 1.55, "Brake"); box(f"PedalArm{i}", 3.24, 3.3, y - 0.03, y + 0.03, 1.5, 2.2, "Brake")
box("MirrorInside", 1.0, 1.1, -0.4, 0.4, 4.38, 4.55, "TrimBlack")
for i, (x0, x1) in enumerate(((3.2, -0.8), (-1.1, -3.5))):
    xs_ = [x0 + (x1 - x0) * k / 6 for k in range(7)]
    for z, wd, m, nm in ((2.15, 0.16, "InteriorTrim", "DoorArmrest"), (2.85, 0.08, "SeatInsert", "DoorStripe")):
        o = strip(f"{nm}{i}", xs_, lambda x, z=z: z, wd, 0.22 if nm == "DoorArmrest" else 0.03, m, out=-0.3)

def seat(name, cx, cy, width=1.45, tilt=14):
    pc = []
    pc.append(box(f"{name}_Base", cx - 0.6, cx + 0.5, cy - 0.45, cy + 0.45, 0.95, 1.22, "TrimBlack"))
    pc.append(box(f"{name}_Cushion", cx - 0.75, cx + 0.72, cy - width / 2 + 0.18, cy + width / 2 - 0.18, 1.22, 1.62, "SeatMain"))
    for s in (-1, 1):
        yb = cy + s * (width / 2 - 0.12)
        pc.append(box(f"{name}_Bolster{s:+d}", cx - 0.78, cx + 0.75, yb - 0.12, yb + 0.12, 1.2, 1.8, "SeatMain"))
    pc.append(box(f"{name}_CushionInsert", cx - 0.6, cx + 0.6, cy - width / 2 + 0.32, cy + width / 2 - 0.32, 1.62, 1.64, "SeatInsert"))
    back = []
    back.append(box(f"{name}_Back", -0.18, 0.18, cy - width / 2 + 0.18, cy + width / 2 - 0.18, 0.0, 2.0, "SeatMain"))
    for s in (-1, 1):
        yb = cy + s * (width / 2 - 0.12)
        back.append(box(f"{name}_BackBolster{s:+d}", -0.2, 0.32, yb - 0.12, yb + 0.12, 0.1, 1.7, "SeatMain"))
    back.append(box(f"{name}_BackInsert", 0.18, 0.2, cy - width / 2 + 0.34, cy + width / 2 - 0.34, 0.25, 1.75, "SeatInsert"))
    back.append(box(f"{name}_Headrest", -0.15, 0.15, cy - 0.42, cy + 0.42, 2.12, 2.65, "SeatMain"))
    for s in (-1, 1): back.append(box(f"{name}_HeadPost{s:+d}", -0.04, 0.04, cy + s * 0.25 - 0.03, cy + s * 0.25 + 0.03, 1.95, 2.17, "Chrome"))
    rot = Matrix.Translation((cx - 0.8, 0, 1.55)) @ Matrix.Rotation(math.radians(tilt), 4, "Y") @ Matrix.Rotation(0, 4, "Z")
    for o in back:
        o.data.transform(Matrix.Rotation(math.radians(-tilt), 4, "Y")); o.data.transform(Matrix.Translation((cx - 0.92, 0, 1.55)))
    return pc + back
FRONT = seat("SeatDriver", -0.05, DRV_Y) + seat("SeatPassenger", -0.05, -DRV_Y)
# rear bench
box("RearBench_Cushion", -3.35, -2.0, -2.65, 2.65, 1.15, 1.58, "SeatMain")
box("RearBench_Insert", -3.25, -2.1, -2.35, 2.35, 1.58, 1.6, "SeatInsert")
rb = box("RearBench_Back", -0.17, 0.17, -2.65, 2.65, 0.0, 1.75, "SeatMain")
rbi = box("RearBench_BackInsert", 0.17, 0.19, -2.35, 2.35, 0.25, 1.55, "SeatInsert")
for o in (rb, rbi):
    o.data.transform(Matrix.Rotation(math.radians(-20), 4, "Y")); o.data.transform(Matrix.Translation((-3.5, 0, 1.5)))
for y in (-1.5, 1.5):
    h = box(f"RearHeadrest{y:+.0f}", -0.13, 0.13, y - 0.38, y + 0.38, 0.0, 0.45, "SeatMain")
    h.data.transform(Matrix.Rotation(math.radians(-20), 4, "Y")); h.data.transform(Matrix.Translation((-3.5 - 0.66, 0, 1.5 + 1.82)))
# VehicleSeat marker for Studio (thin plate on the driver cushion)
box("DriverSeatMount", -0.6, 0.55, DRV_Y - 0.5, DRV_Y + 0.5, 1.64, 1.68, "SeatInsert")

# steering wheel: own part, origin at the hub, column axis tilted 24 degrees
HUB = Vector((1.85, DRV_Y, 2.62)); TILT = math.radians(24)
bm = bmesh.new()
RM, rm_ = 0.52, 0.065
for k in range(20):
    a0 = 2 * math.pi * k / 20
    pass
ring_v = []
for k in range(20):
    a = 2 * math.pi * k / 20; cen = Vector((0, RM * math.cos(a), RM * math.sin(a)))
    rv = []
    for j in range(6):
        b = 2 * math.pi * j / 6; nrm = Vector((math.cos(b), 0, 0)) + Vector((0, math.cos(a), math.sin(a))) * math.sin(b)
        rv.append(bm.verts.new(cen + nrm * rm_))
    ring_v.append(rv)
for k in range(20):
    r0, r1 = ring_v[k], ring_v[(k + 1) % 20]
    for j in range(6): bm.faces.new((r0[j], r0[(j + 1) % 6], r1[(j + 1) % 6], r1[j]))
for ang in (0, 180, 270):
    a = math.radians(ang); c, s = math.cos(a), math.sin(a)
    vs = []
    for xx in (-0.04, 0.04):
        for r, w in ((0.12, -0.07), (RM - 0.03, -0.05), (RM - 0.03, 0.05), (0.12, 0.07)):
            vs.append(bm.verts.new((xx, r * c - w * s, r * s + w * c)))
    lo, hi = vs[:4], vs[4:]; bm.faces.new(lo); bm.faces.new(hi[::-1])
    for j in range(4): bm.faces.new((lo[j], lo[(j + 1) % 4], hi[(j + 1) % 4], hi[j]))
bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=0.16, radius2=0.16, depth=0.14, matrix=Matrix.Rotation(math.radians(90), 4, "Y"))
bmesh.ops.transform(bm, verts=bm.verts, matrix=Matrix.Rotation(TILT, 4, "Y"))
sw = bm_to_obj(bm, "SteeringWheel", "SeatMain"); sw.location = HUB
col_len = 0.75
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=0.08, radius2=0.11, depth=col_len,
                                        matrix=Matrix.Rotation(TILT, 4, "Y") @ Matrix.Translation((0.07 + col_len / 2, 0, 0)) @ Matrix.Rotation(math.radians(90), 4, "Y"))
col = bm_to_obj(bm, "SteeringColumn", "InteriorShell"); col.location = HUB

# ---------------------------------------------------------------- shading, cleanup, report
for o in sc.objects:
    if o.type != "MESH": continue
    bpy.context.view_layer.objects.active = o
    for p in o.data.polygons: p.use_smooth = True
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(32))

def tris(o):
    o.data.calc_loop_triangles(); return len(o.data.loop_triangles)
rep = {"parts": {}, "dims": {}}
mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
for o in sc.objects:
    if o.type != "MESH": continue
    rep["parts"][o.name] = tris(o)
    for c in o.bound_box:
        w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
size = mx - mn
rep["dims"] = {"L": round(size.x, 3), "W": round(size.y, 3), "H": round(size.z, 3), "W/L": round(size.y / size.x, 3), "H/L": round(size.z / size.x, 3),
               "D/L": round(D / size.x, 3), "WB/L": round((XF - XR) / size.x, 3), "OH1/L": round((mx.x - XF - 0) / size.x, 3),
               "OH2/L": round((XR - mn.x) / size.x, 3), "D/H": round(D / size.z, 3), "tyreW/D": round(TYRE_W / D, 3)}
rep["total_tris"] = sum(rep["parts"].values())
json.dump(rep, open(os.path.join(OUT, "report.json"), "w"), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "kestrel.blend"))
print("BUILT", json.dumps(rep["dims"]), "tris", rep["total_tris"], "objects", len(rep["parts"]))
