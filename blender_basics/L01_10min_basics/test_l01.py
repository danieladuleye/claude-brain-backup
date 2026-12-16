"""Hands-on check for L01: do every lesson step through bpy and assert the result. blender -b --factory-startup --python test_l01.py -- outdir"""
import bpy, bmesh, sys, os, math, json
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
R = []
def check(name, cond, info=''): R.append({'step': name, 'ok': bool(cond), 'info': str(info)}); print(('PASS ' if cond else 'FAIL ') + name, info)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
# add + cursor + duplicate + transform
bpy.ops.mesh.primitive_cube_add(); c = bpy.context.object
sc.cursor.location = (3, 0, 0); bpy.ops.mesh.primitive_cube_add(); c2 = bpy.context.object
check('add at 3D cursor', (c2.location - Vector((3, 0, 0))).length < 1e-6, tuple(c2.location))
sc.cursor.location = (0, 0, 0)
for o in bpy.context.selected_objects: o.select_set(False)
c.select_set(True); bpy.context.view_layer.objects.active = c; bpy.ops.object.duplicate(); d = bpy.context.object
d.location.x -= 3; d.rotation_euler.z = math.radians(45); d.scale = (1, 2, 1)
check('duplicate+G/R/S', d is not c and abs(d.location.x + 3) < 1e-6 and d.scale.y == 2)
# edit mode: extrude, inset, bevel
bpy.ops.object.select_all(action='DESELECT'); c.select_set(True); bpy.context.view_layer.objects.active = c
bpy.ops.object.mode_set(mode='EDIT'); bm = bmesh.from_edit_mesh(c.data)
top = max(bm.faces, key=lambda f: f.calc_center_median().z)
r = bmesh.ops.extrude_face_region(bm, geom=[top]); nv = [v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]
bmesh.ops.delete(bm, geom=[top], context='FACES_ONLY')  # interactive E removes the source face; the API does not
bmesh.ops.translate(bm, vec=(0, 0, 1), verts=nv); bmesh.update_edit_mesh(c.data)
check('extrude (cube 6 faces -> 10)', len(bm.faces) == 10, len(bm.faces))
bm.faces.ensure_lookup_table(); top = max(bm.faces, key=lambda f: f.calc_center_median().z)
r = bmesh.ops.inset_region(bm, faces=[top], thickness=0.2); bmesh.update_edit_mesh(c.data)
check('inset adds a ring of 4 faces', len(bm.faces) == 14, len(bm.faces))
sel = [e for e in bm.edges if abs(e.verts[0].co.x - 1) < 1e-4 and abs(e.verts[1].co.x - 1) < 1e-4 and abs(e.verts[0].co.y - 1) < 1e-4 and abs(e.verts[1].co.y - 1) < 1e-4]
before = len(bm.faces)
bmesh.ops.bevel(bm, geom=sel[:1], offset=0.1, segments=3, affect='EDGES'); bmesh.update_edit_mesh(c.data)
check('bevel with 3 segments', len(bm.faces) > before, len(bm.faces) - before)
# per-face material
m1 = bpy.data.materials.new('Red'); m1.use_nodes = True; m1.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (0.8, 0.05, 0.05, 1)
m2 = bpy.data.materials.new('Metal'); m2.use_nodes = True; b = m2.node_tree.nodes['Principled BSDF']; b.inputs['Metallic'].default_value = 1.0; b.inputs['Roughness'].default_value = 0.2
bpy.ops.object.mode_set(mode='OBJECT'); c.data.materials.append(m1); c.data.materials.append(m2)
for p in c.data.polygons:
    if p.center.z > 1.5: p.material_index = 1
check('per-face material slots', len({p.material_index for p in c.data.polygons}) == 2)
# plane, all 4 light types, camera, render
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, -1)); pl = bpy.context.object; pl.scale = (12, 12, 1)
for t, loc in (('POINT', (0, -4, 4)), ('SPOT', (5, 0, 5)), ('AREA', (-5, 0, 5)), ('SUN', (0, 5, 8))):
    L = bpy.data.lights.new(t, t); L.energy = 1000 if t != 'SUN' else 3
    o = bpy.data.objects.new(t, L); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = (Vector((0, 0, 0.5)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
check('4 light types', {o.data.type for o in sc.objects if o.type == 'LIGHT'} == {'POINT', 'SPOT', 'AREA', 'SUN'})
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (7, -9, 6); cam.rotation_euler = (Vector((0, 0, 0.8)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 800, 600, 100
sc.render.engine = 'CYCLES'; sc.cycles.samples = 24; sc.cycles.device = 'CPU'
sc.render.filepath = os.path.join(out, 'l01_render.png'); bpy.ops.render.render(write_still=True)
check('render image saved', os.path.getsize(sc.render.filepath) > 5000, sc.render.filepath)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'l01.blend'))
check('project saved', os.path.exists(os.path.join(out, 'l01.blend')))
json.dump(R, open(os.path.join(out, 'result.json'), 'w'), indent=1)
print('L01_RESULT', sum(r['ok'] for r in R), '/', len(R))
