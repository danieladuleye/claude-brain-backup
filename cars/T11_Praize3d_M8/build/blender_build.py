"""Headless Blender build of the M8 study rebuild (study only, never shipped).
Run: blender -b --factory-startup --python blender_build.py -- OUT.blend EP
One object per panel (car_18 rule), each with Mirror X (Clipping, Merge 0.001) like his. Millimetres -> metres.
Episode 2 shading (his 0:00-2:10): every panel Shade Smooth, character lines Mark Sharp (the chains each Sheet
lists), plus any fold sharper than 60 deg. Hidden tyre guides at both axles (his Cylinder / Cylinder.001)."""
import sys, os, math
import bpy, bmesh
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import m8_all

args = sys.argv[sys.argv.index('--') + 1:]
out = args[0]; EP = int(args[1]) if len(args) > 1 else 2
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
GRILLE = mat('M8_gloss_black', (0.02, 0.02, 0.022), 0.45, 0.0)
HOUSING = mat('M8_housing_dark', (0.06, 0.06, 0.065), 0.5)
ROLE = {'arch_band': TRIM, 'rear_arch_band': TRIM, 'gill_vent': TRIM, 'intake_ducts': TRIM,
        'kidney_grille': GRILLE, 'headlight_recess': HOUSING}
INSIDE = {'gill_vent': None}          # the vent insert faces outward from its own walls: keep its winding

root = bpy.data.objects.new(f'M8_ep{EP}_study', None); sc.collection.objects.link(root)
P = m8_all.build(EP)
stats = {}
for name, sh in P.items():
    me = bpy.data.meshes.new(name)
    me.from_pydata([(x / 1000, y / 1000, z / 1000) for x, y, z in sh.v], [], [tuple(f) for f in sh.f])
    me.validate(clean_customdata=False); me.update()
    bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table()
    for a, b in getattr(sh, 'sharp', []):
        e = bm.edges.get((bm.verts[a], bm.verts[b]))
        if e: e.smooth = False
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
    bad = [f for f in bm.faces if f.calc_area() < 1e-8]
    if bad: bmesh.ops.delete(bm, geom=bad, context='FACES')
    loose = [v for v in bm.verts if not v.link_faces]
    if loose: bmesh.ops.delete(bm, geom=loose, context='VERTS')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if name in ('gill_vent',):
        inside = Vector((0.0, -0.9, 0.5))     # vent walls/back should face out of the car side (+X)
        score = sum(f.calc_area() * f.normal.x for f in bm.faces)
        if score < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    else:
        inside = Vector((0.0, 0.0, 0.6))
        score = sum(f.calc_area() * f.normal.dot(f.calc_center_median() - inside) for f in bm.faces)
        if score < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    if EP >= 2:
        for e in bm.edges:
            if len(e.link_faces) == 2 and e.calc_face_angle(0) > math.radians(60): e.smooth = False
        for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.parent = root
    ob.data.materials.append(ROLE.get(name, PAINT))
    mm = ob.modifiers.new('Mirror', 'MIRROR'); mm.use_axis[0] = True; mm.use_clip = True
    mm.use_mirror_merge = True; mm.merge_threshold = 0.001
    nsharp = sum(1 for e in me.edges if e.use_edge_sharp)
    stats[name] = (len(me.vertices), len(me.polygons), sum(len(p.vertices) - 2 for p in me.polygons), nsharp)

# tyre guides (hidden, like his Cylinder / Cylinder.001 copied to the rear axle at 25:15)
for nm, y in (('tyre_guide_front', -1.5135), ('tyre_guide_rear', 1.5135)):
    if nm.endswith('rear') and EP < 2: continue
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.353, depth=0.275, rotation=(0, math.pi / 2, 0),
                                        location=(0.813, y, 0.353))
    cyl = bpy.context.active_object; cyl.name = nm; cyl.hide_render = True; cyl.hide_set(True); cyl.parent = root

dg = bpy.context.evaluated_depsgraph_get()
tot = [0, 0, 0]
for name in P:
    ev = bpy.data.objects[name].evaluated_get(dg).to_mesh()
    t = (len(ev.vertices), len(ev.polygons), sum(len(p.vertices) - 2 for p in ev.polygons))
    for i in range(3): tot[i] += t[i]
    bpy.data.objects[name].evaluated_get(dg).to_mesh_clear()
for k, v in stats.items(): print(f'{k}: half {v[0]} verts {v[1]} faces {v[2]} tris, {v[3]} sharp edges')
print('scene with mirror: verts %d faces %d tris %d' % tuple(tot))
os.makedirs(os.path.dirname(out), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=out)
print('saved', out)
