# blender -b file --python compare.py -- out.png res objA objB : 6 views, row 1 = A, row 2 = B, same camera framing per view
import bpy, sys, math, numpy as np
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]; out, res, names = a[0], int(a[1]), a[2:]
scn = bpy.context.scene
scn.render.engine = "BLENDER_EEVEE_NEXT"; scn.render.resolution_x = scn.render.resolution_y = res
scn.view_settings.view_transform = "Standard"; scn.render.film_transparent = False
w = scn.world or bpy.data.worlds.new("W"); scn.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.42, 0.44, 0.48, 1)
sun = bpy.data.objects.new("_sun", bpy.data.lights.new("_sun", "SUN")); scn.collection.objects.link(sun)
sun.data.energy = 2.5; sun.rotation_euler = (math.radians(45), 0, math.radians(-35))
VIEWS = [("front", (0, 1, 0.15)), ("back", (0, -1, 0.15)), ("left", (-1, 0, 0.05)), ("right", (1, 0, 0.05)), ("q", (-0.8, 1, 0.35)), ("top", (0, 0.15, 1))]
tiles = []
for name in names:
    o = bpy.data.objects[name]
    for x in scn.objects: x.hide_render = x is not o and x.type == "MESH"
    dg = bpy.context.evaluated_depsgraph_get(); ev = o.evaluated_get(dg)
    pts = [o.matrix_world @ v.co for v in ev.data.vertices]
    mn = Vector([min(p[i] for p in pts) for i in range(3)]); mx = Vector([max(p[i] for p in pts) for i in range(3)])
    c = (mn + mx) / 2; size = max(mx - mn); row = []
    for v, d in VIEWS:
        cd = bpy.data.cameras.new("c"); cd.type = "ORTHO"; cd.ortho_scale = size * 1.2
        cam = bpy.data.objects.new("c", cd); scn.collection.objects.link(cam)
        cam.location = c + Vector(d).normalized() * size * 4; cam.rotation_euler = (c - cam.location).to_track_quat("-Z", "Y").to_euler()
        scn.camera = cam; scn.render.filepath = out + "_tmp.png"; bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(out + "_tmp.png"); px = np.array(im.pixels[:]).reshape(res, res, 4); bpy.data.images.remove(im)
        row.append(px); bpy.data.objects.remove(cam)
    tiles.append(np.concatenate(row, 1))
grid = np.concatenate(tiles[::-1], 0)    # image rows go bottom-up: first object on top
H, W = grid.shape[:2]; img = bpy.data.images.new("cmp", W, H); img.pixels[:] = grid.ravel()
img.filepath_raw = out; img.file_format = "PNG"; img.save()
import os; os.remove(out + "_tmp.png")
