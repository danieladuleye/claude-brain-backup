"""L04 part 3 (59:05-1:30:13): the icing. Loads out/p2_mug.blend.
Values from his frames: Solidify 0.01 m offset +1 (66:55), Shrinkwrap Nearest Surface Point target Donut moved to the top (75:10, 84:40),
Subdivision 2, Solidify Edge Data > Crease Inner 1.0 (81:38). Final mesh after applying all: 16,128 verts (88:50).
blender -b --factory-startup --python test_p3.py -- OUTDIR"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, 'p2_mug.blend'))
random.seed(7)
donut = bpy.data.objects['Donut']; mug = bpy.data.objects['Mug']
mug.location.x += 0.5                         # 60:39 G X: throw the mug to the side
# 61:40 Shift+D, Esc (stays in place), rename Icing
select(donut); bpy.ops.object.duplicate(); icing = bpy.context.object; icing.name = 'Icing'
check('P3 icing is a duplicate in the same spot', (icing.matrix_world.translation - donut.matrix_world.translation).length < 1e-9 and icing.data != donut.data)

bm = bmesh.new(); bm.from_mesh(icing.data)
# 62:40-65:46 front view, X-ray ON, box-select the bottom half incl. the middle row, X > Faces (keeps the middle row)
sel = {v for v in bm.verts if v.co.z <= 1e-6}
kill = [f for f in bm.faces if all(v in sel for v in f.verts)]
bmesh.ops.delete(bm, geom=kill, context='FACES')
bd = [e for e in bm.edges if e.is_boundary]
check('P3 bottom half deleted, edge rows left at the equator', len(bd) == 96 and all(abs(v.co.z) < 1e-6 for e in bd for v in e.verts), len(bd))

# 67:51-71:58 proportional editing (falloff ~3 cm), G Z pulls on the outer edge: an irregular wavy line, some dips below the equator
def ang(v):
    return math.atan2(v.co.y, v.co.x)
MAJ = 0.1
def outer(v):
    return Vector((v.co.x, v.co.y)).length > MAJ
pulls = []
for k in range(14):                            # 14 pulls around the donut, varied depth and falloff size (he scrolls the falloff)
    a = k * 2 * math.pi / 14 + random.uniform(-0.12, 0.12)
    pulls.append((a, random.choice([1, 1, -0.6]) * random.uniform(0.012, 0.026), random.uniform(0.03, 0.05)))   # mostly down, some up (83:20 exposes more donut)
def smooth_fall(d, r):
    return 0.0 if d >= r else (1 - (d / r) ** 2) ** 2
for v in bm.verts:
    if not outer(v):
        continue
    p = v.co
    for a, depth, rad in pulls:
        c = Vector((math.cos(a) * (MAJ + 0.057), math.sin(a) * (MAJ + 0.057), 0))
        v.co.z -= depth * smooth_fall((p - c).length, rad)
# 81:46 inner edge: he forgot in his final but says to do it; gentle, the camera barely sees it
for v in bm.verts:
    if outer(v):
        continue
    v.co.z -= 0.004 * smooth_fall(v.co.z, 0.03) * (0.5 + 0.5 * math.sin(3 * ang(v) + 1.3))

# 71:58-80:13 drips: select 2 neighbouring edge verts, E Z down (a few times), widen the bottom ("globule")
bd = [e for e in bm.edges if e.is_boundary and all(outer(v) for v in e.verts)]
bd.sort(key=lambda e: math.atan2(*(reversed((e.verts[0].co + e.verts[1].co).xy[:]))))
drip_edges = [bd[i] for i in (3, 9, 14, 21, 27, 33, 38, 44)]
tips = []
for e in drip_edges:
    cur = [e]
    segs = random.choice([(0.012, 0.012, 0.008), (0.016, 0.014, 0.010), (0.010, 0.008)])
    for i, L in enumerate(segs):
        r = bmesh.ops.extrude_edge_only(bm, edges=cur)
        nv = [x for x in r['geom'] if isinstance(x, bmesh.types.BMVert)]
        ne = [x for x in r['geom'] if isinstance(x, bmesh.types.BMEdge) and all(v in nv for v in x.verts)]
        c = sum((v.co for v in nv), Vector()) / len(nv)
        out = Vector((c.x, c.y, 0)).normalized()
        for v in nv:                           # down along Z, hugging outward a touch so shrinkwrap finds the side of the donut
            v.co.z -= L
            v.co += out * 0.004
        if i == 0:
            for v in nv:                       # thin neck under the edge (gravity sucks the middle thin)
                v.co = c - Vector((0, 0, L)) + out * 0.004 + (v.co - c + Vector((0, 0, L)) - out * 0.004) * 0.8
        if i == len(segs) - 1:
            for v in nv:                       # bottom piece wider than the neck ("globule")
                v.co = c - Vector((0, 0, L)) + out * 0.004 + (v.co - c + Vector((0, 0, L)) - out * 0.004) * 1.5
        cur = ne
    tips.append(sum((v.co for v in nv), Vector()) / len(nv))
check('P3 8 drips extruded from edge pairs', len(tips) == 8)
bm.to_mesh(icing.data); bm.free()

# modifiers, in the order he ends with (75:10): Shrinkwrap, Solidify, Subdivision
sw = icing.modifiers.new('Shrinkwrap', 'SHRINKWRAP'); sw.target = donut; sw.wrap_method = 'NEAREST_SURFACEPOINT'
so = icing.modifiers.new('Solidify', 'SOLIDIFY'); so.thickness = 0.01; so.offset = 1.0; so.edge_crease_inner = 1.0
su = icing.modifiers.new('Subdivision', 'SUBSURF'); su.levels = 2; su.render_levels = 2
check('P3 stack order Shrinkwrap > Solidify > Subdivision', [m.type for m in icing.modifiers] == ['SHRINKWRAP', 'SOLIDIFY', 'SUBSURF'])
bpy.context.view_layer.update()
render(os.path.join(OUT, 'p3_icing_modifiers.png'), (0.0, -0.62, 0.20), (0, 0, 0.05), lens=50)

# 84:21-85:52 apply top to bottom (Shrinkwrap first, else its snapping is lost), then Solidify, then Subdivision (Ctrl+A)
for name in ('Shrinkwrap', 'Solidify', 'Subdivision'):
    apply_mod(icing, name)
nv = len(icing.data.vertices)
check('P3 all applied; vertex count in his range (16,128 at 88:50)', not icing.modifiers and 12000 < nv < 22000, nv)

# 86:22-88:54 Sculpting workspace, Inflate/Deflate on the drip heads and along the edge (gravity stalls fluid there).
# Headless rebuild: inflate = push verts along their own normal with brush falloff (what the brush does per dab).
from mathutils.bvhtree import BVHTree
dtree = BVHTree.FromObject(donut, bpy.context.evaluated_depsgraph_get())
tips = [dtree.find_nearest(t)[0] for t in tips]          # the shrinkwrap moved them onto the donut surface
bm = bmesh.new(); bm.from_mesh(icing.data); bm.normal_update()
brush_r = 0.011
moved = 0
for v in bm.verts:
    s = 0.0
    for t in tips:
        s = max(s, smooth_fall((v.co - t).length, brush_r))
    if s > 0:
        v.co += v.normal * 0.0025 * s; moved += 1
bm.to_mesh(icing.data); bm.free()
check('P3 drip heads inflated', moved > 50, moved)
select(icing); bpy.ops.object.shade_smooth()
h = mesh_health(icing)
check('P3 icing has no loose/wire/degenerate geometry', h['loose'] == 0 and h['wire'] == 0 and h['degenerate'] == 0, h)

# gap check: icing must sit on the donut (no floating, no deep z-fighting): sample icing verts vs donut surface distance
from mathutils.bvhtree import BVHTree
dg = bpy.context.evaluated_depsgraph_get()
tree = BVHTree.FromObject(donut, dg)
inner = [v.co for v in icing.data.vertices]
dists = sorted(tree.find_nearest(p)[3] for p in inner)
check('P3 icing hugs the donut (closest layer within 1 mm)', dists[0] < 0.001, f'min {dists[0]:.5f} median {dists[len(dists)//2]:.4f}')

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'p3_icing.blend'))
mug.hide_render = True
render(os.path.join(OUT, 'p3_icing_side.png'), (0.0, -0.62, 0.15), (0, 0, 0.05), lens=50)
render(os.path.join(OUT, 'p3_icing_top.png'), (0.3, -0.42, 0.5), (0, 0, 0.05), lens=50)
mug.hide_render = False
save_results('p3')
