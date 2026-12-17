"""blender -b --factory-startup --python turnaround.py -- <blend> <out.png> [obj ...]: 8-angle turnaround sheet + legs close-up per object"""
import bpy, sys, os, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; src, outp, names = a[0], a[1], a[2:]
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
with bpy.data.libraries.load(src) as (fr, to): to.objects = [n for n in fr.objects if n in names]
for o in to.objects:
    sc.collection.objects.link(o); o.location = (0, 0, 0)
    for m in list(o.modifiers):
        if m.type == "ARMATURE": o.modifiers.remove(m)
    o.parent = None
bpy.context.view_layer.update()
for im in bpy.data.images:
    if not im.packed_file:
        import glob
        hits = glob.glob(os.path.join('C:/Users/Eriol/Videos/brainrot_reverse_engineer', '**', os.path.basename(im.filepath.replace('//', ''))), recursive=True)
        if hits: im.filepath = hits[0]
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.render.resolution_x = sc.render.resolution_y = 400; sc.view_settings.view_transform = 'Standard'
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.42, 0.44, 0.48, 1)
sun = bpy.data.objects.new('S', bpy.data.lights.new('S', 'SUN')); sun.data.energy = 2.5; sun.rotation_euler = (math.radians(50), 0, math.radians(150)); sc.collection.objects.link(sun)
cam = bpy.data.objects.new('C', bpy.data.cameras.new('C')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
tmp = os.path.dirname(outp); tiles = []
for o in to.objects:
    for x in to.objects: x.hide_render = (x != o)
    bb = [o.matrix_world @ Vector(c) for c in o.bound_box]; mn = Vector([min(v[i] for v in bb) for i in range(3)]); mx = Vector([max(v[i] for v in bb) for i in range(3)])
    c = (mn + mx) / 2; cam.data.ortho_scale = max(mx - mn) * 1.15
    views = [(ang, 0.25) for ang in range(0, 360, 45)] + [(90, 0.0), (90, 0.95), (30, -0.8)]
    for i, (ang, el) in enumerate(views):
        d = Vector((math.sin(math.radians(ang)), math.cos(math.radians(ang)), el)).normalized()   # ang 0 = front (+Y world)
        cam.location = c + d * 40; cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler()
        f = os.path.join(tmp, f'_t_{o.name}_{i}.png'); sc.render.filepath = f; bpy.ops.render.render(write_still=True); tiles.append(f)
    # legs close-up, side, lower 45%
    cam.data.ortho_scale = (mx - mn).y * 0.75 if False else max(mx - mn) * 0.55
    lc = Vector((c.x, c.y, mn.z + (mx.z - mn.z) * 0.25)); cam.location = lc + Vector((1, 0, 0)) * 40
    cam.rotation_euler = (lc - cam.location).to_track_quat('-Z', 'Y').to_euler()
    f = os.path.join(tmp, f'_t_{o.name}_legs.png'); sc.render.filepath = f; bpy.ops.render.render(write_still=True); tiles.append(f)
print('TILES', len(tiles))
import json; json.dump(tiles, open(outp + '.json', 'w'))
