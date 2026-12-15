# Top-down cutaway: orthographic camera whose near clip slices off the roof, so the cabin shows.
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; src, out = a[0], a[1]; os.makedirs(out, exist_ok=True)
import importlib.util as iu
spec = iu.spec_from_file_location("rm", os.path.join(os.path.dirname(os.path.abspath(__file__)), "roblox_mats.py")); rm = iu.module_from_spec(spec); spec.loader.exec_module(rm)
for name in a[2:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.obj_import(filepath=os.path.join(src, name + ".obj")); rm.apply(os.path.join(os.path.dirname(src), "cars reverse engineer.mtl"))
    obs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
    for o in obs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    size = mx - mn; ctr = (mn + mx) / 2
    sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 520; sc.render.resolution_y = 800
    sc.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.8, .82, .85, 1)
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(20), 0, math.radians(30))); bpy.context.object.data.energy = 3
    cam = bpy.data.cameras.new("C"); cam.type = "ORTHO"; cam.ortho_scale = max(size.x, size.y) * 1.08
    co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co
    co.location = (ctr.x, ctr.y, mx.z + 2); co.rotation_euler = (0, 0, 0 if size.y > size.x else math.radians(90))
    cam.clip_start = 2 + 0.30 * size.z; cam.clip_end = 2 + size.z + 1
    sc.render.filepath = os.path.join(out, f"{name}_cut.png"); bpy.ops.render.render(write_still=True); print("CUT", name)
