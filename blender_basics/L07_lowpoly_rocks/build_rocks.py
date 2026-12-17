"""L07 Grant Abbitt low-poly rocks, his hand edits as seeded bmesh ops. blender -b --factory-startup --python build_rocks.py -- <outdir>"""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def lin(h): return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
ROCK = bpy.data.materials.new('Rock'); ROCK.use_nodes = True; bs = ROCK.node_tree.nodes['Principled BSDF']
bs.inputs['Base Color'].default_value = lin('#E3A93A'); bs.inputs['Roughness'].default_value = 0.85

def rock(seed):
    rnd = random.Random(seed); bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)          # 0:08 subdivisions 1, radius 1
    for v in bm.verts: v.co.z *= 1.592                                   # 0:18 Scale Z 1.592
    bm.verts.ensure_lookup_table()
    # 0:28 vertex bevel on two vertices, segments 1, width ~0.356 (chops a corner into a facet)
    bmesh.ops.bevel(bm, geom=rnd.sample(list(bm.verts), 4), offset=0.356, segments=1, profile=0.5, affect='VERTICES')
    # 1:05-1:31 auto-merge slides: slide a vertex onto a neighbour (merge at the neighbour), top/bottom first
    for _ in range(3):
        bm.verts.ensure_lookup_table(); bm.edges.ensure_lookup_table()
        e = rnd.choice([e for e in bm.edges if e.calc_length() > 0.5])
        a, b = e.verts; bmesh.ops.pointmerge(bm, verts=[a, b], merge_co=b.co.copy())
    # 2:18-2:34 edge bevel one long edge (~0.08), then merge one end at centre -> crack line
    bm.edges.ensure_lookup_table()
    e = max(bm.edges, key=lambda e: e.calc_length())
    r = bmesh.ops.bevel(bm, geom=[e], offset=0.08, segments=1, affect='EDGES')
    nf = r['faces'][0] if r['faces'] else None
    if nf:
        vs = sorted(nf.verts, key=lambda v: v.co.z)[:2]
        bmesh.ops.pointmerge(bm, verts=vs, merge_co=(vs[0].co + vs[1].co) / 2)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-4)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new('Rock'); bm.to_mesh(me); bm.free(); me.materials.append(ROCK)
    for p in me.polygons: p.use_smooth = False
    ob = bpy.data.objects.new('Rock', me); sc.collection.objects.link(ob); return ob

# outro cluster: big tall boulder + 3 shoulder rocks, and a low pair on the left; sunk into the sand
spec = [((0.6, 0, 0.55), (1.45, 1.3, 0.72), (0, 0, 0.3), 3), ((1.6, -0.3, 0.6), (0.6, 0.6, 0.55), (0.3, 0.2, 1.0), 7), ((0.8, 0.2, 1.55), (0.5, 0.45, 0.33), (0.2, 0.5, 2.0), 11),
        ((1.8, -0.6, 0.15), (0.6, 0.55, 0.3), (0, 0.3, 0.5), 13), ((-2.4, -0.6, 0.35), (0.7, 0.55, 0.45), (0, 0.4, 0.8), 17), ((-1.6, -0.8, 0.3), (0.55, 0.6, 0.4), (0.3, 0, 2.2), 19)]
rocks = []
for loc, s, rot, seed in spec:
    o = rock(seed); o.location = loc; o.scale = s; o.rotation_euler = rot; rocks.append(o)
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    o.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(island_margin=0.02); bpy.ops.object.mode_set(mode='OBJECT')
bpy.ops.mesh.primitive_plane_add(size=200); g = bpy.context.object; gm = bpy.data.materials.new('Sand'); gm.use_nodes = True
gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = lin('#D9A956'); g.data.materials.append(gm)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = lin('#E8D88A'); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.3
sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')); sun.data.energy = 3.0; sun.data.color = (1, 0.93, 0.8); sun.rotation_euler = (math.radians(55), 0, math.radians(-50)); sc.collection.objects.link(sun)
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.view_settings.view_transform = 'Filmic'; sc.render.resolution_x, sc.render.resolution_y = 1280, 720
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam
def shot(name, loc, tgt):
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
shot('outro', (0, -9.5, 1.6), (0, 0, 1.0)); shot('threequarter', (6, -6.5, 3.0), (0, 0, 0.9))
# single hero rock for QA / wire
for o in rocks[1:] + [g]: o.hide_render = True
r0 = rocks[0]; print('TRIS', sum(len(p.vertices) - 2 for p in r0.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'rocks.blend'))
