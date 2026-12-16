# Follow of "Speed Modeling Gpo Submitted Clothing #1" (Mxke Hawk, jV44iTDneUI), rebuilt headless.
# Blocky R6 dummy (1 BU = 1 stud) + layered 3D outfit built the way he did it:
#   coat shell = mirrored plane wrapped round the torso -> Mirror(clip) -> Subsurf -> Solidify(offset -1)
#   gold facing + frog tabs + cuff bars = flat strips Shrinkwrapped onto the shell, then Solidify
#   waistcoat panel, V collar band + hem band with octagon studs, grommet lacing, pleated jabot,
#   stacked-band sleeves and breeches, flared turned-back cuffs.
# Usage: blender -b --factory-startup --python build_gpo_coat.py -- OUT.blend RENDER_DIR
import bpy, bmesh, math, sys, os
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT_BLEND = argv[0] if argv else os.path.join(os.path.dirname(__file__), 'gpo_coat.blend')
OUT_DIR = argv[1] if len(argv) > 1 else os.path.dirname(OUT_BLEND)
os.makedirs(OUT_DIR, exist_ok=True)

for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
scene = bpy.context.scene

def coll(name):
    c = bpy.data.collections.get(name) or bpy.data.collections.new(name)
    if c.name not in scene.collection.children:
        scene.collection.children.link(c)
    return c
C_DUMMY, C_GARM, C_CAM = coll('Dummy'), coll('Garment'), coll('Cameras')

# ---------------------------------------------------------------- materials
def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]

def mat(name, hexcol, rough=0.6, metal=0.0):
    m = bpy.data.materials.new(name)
    rgb = lin(hexcol)
    m.diffuse_color = (*rgb, 1.0); m.roughness = rough; m.metallic = metal
    try:
        nt = m.node_tree
        if nt:
            for n in nt.nodes:
                if n.type == 'BSDF_PRINCIPLED':
                    n.inputs[0].default_value = (*rgb, 1.0)
                    n.inputs['Roughness'].default_value = rough
                    n.inputs['Metallic'].default_value = metal
    except Exception:
        pass
    return m

M = {
    'dummy': mat('Dummy', '#c9d0d4', 0.7),
    'coat': mat('Coat_Olive', '#4c4d3b', 0.75),
    'gold': mat('Trim_Gold', '#b3a067', 0.45, 0.2),
    'vest': mat('Vest_Olive', '#45473a', 0.75),
    'band': mat('Vest_Band', '#6a6c66', 0.55),
    'metal': mat('Metal', '#7d858b', 0.35, 0.6),
    'jabot': mat('Jabot', '#c3cdd9', 0.6),
    'pants': mat('Breeches', '#48493a', 0.75),
}

# ---------------------------------------------------------------- mesh helpers
def make(name, verts, faces, mats, mat_idx=None, collection=C_GARM, smooth_angle=None, recalc=False):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    for m in mats:
        me.materials.append(m)
    if mat_idx:
        for p, i in zip(me.polygons, mat_idx):
            p.material_index = i
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    if recalc:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    if smooth_angle is not None:
        lim = math.radians(smooth_angle)
        for e in bm.edges:
            if len(e.link_faces) == 2:
                e.smooth = e.calc_face_angle(0.0) < lim
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me)
    collection.objects.link(ob)
    return ob

def grid_faces(rows, cols, base=0, closed=False):
    """quads for a rows x cols vertex grid laid out row-major; rows run top->bottom."""
    f = []
    cc = cols if closed else cols - 1
    for i in range(rows - 1):
        for j in range(cc):
            j2 = (j + 1) % cols
            f.append((base + i * cols + j, base + (i + 1) * cols + j,
                      base + (i + 1) * cols + j2, base + i * cols + j2))
    return f

def add_mod(ob, kind, **kw):
    m = ob.modifiers.new(kind.title(), kind)
    for k, v in kw.items():
        if k == 'axis':
            m.use_axis[0], m.use_axis[1], m.use_axis[2] = v
        else:
            setattr(m, k, v)
    return m

def mirror(ob, merge=True, clip=True):
    return add_mod(ob, 'MIRROR', axis=(True, False, False), use_clip=clip,
                   use_mirror_merge=merge, merge_threshold=0.001)

def rrect_ring(cx, cy, hw, hd, r, z, xmin=None):
    """16 points CCW (seen from +Z), starting at the front-right corner. Front = -Y."""
    r = max(0.01, min(r, hw - 0.01, hd - 0.01))
    corners = [(cx + hw - r, cy - hd + r, -90), (cx + hw - r, cy + hd - r, 0),
               (cx - hw + r, cy + hd - r, 90), (cx - hw + r, cy - hd + r, 180)]
    pts = []
    for (ccx, ccy, a0) in corners:
        pts.append([(ccx + r * math.cos(math.radians(a0 + 45 * k)),
                     ccy + r * math.sin(math.radians(a0 + 45 * k))) for k in range(3)])
    out = []
    for i in range(4):
        out.extend(pts[i])
        a, b = pts[i][2], pts[(i + 1) % 4][0]
        out.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2))
    if xmin is not None:
        out = [(max(x, xmin), y) for x, y in out]
    return [Vector((x, y, z)) for x, y in out]

def tube(path, r, sides, closed, caps=False):
    verts, faces = [], []
    n = len(path)
    for i, p in enumerate(path):
        if closed:
            t = (path[(i + 1) % n] - path[i - 1]).normalized()
        else:
            t = (path[min(i + 1, n - 1)] - path[max(i - 1, 0)]).normalized()
        ref = Vector((0, 1, 0)) if abs(t.y) < 0.9 else Vector((0, 0, 1))
        u = t.cross(ref).normalized(); v = t.cross(u).normalized()
        for k in range(sides):
            a = 2 * math.pi * k / sides
            verts.append(p + (u * math.cos(a) + v * math.sin(a)) * r)
    faces = grid_faces(n, sides, closed=True)
    if closed:
        last = n - 1
        for k in range(sides):
            k2 = (k + 1) % sides
            faces.append((last * sides + k, k, k2, last * sides + k2))
    if caps and not closed:
        for idx, p in ((0, path[0]), (n - 1, path[-1])):
            c = len(verts); verts.append(p)
            for k in range(sides):
                faces.append((c, idx * sides + k, idx * sides + (k + 1) % sides))
    return verts, faces

def merge_parts(parts):
    V, F = [], []
    for v, f in parts:
        b = len(V); V.extend(v); F.extend([tuple(i + b for i in face) for face in f])
    return V, F

# ---------------------------------------------------------------- R6 dummy (stud units)
def box(name, x0, x1, y0, y1, z0, z1):
    v = [(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    f = [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)]
    return make(name, v, f, [M['dummy']], collection=C_DUMMY, smooth_angle=30, recalc=True)

box('Dummy_Torso', -1, 1, -0.5, 0.5, 2, 4)
box('Dummy_ArmR', 1, 2, -0.5, 0.5, 2, 4)
box('Dummy_ArmL', -2, -1, -0.5, 0.5, 2, 4)
box('Dummy_LegR', 0, 1, -0.5, 0.5, 0, 2)
box('Dummy_LegL', -1, 0, -0.5, 0.5, 0, 2)
# head: rounded cylinder 1.2 tall, r 0.6 (Roblox default head)
hv, hf, seg = [], [], 24
prof = [(0.0, 4.0), (0.5, 4.0), (0.58, 4.04), (0.6, 4.12), (0.6, 5.0), (0.58, 5.12), (0.5, 5.18), (0.0, 5.2)]
for (r, z) in prof:
    for k in range(seg):
        a = 2 * math.pi * k / seg
        hv.append((r * math.cos(a), r * math.sin(a), z))
hf = grid_faces(len(prof), seg, closed=True)
head = make('Dummy_Head', hv, hf, [M['dummy']], collection=C_DUMMY, smooth_angle=50, recalc=True)

# ---------------------------------------------------------------- coat shell (his Plane.000)
# rows top -> bottom: z, half-width W, half-depth D, corner radius R, front opening xf (arc length from front centre)
ROWS = [
    (4.48, 0.90, 0.78, 0.34, 0.74),   # collar top, turned outward (his lapel points, 5:44)
    (4.29, 0.78, 0.72, 0.32, 0.64),
    (4.11, 0.68, 0.67, 0.30, 0.55),   # collar base
    (4.07, 1.02, 0.57, 0.15, 0.52),   # shoulder edge (yoke between this and collar base)
    (3.95, 1.07, 0.59, 0.13, 0.50),
    (3.50, 1.07, 0.59, 0.13, 0.48),
    (3.00, 1.07, 0.59, 0.13, 0.46),
    (2.50, 1.075, 0.595, 0.13, 0.54),
    (2.00, 1.10, 0.62, 0.14, 0.65),
    (1.50, 1.17, 0.68, 0.15, 0.80),
    (1.00, 1.27, 0.74, 0.17, 0.99),
    (0.62, 1.35, 0.78, 0.19, 1.10),
    (0.26, 1.42, 0.82, 0.21, 1.16),   # hem, lifted toward the front (cut-away)
]
NCOL = 22
HEM_LIFT = 0.22

def FACE(z):
    """gold facing width along the front edge: wide lapel at the chest, 0.10 below."""
    t = min(1.0, max(0.0, (z - 3.45) / 0.5))
    return 0.10 + 0.07 * t * t * (3 - 2 * t)
THICK = 0.035

def rr_len(W, D, R):
    return 2 * (W - R) + math.pi * R + 2 * (D - R)

def rr_point(W, D, R, s):
    seg = [W - R, math.pi * R / 2, 2 * (D - R), math.pi * R / 2, W - R]
    s = max(0.0, min(sum(seg), s))
    if s <= seg[0]: return (s, -D)
    s -= seg[0]
    if s <= seg[1]:
        a = s / R; return (W - R + R * math.sin(a), -D + R - R * math.cos(a))
    s -= seg[1]
    if s <= seg[2]: return (W, -D + R + s)
    s -= seg[2]
    if s <= seg[3]:
        a = s / R; return (W - R + R * math.cos(a), D - R + R * math.sin(a))
    s -= seg[3]
    return (W - R - s, D)

def row_at(z):
    if z >= ROWS[0][0]: return ROWS[0]
    if z <= ROWS[-1][0]: return ROWS[-1]
    for a, b in zip(ROWS, ROWS[1:]):
        if b[0] <= z <= a[0]:
            t = (a[0] - z) / (a[0] - b[0])
            return tuple(a[k] + (b[k] - a[k]) * t for k in range(5))

def coat_point(z, s_from_edge):
    _, W, D, R, xf = row_at(z)
    x, y = rr_point(W, D, R, xf + s_from_edge)
    return Vector((x, y, z))

def vent_x(z):
    if z > 1.0: return 0.0
    return 0.004 + (1.0 - z) / 0.74 * 0.036

cv, cmat = [], []
for i, (z, W, D, R, xf) in enumerate(ROWS):
    tot = rr_len(W, D, R)
    s1 = xf + FACE(z)
    ss = [xf, s1] + [s1 + (tot - s1) * (k - 1) / (NCOL - 2) for k in range(2, NCOL)]
    for j, s in enumerate(ss):
        x, y = rr_point(W, D, R, s)
        zz = z
        if i == len(ROWS) - 1:
            t = j / (NCOL - 1); zz = z + HEM_LIFT * (1 - t) ** 2
        if j == NCOL - 1:
            x = vent_x(z)
        cv.append(Vector((x, y, zz)))
cf = grid_faces(len(ROWS), NCOL)
cidx = [1 if fi // (NCOL - 1) < 2 else 0 for fi in range(len(cf))]   # rows 0-2 = gold standing collar
coat = make('Coat', cv, cf, [M['coat'], M['gold']], cidx)
mirror(coat)
add_mod(coat, 'SUBSURF', levels=1, render_levels=1)
add_mod(coat, 'SOLIDIFY', thickness=THICK, offset=-1.0, use_even_offset=True, use_rim=True)

def wrap(ob, target, off=0.006, thick=0.018, sub=0):
    if sub:
        add_mod(ob, 'SUBSURF', levels=sub, render_levels=sub)
    add_mod(ob, 'SHRINKWRAP', target=target, wrap_method='NEAREST_SURFACEPOINT',
            wrap_mode='ABOVE_SURFACE', offset=off)
    mirror(ob, merge=False, clip=False)
    add_mod(ob, 'SOLIDIFY', thickness=thick, offset=1.0, use_even_offset=True, use_rim=True)

# ---- gold facing strip down each front edge (his shrinkwrapped strip, 8:37)
z_top, z_bot = ROWS[0][0], ROWS[-1][0] + HEM_LIFT + 0.03
nz = 60
fv = []
for i in range(nz + 1):
    z = z_top - (z_top - z_bot) * i / nz
    for s in (-0.004, FACE_W / 2, FACE_W):
        fv.append(coat_point(z, s))
facing = make('Coat_Facing', fv, grid_faces(nz + 1, 3), [M['gold']])
wrap(facing, coat, sub=1)

# ---- frog / comb tabs (9:38): perpendicular gold tabs off the facing
tv, tf = [], []
TAB_Z = [3.86 - 0.265 * k for k in range(12)]
for zc in TAB_Z:
    b = len(tv)
    L = 0.24 if zc < 3.7 else 0.17
    cols = 5
    for i, dz in enumerate((0.042, -0.042)):
        for j in range(cols):
            t = j / (cols - 1)
            half = 0.042 - 0.012 * t
            tv.append(coat_point(zc + math.copysign(half, dz) - 0.03 * t, FACE_W - 0.01 + L * t))
    tf += grid_faces(2, cols, base=b)
tabs = make('Coat_Frogs', tv, tf, [M['gold']])
wrap(tabs, coat)

# ---------------------------------------------------------------- waistcoat (6:26)
def vest_y(z):
    return -(0.518 + max(0.0, 2.1 - z) * 0.16)

def vest_bottom(x):
    return 1.38 + 0.30 * (x / 0.92)

VX = [0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.92]
VZ = [4.02, 3.7, 3.4, 3.1, 2.8, 2.5, 2.2, 1.95, 1.8]
vv = []
for z in VZ + [None]:
    for x in VX:
        zz = vest_bottom(x) if z is None else z
        vv.append(Vector((x, vest_y(zz), zz)))
vest = make('Vest', vv, grid_faces(len(VZ) + 1, len(VX)), [M['vest']])
mirror(vest)
add_mod(vest, 'SUBSURF', levels=1, render_levels=1)
add_mod(vest, 'SOLIDIFY', thickness=0.012, offset=-1.0, use_rim=True)

# V collar band with studs (6:40-7:20)
def band_low(x):
    return 2.80 + 0.53 * x
BAND_Y = -0.528
bx = [0.1 * k for k in range(8)]
bv = [Vector((x, BAND_Y, band_low(x) + 0.13)) for x in bx] + [Vector((x, BAND_Y, band_low(x))) for x in bx]
vband = make('Vest_CollarBand', bv, grid_faces(2, len(bx)), [M['band']])
mirror(vband)
add_mod(vband, 'SOLIDIFY', thickness=0.008, offset=-1.0, use_rim=True)

# scalloped hem band (7:30)
hx = [0.92 * k / 12 for k in range(13)]
hv_ = [Vector((x, vest_y(vest_bottom(x) + 0.1) - 0.01, vest_bottom(x) + 0.1)) for x in hx]
hv_ += [Vector((x, vest_y(vest_bottom(x)) - 0.01, vest_bottom(x) + (-0.035 if k % 2 == 0 else 0.012)))
        for k, x in enumerate(hx)]
hband = make('Vest_HemBand', hv_, grid_faces(2, len(hx)), [M['band']])
mirror(hband)
add_mod(hband, 'SOLIDIFY', thickness=0.008, offset=-1.0, use_rim=True)

# octagon studs (8-sided, as he used)
def stud(cx, cz, y0, r=0.028, depth=0.018, sides=8):
    v, f = [], []
    for k in range(sides):
        a = 2 * math.pi * k / sides + math.pi / 8
        v.append(Vector((cx + r * math.cos(a), y0, cz + r * math.sin(a))))
    for k in range(sides):
        a = 2 * math.pi * k / sides + math.pi / 8
        v.append(Vector((cx + r * 0.75 * math.cos(a), y0 - depth, cz + r * 0.75 * math.sin(a))))
    v.append(Vector((cx, y0 - depth - 0.004, cz)))
    for k in range(sides):
        k2 = (k + 1) % sides
        f.append((k, k2, sides + k2, sides + k))
        f.append((sides + k, sides + k2, 2 * sides))
    return v, f

studs = [stud(x, band_low(x) + 0.065, BAND_Y) for x in (0.07, 0.21, 0.35, 0.49)]
studs += [stud(x, vest_bottom(x) + 0.05, vest_y(vest_bottom(x) + 0.05) - 0.012, r=0.022)
          for x in (0.15, 0.38, 0.61, 0.84)]
sv, sf = merge_parts(studs)
st = make('Vest_Studs', sv, sf, [M['metal']], smooth_angle=40, recalc=True)
mirror(st, merge=False, clip=False)

# grommet lacing (8:02-8:33): two oval rings per row + a bar through them
parts = []
for zc in (2.34, 1.99):
    y = vest_y(zc) - 0.042
    for cx in (-0.115, 0.115):
        a, b, rc = 0.078, 0.11, 0.06
        ring = []
        for k in range(20):
            ang = 2 * math.pi * k / 20
            ca, sa = math.cos(ang), math.sin(ang)
            # superellipse for a rounded-rectangle grommet
            px = a * math.copysign(abs(ca) ** 0.6, ca)
            pz = b * math.copysign(abs(sa) ** 0.6, sa)
            ring.append(Vector((cx + px, y, zc + pz)))
        parts.append(tube(ring, 0.026, 8, True))
    parts.append(tube([Vector((-0.23, y - 0.036, zc)), Vector((0, y - 0.042, zc)), Vector((0.23, y - 0.036, zc))],
                      0.036, 10, False, caps=True))
lv, lf = merge_parts(parts)
lacing = make('Lacing', lv, lf, [M['metal']], smooth_angle=60, recalc=True)

# ---------------------------------------------------------------- jabot / cravat (12:20-13:05)
JR = [(3.96, 0.36), (3.87, 0.48), (3.77, 0.53), (3.67, 0.48), (3.57, 0.34), (3.49, 0.19),
      (3.41, 0.22), (3.31, 0.28), (3.20, 0.29), (3.09, 0.24), (2.99, 0.12)]
JA = [0, 0.2, 0.4, 0.6, 0.8, 1.0]
jv = []
for i, (z, w) in enumerate(JR):
    for j, a in enumerate(JA):
        bulge = (0.12 * math.exp(-((z - 3.74) / 0.16) ** 2) + 0.07 * math.exp(-((z - 3.22) / 0.16) ** 2)) * (1 - a * a)
        knot = 0.06 * math.exp(-((z - 3.49) / 0.07) ** 2) * (1 - a) ** 2
        if z >= 3.57:
            pleat = 0.03 * a * (1 if i % 2 else 0)            # wings: radial-ish pleats by row
        else:
            pleat = 0.026 * (1 - 0.7 * a) * (1 if j % 2 else 0)   # tail: vertical pleats by column
        jv.append(Vector((a * w, -0.535 - bulge - knot - pleat, z)))
jabot = make('Jabot', jv, grid_faces(len(JR), len(JA)), [M['jabot']])
mirror(jabot)
add_mod(jabot, 'SUBSURF', levels=2, render_levels=2)
add_mod(jabot, 'SOLIDIFY', thickness=0.02, offset=1.0, use_rim=True)

# ---------------------------------------------------------------- sleeves with stacked fold bands (13:52)
def banded(profile, cx, cy, hw, hd, rbase, xmin=None, cap_top=False, close_bottom=False):
    v = []
    for (z, off) in profile:
        v += rrect_ring(cx, cy, hw + off, hd + off, rbase + off, z, xmin)
    rows = len(profile)
    f = grid_faces(rows, 16, closed=True)
    if close_bottom:
        b = len(v); z = profile[-1][0]
        v += rrect_ring(cx, cy, hw - 0.02, hd - 0.02, rbase, z, xmin)
        f += [(b - 16 + j, b + j, b + (j + 1) % 16, b - 16 + (j + 1) % 16) for j in range(16)]
    if cap_top:
        z0, off0 = profile[0]
        b = len(v)
        inner = rrect_ring(cx, cy, hw + off0 - 0.14, hd + off0 - 0.14, rbase, z0 + 0.025, xmin)
        v += inner
        # cap: inner ring -> outer top ring, then a fan to the centre
        f += [(b + j, j, (j + 1) % 16, b + (j + 1) % 16) for j in range(16)]
        c = len(v); v.append(Vector((cx, cy, z0 + 0.03)))
        f += [(c, b + j, b + (j + 1) % 16) for j in range(16)]
    return v, f

SLEEVE = [(4.08, 0.06), (3.72, 0.095), (3.70, 0.05), (3.38, 0.09), (3.36, 0.05), (3.06, 0.09),
          (3.04, 0.05), (2.72, 0.08)]
sv_, sf_ = banded(SLEEVE, 1.5, 0.0, 0.5, 0.5, 0.06, cap_top=True)
sleeves = make('Sleeves', sv_, sf_, [M['coat']], smooth_angle=38)
mirror(sleeves, merge=False, clip=False)

# turned-back cuffs (1:00 -> remade with Solidify)
CUFF = [(2.86, 0.09), (2.82, 0.125), (2.5, 0.138), (2.2, 0.15)]
cv_, cf_ = banded(CUFF, 1.5, 0.0, 0.5, 0.5, 0.06)
cuffs = make('Cuffs', cv_, cf_, [M['coat']], smooth_angle=38)
mirror(cuffs, merge=False, clip=False)
add_mod(cuffs, 'SOLIDIFY', thickness=0.03, offset=-1.0, use_rim=True)

def cuff_off(z):
    for a, b in zip(CUFF[1:], CUFF[2:]):
        if b[0] <= z <= a[0]:
            t = (a[0] - z) / (a[0] - b[0]); return a[1] + (b[1] - a[1]) * t
    return CUFF[-1][1] if z < CUFF[-1][0] else CUFF[1][1]

# cuff bars with flared T tops (10:13-11:00), 3 per visible face
BAR = [(0.0, 0.032), (0.36, 0.040), (0.41, 0.048), (0.45, 0.068), (0.50, 0.078), (0.54, 0.066)]
bar_parts = []
faces_def = [  # (right vector, outward normal, face centre)
    (Vector((1, 0, 0)), Vector((0, -1, 0)), (1.5, 0.0)),
    (Vector((-1, 0, 0)), Vector((0, 1, 0)), (1.5, 0.0)),
    (Vector((0, 1, 0)), Vector((1, 0, 0)), (1.5, 0.0)),
]
for rvec, nvec, (cx, cy) in faces_def:
    for u0 in (-0.3, 0.0, 0.3):
        v = []
        for (h, half) in BAR:
            z = 2.25 + h
            d = 0.5 + cuff_off(z) + 0.006
            for side in (-1, 1):
                p = Vector((cx, cy, z)) + nvec * d + rvec * (u0 + side * half)
                v.append(p)
        f = [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(len(BAR) - 1)]
        bar_parts.append((v, f))
bv_, bf_ = merge_parts(bar_parts)
bars = make('CuffBars', bv_, bf_, [M['gold']])
mirror(bars, merge=False, clip=False)
add_mod(bars, 'SOLIDIFY', thickness=0.022, offset=1.0, use_rim=True)

# ---------------------------------------------------------------- breeches with stacked bands (13:30-13:44)
PANTS = [(1.9, 0.02), (1.62, 0.06), (1.60, 0.03), (1.32, 0.07), (1.30, 0.03), (1.02, 0.07),
         (1.00, 0.03), (0.72, 0.07), (0.70, 0.03), (0.42, 0.075), (0.40, 0.035), (0.24, 0.06)]
pv, pf = banded(PANTS, 0.5, 0.0, 0.5, 0.5, 0.06, xmin=0.004, close_bottom=True)
pants = make('Breeches', pv, pf, [M['pants']], smooth_angle=38)
mirror(pants, merge=False, clip=False)

# ---------------------------------------------------------------- normals sanity: every open shell must face out
def check_out(ob, probe_axis):
    me = ob.data
    bad = 0
    for p in me.polygons:
        c = p.center
        if probe_axis == 'radial':
            d = Vector((c.x, c.y, 0))
        else:
            d = probe_axis
        if d.length > 1e-6 and p.normal.dot(d) < -0.2:
            bad += 1
    return bad

report = {'inward_faces': {n: check_out(bpy.data.objects[n], 'radial') for n in ('Coat', 'Vest', 'Jabot')}}

# ---------------------------------------------------------------- render setup (his solid viewport look)
scene.render.engine = 'BLENDER_WORKBENCH'
sh = scene.display.shading
sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'
sh.show_specular_highlight = True
try:
    sh.show_object_outline = False
except Exception:
    pass
scene.render.resolution_x = scene.render.resolution_y = 900
scene.render.film_transparent = False
if scene.world is None:
    scene.world = bpy.data.worlds.new('World')
scene.world.color = (0.045, 0.045, 0.045)

def cam(name, loc, target, ortho=None, lens=50):
    cd = bpy.data.cameras.new(name)
    if ortho:
        cd.type = 'ORTHO'; cd.ortho_scale = ortho
    else:
        cd.lens = lens
    ob = bpy.data.objects.new(name, cd); C_CAM.objects.link(ob)
    ob.location = loc
    ob.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    return ob

views = [
    cam('Cam_Front', (0, -20, 2.6), (0, 0, 2.6), ortho=5.8),
    cam('Cam_34', (4.2, -8.6, 4.6), (0, 0, 2.45), lens=50),
    cam('Cam_Back34', (-3.8, 8.6, 4.8), (0, 0, 2.5), lens=50),
    cam('Cam_Side', (20, 0, 2.6), (0, 0, 2.6), ortho=5.8),
    cam('Cam_Chest', (0, -20, 3.05), (0, 0, 3.05), ortho=2.5),
]
renders = []
for c in views:
    scene.camera = c
    path = os.path.join(OUT_DIR, f'{c.name}.png')
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    renders.append(path)

# tri counts (evaluated)
dg = bpy.context.evaluated_depsgraph_get()
tris = {}
for ob in C_GARM.objects:
    me = ob.evaluated_get(dg).to_mesh()
    me.calc_loop_triangles(); tris[ob.name] = len(me.loop_triangles)
    ob.evaluated_get(dg).to_mesh_clear()
report['tris'] = tris; report['tris_total'] = sum(tris.values())
report['renders'] = renders
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
print('REPORT', report)
