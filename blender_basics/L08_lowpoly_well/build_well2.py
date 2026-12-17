"""L08 v2 - Grant Abbitt low-poly well, parts 1-3, his shading/lighting. blender -b --factory-startup --python build_well2.py -- <outdir>"""
import bpy, bmesh, sys, os, math, random
from mathutils import Vector, Matrix
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def lin(h): return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)
def mat(n, h, r=0.6):  # part 3: plain Principled, specular 0.5, roughness 0.5-0.655
    m = bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = lin(h); b.inputs['Roughness'].default_value = r; return m
# his shades, assigned per piece by hand (stone main #72767C + lighter/darker/mauve/navy as in his viewport frame)
STONES = [mat('Stone', '#6F7B86'), mat('StoneLight', '#87919B'), mat('StoneDark', '#58626F'), mat('StoneMauve', '#8C8189'), mat('StoneNavy', '#3C4355')]
SW = (6, 3, 2, 2, 1)
WOOD = mat('Wood', '#8E5A30', 0.655); WOODD = mat('WoodDark', '#6E4426', 0.655)
ROOF = [mat('BrownRed', '#A8483F', 0.9), mat('BrownRedLight', '#BA5849', 0.9), mat('BrownRedDark', '#6E3431', 0.9)]
for m in ROOF: m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0.15
SAND = mat('Ground', '#D9A57A', 0.8); ROPE = mat('Rope', '#D9A75E', 0.7)
rnd = random.Random(8)

# ---- part 1: stone ring (bricks bevel 0.131 as he does; bent strip; 4 courses)
def course(seed):
    r = random.Random(seed); bm = bmesh.new(); x = 0.0
    for row in range(4):
        for L in (2.0, 3.0, 4.0):
            before = set(bm.verts); bmesh.ops.create_cube(bm, size=2.0)
            nv = [v for v in bm.verts if v not in before]
            bmesh.ops.bevel(bm, geom=list({e for v in nv for e in v.link_edges}), offset=0.131, segments=1, affect='EDGES')
            nv = [v for v in bm.verts if v not in before]
            for v in nv:
                if v.co.x > 0: v.co.x += L - 2.0
                v.co.x += x + 1.0
            for k in range(1, int(L)):
                nv = [v for v in bm.verts if v not in before]
                g = list(set(nv) | {e for v in nv for e in v.link_edges} | {f for v in nv for f in v.link_faces})
                bmesh.ops.bisect_plane(bm, geom=g, plane_co=(x + k * L / int(L), 0, 0), plane_no=(1, 0, 0))
            nv = [v for v in bm.verts if v not in before]
            mi = r.choices(range(5), weights=SW)[0]
            for f in {f for v in nv for f in v.link_faces}: f.material_index = mi
            off = Vector((r.uniform(-.12, .12), r.uniform(-.12, .12), r.uniform(-.1, 0)))
            for v in nv: v.co += off + Vector((r.uniform(-.04, .04), r.uniform(-.04, .04), r.uniform(-.03, .0)))
            x += L + 0.1
    for v in bm.verts: v.co.x -= (x - 0.1) / 2
    me = bpy.data.meshes.new('Course'); bm.to_mesh(me); bm.free()
    for m in STONES: me.materials.append(m)
    ob = bpy.data.objects.new('Course', me); sc.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    md = ob.modifiers.new('Bend', 'SIMPLE_DEFORM'); md.deform_method = 'BEND'; md.deform_axis = 'Z'; md.angle = math.radians(360)
    bpy.ops.object.modifier_apply(modifier='Bend'); bpy.ops.object.origin_set(type='ORIGIN_GEOMETRY'); return ob
courses = []
for i, (s, rz) in enumerate([(1.0, 0), (0.92, 15), (0.92, 32), (0.97, 50)]):
    c = course(30 + i); c.location = (0, 0, 1.0 + 1.88 * i); c.scale = (s, s, 1); c.rotation_euler.z = math.radians(rz); courses.append(c)

# ---- wooden frame: sharp edges (no bevel in parts 2-3), slight hand wobble on loop cuts
def beam(name, size, loc, rot=(0, 0, 0), cuts=3, upturn=0.0, m=WOOD):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    ax = max(range(3), key=lambda i: size[i])
    for k in range(1, cuts + 1):
        co = [0, 0, 0]; co[ax] = -size[ax] / 2 + k * size[ax] / (cuts + 1); no = [0, 0, 0]; no[ax] = 1
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=co, plane_no=no)
    r = random.Random(sum(map(ord, name)))
    loops = {}
    for v in bm.verts: loops.setdefault(round(v.co[ax], 3), []).append(v)
    for k, vs in loops.items():                     # his "slight variations": per-loop shift/scale
        d = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-1, 1))) * 0.08; d[ax] = 0; sc_ = r.uniform(0.92, 1.06)
        c = sum((v.co for v in vs), Vector()) / len(vs)
        for v in vs:
            p = v.co - c; p[(ax + 1) % 3] *= sc_; p[(ax + 2) % 3] *= sc_; v.co = c + p + d
            if upturn: t = v.co[ax] / (size[ax] / 2); v.co.z += upturn * max(0, abs(t) - 0.5) ** 2 / 0.25
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m)
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = rot; return ob
px = 8.3; H = 15.5
frame = [beam('PostL', (1.3, 1.3, H), (-px, 0, H / 2 - 0.4), (0, math.radians(2.5), 0)), beam('PostR', (1.3, 1.3, H), (px, 0, H / 2 - 0.4), (0, math.radians(-1.5), 0)),
         beam('TopBeam', (2 * px + 4.0, 1.5, 1.1), (0, 0, H), cuts=6, upturn=1.2),
         beam('RidgeBeam', (2 * px + 1.0, 1.0, 0.8), (0, 0, H - 1.6), cuts=4, m=WOODD),
         beam('Windlass', (2 * px + 2.4, 0.8, 0.8), (0, 0, 9.8), cuts=4),
         beam('BraceTL', (0.65, 0.65, 3.0), (-px + 1.2, 0, H - 2.4), (0, math.radians(45), 0), cuts=1), beam('BraceTR', (0.65, 0.65, 3.0), (px - 1.2, 0, H - 2.4), (0, math.radians(-45), 0), cuts=1),
         beam('CrankArm', (0.5, 0.5, 2.2), (px + 1.9, 0, 9.0), cuts=1, m=WOODD), beam('CrankGrip', (1.5, 0.6, 0.6), (px + 2.4, 0, 8.1), cuts=0, m=WOODD),
         beam('PlankLean', (1.4, 0.35, 4.2), (-px - 0.3, -2.4, 1.9), (math.radians(-18), 0, math.radians(8)), cuts=1, m=WOODD),
         beam('Footing', (1.6, 1.6, 1.2), (px, 0.2, 0.6), cuts=0, m=WOODD)]
# part 3: rope coil on the windlass + hanging rope
coil = []
for i in range(9):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.62, minor_radius=0.16, major_segments=12, minor_segments=6, location=(-1.0 + i * 0.25, 0, 9.8), rotation=(0, math.radians(90), 0))
    o = bpy.context.object; o.data.materials.append(ROPE); coil.append(o)
bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.16, depth=3.6, location=(0, -0.55, 7.8)); rope = bpy.context.object; rope.data.materials.append(ROPE)

# ---- part 2: roof shingles: 5-6 sided cut plane, slight extrude, rows with half offset, varied, bent onto the beam
def shingle(w, h, seed):
    r = random.Random(seed); bm = bmesh.new()
    cut = r.uniform(0.15, 0.35) * w
    pts = [(-w / 2, 0), (w / 2, 0), (w / 2, h - (cut if r.random() < 0.5 else 0)), (w / 2 - cut, h), (-w / 2 + cut * r.uniform(0, 1), h), (-w / 2, h - cut * r.uniform(0, .8))]
    vs = [bm.verts.new((x, y, 0)) for x, y in pts]; f = bm.faces.new(vs)
    ex = bmesh.ops.extrude_face_region(bm, geom=[f]); top = [g for g in ex['geom'] if isinstance(g, bmesh.types.BMVert)]
    for v in top: v.co.z += 0.45
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm
roof_bm = bmesh.new(); roof_mi = []
span = 2 * px + 1.2; slope_len = 6.2; pitch = math.radians(48)
for side in (-1, 1):
    for row in range(4):
        n = 7; tw = span / n
        for k in range(n + (row % 2)):
            seed = side * 1000 + row * 50 + k; r = random.Random(seed)
            sb = shingle(tw * r.uniform(0.92, 1.05), 1.95 * r.uniform(0.92, 1.08), seed)
            x = -span / 2 + (k + (0.0 if row % 2 else 0.5)) * tw + r.uniform(-.1, .1)
            d = 0.25 + row * 1.45                     # distance down the slope from the ridge
            ridge = H - 0.2; cp, sp = math.cos(pitch), math.sin(pitch)
            tilt = r.uniform(-.1, .18); lift = r.uniform(0, .3)
            for v in sb.verts:                      # tile local: x along ridge, y = down-slope (0..h), z = thickness
                lx, ly = v.co.x, v.co.y; lz = v.co.z + lift + ly * tilt
                s_ = d + ly                         # distance down the slope
                wx = x + lx
                wy = side * (s_ * cp + lz * sp)
                wz = ridge - s_ * sp + lz * cp + 0.22 * row
                t = wx / (span / 2); wz += 0.35 * max(0, abs(t) - 0.5) ** 2 / 0.25
                v.co = Vector((wx, wy, wz))
            if side < 0: bmesh.ops.reverse_faces(sb, faces=sb.faces)
            mi = r.choices(range(3), weights=(6, 2, 2))[0]
            tmp = bpy.data.meshes.new('t'); sb.to_mesh(tmp); sb.free()
            for p in tmp.polygons: p.material_index = mi
            roof_bm.from_mesh(tmp); bpy.data.meshes.remove(tmp)
me = bpy.data.meshes.new('Roof'); roof_bm.to_mesh(me); roof_bm.free()
for m in ROOF: me.materials.append(m)
roof = bpy.data.objects.new('Roof', me); sc.collection.objects.link(roof)

# ---- ground disc + pebbles (flattened icospheres in clusters, bigger rocks against the base)
bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=17, depth=0.8, location=(0, 0, -0.4)); disc = bpy.context.object; disc.data.materials.append(SAND)
peb = []
for i in range(26):
    r = random.Random(500 + i); a = r.uniform(0, 2 * math.pi); d = r.uniform(8.5, 15.5) if i > 3 else 7.6
    s = r.uniform(0.25, 0.6) if i > 3 else r.uniform(0.9, 1.4)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1, location=(math.cos(a) * d, math.sin(a) * d, s * 0.25))
    o = bpy.context.object; o.scale = (s, s * r.uniform(.8, 1.2), s * 0.55); o.rotation_euler = (0, 0, r.uniform(0, 3))
    o.data.materials.append(STONES[r.choices(range(5), weights=SW)[0]]); peb.append(o)

# ---- part 3 lighting + render: HDRI world 0.8, key sun #FFF1DB 2.0 angle 11.4, fill sun #9AB7FF 0.4, EEVEE AO, soft shadows, Filmic
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(r'C:\Program Files\Blender Foundation\Blender 4.5\4.5\datafiles\studiolights\world\city.exr')
nt.links.new(env.outputs['Color'], nt.nodes['Background'].inputs['Color']); nt.nodes['Background'].inputs['Strength'].default_value = 0.8
def sun(n, col, e, rot):
    s = bpy.data.objects.new(n, bpy.data.lights.new(n, 'SUN')); s.data.color = lin(col)[:3]; s.data.energy = e; s.data.angle = math.radians(11.4)
    s.rotation_euler = [math.radians(a) for a in rot]; sc.collection.objects.link(s)
sun('Key', '#FFF1DB', 2.0, (40, 0, -60)); sun('Fill', '#9AB7FF', 0.4, (60, 0, -140))
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.eevee.taa_render_samples = 64; sc.eevee.use_raytracing = True
try: sc.eevee.use_shadows = True
except Exception: pass
sc.view_settings.view_transform = 'Filmic'; sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50
def shot(name, loc, tgt):
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
shot('v2_front34', (-22, -50, 25), (0, 0, 7.0)); shot('v2_side34', (44, -30, 24), (0, 0, 5.8))
print('TRIS', sum(len(p.vertices) - 2 for o in sc.objects if o.type == 'MESH' and o is not disc for p in o.data.polygons))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'well_v2.blend'))
