# Render the Kestrel with the same light/world as the lot renders (render_cars2.py), plus a roof-off cutaway and a cabin shot.
# Run: blender -b BLEND --python render_kestrel.py -- OUT_DIR [views...]
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; out = a[0]; os.makedirs(out, exist_ok=True)
want = a[1:] or ["q", "qr", "side", "front", "cut", "cabin"]
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 800; sc.render.resolution_y = 520
sc.view_settings.view_transform = "AgX"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.8, .82, .85, 1)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(30))); bpy.context.object.data.energy = 3
obs = [o for o in sc.objects if o.type == "MESH"]
mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
for o in obs:
    for c in o.bound_box:
        p = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, p)); mx = Vector(map(max, mx, p))
ctr = (mn + mx) / 2; size = mx - mn; Rr = size.length
cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co
views = {"q": Vector((1, -1, .45)), "qr": Vector((-1, 1, .45)), "side": Vector((0, -1, .05)), "front": Vector((1, 0, .1))}
for k in want:
    cam.type = "PERSP"; cam.lens = 50; cam.clip_start = 0.1; cam.clip_end = 500
    sc.render.resolution_x, sc.render.resolution_y = 800, 520
    if k in views:
        d = views[k].normalized(); co.location = ctr + d * Rr * 1.25
        co.rotation_euler = (ctr - co.location).to_track_quat("-Z", "Y").to_euler()
    elif k == "cut":
        sc.render.resolution_x, sc.render.resolution_y = 520, 800
        cam.type = "ORTHO"; cam.ortho_scale = size.x * 1.08
        co.location = (ctr.x, ctr.y, mx.z + 2); co.rotation_euler = (0, 0, math.radians(90))
        cam.clip_start = 2 + 0.30 * size.z; cam.clip_end = 2 + size.z + 1
    elif k == "cabin":   # from the rear passenger's head toward the dash
        cam.lens = 18; co.location = (-2.4, -0.6, 4.2)
        co.rotation_euler = (Vector((2.8, 0.9, 2.7)) - co.location).to_track_quat("-Z", "Y").to_euler()
    elif k == "door":    # look in through the driver window
        cam.lens = 24; co.location = (0.6, 7.5, 4.6)
        co.rotation_euler = (Vector((0.3, 0.5, 2.3)) - co.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(out, f"kestrel_{k}.png"); bpy.ops.render.render(write_still=True)
print("RENDERED", want)
