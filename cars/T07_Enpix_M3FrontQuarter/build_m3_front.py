# Tutorial #6 in the queue: Enpix 6r7GbenoMro "How to Model a Car in Blender - Beginner Step-by-Step" (Low Poly BMW M3 course, ep 1)
# The episode builds the FRONT QUARTER only, vertex by vertex over blueprints, as ONE mirrored object named "Paint":
#   S1 hood base shape (rows extruded across, faces F, mirror + clipping)
#   S2 hood details (loop cut + merge -> triangles for the crease lines, inset the centre panels and drop them with S Z)
#   S3 front fender: rows down the side, a 10-vertex circle for the wheel arch, faces filled arch -> top edge
#   S4 front bumper: rows down the nose, then (our finish) headlight / kidney grille / intake panels inset + recessed
#   S5 presentation (ours): paint, dark trim, a low-poly wheel in the arch for scale
# No blueprints shipped with the free episode, so proportions come from the real G80 M3 (L 4.79, W 1.90, H 1.43, WB 2.86 m).
# Frame: metres, front of the car at -Y, X = width (mirror on X), ground z = 0. Front axle y = -1.52, wheel r = 0.34.
# Usage: blender -b --python build_m3_front.py -- STAGE OUTDIR
import bpy, bmesh, math, sys, os
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]
STAGE = int(a[0]); OUT = a[1]; os.makedirs(OUT, exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)

AX, AZ, AR = -1.52, 0.34, 0.41                  # wheel arch centre (y, z) and radius
RIBS = [-0.55, -1.12, -1.25, -1.40, -1.64, -1.84, -2.00, -2.18]   # rib stations, matched to the arch points (see S3)
XS = [0.0, 0.20, 0.42, 0.60, 0.80, 0.93]       # centre, dome ridge, dome edge, hood shut line, fender crest, shoulder

def width(y):                                   # nose tapers in plan view
    return 1.0 if y > -1.6 else 1.0 - 0.07 * (-1.6 - y) / 0.58
def hood_z(y):                                  # hood falls from the cowl to the nose
    t = (-0.55 - y) / (2.0 - 0.55)
    return 1.0 - 0.14 * min(t, 1.0) ** 1.2
def rib(y, i):
    """one hood/fender cross-section point. index into XS."""
    w = width(y); zc = hood_z(y); x = XS[i] * w
    nose = y <= -2.17
    if i == 0: z = zc
    elif i == 1: z = zc + (0.022 if -1.95 < y < -0.6 and STAGE >= 2 else 0.0)   # S2: the M3's twin power-dome ridges
    elif i == 2: z = zc - 0.012
    elif i == 3: z = zc - 0.035                                                  # hood shut line sits a touch low
    elif i == 4: z = zc - 0.02 + (0.02 if -1.95 < y < -1.1 else 0.0)            # fender crest bulges over the wheel
    else: z = 0.80
    if nose:
        z -= 0.05 if i < 5 else 0.04                                             # the nose rolls down into the bumper
        y += (0.0, 0.0, 0.01, 0.03, 0.06, 0.10)[i]                               # corners rounded back in plan
    if i == 5 and -1.95 < y < -1.1: x += 0.03                                    # fender flare over the wheel
    return Vector((x, y, z))

bm = bmesh.new()
V = {}
def v(key, co):
    if key not in V: V[key] = bm.verts.new(co)
    return V[key]
mats = {"paint": 0, "trim": 1, "light": 2, "grille": 3}
def face(vs, m="paint"):
    f = bm.faces.new(vs); f.material_index = mats[m]; return f

# ---- S1 hood base shape: ribs across the hood out to the shut line ----
last_i = 3 if STAGE < 3 else 5
for j, y in enumerate(RIBS):
    for i in range(last_i + 1): v(("r", j, i), rib(y, i))
for j in range(len(RIBS) - 1):
    for i in range(last_i):
        face([V[("r", j, i)], V[("r", j, i + 1)], V[("r", j + 1, i + 1)], V[("r", j + 1, i)]])

# ---- S3 front fender side with the 10-vertex wheel arch ----
if STAGE >= 3:
    # 10-gon in the side view; the half above the axle is the arch (angles 0..180 from the back)
    arch = [Vector((0.0, AX + AR * math.cos(math.radians(k)), AZ + AR * math.sin(math.radians(k)))) for k in (0, 36, 72, 108, 144, 180)]
    bottom = [Vector((0, -0.55, 0.28))] + arch + [Vector((0, -2.16, 0.26))]
    for k, p in enumerate(bottom):
        y = p.y; x = 0.92 * width(min(y, -0.55)) - (0.01 if 0 < k < 7 else 0.0)   # arch lip tucked in a hair
        v(("s", k), (x, y, p.z))
    for k in range(len(RIBS) - 1):
        face([V[("s", k)], V[("s", k + 1)], V[("r", k + 1, 5)], V[("r", k, 5)]])

# ---- S4 front bumper: rows down the nose ----
if STAGE >= 4:
    nose = len(RIBS) - 1
    ROWS = [0.70, 0.47, 0.20]                                     # z of each row below the nose rib
    YB = {0.70: (-2.27, -2.26, -2.24, -2.21, -2.17, -2.10), 0.47: (-2.33, -2.32, -2.30, -2.26, -2.20, -2.12),
          0.20: (-2.31, -2.30, -2.28, -2.24, -2.18, -2.11)}             # plan curve of each row, centre to corner
    for r, z in enumerate(ROWS):
        for i in range(6):
            x = XS[i] * width(-2.18) * (0.985 if i == 5 else 1.0)
            v(("b", r, i), (x, YB[z][i], z))
    rows = [[V[("r", nose, i)] for i in range(6)]] + [[V[("b", r, i)] for i in range(6)] for r in range(3)]
    GROUPS = {"light": [(0, 2), (0, 3), (0, 4)],                  # one slim headlight band per side
              "kidney": [(0, 0), (1, 0)],                         # tall twin kidneys (the mirror seam makes the centre bar)
              "intake": [(2, 2), (2, 3), (2, 4)],                 # side intakes
              "lower": [(2, 0)]}                                  # lower centre grille
    cell = {}
    for r in range(3):
        for i in range(5):
            cell[(r, i)] = face([rows[r][i], rows[r + 1][i], rows[r + 1][i + 1], rows[r][i + 1]])
    panels = [([cell[c] for c in cs], k) for k, cs in GROUPS.items()]
    # bumper corner closes onto the fender's front edge
    face([V[("r", nose, 5)], V[("s", 7)], V[("b", 2, 5)], V[("b", 1, 5)], V[("b", 0, 5)]])

bm.normal_update()
# ---- S2 hood detail: inset the two centre panels and drop them (the tutorial's I + S Z on the active edge) ----
if STAGE >= 2:
    hood = [f for f in bm.faces if f.calc_center_median().y < -0.9 and f.calc_center_median().y > -1.9
            and f.calc_center_median().x < 0.2 and f.calc_center_median().z > 0.8]
    r = bmesh.ops.inset_region(bm, faces=hood, thickness=0.03, depth=-0.012, use_even_offset=True)
if STAGE >= 4:
    for fs, k in panels:
        r = bmesh.ops.inset_region(bm, faces=fs, thickness=0.022 if k != "light" else 0.015, depth=-0.035 if k != "light" else -0.01, use_even_offset=True, use_boundary=k in ("kidney", "lower"))
        for f in fs: f.material_index = mats["light" if k == "light" else "grille"]
        for f in r["faces"]: f.material_index = mats["trim"]          # the recess walls
    # wheel-well liner: the arch pushed inwards, dark
    ring = [V[("s", k)] for k in range(1, 7)]
    inner = [bm.verts.new(q.co - Vector((0.24, 0, 0))) for q in ring]
    for k in range(5):
        face([ring[k], inner[k], inner[k + 1], ring[k + 1]], "trim")
# kidney grille vertical split (the M3's twin kidneys): a dark bar is just an edge pair, no extra geometry here
bm.normal_update()
me = bpy.data.meshes.new("Paint"); bm.to_mesh(me); bm.free()
ob = bpy.data.objects.new("Paint", me); bpy.context.scene.collection.objects.link(ob)
mm = ob.modifiers.new("Mirror", "MIRROR"); mm.use_clip = True; mm.use_mirror_merge = True
for p in me.polygons: p.use_smooth = False

def mat(name, col, rough=0.35, metal=0.0, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = 1.5
    return m
if STAGE >= 5:
    def srgb(h):
        h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
        return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
    for m in (mat("Paint", srgb("#1f6b55"), 0.28), mat("Trim", srgb("#1b1d21"), 0.6), mat("Light", srgb("#dfe8ef"), 0.1, emit=srgb("#cfe6ff")), mat("Grille", srgb("#0d0e10"), 0.5)):
        me.materials.append(m)
    # low-poly wheel in the arch for scale (16-sided tyre, 5 split spokes), our addition
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.34, depth=0.25, location=(0.80, AX, 0.34), rotation=(0, math.radians(90), 0))
    t = bpy.context.object; t.name = "Tyre"; t.data.materials.append(mat("Rubber", (0.02, 0.02, 0.022), 0.8))
    bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.235, depth=0.04, location=(0.92, AX, 0.34), rotation=(0, math.radians(90), 0))
    r_ = bpy.context.object; r_.name = "Rim"; r_.data.materials.append(mat("Rim", (0.55, 0.56, 0.58), 0.3, 1.0))
    for o in (t, r_):
        for p in o.data.polygons: p.use_smooth = False
else:
    me.materials.append(mat("Clay", (0.6, 0.6, 0.62), 0.6))

# ---- check + render ----
dg = bpy.context.evaluated_depsgraph_get(); e = ob.evaluated_get(dg); m2 = e.to_mesh()
print("STATS", STAGE, "verts", len(me.vertices), "faces", len(me.polygons), "mirrored faces", len(m2.polygons))
e.to_mesh_clear()
sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 900; sc.render.resolution_y = 650
sc.view_settings.view_transform = "AgX"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.64, 0.68, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 0.9
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(40), math.radians(10), math.radians(-35))); bpy.context.object.data.energy = 3.5
bpy.ops.mesh.primitive_plane_add(size=30); g = bpy.context.object; g.data.materials.append(mat("Floor", (0.5, 0.5, 0.52), 0.9))
cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co
cam.lens = 50
target = Vector((0, -1.45, 0.55))
for name, d in (("q", (2.2, -2.6, 1.3)), ("front", (0.0, -4.0, 0.7)), ("side", (4.2, -0.15, 0.5)), ("top", (0.01, -0.3, 4.5))):
    co.location = target + Vector(d); co.rotation_euler = (target - co.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(OUT, f"S{STAGE}_{name}.png"); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"m3_front_S{STAGE}.blend"))
