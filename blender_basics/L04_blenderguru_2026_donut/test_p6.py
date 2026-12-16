"""L04 part 6 (2:35:40-3:08:50): UV unwrap the mug, scanned-ceramic texture lined up, concrete colour grading, coffee foam.
Loads out/p5_textures.blend. He cuts seams (Ctrl+E > Mark Seam, Live Unwrap on): both handle joins, one cut down the handle,
one vertical cut on the body hidden beside the handle, and the underside; then the Mio3 UV extension's Gridify squares each
island so the ceramic's dip line runs level. Mio3 is a download; Blender's built-in Follow Active Quads does the same job."""
import sys, os, math, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *
import tex_gen
from mathutils.bvhtree import BVHTree

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, 'p5_textures.blend'))
sc = bpy.context.scene; TEX = os.path.join(OUT, 'textures')
mug, table = bpy.data.objects['Mug'], bpy.data.objects['Table']
me = mug.data

# ---------------- seams
bm = bmesh.new(); bm.from_mesh(me); bm.verts.ensure_lookup_table()
rad = lambda v: math.hypot(v.co.x, v.co.y)
ang = lambda v: math.degrees(math.atan2(v.co.y, v.co.x))
# handle faces: flood from the face farthest out in +x, stopping at faces whose centre radius is body-like
far = max(bm.faces, key=lambda f: f.calc_center_median().x)
zs = [v.co.z for v in bm.verts]
body_r = {}                                                     # max cage radius of non-handle verts per height band
handle = set(); stack = [far]
def is_handle(f):
    c = f.calc_center_median()
    return c.x > 0.13 and abs(c.y) < 0.03 and math.hypot(c.x, c.y) > 0.135
while stack:
    f = stack.pop()
    if f in handle: continue
    handle.add(f)
    for e in f.edges:
        for g in e.link_faces:
            if g not in handle and is_handle(g): stack.append(g)
seams = {'handle joins': 0, 'handle length': 0, 'body side': 0, 'rim': 0, 'underside': 0}
for e in bm.edges:                                              # 1+2: the two incisions where handle meets body
    lf = e.link_faces
    if len(lf) == 2 and ((lf[0] in handle) != (lf[1] in handle)):
        e.seam = True; seams['handle joins'] += 1
# 3: one cut down the handle: the corner row on the +y side facing the inside of the C (hidden from the camera)
hverts = {v for f in handle for v in f.verts}
C = sum((v.co for v in hverts), Vector()) / len(hverts)
for e in bm.edges:
    if not (all(v in hverts for v in e.verts) and len(e.link_faces) == 2 and all(f in handle for f in e.link_faces)): continue
    a, b = e.verts
    if abs((a.co - b.co).normalized().y) > 0.5 or a.co.y <= 0 or b.co.y <= 0: continue
    other = [f for f in e.link_faces if abs(f.normal.y) < 0.7]
    if len(other) == 1 and other[0].normal.dot(C - (a.co + b.co) / 2) > 0:
        e.seam = True; seams['handle length'] += 1
# 4: vertical body cut at the vertex column next to the handle, on the back (+y) side
col_angles = sorted({round(ang(v), 1) for v in bm.verts if rad(v) > 0.06 and v not in hverts})
seam_ang = min(col_angles, key=lambda a: abs(a - 38.6))
for e in bm.edges:
    a, b = e.verts
    if a in hverts or b in hverts: continue
    if abs(ang(a) - seam_ang) < 0.6 and abs(ang(b) - seam_ang) < 0.6 and rad(a) > 0.02 and rad(b) > 0.02:
        e.seam = True; seams['body side'] += 1
# 5: rim (separates the inside from the outside) = the highest ring; 6: underside = the foot's lowest outer ring
zmax = max(zs); zmin = min(zs)
for e in bm.edges:
    a, b = e.verts
    if abs(a.co.z - zmax) < 1e-4 and abs(b.co.z - zmax) < 1e-4 and rad(a) > rad(next(iter(set(bm.verts)))) * 0:
        pass
top_ring = [v for v in bm.verts if abs(v.co.z - zmax) < 1e-4]
outer_top = max(rad(v) for v in top_ring)
for e in bm.edges:
    a, b = e.verts
    if all(abs(v.co.z - zmax) < 1e-4 and rad(v) > outer_top - 1e-4 for v in (a, b)):
        e.seam = True; seams['rim'] += 1
bot_ring = [v for v in bm.verts if abs(v.co.z - zmin) < 1e-4]
outer_bot = max(rad(v) for v in bot_ring)
for e in bm.edges:
    a, b = e.verts
    if all(abs(v.co.z - zmin) < 1e-4 and rad(v) > outer_bot - 1e-4 for v in (a, b)):
        e.seam = True; seams['underside'] += 1
bm.to_mesh(me)
check('P6 seams: both handle joins, handle length, body side, rim, underside', all(v > 0 for v in seams.values()), seams)

# ---------------- islands (flood across non-seam edges)
def islands(bm):
    left = set(bm.faces); out = []
    while left:
        st = [left.pop()]; isl = set(st)
        while st:
            f = st.pop()
            for e in f.edges:
                if e.seam: continue
                for g in e.link_faces:
                    if g in left: left.discard(g); isl.add(g); st.append(g)
        out.append(isl)
    return out
isl = islands(bm)
check('P6 seams cut the mug into separate islands (handle, outside, inside, underside...)', 4 <= len(isl) <= 8, [len(i) for i in isl])
bm.free()

# ---------------- unwrap, then 'gridify' each quad island with Follow Active Quads
select(mug); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type='FACE')
bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=0.02)
bm = bmesh.from_edit_mesh(me); bm.faces.ensure_lookup_table()
isl = islands(bm)
done = 0
for I in isl:
    quads = [f for f in I if len(f.verts) == 4]
    if len(quads) < 0.9 * len(I) or len(I) < 8: continue        # ngon islands (the floors) keep the angle-based result
    for f in bm.faces: f.select = False
    for f in I: f.select = True
    # active = the quad nearest the island's middle, sides most rectangular
    cen = sum((f.calc_center_median() for f in I), Vector()) / len(I)
    bm.faces.active = min(quads, key=lambda f: (f.calc_center_median() - cen).length)
    bmesh.update_edit_mesh(me)
    r = bpy.ops.uv.follow_active_quads(mode='LENGTH_AVERAGE')
    done += 'FINISHED' in r
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.object.mode_set(mode='OBJECT')
check('P6 follow-active-quads (Gridify stand-in) ran on the quad islands', done >= 2, done)

# ---------------- texel density: scale every island to the same UV-area / 3D-area (his S, S Y square matching)
bm = bmesh.new(); bm.from_mesh(me); uvl = bm.loops.layers.uv.active
def uv_area(f):
    uv = [l[uvl].uv for l in f.loops]
    return 0.5 * abs(sum(uv[i].x * uv[i - 1].y - uv[i - 1].x * uv[i].y for i in range(len(uv))))
isl = islands(bm)
TARGET = 1 / 0.30 ** 2                     # texture tile = 30 cm of ceramic -> UV units^2 per m^2
for I in isl:
    a3 = sum(f.calc_area() for f in I); a2 = sum(uv_area(f) for f in I)
    if a2 < 1e-12: continue
    s = math.sqrt(TARGET * a3 / a2)
    loops = [l for f in I for l in f.loops]
    c = sum((l[uvl].uv for l in loops), Vector((0, 0))) / len(loops)
    for l in loops: l[uvl].uv = (l[uvl].uv - c) * s + c
dens = []
for I in isl:
    a3 = sum(f.calc_area() for f in I); a2 = sum(uv_area(f) for f in I)
    if a3 > 1e-5: dens.append(a2 / a3)
check('P6 matched texel density across islands (spread < 5 %)', statistics.pstdev(dens) / statistics.mean(dens) < 0.05,
      f'{statistics.pstdev(dens) / statistics.mean(dens):.3f}')

# Gridify, exactly: Follow Active Quads only moved the outside island's ring spread 0.028 -> 0.034 (no straightening), so
# lay the outside island on a true grid myself: U = angle round the mug x mean circumference, V = arc length up the profile.
bf = max((f for f in bm.faces if abs(f.calc_center_median().y) > 0.05), key=lambda f: f.calc_center_median().xy.length)
outer = next(I for I in isl if bf in I)
ovs = {v for f in outer for v in f.verts}
ringr = {}
for v in ovs: ringr.setdefault(round(v.co.z, 4), []).append(rad(v))
zs_sorted = sorted(ringr); prof = {zs_sorted[0]: 0.0}
for z0, z1 in zip(zs_sorted, zs_sorted[1:]):
    r0, r1 = statistics.mean(ringr[z0]), statistics.mean(ringr[z1])
    prof[z1] = prof[z0] + math.hypot(z1 - z0, r1 - r0)
Rm = statistics.mean(rad(v) for v in ovs); circ = 2 * math.pi * Rm
off = lambda deg: (deg - seam_ang) % 360.0
for f in outer:
    fo = off(math.degrees(math.atan2(f.calc_center_median().y, f.calc_center_median().x)))
    for l in f.loops:
        o = off(ang(l.vert))
        if o < 1.0 and fo > 180: o = 360.0          # loop on the seam column, face on the far side: other end of the strip
        if o > 359.0 and fo < 180: o = 0.0
        l[uvl].uv = Vector((o / 360.0 * circ, prof[round(l.vert.co.z, 4)]))
a3 = sum(f.calc_area() for f in outer); a2 = sum(uv_area(f) for f in outer); s_ = math.sqrt(TARGET * a3 / a2)
for f in outer:
    for l in f.loops: l[uvl].uv = l[uvl].uv * s_
by_ring = {}
for f in outer:
    for l in f.loops: by_ring.setdefault(round(l.vert.co.z, 4), []).append(Vector(l[uvl].uv))
rings = [v for v in by_ring.values() if len(v) > 20]
level = max(max(p.y for p in r) - min(p.y for p in r) for r in rings)
ring_gap = statistics.mean(abs(a[0].y - b[0].y) for a, b in zip(rings, rings[1:]))
check('P6 outside island is a straight grid: each height ring is level in UV', level < 0.01 * ring_gap,
      f'ring spread {level:.5f} vs ring gap {ring_gap:.4f}')
uv_cv = statistics.pstdev([uv_area(f) / f.calc_area() for f in outer if f.calc_area() > 1e-8]) / statistics.mean(
    [uv_area(f) / f.calc_area() for f in outer if f.calc_area() > 1e-8])
check('P6 outside island stretch low (area-ratio spread < 20 %)', uv_cv < 0.20, f'{uv_cv:.3f}')
floor = min((f for f in bm.faces if f.normal.z > 0.5 and f.calc_center_median().xy.length < 0.05), key=lambda f: f.calc_center_median().z)
inside = next(I for I in isl if floor in I)
gl = bm.faces.layers.float.new('glazed_inside')
for f in bm.faces: f[gl] = 1.0 if f in inside else 0.0
check('P6 inside island found (floor + inner wall), marked glazed', inside is not outer and len(inside) > 50, len(inside))
bm.to_mesh(me); bm.free()

# ---------------- mug material: speckled ceramic, dark glaze dipped down to a level line (driven by object height, which
# the level UVs make equivalent), roughness slider instead of the scan's map (176:07), no AO
m = bpy.data.materials.new('MugCeramic'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
b = N['Principled BSDF']
def img(k, cs, y):
    n = N.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(os.path.join(TEX, f'CeramicSpeckle_{k}.png'), check_existing=True)
    n.image.colorspace_settings.name = cs; n.location = (-900, y); return n
base = img('BaseColor', 'sRGB', 300); nrm = img('Normal', 'Non-Color', -300)
# dip mask from object height (a dip is a level line in space) + a face attribute marking the inside island (glazed inside)
tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Object'], sep.inputs[0])
noise = N.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value = 25.0; L.new(tc.outputs['Object'], noise.inputs['Vector'])
wob = N.new('ShaderNodeMath'); wob.operation = 'MULTIPLY_ADD'; wob.inputs[1].default_value = 0.004
L.new(noise.outputs['Fac'], wob.inputs[0]); L.new(sep.outputs['Z'], wob.inputs[2])
line = zmin + 0.30 * (zmax - zmin) + 0.002
mr = N.new('ShaderNodeMapRange'); L.new(wob.outputs[0], mr.inputs['Value'])
mr.inputs['From Min'].default_value = line - 0.0012; mr.inputs['From Max'].default_value = line + 0.0012
att = N.new('ShaderNodeAttribute'); att.attribute_name = 'glazed_inside'
mx = N.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; L.new(mr.outputs['Result'], mx.inputs[0]); L.new(att.outputs['Fac'], mx.inputs[1])
glaze = N.new('ShaderNodeMix'); glaze.data_type = 'RGBA'; glaze.inputs['B'].default_value = (0.012, 0.011, 0.012, 1)
L.new(mx.outputs[0], glaze.inputs['Factor']); L.new(base.outputs['Color'], glaze.inputs['A'])
L.new(glaze.outputs['Result'], b.inputs['Base Color'])
rmix = N.new('ShaderNodeMapRange'); L.new(mx.outputs[0], rmix.inputs['Value'])
rmix.inputs['To Min'].default_value = 0.45; rmix.inputs['To Max'].default_value = 0.1        # raw clay matte, glaze shiny
L.new(rmix.outputs['Result'], b.inputs['Roughness'])
nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 0.35
L.new(nrm.outputs['Color'], nm.inputs['Color']); L.new(nm.outputs['Normal'], b.inputs['Normal'])
mug.data.materials.clear(); mug.data.materials.append(m)
check('P6 mug: ceramic colour, roughness driven by a slider-style range not the scan map, normal kept',
      b.inputs['Base Color'].is_linked and not any(l.from_node.type == 'TEX_IMAGE' for l in nt.links if l.to_socket == b.inputs['Roughness']))

# ---------------- concrete: RGB Curves (S-curve) + Hue/Saturation/Value (saturation down) between texture and BSDF (177:38)
tm = table.active_material; tn = tm.node_tree; tb = tn.nodes['Principled BSDF']
src = next(l.from_socket for l in tn.links if l.to_socket == tb.inputs['Base Color'])
curves = tn.nodes.new('ShaderNodeRGBCurve'); c = curves.mapping.curves[3]
c.points[0].location = (0, 0); c.points[1].location = (1, 1)
c.points.new(0.3, 0.16); c.points.new(0.72, 0.84)                 # S: darker darks, brighter whites
curves.mapping.update()
hsv = tn.nodes.new('ShaderNodeHueSaturation'); hsv.inputs['Saturation'].default_value = 0.35
tn.links.new(src, curves.inputs['Color']); tn.links.new(curves.outputs['Color'], hsv.inputs['Color'])
tn.links.new(hsv.outputs['Color'], tb.inputs['Base Color'])
check('P6 concrete graded: texture -> RGB Curves -> Hue/Sat -> Base Color', tb.inputs['Base Color'].links[0].from_node == hsv)

# ---------------- coffee foam: reuse the mug's inner ring as the outline (Shift+D, P), F fill, inset, drop the middle, inset,
# shade smooth. My mug has Subdivision on, which pulls the inner wall in from the cage ring, so I measure the real wall.
dg = bpy.context.evaluated_depsgraph_get(); ev = mug.evaluated_get(dg); tree = BVHTree.FromObject(mug, dg)
ZF = zmax - 0.022                                                   # coffee 2.2 cm under the rim
bm = bmesh.new(); bm.from_mesh(me)
ring = [v for v in bm.verts if abs(v.co.z - ZF) < 0.012]
inner_r = []
for k in range(64):
    a = 2 * math.pi * k / 64; d = Vector((math.cos(a), math.sin(a), 0))
    hit = tree.ray_cast(Vector((0, 0, ZF)), d)
    inner_r.append(hit[3] if hit[0] else None)
bm.free()
inner_r = [r for r in inner_r if r]
R = min(inner_r) + 0.0015                                           # 1.5 mm into the wall: no gap from any angle
fb = bmesh.new()
verts = [fb.verts.new((R * math.cos(2 * math.pi * k / 64), R * math.sin(2 * math.pi * k / 64), 0)) for k in range(64)]
face = fb.faces.new(verts)                                          # F
bmesh.ops.inset_individual(fb, faces=[face], thickness=0.006)    # I (inset_region does nothing on a lone face)
for v in face.verts: v.co.z -= 0.0025                               # G Z down: the edge now climbs the wall (meniscus)
bmesh.ops.inset_individual(fb, faces=[face], thickness=0.004)       # I again, softens the crimp
fme = bpy.data.meshes.new('Foam'); fb.to_mesh(fme); fb.free()
foam = bpy.data.objects.new('Foam', fme); sc.collection.objects.link(foam)
foam.matrix_world = mug.matrix_world @ Matrix.Translation((0, 0, ZF))
for p in fme.polygons: p.use_smooth = True                          # shade smooth
fme.uv_layers.new(name='UVMap')                                     # 7 + U: project from top view
for l in fme.loops:
    co = fme.vertices[l.vertex_index].co
    fme.uv_layers.active.data[l.index].uv = (co.x / (2 * R) + 0.5, co.y / (2 * R) + 0.5)
fp = tex_gen.make_foam(TEX)
fm = bpy.data.materials.new('CoffeeFoam'); fm.use_nodes = True; fn = fm.node_tree; fbsdf = fn.nodes['Principled BSDF']
for k, cs, sock in (('BaseColor', 'sRGB', 'Base Color'), ('Roughness', 'Non-Color', 'Roughness')):
    n = fn.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(fp[('CoffeeFoam', k)]); n.image.colorspace_settings.name = cs
    fn.links.new(n.outputs['Color'], fbsdf.inputs[sock])            # no alpha link: he unplugs it (188:20)
n = fn.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(fp[('CoffeeFoam', 'Normal')]); n.image.colorspace_settings.name = 'Non-Color'
nm = fn.nodes.new('ShaderNodeNormalMap'); fn.links.new(n.outputs['Color'], nm.inputs['Color']); fn.links.new(nm.outputs['Normal'], fbsdf.inputs['Normal'])
foam.data.materials.append(fm)
dg = bpy.context.evaluated_depsgraph_get()
edge_hits = 0
for k in range(0, 64, 4):
    a = 2 * math.pi * k / 64
    p = Vector((R * math.cos(a), R * math.sin(a), ZF + 0.0005))
    loc, nrm_, idx, dist = BVHTree.FromObject(mug, dg).find_nearest(p)
    edge_hits += dist < 0.004
check('P6 foam fills the cup: edge buried in the wall all the way round', edge_hits == 16, edge_hits)
zs_f = [v.co.z for v in fme.vertices]
check('P6 foam meniscus: outer ring sits above the centre', max(zs_f) - min(zs_f) > 0.002, f'{(max(zs_f) - min(zs_f)) * 1000:.1f} mm')

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'p6_mug_uv.blend'))
sc.render.resolution_x, sc.render.resolution_y = 960, 540; sc.eevee.taa_render_samples = 64
sc.render.filepath = os.path.join(OUT, 'p6_render_eevee.png'); bpy.ops.render.render(write_still=True)
mp = mug.matrix_world.translation
render(os.path.join(OUT, 'p6_mug_closeup.png'), mp + Vector((-0.15, -0.42, 0.3)), mp + Vector((0.03, 0, 0.0)), lens=50, engine='BLENDER_EEVEE')
render(os.path.join(OUT, 'p6_mug_back.png'), mp + Vector((0.25, 0.4, 0.22)), mp + Vector((0.0, 0, 0.0)), lens=50, engine='BLENDER_EEVEE')
save_results('p6')
