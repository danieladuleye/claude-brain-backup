# Tutorial #7 in the queue: Seven gray Cubes OWN6huwRFro "Modeling LOW POLY muscle car in Blender - FULL TUTORIAL" (54:18)
# Subject: 1970 Plymouth Barracuda (Hemi 'Cuda), blueprint L 4742 / WB 2743 / W ~1900 mm. The tutorial has no voice, only captions.
# Its stages, rebuilt here as STAGE 1..5:
#   S1 blockout: a box lined up to the side blueprint with loop cuts, bottom face deleted, mirrored
#   S2 shaping: rows moved to the blueprint in side/top/front, the greenhouse pulled up from the roof
#   S3 wheel arches: extra loops for arch definition, then the arch cut and its wall pushed in
#   S4 front end (grille slats, quad headlights in bezels, hood vent), rear end (taillight grid), bumpers
#   S5 windows, rims, then "mark sharp" + paint (his final: sage green, black vinyl roof)
# Frame: metres, front at -Y, ground z=0. Axles y = -1.37 / +1.37, tyre r = 0.33.
# Usage: blender -b --factory-startup --python build_cuda.py -- STAGE OUTDIR
import bpy, bmesh, math, sys, os
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index("--") + 1:]
STAGE = int(a[0]); OUT = a[1]; os.makedirs(OUT, exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
AX = (-1.37, 1.37); AZ = 0.33
MATS = ["paint", "roof", "glass", "chrome", "trim", "red", "lamp", "rubber"]
MI = {m: i for i, m in enumerate(MATS)}

# ---- body rings: (y, width factor, top centre z, fender top z, belt z, low side z, bottom z) ----
RIBS = [(-2.30, 0.93, 0.80, 0.82, 0.76, 0.42, 0.32),
        (-2.22, 0.97, 0.84, 0.86, 0.80, 0.37, 0.26),
        (-1.85, 1.00, 0.86, 0.88, 0.82, 0.34, 0.22),
        (-1.37, 1.00, 0.87, 0.89, 0.82, 0.34, 0.22),
        (-0.90, 1.00, 0.88, 0.89, 0.82, 0.34, 0.20),
        (-0.55, 1.00, 0.89, 0.88, 0.82, 0.34, 0.20),
        ( 0.00, 1.00, 0.88, 0.87, 0.82, 0.34, 0.20),
        ( 0.55, 1.00, 0.88, 0.87, 0.82, 0.34, 0.20),
        ( 1.00, 1.00, 0.89, 0.88, 0.82, 0.34, 0.21),
        ( 1.37, 1.015, 0.89, 0.90, 0.84, 0.34, 0.22),       # hip over the rear wheel
        ( 1.80, 1.00, 0.89, 0.90, 0.84, 0.35, 0.23),
        ( 2.25, 0.98, 0.88, 0.89, 0.83, 0.38, 0.28),
        ( 2.44, 0.95, 0.84, 0.85, 0.79, 0.42, 0.34)]
HW = 0.95                                                   # half width
def ring(r):
    y, w, zt, zf, zb, zl, zbot = r
    if STAGE == 1:      # blockout: a box section with one loop at the belt
        half = [(0, zt), (HW * w, zt), (HW * w, zb), (HW * w, zbot)]
    else:
        half = [(0, zt), (0.45 * w, zt - 0.01), (0.80 * w, zf), (0.93 * w * HW / 0.95, zb + 0.01),
                (HW * w, zb - 0.16), (0.98 * HW * w, zl), (0.90 * HW * w, zbot)]
    right = [Vector((x, y, z)) for x, z in half]
    left = [Vector((-p.x, p.y, p.z)) for p in reversed(right[1:])]
    return right + left                                     # closed loop: top centre, down the right, across the bottom, up the left

bm = bmesh.new()
def mk(pts): return [bm.verts.new(p) for p in pts]
def face(vs, m="paint"):
    f = bm.faces.new(vs); f.material_index = MI[m]; return f
rings = [mk(ring(r)) for r in RIBS]
n = len(rings[0])
for j in range(len(rings) - 1):
    for i in range(n):
        face([rings[j][i], rings[j][(i + 1) % n], rings[j + 1][(i + 1) % n], rings[j + 1][i]])
nose = face(list(reversed(rings[0]))); tail = face(rings[-1])

# ---- S2 greenhouse: rings pulled up from the roof (base, roof edge, centre) ----
GH = [(-0.78, 0.89, 0.70, 0.89, 0.80, 0.88),   # windshield foot (flat ring)
      (-0.12, 1.30, 0.62, 1.27, 0.80, 0.86),   # windshield top / A-pillar top
      ( 0.72, 1.31, 0.62, 1.28, 0.80, 0.86),   # roof rear
      ( 1.30, 0.91, 0.72, 0.90, 0.80, 0.89)]   # rear-window foot
glass_faces = []
if STAGE >= 2:
    gr = []
    for y, zc, xt, zt, xb, zb in GH:
        # left base -> left roof edge -> centre -> right roof edge -> right base (open at the bottom, it sits on the body)
        gr.append(mk([Vector((-xb, y, zb)), Vector((-xt, y, zt)), Vector((0, y, zc)), Vector((xt, y, zt)), Vector((xb, y, zb))]))
    for j in range(3):
        for i in range(4):
            top = i in (1, 2)
            kind = ("glass" if top else "glass") if j == 0 else ("roof" if top else "glass") if j == 1 else ("glass" if top else "paint")
            f = face([gr[j][i], gr[j + 1][i], gr[j + 1][i + 1], gr[j][i + 1]], kind)
            if kind == "glass": glass_faces.append(f)

bm.normal_update()
bmesh.ops.recalc_face_normals(bm, faces=[f for f in bm.faces if f not in glass_faces and f.material_index != MI['roof'] and f.calc_center_median().z < 0.95 or f in (nose, tail)])
# ---- S4 front + rear ends: grille recess in the nose, dark panel in the tail ----
if STAGE >= 4:
    r = bmesh.ops.inset_region(bm, faces=[nose], thickness=0.05, depth=-0.06)
    nose.material_index = MI["trim"]
    r = bmesh.ops.inset_region(bm, faces=[tail], thickness=0.06, depth=-0.025)
    tail.material_index = MI["trim"]
# ---- S5 windows: each glass panel inset so a paint-coloured frame (the pillars) stays round it ----
if STAGE >= 5:
    for f in glass_faces:
        rr = bmesh.ops.inset_individual(bm, faces=[f], thickness=0.035, depth=-0.008)
        for g in rr["faces"]: g.material_index = MI["paint"]
me = bpy.data.meshes.new("Body"); bm.to_mesh(me); bm.free()
body = bpy.data.objects.new("Body", me); bpy.context.scene.collection.objects.link(body)

def mat(name, col, rough=0.4, metal=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit
    return m
def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
if STAGE >= 5:
    PAL = {"paint": ("#7f9e84", 0.3, 0.0), "roof": ("#17181a", 0.75, 0.0), "glass": ("#28323d", 0.08, 0.0), "chrome": ("#c9ccd1", 0.18, 1.0),
           "trim": ("#141518", 0.6, 0.0), "red": ("#b3201c", 0.3, 0.0), "lamp": ("#eef3f7", 0.05, 0.0), "rubber": ("#1a1a1b", 0.85, 0.0)}
else:
    PAL = {k: ("#a3a6ab", 0.6, 0.0) for k in MATS}
    PAL["trim"] = ("#55585d", 0.6, 0.0); PAL["rubber"] = ("#3a3b3e", 0.8, 0.0)
M = {k: mat(k, srgb(c), r_, m_) for k, (c, r_, m_) in PAL.items()}
if STAGE >= 5: M["lamp"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 0.0
for k in MATS: me.materials.append(M[k])

# ---- S3 wheel arches: 12-sided cutters through each side; the cutter wall becomes the dark wheel well ----
def cyl(name, r, depth, loc, sides, matk, axis="X"):
    bm2 = bmesh.new()
    bmesh.ops.create_cone(bm2, cap_ends=True, segments=sides, radius1=r, radius2=r, depth=depth)
    me2 = bpy.data.meshes.new(name); bm2.to_mesh(me2); bm2.free()
    o = bpy.data.objects.new(name, me2); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = (0, math.radians(90), 0) if axis == "X" else (math.radians(90), 0, 0); o.location = loc
    me2.materials.append(M[matk]); return o
if STAGE >= 3:
    cut = []
    for y in AX:
        for sx in (1, -1):
            c = cyl("Cut", 0.43, 0.42, (sx * 1.0, y, AZ + 0.01), 12, "trim"); cut.append(c)
    for c in cut:
        bo = body.modifiers.new("Arch", "BOOLEAN"); bo.object = c; bo.operation = "DIFFERENCE"; bo.solver = "EXACT"; bo.material_mode = "TRANSFER"
    dg = bpy.context.evaluated_depsgraph_get(); m3 = bpy.data.meshes.new_from_object(body.evaluated_get(dg))
    body.modifiers.clear(); old = body.data; body.data = m3; bpy.data.meshes.remove(old)
    for c in cut: bpy.data.objects.remove(c, do_unlink=True)
    me = body.data

def box(name, x0, x1, y0, y1, z0, z1, matk, mirror=False):
    out = []
    for sx in ((1, -1) if mirror else (1,)):
        bm2 = bmesh.new(); bmesh.ops.create_cube(bm2, size=1)
        for v in bm2.verts: v.co = Vector(((x0 + (x1 - x0) * (v.co.x + 0.5)) * sx, y0 + (y1 - y0) * (v.co.y + 0.5), z0 + (z1 - z0) * (v.co.z + 0.5)))
        me2 = bpy.data.meshes.new(name); bm2.to_mesh(me2); bm2.free()
        o = bpy.data.objects.new(name, me2); bpy.context.scene.collection.objects.link(o); me2.materials.append(M[matk]); out.append(o)
    return out
if STAGE >= 4:
    # grille: horizontal slats across the recess, a centre divider; quad headlights in chrome bezels at the ends
    for k in range(5):
        z = 0.47 + k * 0.065
        box("Slat", -0.80, 0.80, -2.27, -2.255, z, z + 0.018, "chrome")
    box("Divider", -0.02, 0.02, -2.28, -2.25, 0.44, 0.76, "chrome")
    for x in (0.53, 0.75):
        for sx in (1, -1):
            cyl("Bezel", 0.098, 0.04, (sx * x, -2.27, 0.615), 12, "chrome", "Y")
            cyl("Headlight", 0.075, 0.05, (sx * x, -2.275, 0.615), 12, "lamp", "Y")
    # hood vent: a raised box on the hood with a dark mouth, ahead of the cowl
    box("Vent", -0.20, 0.20, -1.55, -1.05, 0.87, 0.95, "paint")
    box("VentMouth", -0.16, 0.16, -1.56, -1.54, 0.885, 0.935, "trim")
    # taillights: a red block each side with a grid of chrome bars (the tutorial's "grid on the light")
    for sx in (1, -1):
        box("Tail", 0.28 * sx if sx > 0 else -0.78, 0.78 if sx > 0 else -0.28, 2.435, 2.455, 0.60, 0.72, "red")
        for z in (0.64, 0.68):
            box("TailBar", 0.28 * sx if sx > 0 else -0.78, 0.78 if sx > 0 else -0.28, 2.455, 2.46, z, z + 0.008, "chrome")
    # bumpers: chrome bars, ends wrapping back round the corners
    for yb, zb in ((-2.36, 0.36), (2.50, 0.38)):                # one straight chrome bar, ends wrapped round the corners
        box("Bumper", -0.84, 0.84, yb - 0.04, yb + 0.04, zb, zb + 0.1, "chrome")
        back = 0.14 if yb < 0 else -0.14
        for sx in (1, -1):
            bm2 = bmesh.new()
            pts = [(0.84, yb - 0.04), (0.84, yb + 0.04), (0.97, yb + 0.04 + back), (0.97, yb - 0.04 + back)]
            vs = [bm2.verts.new((sx * x, y, z)) for z in (zb, zb + 0.1) for x, y in pts]
            for f in ([0, 1, 2, 3], [7, 6, 5, 4], [0, 4, 5, 1], [1, 5, 6, 2], [2, 6, 7, 3], [3, 7, 4, 0]):
                bm2.faces.new([vs[i] for i in f])
            bmesh.ops.recalc_face_normals(bm2, faces=bm2.faces)
            me2 = bpy.data.meshes.new("BumperEnd"); bm2.to_mesh(me2); bm2.free()
            o = bpy.data.objects.new("BumperEnd", me2); bpy.context.scene.collection.objects.link(o); me2.materials.append(M["chrome"])
    # mirrors + door handle hint
    box("Mirror", 0.86, 0.96, -0.50, -0.40, 0.88, 0.95, "chrome", mirror=True)
if STAGE >= 5:
    for y in AX:
        for sx in (1, -1):
            cyl("Tyre", 0.33, 0.24, (sx * 0.80, y, AZ), 16, "rubber")
            cyl("Rim", 0.215, 0.25, (sx * 0.80, y, AZ), 10, "chrome")
            cyl("Hub", 0.08, 0.27, (sx * 0.80, y, AZ), 8, "trim")
for o in bpy.context.scene.objects:
    if o.type == "MESH":
        for p in o.data.polygons: p.use_smooth = False

print("STATS", STAGE, "body verts", len(body.data.vertices), "faces", len(body.data.polygons),
      "all tris", sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in bpy.context.scene.objects if o.type == "MESH"))
sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 960; sc.render.resolution_y = 600
sc.view_settings.view_transform = "AgX"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.64, 0.68, 1)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(45), math.radians(12), math.radians(-30))); bpy.context.object.data.energy = 3.5
bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(mat("Floor", (0.48, 0.48, 0.5), 0.9))
cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = 50
t = Vector((0, 0.05, 0.6))
for name, d in (("q", (4.6, -5.2, 2.2)), ("rear", (-4.2, 5.6, 2.0)), ("side", (8.2, 0.0, 0.8)), ("front", (0.0, -7.5, 1.1))):
    co.location = t + Vector(d); co.rotation_euler = (t - co.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(OUT, f"S{STAGE}_{name}.png"); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"cuda_S{STAGE}.blend"))
