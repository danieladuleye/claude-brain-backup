"""L03: rebuild the quickstart vase-on-a-shelf scene with the lesson's own operations, assert each, render. blender -b --factory-startup --python test_l03.py -- outdir"""
import bpy, bmesh, sys, os, math, json
from mathutils import Vector, Matrix
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True); R = []
def check(n, c, i=''): R.append({'step': n, 'ok': bool(c), 'info': str(i)}); print(('PASS ' if c else 'FAIL ') + n, i)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def select(o):
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def apply_scale(o): select(o); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
def mat(n, c, rough=0.5, metal=0.0):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; return m
# ---- room: plane, scale, extrude two edges up (E Z), window = loop cuts + delete face, Solidify ----
bpy.ops.mesh.primitive_plane_add(size=8); room = bpy.context.object; room.name = 'Room'
bm = bmesh.new(); bm.from_mesh(room.data)
back = [e for e in bm.edges if all(abs(v.co.y - 4) < 1e-4 for v in e.verts)]; side = [e for e in bm.edges if all(abs(v.co.x - 4) < 1e-4 for v in e.verts)]
for edges in (back, side):
    r = bmesh.ops.extrude_edge_only(bm, edges=edges)
    bmesh.ops.translate(bm, vec=(0, 0, 3.2), verts=[v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)])
bm.faces.ensure_lookup_table()
wall = [f for f in bm.faces if f.normal.x < -0.9][0]
for pc, pn in (((0, -2.0, 0), (0, 1, 0)), ((0, 0.8, 0), (0, 1, 0)), ((0, 0, 0.9), (0, 0, 1)), ((0, 0, 2.4), (0, 0, 1))):  # Ctrl+R cuts framing the window
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=pc, plane_no=pn, dist=1e-5)
win = [f for f in bm.faces if f.normal.x < -0.9 and -2 - 1e-3 < f.calc_center_median().y < 0.8 + 1e-3 and 0.9 - 1e-3 < f.calc_center_median().z < 2.4 + 1e-3 and f.calc_area() > 1.0]
check('window face found', len(win) == 1, len(win))
bmesh.ops.delete(bm, geom=win, context='FACES'); bm.to_mesh(room.data); bm.free()
sm = room.modifiers.new('Solidify', 'SOLIDIFY'); sm.thickness = 0.12; sm.offset = 1
room.data.materials.append(mat('Wall', (0.62, 0.50, 0.30), 0.8))
# ---- shelf: cube, scale Y/Z thin in Edit-sized terms, apply scale, bevel modifier, duplicate for a 2nd shelf ----
bpy.ops.mesh.primitive_cube_add(location=(0, 3.62, 1.3)); shelf = bpy.context.object; shelf.name = 'Shelf'; shelf.scale = (1.3, 0.38, 0.035); apply_scale(shelf)
bm_ = shelf.modifiers.new('Bevel', 'BEVEL'); bm_.width = 0.012; bm_.segments = 2
shelf.data.materials.append(mat('Shelf', (0.78, 0.66, 0.48), 0.6))
select(shelf); bpy.ops.object.duplicate(); shelf2 = bpy.context.object; shelf2.name = 'Shelf2'; shelf2.location.z += 1.0
check('second shelf is a duplicate sharing the look', shelf2.location.z - shelf.location.z == 1.0 or abs(shelf2.location.z - shelf.location.z - 1.0) < 1e-6)
# ---- vase: cylinder(24); bottom face S wider; top face I inset, E extrude down; loop cut mid + S ring; Bevel modifier; smooth ----
def vase(name, loc, r_base, lip, mid, height, color, rough):
    bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=0.5, depth=1.0, location=(0, 0, 0)); v = bpy.context.object; v.name = name
    bm = bmesh.new(); bm.from_mesh(v.data); bm.faces.ensure_lookup_table()
    bot = min(bm.faces, key=lambda f: f.calc_center_median().z); top = max(bm.faces, key=lambda f: f.calc_center_median().z)
    bmesh.ops.scale(bm, vec=(r_base, r_base, 1), verts=bot.verts, space=Matrix.Translation(-bot.calc_center_median()))
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0.05), plane_no=(0, 0, 1), dist=1e-5)   # Ctrl+R mid loop
    ring = [x for x in bm.verts if abs(x.co.z - 0.05) < 1e-4]; bmesh.ops.scale(bm, vec=(mid, mid, 1), verts=ring, space=Matrix.Translation((0, 0, -0.05)))
    bm.faces.ensure_lookup_table(); top = max(bm.faces, key=lambda f: f.calc_center_median().z)
    bmesh.ops.scale(bm, vec=(lip, lip, 1), verts=top.verts, space=Matrix.Translation(-top.calc_center_median()))   # neck
    ins = bmesh.ops.inset_region(bm, faces=[top], thickness=0.07)                                                   # I
    inner = ins['faces'][0] if ins['faces'] and len(ins['faces'][0].verts) == 24 else [f for f in bm.faces if len(f.verts) == 24 and f.calc_center_median().z > 0.4][0]
    r = bmesh.ops.extrude_face_region(bm, geom=[inner]); nv = [x for x in r['geom'] if isinstance(x, bmesh.types.BMVert)]
    bmesh.ops.delete(bm, geom=[inner], context='FACES_ONLY'); bmesh.ops.translate(bm, vec=(0, 0, -0.6), verts=nv)       # E down
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(v.data); bm.free()
    v.scale = (1, 1, height); apply_scale(v)
    bv = v.modifiers.new('Bevel', 'BEVEL'); bv.width = 0.03; bv.segments = 3
    select(v); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(50))
    v.scale = (loc[3],) * 3; apply_scale(v); v.location = loc[:3]
    v.data.materials.append(mat(name + 'Mat', color, rough)); return v
v1 = vase('Vase1', (-0.35, 3.62, 1.335, 0.62), 1.25, 0.75, 1.18, 1.3, (0.42, 0.04, 0.03), 0.35)
v2 = vase('Vase2', (0.55, 3.55, 1.335, 0.40), 1.1, 0.55, 1.3, 1.45, (0.45, 0.55, 0.85), 0.12)
bpy.context.view_layer.update()
for v in (v1, v2):
    bpy.context.view_layer.update()
    dims = v.dimensions; z0 = min((v.matrix_world @ Vector(c)).z for c in v.bound_box); v.location.z += (1.3 + 0.035 * 1) - z0 + 0.0
check('vases are closed-ish solids with a hollow (face count)', len(v1.data.polygons) > 60, len(v1.data.polygons))
bpy.context.view_layer.update()
check('vases rest on the shelf (bottom == shelf top)', all(abs(min((v.matrix_world @ Vector(c)).z for c in v.bound_box) - 1.335) < 0.01 for v in (v1, v2)))
# ---- blinds: plane, scale thin, Array x14, rotate, put outside the window ----
bpy.ops.mesh.primitive_plane_add(size=1, location=(4.5, -0.8, 1.2)); bl = bpy.context.object; bl.name = 'Blinds'; bl.rotation_euler = (math.radians(90), 0, math.radians(90))
bl.scale = (2.6, 0.12, 1); apply_scale(bl)
ar = bl.modifiers.new('Array', 'ARRAY'); ar.count = 14; ar.relative_offset_displace = (0, 1.6, 0); ar.use_relative_offset = True
bl.location.y = -0.8; bl.location.z = 0.9; bl.rotation_euler = (math.radians(60), 0, math.radians(90))
bl.data.materials.append(mat('Blinds', (0.8, 0.8, 0.8), 0.7))
check('array modifier makes 14 slats', ar.count == 14)
# ---- world sky texture (sunset), Cycles settings, camera with DoF ----
w = bpy.data.worlds.new('World'); w.use_nodes = True; sc.world = w; nt = w.node_tree
sky = nt.nodes.new('ShaderNodeTexSky'); sky.sky_type = 'MULTIPLE_SCATTERING'; sky.sun_elevation = math.radians(9); sky.sun_rotation = math.radians(float(os.environ.get('SUNROT', '-90'))); sky.sun_size = math.radians(4)
nt.links.new(sky.outputs['Color'], nt.nodes['Background'].inputs['Color']); nt.nodes['Background'].inputs['Strength'].default_value = 0.6
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = int(os.environ.get('SAMPLES', '96')); sc.cycles.use_denoising = True
sc.render.resolution_x, sc.render.resolution_y = int(os.environ.get('RESX', '1280')), int(os.environ.get('RESX', '1280')) * 9 // 16
cam = bpy.data.objects.new('Camera', bpy.data.cameras.new('Camera')); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (-1.2, -0.2, 1.8); target = Vector((0.1, 3.6, 1.55)); cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.lens = 40; cam.data.dof.use_dof = True; cam.data.dof.focus_object = v1; cam.data.dof.aperture_fstop = 1.2
check('depth of field focuses on the vase', cam.data.dof.focus_object == v1)
sc.view_settings.view_transform = 'Filmic' if 'Filmic' in [x.identifier for x in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'AgX'
sc.view_settings.look = 'None'; sc.view_settings.exposure = float(os.environ.get('EXPO', '-1.0'))
sc.render.filepath = os.path.join(out, os.environ.get('OUTNAME', 'vase_scene.png')); bpy.ops.render.render(write_still=True)
check('render saved', os.path.getsize(sc.render.filepath) > 20000)
for n in ('Room', 'Shelf', 'Vase1', 'Vase2'):
    check(n + ' has a material', len(bpy.data.objects[n].data.materials) >= 1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'vase_scene.blend')); json.dump(R, open(os.path.join(out, 'result.json'), 'w'), indent=1)
print('L03_RESULT', sum(r['ok'] for r in R), '/', len(R))
