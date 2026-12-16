"""Blender: import car_00, orient length along X, render ortho silhouettes as fake photos (tight crops), save scene."""
import bpy, sys, math, os
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]; obj = sys.argv[sys.argv.index('--') + 2]
bpy.ops.wm.read_factory_settings(use_empty=True)
col = bpy.data.collections.new('CAR'); bpy.context.scene.collection.children.link(col)
bpy.ops.wm.obj_import(filepath=obj)
obs = [o for o in bpy.context.selected_objects]
for o in obs:
    for c in o.users_collection: c.objects.unlink(o)
    col.objects.link(o)
def bbox():
    pts = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    return Vector([min(p[i] for p in pts) for i in range(3)]), Vector([max(p[i] for p in pts) for i in range(3)])
lo, hi = bbox(); size = hi - lo
root = bpy.data.objects.new('ROOT', None); col.objects.link(root)
for o in obs: o.parent = root
if size.y > size.x: root.rotation_euler.z = math.radians(90)
bpy.context.view_layer.update(); lo, hi = bbox(); c = (lo + hi) / 2
root.location -= Vector((c.x, c.y, lo.z)); bpy.context.view_layer.update(); lo, hi = bbox(); size = hi - lo
print('DIMS', tuple(round(v, 4) for v in size))
sc = bpy.context.scene; sc.render.engine = 'BLENDER_WORKBENCH'; sc.render.film_transparent = True
cd = bpy.data.cameras.new('cam'); cd.type = 'ORTHO'; cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam); sc.camera = cam
L, W, H = size; far = 50; cd.clip_end = 200
views = {'side': ((0, -far, H / 2), (math.radians(90), 0, 0), L, H), 'front': ((-far, 0, H / 2), (math.radians(90), 0, math.radians(-90)), W, H),
         'back': ((far, 0, H / 2), (math.radians(90), 0, math.radians(90)), W, H), 'top': ((0, 0, far), (0, 0, 0), L, W)}
for v, (loc, rot, w, h) in views.items():
    cam.location = loc; cam.rotation_euler = rot; cd.ortho_scale = max(w, h) * 1.3
    sc.render.resolution_x = 900; sc.render.resolution_y = int(900 * max(h / w, 0.3) * 1.0 + 200)
    sc.render.filepath = os.path.join(out, f'{v}_photo.png'); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'car_scene.blend'))
print('PHOTOS_OK')
