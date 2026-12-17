"""L08 Grant Abbitt low-poly well (part 1: stone ring + frame). blender -b --factory-startup --python build_well.py -- <outdir>"""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector, Matrix
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def lin(h): return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
def mat(n, h, r=0.8):
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = lin(h); b.inputs['Roughness'].default_value = r; return m
STONES = [mat('StoneLight', '#B9B4B2'), mat('StoneDark', '#7F8590'), mat('StoneBlue', '#5E6675'), mat('StonePink', '#B7A3AA')]
WOOD, SAND = mat('Wood', '#B8783A'), mat('Sand', '#E8BE90', 0.95)
rnd = random.Random(8)

def brick(bm, x0, L):
    # 1-2: 2 m cube, bevel 0.131 seg 1; 4-5: stretch +X end to length L; loop cuts ~1 per metre
    g = bmesh.ops.create_cube(bm, size=2.0)['verts']
    edges = list({e for v in g for e in v.link_edges})
    r = bmesh.ops.bevel(bm, geom=list(set(g) | set(edges)), offset=0.131, segments=1, profile=0.5, affect='EDGES')
    vs = list({v for f in r['faces'] for v in f.verts} | set(v for v in g if v.is_valid))
    vs = [v for v in bm.verts if v.tag is False and v.is_valid and v in set(vs) or False]
    return
def strip():
    bm = bmesh.new(); x = 0.0; mats = []
    for row in range(4):
        for L in (2.0, 3.0, 4.0):
            before = set(bm.verts)
            cube = bmesh.ops.create_cube(bm, size=2.0)
            nv = [v for v in bm.verts if v not in before]
            ne = list({e for v in nv for e in v.link_edges})
            bmesh.ops.bevel(bm, geom=ne, offset=0.131, segments=1, profile=0.5, affect='EDGES')
            nv = [v for v in bm.verts if v not in before]
            for v in nv:
                if v.co.x > 0: v.co.x += L - 2.0
                v.co.x += x + 1.0
            # loop cuts: one per metre of length (bisect across the brick)
            geom = list({e for v in nv for e in v.link_edges} | {f for v in nv for f in v.link_faces} | set(nv))
            for k in range(1, int(L)):
                cx = x + k * (L / int(L)) if L > 2 else x + 1.0
                res = bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(cx, 0, 0), plane_no=(1, 0, 0))
                nv = [v for v in bm.verts if v not in before]
                geom = list({e for v in nv for e in v.link_edges} | {f for v in nv for f in v.link_faces} | set(nv))
            mi = rnd.choices(range(4), weights=(5, 3, 1, 2))[0]
            for f in {f for v in nv for f in v.link_faces}: f.material_index = mi
            x += L + 0.1
    total = x - 0.1
    for v in bm.verts: v.co.x -= total / 2
    me = bpy.data.meshes.new('Course'); bm.to_mesh(me); bm.free()
    for m in STONES: me.materials.append(m)
    ob = bpy.data.objects.new('Course1', me); sc.collection.objects.link(ob); return ob

c1 = strip()
bpy.context.view_layer.objects.active = c1; c1.select_set(True)
# 7: Simple Deform Bend, Z, 360, apply
m = c1.modifiers.new('Bend', 'SIMPLE_DEFORM'); m.deform_method = 'BEND'; m.deform_axis = 'Z'; m.angle = math.radians(360)
bpy.ops.object.modifier_apply(modifier='Bend')
# 8: origin to geometry, location 0
bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY'); c1.location = (0, 0, 1.0)
print('RING_DIM', tuple(round(d, 2) for d in c1.dimensions))
# 9-11: courses: up 2 m each, inward step, rotated so joints don't line up, wider lip on top
courses = [c1]
for i, (s, rz) in enumerate([(0.92, 15), (0.92, 32), (0.97, 50)]):
    c = c1.copy(); c.data = c1.data.copy(); sc.collection.objects.link(c)
    c.location.z = 1.0 + 1.88 * (i + 1); c.scale = (s, s, 1); c.rotation_euler.z = math.radians(rz); c.name = f'Course{i+2}'
    for p in c.data.polygons: pass
    courses.append(c)
# per-course re-roll of brick colours so stacked copies don't repeat
for c in courses[1:]:
    bm = bmesh.new(); bm.from_mesh(c.data); bm.faces.ensure_lookup_table()
    for isl in _islands(bm) if False else []: pass
    bm.free()
# 13: proportional-edit roughness, done per brick island (blocks stay solid) + small per-vert jitter
def roughen(ob, seed):
    r = random.Random(seed); bm = bmesh.new(); bm.from_mesh(ob.data)
    seen = set()
    for v in bm.verts:
        if v in seen: continue
        isl, stack = set(), [v]
        while stack:
            a = stack.pop()
            if a in isl: continue
            isl.add(a); stack.extend(e.other_vert(a) for e in a.link_edges)
        seen |= isl
        off = Vector((r.uniform(-.15, .15), r.uniform(-.15, .15), r.uniform(-.12, 0.0)))  # settle only: never lift a brick off the course below
        mi = r.choices(range(4), weights=(5, 3, 1, 2))[0]
        for f in {f for a in isl for f in a.link_faces}: f.material_index = mi
        for a in isl: a.co += off + Vector((r.uniform(-.05, .05), r.uniform(-.05, .05), r.uniform(-.04, .04)))
    bm.to_mesh(ob.data); bm.free()
for i, c in enumerate(courses): roughen(c, 100 + i)

# 15-17: wooden frame: 2 posts outside the ring on X, top beam with upturned ends, windlass crossbeam, braces, crank
def beam(name, size, loc, rot=(0, 0, 0), cuts=3, wobble=0.06, upturn=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)                  # scale applied first (his Ctrl+A) so the bevel is even
    long_ax = max(range(3), key=lambda i: size[i])
    for k in range(1, cuts + 1):
        co = [0, 0, 0]; co[long_ax] = -size[long_ax] / 2 + k * size[long_ax] / (cuts + 1); no = [0, 0, 0]; no[long_ax] = 1
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)
    bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle() > 1.0], offset=0.118 * min(size) / 0.6, segments=1, affect='EDGES')
    r = random.Random(hash(name) % 999)
    for v in bm.verts:
        t = v.co[long_ax] / (size[long_ax] / 2)
        v.co += Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * wobble * 0.3
        if upturn: v.co.z += upturn * max(0, abs(t) - 0.55) ** 2 / 0.2
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(WOOD)
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = rot; return ob
R0 = 6.9; px = R0 + 0.7; H = 14.5
frame = [beam('PostL', (1.35, 1.35, H), (-px, 0, H / 2 - 0.5)), beam('PostR', (1.35, 1.35, H), (px, 0, H / 2 - 0.5)),
         beam('TopBeam', (2 * px + 4.5, 1.6, 1.2), (0, 0, H - 0.2), cuts=6, upturn=1.4),
         beam('Windlass', (2 * px + 1.6, 0.85, 0.85), (0, 0, 9.4), cuts=4),
         beam('BraceTL', (0.7, 0.7, 3.2), (-px + 1.3, 0, H - 2.1), (0, math.radians(45), 0), cuts=1), beam('BraceTR', (0.7, 0.7, 3.2), (px - 1.3, 0, H - 2.1), (0, math.radians(-45), 0), cuts=1),
         beam('CrankArm', (0.45, 0.45, 2.0), (px + 1.9, 0, 8.6), cuts=1), beam('CrankGrip', (1.4, 0.4, 0.4), (px + 2.5, 0, 7.7), cuts=0)]
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.14, depth=3.2, location=(0, 0, 7.6)); rope = bpy.context.object; rope.data.materials.append(mat('Rope', '#D9B56E'))
# ground disc (his part 2 dressing, for comparison only)
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=17, depth=0.8, location=(0, 0, -0.4)); disc = bpy.context.object; disc.data.materials.append(SAND)
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = lin('#B9D6EA'); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1.0
sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')); sun.data.energy = 3.2; sun.rotation_euler = (math.radians(45), 0, math.radians(30)); sc.collection.objects.link(sun)
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x, sc.render.resolution_y = 1280, 720
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50
def shot(name, loc, tgt):
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
shot('front34', (-26, -40, 30), (0, 0, 5.5)); shot('side34', (50, -38, 28), (0, 0, 6.5))
for o in courses + frame + [rope]:
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    o.data.uv_layers.new(name='UVMap'); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(island_margin=0.01); bpy.ops.object.mode_set(mode='OBJECT')
tris = sum(len(p.vertices) - 2 for o in courses + frame for p in o.data.polygons); print('TRIS', tris)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'well.blend'))
