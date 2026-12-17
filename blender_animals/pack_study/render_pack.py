"""Render every StudioModels object (pack animals + brainrots): front 3/4 and side, their own texture, flat studio light.
blender -b brainrot_study.blend --python render_pack.py -- <outdir>"""
import bpy, sys, os, math
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
sc = bpy.context.scene
models = list(bpy.data.collections['StudioModels'].objects)
for o in sc.objects: o.hide_render = True
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.render.resolution_x = sc.render.resolution_y = 360; sc.render.film_transparent = False
sc.view_settings.view_transform = 'Standard'
w = bpy.data.worlds.new('StudyW'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.42, 0.44, 0.48, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.0
sun = bpy.data.objects.new('StudySun', bpy.data.lights.new('StudySun', 'SUN')); sun.data.energy = 2.5
sun.rotation_euler = (math.radians(50), 0, math.radians(150)); sc.collection.objects.link(sun)
cam = bpy.data.objects.new('StudyCam', bpy.data.cameras.new('StudyCam')); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = 'ORTHO'
for o in models:
    o.hide_render = False
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
    mn = Vector([min(v[i] for v in bb) for i in range(3)]); mx = Vector([max(v[i] for v in bb) for i in range(3)])
    c = (mn + mx) / 2; size = max(mx - mn) * 1.15
    cam.data.ortho_scale = size
    for tag, d in (('a34', Vector((0.75, 1.0, 0.55))), ('side', Vector((1, 0, 0.05))), ('front', Vector((0, 1, 0.05)))):
        cam.location = c + d.normalized() * 40
        cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
        sc.render.filepath = os.path.join(out, f'{o.name}_{tag}.png'); bpy.ops.render.render(write_still=True)
    o.hide_render = True
print('PACKDONE', len(models))
