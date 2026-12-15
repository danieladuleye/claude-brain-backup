import bpy, sys, os, glob, math
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; src, out = a[0], a[1]; os.makedirs(out, exist_ok=True)
only = a[2:] if len(a) > 2 else None
for f in sorted(glob.glob(os.path.join(src, "car_*.obj"))):
    name = os.path.splitext(os.path.basename(f))[0]
    if only and name not in only: continue
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.wm.obj_import(filepath=f)
    # Studio exports point colour-only parts at one shared texture: drop shared images, keep Kd colour
    use = {}
    for m in bpy.data.materials:
        if m.use_nodes:
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE" and n.image: use[n.image.name] = use.get(n.image.name, 0) + 1
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        for n in list(m.node_tree.nodes):
            if n.type == "TEX_IMAGE" and n.image and use[n.image.name] > 2:
                for l in list(n.outputs[0].links): m.node_tree.links.remove(l)
                bs = m.node_tree.nodes.get("Principled BSDF")
                if bs: bs.inputs["Base Color"].default_value = (*m.diffuse_color[:3], 1)
    obs = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    mn = Vector((1e9,) * 3); mx = Vector((-1e9,) * 3)
    for o in obs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c); mn = Vector(map(min, mn, w)); mx = Vector(map(max, mx, w))
    ctr = (mn + mx) / 2; size = (mx - mn); R = size.length
    sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 800; sc.render.resolution_y = 520
    sc.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.8, .82, .85, 1)
    bpy.ops.object.light_add(type="SUN", rotation=(math.radians(50), 0, math.radians(30))); bpy.context.object.data.energy = 3
    cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = 50
    long_axis = 0 if size.x > size.y else 1
    views = {"q": Vector((1, -1, .45)), "side": Vector((1, 0, .05)) if long_axis == 1 else Vector((0, -1, .05)),
             "front": Vector((0, -1, .1)) if long_axis == 1 else Vector((1, 0, .1)), "top": Vector((0.001, 0.001, 1))}
    for k, d in views.items():
        d = d.normalized(); co.location = ctr + d * R * 1.25
        co.rotation_euler = (ctr - co.location).to_track_quat("-Z", "Y").to_euler()
        sc.render.filepath = os.path.join(out, f"{name}_{k}.png"); bpy.ops.render.render(write_still=True)
    print("RENDERED", name, [round(x, 2) for x in size], len(obs))
