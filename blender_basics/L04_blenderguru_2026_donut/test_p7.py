"""L04 part 7 (3:09:28-3:46:20): sprinkles. Model a few sprinkle shapes, put them in a collection, scatter them over the icing
with Blender 5's Scatter on Surface modifier (the essentials node group, same one his Add Modifier menu uses), limit it with a
weight-painted vertex group as Distribution Mask (not Density), Poisson Disk + Minimum Distance against overlaps, random
colours from one shared material: Object Info Random -> Color Ramp (Constant), SSS, a bit shiny. Loads out/p6_mug_uv.blend."""
import sys, os, math, random, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, 'p6_mug_uv.blend'))
sc = bpy.context.scene; vl = bpy.context.view_layer
icing, donut = bpy.data.objects['Icing'], bpy.data.objects['Donut']
random.seed(7)

# ---------------- sprinkle shapes: 6-vertex cylinder, loop cuts near the ends (tight round caps under Subdivision), smooth
coll = bpy.data.collections.new('Sprinkles'); sc.collection.children.link(coll)
R0 = 0.0036                 # his final frame: sprinkle ~1/10 of the donut's width, ~1/45 thick (my first pass was half that)
def sprinkle(name, length, bend=0.0, kink=0.0, radius=R0):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=radius, radius2=radius, depth=length)
    for zc in (length / 2 - 0.0019, -length / 2 + 0.0019) + ((0.0, length / 4, -length / 4) if (bend or kink) else ()):
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, zc), plane_no=(0, 0, 1))
    for v in bm.verts:                       # piped-and-snapped sprinkles: some bow, some kink
        t = v.co.z / (length / 2)
        v.co.x += bend * (1 - t * t) + kink * max(0.0, t)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    o = bpy.data.objects.new(name, me); coll.objects.link(o)
    o.modifiers.new('Subdivision', 'SUBSURF').levels = 2
    o.modifiers['Subdivision'].render_levels = 2
    return o
K = 1.8
shapes = [sprinkle('Sprinkle', 0.0150 * K), sprinkle('Sprinkle.short', 0.0095 * K), sprinkle('Sprinkle.long', 0.0190 * K),
          sprinkle('Sprinkle.bow', 0.0160 * K, bend=0.0016 * K), sprinkle('Sprinkle.kink', 0.0140 * K, kink=0.0018 * K),
          sprinkle('Sprinkle.stub', 0.0065 * K, radius=R0 * 1.05)]
for o in shapes:                            # Set Origin > Origin to Geometry: spawn point = middle of the sprinkle
    c = sum((Vector(b) for b in o.bound_box), Vector()) / 8
    o.data.transform(Matrix.Translation(-c))
check('P7 six sprinkle shapes: 6-sided, end loop cuts, Subdivision, smooth, origin centred',
      len(coll.objects) == 6 and all(o.modifiers and all(p.use_smooth for p in o.data.polygons) and
                                     (sum((Vector(b) for b in o.bound_box), Vector()) / 8).length < 1e-5 for o in shapes))

# one shared material for all of them (Ctrl+L > Link Materials) with random colours per object
m = bpy.data.materials.new('Sprinkles'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links
b = N['Principled BSDF']
oi = N.new('ShaderNodeObjectInfo'); ramp = N.new('ShaderNodeValToRGB'); ramp.color_ramp.interpolation = 'CONSTANT'
L.new(oi.outputs['Random'], ramp.inputs['Fac']); L.new(ramp.outputs['Color'], b.inputs['Base Color'])
from tex_gen import srgb_to_lin
stops = [(0.00, (0.62, 0.50, 0.86)),       # purple: the primary colour, ~half of them
         (0.48, (0.52, 0.84, 0.82)),       # aqua
         (0.64, (0.96, 0.62, 0.78)),       # pink
         (0.78, (0.98, 0.88, 0.52)),       # pastel yellow
         (0.90, (0.97, 0.96, 0.93))]       # white
el = ramp.color_ramp.elements
while len(el) < len(stops): el.new(0.5)
for e, (pos, c) in zip(el, stops):
    e.position = pos; e.color = (*srgb_to_lin(c).tolist(), 1)
b.inputs['Roughness'].default_value = 0.32                                   # a little shiny
b.inputs['Subsurface Weight'].default_value = 1.0; b.inputs['Subsurface Radius'].default_value = (1, 1, 1)
b.inputs['Subsurface Scale'].default_value = 0.004
for o in shapes: o.data.materials.append(m)
check('P7 one shared sprinkle material (6 users), Constant ramp, purple dominant, no stop fully saturated',
      m.users >= 6 and ramp.color_ramp.interpolation == 'CONSTANT' and el[1].position - el[0].position > 0.4 and
      all(max(e.color[:3]) - min(e.color[:3]) < 0.85 for e in el))
icing.data.materials.append(m)              # his tip: park the material in an unused slot on the icing to reach it quickly
vl.layer_collection.children['Sprinkles'].exclude = True                  # unchecked: only the scattered copies show

# ---------------- weight paint: top of the icing = 1, fading out down the sides; the shell on the donut = 0
dg = bpy.context.evaluated_depsgraph_get(); dtree = BVHTree.FromObject(donut, dg)
mw = icing.matrix_world; dmi = donut.matrix_world.inverted(); dc = donut.matrix_world.translation
bm = bmesh.new(); bm.from_mesh(icing.data); bm.normal_update()
vg = icing.vertex_groups.new(name='Group')
w = {}
for v in bm.verts:
    p = mw @ v.co; n = (mw.to_3x3() @ v.normal).normalized()
    on_donut = dtree.find_nearest(dmi @ p)[3] < 0.004
    up = min(1.0, max(0.0, (n.z - 0.25) / 0.45))                             # soft brush edge down the shoulder
    w[v.index] = 0.0 if on_donut else up * (0.85 + 0.15 * random.random())   # hand-painted: not perfectly even
bm.free()
for i, val in w.items():
    if val > 0: vg.add([i], val, 'REPLACE')
painted = sum(1 for x in w.values() if x > 0.5)
check('P7 weight-painted vertex group: top painted, underside/inner shell zero', painted > 0.2 * len(w), f'{painted}/{len(w)}')

# ---------------- Scatter on Surface
lib = os.path.join(os.path.dirname(bpy.app.binary_path), f'{bpy.app.version[0]}.{bpy.app.version[1]}', 'datafiles', 'assets',
                   'nodes', 'geometry_nodes_essentials.blend')
with bpy.data.libraries.load(lib) as (src, dst):
    dst.node_groups = ['Scatter on Surface']
grp = bpy.data.node_groups['Scatter on Surface']
mod = icing.modifiers.new('Scatter on Surface', 'NODES'); mod.node_group = grp
ids = {it.name: it.identifier for it in grp.interface.items_tree if it.item_type == 'SOCKET' and it.in_out == 'INPUT'}
def menu_items(name):
    """the menu socket's items live on the Menu Switch node it drives"""
    for n in grp.nodes:
        if n.type == 'GROUP_INPUT':
            for o in n.outputs:
                if o.name == name and o.links:
                    tgt = o.links[0].to_node
                    if tgt.type == 'MENU_SWITCH': return [it.name for it in tgt.enum_items]
    return []
# Blender 5.3: modifier inputs are no longer ID properties (mod["Socket_2"] raises); they live on
# mod.properties.inputs.<identifier>.value, attribute mode via .type = 'ATTRIBUTE' + .attribute_name; menus take the item name.
def sock(name): return getattr(mod.properties.inputs, ids[name])
def setv(name, v): sock(name).value = v
def setm(name, item): sock(name).value = item
setm('Density Method', 'Density'); setm('Distribution Method', 'Poisson Disk')
setm('Instance Type', 'Collection'); setv('Collection', coll)
setv('Pick Instance', True); setv('Reset Transform', True)
setm('Alignment Axis', 'Y')                                                   # lie flat, long axis along the surface
setv('Randomize', True)
setv('Randomize Rotation', (0.18, math.tau, 0.0))  # spin about the normal + a little tilt (211:26)
setv('Surface Offset', R0 * 0.55)  # resting on the wet icing, slightly sunk
sock('Distribution Mask').type = 'ATTRIBUTE'; sock('Distribution Mask').attribute_name = 'Group'
area = sum(p.area * statistics.mean(w[i] for i in p.vertices) for p in icing.data.polygons)
setv('Density', 600 / max(area, 1e-6))  # aim ~600 raw points before Poisson pruning
setv('Minimum Distance', 0.0125)
setv('Seed', 4)
got = {n: sock(n).value for n in ('Density Method', 'Distribution Method', 'Instance Type', 'Alignment Axis')}
check('P7 menus set: Density / Poisson Disk / Collection / axis Y', list(got.values()) == ['Density', 'Poisson Disk', 'Collection', 'Y'], got)
check('P7 mask wired as Distribution Mask (attribute Group), not Density', sock('Distribution Mask').type == 'ATTRIBUTE' and sock('Density').type != 'ATTRIBUTE')
icing.data.update(); dg = bpy.context.evaluated_depsgraph_get(); dg.update()

# ---------------- verify the scatter
pts = []; kinds = set()
for inst in dg.object_instances:
    if inst.is_instance and inst.parent and inst.parent.original == icing:
        pts.append((inst.matrix_world.translation.copy(), inst.matrix_world.to_3x3().copy())); kinds.add(inst.object.original.name)
n = len(pts)
check('P7 sprinkle count in range 120-500, all 6 shapes used (Pick Instance)', 120 <= n <= 500 and len(kinds) == 6, f'{n}, {len(kinds)} shapes')
ib = bmesh.new(); ib.from_mesh(icing.data); itree = BVHTree.FromBMesh(ib); ib.verts.ensure_lookup_table(); ib.faces.ensure_lookup_table()
imi = icing.matrix_world.inverted()
masked = rest = flat = 0
for p, R3 in pts:
    loc, nrm, idx, dist = itree.find_nearest(imi @ p)
    f = ib.faces[idx]; wf = statistics.mean(w[v.index] for v in f.verts)
    masked += wf > 0.15
    rest += dist < R0 * 1.6
    along = (R3 @ Vector((0, 0, 1))).normalized()
    flat += abs(along.dot((icing.matrix_world.to_3x3() @ nrm).normalized())) < 0.35
check('P7 sprinkles only where painted', masked / max(n, 1) > 0.97, f'{masked}/{n}')
check('P7 sprinkles rest on the icing (origin within 1.6 radii of the surface)', rest / max(n, 1) > 0.97, f'{rest}/{n}')
check('P7 sprinkles lie flat (long axis tangent to the icing)', flat / max(n, 1) > 0.95, f'{flat}/{n}')
kd = KDTree(n)
for i, (p, _) in enumerate(pts): kd.insert(p, i)
kd.balance()
close = sum(1 for p, _ in pts if len(kd.find_range(p, 2.2 * R0)) > 1)
check('P7 few overlapping pairs (centres closer than a sprinkle width) < 3 %', close / max(n, 1) < 0.03, f'{close}/{n}')

# ---------------- icing a touch hotter, towards purple (223:46); AgX Medium High Contrast look
ib_ = icing.active_material.node_tree.nodes['Principled BSDF']
ib_.inputs['Base Color'].default_value = (*srgb_to_lin((0.95, 0.56, 0.76)).tolist(), 1)
try:
    sc.view_settings.look = 'AgX - Medium High Contrast'
except TypeError:
    sc.view_settings.look = 'Medium High Contrast'
check('P7 colour management look: Medium High Contrast', 'Medium High' in sc.view_settings.look, sc.view_settings.look)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'p7_sprinkles.blend'))
sc.render.resolution_x, sc.render.resolution_y = 960, 540; sc.eevee.taa_render_samples = 64
sc.render.filepath = os.path.join(OUT, 'p7_render_eevee.png'); bpy.ops.render.render(write_still=True)
d = donut.matrix_world.translation
render(os.path.join(OUT, 'p7_closeup.png'), d + Vector((0.02, -0.3, 0.28)), d + Vector((0, 0, 0.04)), lens=50, engine='BLENDER_EEVEE')
render(os.path.join(OUT, 'p7_top.png'), d + Vector((0, -0.001, 0.62)), d, lens=50, engine='BLENDER_EEVEE')
save_results('p7')
