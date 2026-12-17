# 6-angle original (top row) vs trace (bottom row), EEVEE, same camera offsets per object
import bpy, sys, math, numpy as np
from mathutils import Vector
OUT = r"C:\Users\Eriol\claude-brain-backup\blender_animals\pack_traces"
scn = bpy.context.scene; scn.render.engine = "BLENDER_EEVEE_NEXT"; R = 320
scn.render.resolution_x = scn.render.resolution_y = R; scn.view_settings.view_transform = "Standard"
w = scn.world; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.45, 0.47, 0.5, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
sun = bpy.data.objects.new("_sun", bpy.data.lights.new("_sun", "SUN")); scn.collection.objects.link(sun); sun.data.energy = 3; sun.rotation_euler = (math.radians(40), 0, math.radians(-30))
cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"; cam = bpy.data.objects.new("c", cd); scn.collection.objects.link(cam); scn.camera = cam
scn.frame_set(0)
def shot(ob, ang, el, path):
    keep = {o: o.hide_render for o in bpy.data.objects}
    for o in bpy.data.objects:
        if o.type == "MESH": o.hide_render = o is not ob
    for m in ob.modifiers: m.show_render = False
    dg = bpy.context.evaluated_depsgraph_get(); P = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    c = sum(P, Vector()) / 8; s = max((p - c).length for p in P)
    d = Vector((math.sin(math.radians(ang)) * math.cos(math.radians(el)), -math.cos(math.radians(ang)) * math.cos(math.radians(el)), math.sin(math.radians(el))))
    cam.location = c + d * 20; cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler(); cd.ortho_scale = s * 2.1
    scn.render.filepath = path; bpy.ops.render.render(write_still=True)
    for o, h in keep.items(): o.hide_render = h
    for m in ob.modifiers: m.show_render = True
    im = bpy.data.images.load(path); a = np.array(im.pixels[:]).reshape(R, R, 4); bpy.data.images.remove(im); return a
ANG = [(0, 8), (90, 8), (180, 8), (270, 8), (45, 30), (225, 30)]   # front-ish(-Y.. pack faces +Y), sides, back, 3/4s
for code, src in (("LM", "Animalllama1"), ("PY", "Animalpony1")):
    o1 = bpy.data.objects[src]; o2 = bpy.data.objects[code + "_Traced"]
    rows = []
    for ob in (o1, o2):
        rows.append(np.concatenate([shot(ob, 180 + a, e, OUT + "\\_tmp.png") for a, e in ANG], 1))
    g = np.concatenate([rows[1], rows[0]], 0)          # pixel rows are bottom-up: original ends on top
    im = bpy.data.images.new(code + "_cmp", g.shape[1], g.shape[0]); im.pixels[:] = g.ravel()
    im.filepath_raw = OUT + "\\" + code + "_compare_6angles.png"; im.file_format = "PNG"; im.save()
