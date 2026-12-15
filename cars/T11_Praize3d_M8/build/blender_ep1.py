"""Headless Blender build of the episode 1 rebuild (study only, never shipped).
Run: blender -b --factory-startup --python blender_ep1.py -- OUT.blend
One object per panel (car_18 rule: separate single-sided sheets per colour role), each with Mirror X
(Clipping, Merge 0.001) like his. Flat shading. Millimetre data -> metres. A hidden tyre guide cylinder at the
real tyre size, like his arch guide."""
import sys, os, math
import bpy, bmesh
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import m8_all

out = sys.argv[sys.argv.index('--') + 1]
for ob in list(bpy.data.objects): bpy.data.objects.remove(ob, do_unlink=True)
for me in list(bpy.data.meshes): bpy.data.meshes.remove(me)
sc = bpy.context.scene
sc.unit_settings.system = 'METRIC'; sc.unit_settings.length_unit = 'METERS'

def mat(name, rgb, rough=0.5, metal=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True; b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = (*rgb, 1); b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal; m.diffuse_color = (*rgb, 1)
    return m
PAINT = mat('M8_paint', (0.55, 0.57, 0.60), 0.35, 0.4)
TRIM = mat('M8_trim_black', (0.03, 0.03, 0.035), 0.6)
ROLE = {'roof': PAINT, 'hood': PAINT, 'fender': PAINT, 'arch_band': TRIM, 'bumper': PAINT}

root = bpy.data.objects.new('M8_ep1_study', None); sc.collection.objects.link(root)
P = m8_all.build()
stats = {}
for name, sh in P.items():
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x / 1000, y / 1000, z / 1000) for x, y, z in sh.v], [], [tuple(f) for f in sh.f])
    me.validate(clean_customdata=False); me.update()
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
    # drop degenerate faces (zero area) left by the merge
    bad = [f for f in bm.faces if f.calc_area() < 1e-8]
    if bad: bmesh.ops.delete(bm, geom=bad, context='FACES')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    # panels face outward: flip the sheet if its area-weighted normals point toward the car's inside
    from mathutils import Vector
    inside = Vector((0.0, -0.6, 0.6))
    score = sum(f.calc_area() * f.normal.dot(f.calc_center_median() - inside) for f in bm.faces)
    if score < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = False
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.parent = root
    ob.data.materials.append(ROLE.get(name, PAINT))
    mm = ob.modifiers.new('Mirror', 'MIRROR'); mm.use_axis[0] = True; mm.use_clip = True
    mm.use_mirror_merge = True; mm.merge_threshold = 0.001
    stats[name] = (len(me.vertices), len(me.polygons), sum(len(p.vertices) - 2 for p in me.polygons))

# tyre guide (hidden, like his "Cylinder"): real tyre size, outer face on the track
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.353, depth=0.275, rotation=(0, math.pi / 2, 0),
                                    location=(0.813 - 0.1375 + 0.1375, -1.5135, 0.353))
cyl = bpy.context.active_object; cyl.name = 'tyre_guide'; cyl.hide_render = True; cyl.hide_set(True); cyl.parent = root

dg = bpy.context.evaluated_depsgraph_get()
tot = [0, 0, 0]
for name in P:
    ev = bpy.data.objects[name].evaluated_get(dg).to_mesh()
    t = (len(ev.vertices), len(ev.polygons), sum(len(p.vertices) - 2 for p in ev.polygons))
    for i in range(3): tot[i] += t[i]
    bpy.data.objects[name].evaluated_get(dg).to_mesh_clear()
for k, v in stats.items(): print(f'{k}: half {v[0]} verts {v[1]} faces {v[2]} tris')
print('scene with mirror: verts %d faces %d tris %d' % tuple(tot))
os.makedirs(os.path.dirname(out), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=out)
print('saved', out)
