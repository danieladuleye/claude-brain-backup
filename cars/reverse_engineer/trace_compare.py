# Render the original lot car and our trace from the same cameras, plus detail close-ups and a random-colour
# exploded view of the trace. Run: blender -b TRACE_BLEND --python trace_compare.py -- OUT_DIR
import bpy, sys, os, math, random
from mathutils import Vector
out = sys.argv[sys.argv.index("--") + 1]; os.makedirs(out, exist_ok=True)
sc = bpy.context.scene; S = bpy.data.collections["Source"]; T = bpy.data.collections["Trace"]
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 1100; sc.render.resolution_y = 720
sc.view_settings.view_transform = "AgX"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.78, .8, .84, 1)
w.node_tree.nodes["Background"].inputs[1].default_value = 1.0
sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy = 3.2; sun.rotation_euler = (math.radians(48), 0, math.radians(35))
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam); sc.camera = cam
VIEWS = {  # target, direction from target, distance, lens
    "front_q": ((0, 0.6, 3.0), (-1, 1.15, 0.5), 26, 50), "rear_q": ((0, -0.6, 3.0), (1, -1.15, 0.45), 26, 50),
    "side": ((0, 0, 3.0), (-1, 0, 0.1), 30, 50),
    "door_gap": ((-3.8, 1.2, 3.2), (-1, -0.55, 0.25), 6.5, 50), "door_top": ((-3.6, -1.1, 4.4), (-0.7, -0.5, 0.9), 4.5, 50),
    "nose": ((-1.8, 9.6, 2.8), (-0.55, 1, 0.25), 8, 50), "tail": ((-1.8, -9.8, 3.8), (-0.5, -1, 0.3), 8, 50),
    "wheel": ((-3.5, 6.2, 1.5), (-1, 0.25, 0.12), 5.5, 50),
}
def shoot(path, tgt, d, dist, lens):
    tgt = Vector(tgt); d = Vector(d).normalized(); cam.location = tgt + d * dist
    cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens
    sc.render.filepath = path; bpy.ops.render.render(write_still=True)
for coll, tag in ((S, "orig"), (T, "trace")):
    S.hide_render = coll is not S; T.hide_render = coll is not T
    for k, v in VIEWS.items(): shoot(os.path.join(out, f"{k}_{tag}.png"), *v)
# exploded trace, one random colour per part, plus wireframe
S.hide_render = True; T.hide_render = False; random.seed(3)
obs = [o for o in T.objects if o.type == "MESH"]
for o in obs:
    m = bpy.data.materials.new("R_" + o.name); m.diffuse_color = (*[random.uniform(.15, .95) for _ in range(3)], 1)
    m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs[0].default_value = m.diffuse_color
    o.data.materials.clear(); o.data.materials.append(m)
    c = sum((v.co for v in o.data.vertices), Vector()) / max(1, len(o.data.vertices))
    o.location = Vector((c.x * 0.7, c.y * 0.25, (c.z - 2.5) * 0.9))
shoot(os.path.join(out, "exploded_trace.png"), (0, 0, 3.2), (-1, 0.9, 0.55), 34, 50)
for o in obs: o.location = (0, 0, 0)
# wireframes, original and trace, same camera (wire-only modifier, dark wire on light ground)
wm = bpy.data.materials.new("Wire"); wm.use_nodes = True; wm.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (.03, .03, .04, 1)
for coll, tag in ((S, "orig"), (T, "trace")):
    S.hide_render = coll is not S; T.hide_render = coll is not T
    for o in coll.objects:
        if o.type != "MESH": continue
        o.data.materials.clear() if coll is T else None
        md = o.modifiers.new("w", "WIREFRAME"); md.thickness = 0.02; md.use_replace = True; md.use_even_offset = False
        if coll is S: md.material_offset = 100
        if coll is T: o.data.materials.append(wm)
    if coll is S:
        for o in S.objects:
            if o.type == "MESH": o.data.materials.append(wm); o.modifiers["w"].material_offset = len(o.data.materials) - 1
    shoot(os.path.join(out, f"wire_{tag}.png"), (0, 0.6, 3.0), (-1, 1.15, 0.5), 26, 50)
print("RENDERED", len(VIEWS) * 2 + 3)
