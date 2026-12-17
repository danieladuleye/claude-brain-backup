"""L05 Grant Abbitt low-poly barrel, his steps 1:1 in bmesh.
blender -b --factory-startup --python build_barrel.py -- <outdir>"""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene

def mat(name, hexc, rough, metal=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    c = [int(hexc[i:i+2], 16) / 255 for i in (1, 3, 5)]; c = [x ** 2.2 for x in c]
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    return m
WOOD, METAL, FLOOR = mat('Wood', '#885E3F', 0.8), mat('Metal', '#9AA39A', 0.3, 1.0), mat('Floor', '#3E485E', 1.0)

def barrel(seed):
    rnd = random.Random(seed)
    me = bpy.data.meshes.new('Barrel'); bm = bmesh.new()
    # 2: cylinder 16 verts, r 1, depth 2, n-gon caps
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=16, radius1=1, radius2=1, depth=2)
    # 3: 2 loop cuts on the vertical edges -> rings at z = +-1/3
    vert_e = [e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) > 1.9]
    bmesh.ops.subdivide_edges(bm, edges=vert_e, cuts=2, use_grid_fill=False)
    rings = [v for v in bm.verts if abs(abs(v.co.z) - 1 / 3) < 1e-4]
    # 4: scale both loops out 1.15 (belly)
    for v in rings: v.co.x *= 1.15; v.co.y *= 1.15
    ring_e = [e for e in bm.edges if all(abs(abs(v.co.z) - 1 / 3) < 1e-4 for v in e.verts) and abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-4]
    # 5: edge bevel each loop, 1 segment, width 0.17 -> hoop bands
    r = bmesh.ops.bevel(bm, geom=ring_e, offset=0.17, offset_type='OFFSET', segments=1, profile=0.5, affect='EDGES')
    hoop = list(r['faces'])
    # 7: extrude hoop faces, scale XY 1.113 about the axis (interactive E drops the source faces)
    ex = bmesh.ops.extrude_face_region(bm, geom=hoop)
    nv = [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]
    newf = [g for g in ex['geom'] if isinstance(g, bmesh.types.BMFace)]
    bmesh.ops.delete(bm, geom=hoop, context='FACES_ONLY')
    for v in nv: v.co.x *= 1.113; v.co.y *= 1.113
    metal_f = set(newf) | {f for v in nv for f in v.link_faces}
    # 8: inset both caps 0.12 (plank rim)
    caps = [f for f in bm.faces if len(f.verts) == 16]
    ins = bmesh.ops.inset_individual(bm, faces=caps, thickness=0.2953)  # panel at 6:55 reads 0.2953
    # 9: extrude inner caps in place, sink 15% in Z
    for cf in caps:
        e2 = bmesh.ops.extrude_face_region(bm, geom=[cf]); vv = [g for g in e2['geom'] if isinstance(g, bmesh.types.BMVert)]
        bmesh.ops.delete(bm, geom=[cf], context='FACES_ONLY')
        for v in vv: v.co.z *= 0.8359  # panel: 'Scale 0.8359 along global Z'
    # 10-11: notches + undulation on the rim planks (seeded, repeatable)
    bm.faces.ensure_lookup_table()
    rim = [f for f in bm.faces if len(f.verts) == 4 and all(abs(abs(v.co.z) - 1) < 1e-4 for v in f.verts)]
    top = [f for f in rim if f.calc_center_median().z > 0]; bot = [f for f in rim if f.calc_center_median().z < 0]
    for faces, sgn, n in ((top, -1, 2), (bot, 1, 1)):
        for f, d in zip(rnd.sample(faces, n), (0.08, 0.05)):
            for v in f.verts: v.co.z += sgn * d
    rimv = {v for f in rim for v in f.verts if abs(abs(v.co.z) - 1) < 1e-4}
    for v in rimv: v.co.z += rnd.uniform(-0.025, 0.025)
    # 12: hoop wobble - drop a couple of outer hoop edges slightly
    for v in rnd.sample(nv, 4): v.co.z -= 0.02
    # cleanup for Roblox: wire edges left by deleting the source hoop faces; fan the 16-gon caps; rest on z=-1
    bmesh.ops.delete(bm, geom=[e for e in bm.edges if not e.link_faces], context='EDGES')
    bmesh.ops.poke(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    dz = -1 - min(v.co.z for v in bm.verts)
    for v in bm.verts: v.co.z += dz
    # 15: two slots, hoops = metal
    for f in bm.faces: f.material_index = 1 if f in metal_f else 0
    bm.to_mesh(me); bm.free()
    me.materials.append(WOOD); me.materials.append(METAL)
    for p in me.polygons: p.use_smooth = False
    uv = me.uv_layers.new(name='UVMap')
    ob = bpy.data.objects.new('Barrel', me); sc.collection.objects.link(ob); return ob

b = barrel(1); b.location.z = 1.0
bpy.context.view_layer.objects.active = b; b.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02); bpy.ops.object.mode_set(mode='OBJECT')
# 17: hero stack - 5 barrels, one on its side, flipped copies vary top/bottom
S = [b]
for i, (loc, rot) in enumerate([((2.25, 0.3, 1.0), (0, 0, 0.4)), ((1.1, 0.15, 3.0), (math.pi, 0, 1.0)), ((-2.2, 0.4, 1.0), (math.pi, 0, 0.2)), ((0.3, -2.5, 1.12), (math.pi / 2, 0, 0.3))]):
    o = barrel(10 + i); o.location = loc; o.rotation_euler = rot; S.append(o)
# 16: floor + world
bpy.ops.mesh.primitive_plane_add(size=400); fl = bpy.context.object; fl.data.materials.append(FLOOR)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.09, 0.11, 0.16, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.6
sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')); sun.data.energy = 3.5; sun.rotation_euler = (math.radians(50), 0, math.radians(35)); sc.collection.objects.link(sun)
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.render.resolution_x, sc.render.resolution_y = 1280, 720
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam
def shot(name, loc, tgt, ortho=False, scale=6):
    cam.location = loc; d = Vector(tgt) - Vector(loc); cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.type = 'ORTHO' if ortho else 'PERSP'; cam.data.ortho_scale = scale; cam.data.lens = 50
    sc.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
shot('hero_threequarter', (13, -16, 8.5), (0.3, -0.4, 1.6))
for o in S[1:] + [fl]: o.hide_render = True
shot('single_side_ortho', (0, -10, 1.0), (0, 0, 1.0), True, 3.2)
shot('single_threequarter', (4.5, -5.5, 3.2), (0, 0, 1.0))
shot('single_top', (0, -0.01, 8), (0, 0, 1.0), True, 3.0)
for o in S[1:] + [fl]: o.hide_render = False
me = b.data; print('TRIS', sum(len(p.vertices) - 2 for p in me.polygons), 'VERTS', len(me.vertices))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'barrel.blend'))
