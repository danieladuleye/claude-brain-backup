"""L02 hands-on: build the video's pine tree with only: add cylinder(8), scale, extrude, circle(12), extrude E Z, scale, loop cut, duplicate+scale+rotate, smooth shading. Asserts + render.
blender -b --factory-startup --python test_l02.py -- outdir"""
import bpy, bmesh, sys, os, math, json
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True); R = []
def check(n, c, i=''): R.append({'step': n, 'ok': bool(c), 'info': str(i)}); print(('PASS ' if c else 'FAIL ') + n, i)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def top_face(bm): return max(bm.faces, key=lambda f: f.calc_center_median().z)
# trunk: Shift+A cylinder, vertices=8, Tab, scale down, grab top face up, S
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.3, depth=1.0, location=(0, 0, 0.5)); trunk = bpy.context.object; trunk.name = 'Trunk'
check('cylinder with 8 sides', len(trunk.data.vertices) == 16, len(trunk.data.vertices))
bpy.ops.object.mode_set(mode='EDIT'); bm = bmesh.from_edit_mesh(trunk.data); t = top_face(bm)
bmesh.ops.translate(bm, vec=(0, 0, 0.6), verts=t.verts); bmesh.ops.scale(bm, vec=(0.7, 0.7, 1), verts=t.verts, space=__import__('mathutils').Matrix.Translation(-t.calc_center_median()))
bmesh.update_edit_mesh(trunk.data); bpy.ops.object.mode_set(mode='OBJECT')
check('trunk taller after grabbing top face', trunk.dimensions.z > 1.55, round(trunk.dimensions.z, 3))
# canopy tier: circle(12) -> extrude edges E Z -> S -> Ctrl+R -> S
bpy.ops.mesh.primitive_circle_add(vertices=12, radius=1.4, fill_type='NOTHING', location=(0, 0, 1.2)); tier = bpy.context.object; tier.name = 'Canopy'
bpy.ops.object.mode_set(mode='EDIT'); bm = bmesh.from_edit_mesh(tier.data)
res = bmesh.ops.extrude_edge_only(bm, edges=bm.edges[:]); nv = [v for v in res['geom'] if isinstance(v, bmesh.types.BMVert)]
bmesh.ops.translate(bm, vec=(0, 0, 0.9), verts=nv); bmesh.ops.scale(bm, vec=(0.05, 0.05, 1), verts=nv, space=__import__('mathutils').Matrix.Translation(Vector((0, 0, -2.1))))
bmesh.update_edit_mesh(tier.data)
check('extruded ring is a cone (12 base + 12 tip verts)', len(bm.verts) == 24, len(bm.verts))
# loop cut near the middle of the 12 side quads
bm.edges.ensure_lookup_table(); vert_edges = [e for e in bm.edges if abs(e.verts[0].co.x - e.verts[1].co.x) + abs(e.verts[0].co.y - e.verts[1].co.y) > 0.05 and abs(e.verts[0].co.z - e.verts[1].co.z) > 0.5]
bmesh.ops.subdivide_edges(bm, edges=vert_edges, cuts=1, use_grid_fill=True); bmesh.update_edit_mesh(tier.data)
check('loop cut adds 12 verts', len(bm.verts) == 36, len(bm.verts))
bpy.ops.object.mode_set(mode='OBJECT')
# L = linked, Shift+D, S, R: stack three tiers, each smaller, the middle one rotated R Z
tiers = [tier]
for i, (s, z, rz) in enumerate(((0.75, 0.9, 15), (0.5, 1.7, 0))):
    for o in bpy.context.selected_objects: o.select_set(False)
    tier.select_set(True); bpy.context.view_layer.objects.active = tier; bpy.ops.object.duplicate(); d = bpy.context.object
    d.scale = (s, s, s); d.location.z = tier.location.z + z; d.rotation_euler.z = math.radians(rz); tiers.append(d)
check('3 canopy tiers, shrinking', [round(o.scale.x, 2) for o in tiers] == [1.0, 0.75, 0.5])
# shade smooth by angle (auto smooth)
for o in [trunk] + tiers:
    for x in bpy.context.selected_objects: x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))
check('shade smooth by angle applied', all(any(p.use_smooth for p in o.data.polygons) for o in [trunk] + tiers))
# materials, ground, light, camera, render
def mat(n, c): m = bpy.data.materials.new(n); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*c, 1); return m
trunk.data.materials.append(mat('Bark', (0.25, 0.14, 0.07)))
for o in tiers: o.data.materials.append(mat('Pine', (0.07, 0.30, 0.12)))
bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, 0)); bpy.context.object.data.materials.append(mat('Ground', (0.6, 0.62, 0.55)))
L = bpy.data.lights.new('Sun', 'SUN'); L.energy = 4; lo = bpy.data.objects.new('Sun', L); lo.rotation_euler = (math.radians(50), 0, math.radians(30)); sc.collection.objects.link(lo)
w = bpy.data.worlds.new('w'); w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (0.5, 0.65, 0.85, 1); sc.world = w
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.location = (6.5, -7.5, 4.2)
cam.rotation_euler = (Vector((0, 0, 1.8)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.samples = 32; sc.cycles.device = 'CPU'; sc.render.resolution_x, sc.render.resolution_y = 900, 900
sc.render.filepath = os.path.join(out, 'pine.png'); bpy.ops.render.render(write_still=True)
check('render saved', os.path.getsize(sc.render.filepath) > 5000)
tris = sum(len(o.data.polygons) for o in bpy.data.objects if o.type == 'MESH' and o.name != 'Plane'); check('tree stays low poly (<300 faces)', tris < 300, tris)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'pine.blend')); json.dump(R, open(os.path.join(out, 'result.json'), 'w'), indent=1)
print('L02_RESULT', sum(r['ok'] for r in R), '/', len(R))
