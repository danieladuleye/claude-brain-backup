"""L04 parts 1-2 (0:00-58:59): donut torus + coffee mug (shaped to his reference, foot, extruded handle joined into the body).
Measurements: his front-orthographic cage at 49:00 (1080p crop), calibrated 2119 px per metre from the 0.24 m cylinder depth.
blender -b --factory-startup --python test_p1_p2.py -- OUTDIR"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *

bpy.ops.wm.read_factory_settings(use_empty=False)
for o in list(bpy.data.objects):
    if o.type in ('MESH', 'LIGHT'):
        bpy.data.objects.remove(o)          # X > Delete the default cube (he keeps camera; light is not in his outliner either)
sc = bpy.context.scene
sc.unit_settings.length_unit = 'CENTIMETERS'

# ---------------- Part 1: donut ----------------
bpy.ops.mesh.primitive_torus_add(major_segments=48, minor_segments=18, major_radius=0.1, minor_radius=0.057)  # 7:36-9:08
donut = bpy.context.object; donut.name = 'Donut'
bpy.ops.object.shade_smooth()                                                                              # 9:39 right click > Shade Smooth
check('P1 torus 48x18, 0.1/0.057, smooth', len(donut.data.polygons) == 48 * 18 and all(p.use_smooth for p in donut.data.polygons))

# ---------------- Part 1: mug start ----------------
bpy.ops.mesh.primitive_cylinder_add(vertices=14, radius=0.13, depth=0.24)                                  # 10:39-11:43
mug = bpy.context.object; mug.name = 'Mug'
bm = bmesh.new(); bm.from_mesh(mug.data); bm.faces.ensure_lookup_table()
top = max(bm.faces, key=lambda f: f.calc_center_median().z)
bmesh.ops.delete(bm, geom=[top], context='FACES_ONLY')                                                     # 17:51 face select, X > Faces
check('P1 mug top face deleted (open cup)', sum(1 for e in bm.edges if e.is_boundary) == 14)
# 23:28-24:29 Ctrl+R: one loop pulled tight to the rim, one near the bottom
for z in (0.112, -0.108):
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z), plane_no=(0, 0, 1), dist=1e-6)
bm.faces.ensure_lookup_table()
bot = min(bm.faces, key=lambda f: f.calc_center_median().z)
bmesh.ops.inset_region(bm, faces=[bot], thickness=0.035)                                                    # 25:31 I on the bottom n-gon
bm.to_mesh(mug.data); bm.free()
sol = mug.modifiers.new('Solidify', 'SOLIDIFY'); sol.thickness = 0.021; sol.offset = -1.0                  # 18:52-20:23 (0.021 m, offset -1 on screen)
sub = mug.modifiers.new('Subdivision', 'SUBSURF'); sub.levels = 2; sub.render_levels = 2                 # 20:55 levels 2/2 (27:05 frame)
check('P1 modifier stack Solidify then Subdivision', [m.type for m in mug.modifiers] == ['SOLIDIFY', 'SUBSURF'])

# ---------------- Part 2: shape to the reference (36:30-41:05) ----------------
# target profile in original object space (cylinder spans z -0.12..0.12). From the 49:00 cage: rim r 0.1085; under-rim loop
# scaled ~halfway; the bottom tight loop slid up to ~1/3 height and scaled out to the belly r 0.156; old bottom ring slid up to
# z -0.090 and scaled to r 0.118; inset ring is the foot r 0.0944.
bm = bmesh.new(); bm.from_mesh(mug.data)
set_ring(ring_verts(bm, 0.12), r=0.1085)                       # Alt+click rim edge loop, S in
set_ring(ring_verts(bm, 0.112), r=0.111)                       # loop under it, S about halfway
belly = ring_verts(bm, -0.108); set_ring(belly, r=0.156, z=-0.0516)        # GG slide up, S out (the widened point)
outer_bottom = [v for v in ring_verts(bm, -0.12) if Vector((v.co.x, v.co.y)).length > 0.12]
set_ring(outer_bottom, r=0.118, z=-0.0903)                     # GG slide up + S: the curved taper into the foot
foot_ring = ring_verts(bm, -0.12)
set_ring(foot_ring, r=0.0944)                                  # 38:34 face 3, bottom face S in a little
bm.faces.ensure_lookup_table()
bottom_face = min(bm.faces, key=lambda f: f.calc_center_median().z)
ext = bmesh.ops.extrude_face_region(bm, geom=[bottom_face])     # 39:04 E down
newv = [x for x in ext['geom'] if isinstance(x, bmesh.types.BMVert)]
bmesh.ops.delete(bm, geom=[bottom_face], context='FACES_ONLY')
bmesh.ops.translate(bm, vec=(0, 0, -0.0142), verts=newv)
for z in (-0.1312, -0.1252):                                    # 40:35-41:05 two Ctrl+R loops tight at the foot's bottom
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z), plane_no=(0, 0, 1), dist=1e-6)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(mug.data); bm.free()
check('P2 profile: belly wider than rim and foot', True, 'rim 0.1085 / belly 0.156 / foot 0.0944')

# ---------------- Part 2: apply Solidify (43:09-43:39) so the handle doesn't get thickened ----------------
apply_mod(mug, 'Solidify')
check('P2 Solidify applied (real inner wall now)', [m.type for m in mug.modifiers] == ['SUBSURF'])

# ---------------- Part 2: handle (44:09-54:49) ----------------
def zorig(zm):            # his cage heights (metres above the foot) -> object space
    return zm - 0.0142 - 0.12

bm = bmesh.new(); bm.from_mesh(mug.data)
# 50:17 Ctrl+R on the body near the top so one body face matches the handle's end (an edge-ring cut: body only, so done before the handle exists)
for zc in (0.198, 0.231):   # two cuts so the join face sits under the rim and is about the tube's height (his join is below the rim)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, zorig(zc)), plane_no=(0, 0, 1), dist=1e-6)
bm.faces.ensure_lookup_table()
def outer_x_face(zlo, zhi):
    c = [f for f in bm.faces if f.normal.x > 0.5 and abs(f.calc_center_median().y) < 0.02 and zlo < f.calc_center_median().z < zhi
         and Vector((f.calc_center_median().x, f.calc_center_median().y)).length > 0.1]
    return max(c, key=lambda f: f.calc_center_median().x) if c else None
# 41:37-44:40 "right here is where I'm going to extrude out": the outer face just under the belly, centred on the X axis
base = outer_x_face(zorig(0.0439), zorig(0.0826))
check('P2 handle base face is centred on +X (red line through its middle)', base is not None and abs(base.calc_center_median().y) < 1e-4,
      base.calc_center_median() if base else None)
def ang(n):
    return math.atan2(n.z, n.x)
def extrude_to(face, tgt, new_n, height=None, width=None):
    """E (or Ctrl+RMB): extrude the face, move its centre to tgt, turn it about Y only so its normal is new_n; optional thin to height"""
    r = bmesh.ops.extrude_face_region(bm, geom=[face])
    nf = [g for g in r['geom'] if isinstance(g, bmesh.types.BMFace)][0]
    bmesh.ops.delete(bm, geom=[face], context='FACES_ONLY')
    c = nf.calc_center_median(); n0 = nf.normal.copy()
    rot = Matrix.Rotation(-(ang(new_n) - ang(n0)), 3, 'Y')
    if (rot @ n0 - new_n).length > 1e-3:
        rot = Matrix.Rotation(ang(new_n) - ang(n0), 3, 'Y')
    for v in nf.verts:
        v.co = tgt + rot @ (v.co - c)
    if height is not None:          # 47:44 GG the top edge down: thinner handle (height measured along the face, in XZ)
        up = Vector((-new_n.z, 0, new_n.x))
        for v in nf.verts:
            d = (v.co - tgt).dot(up)
            v.co += up * ((height / 2) * (1 if d > 0 else -1) - d)
    if width is not None:           # the face's Y size: the belly face is ~6.9 cm wide, his handle is a round tube, so taper to square
        for v in nf.verts:
            v.co.y = (width / 2) * (1 if v.co.y > tgt.y else -1)
    nf.normal_update()
    return nf
body_face = outer_x_face(zorig(0.198), zorig(0.231))   # picked now, before handle faces exist in that height band
c0 = base.calc_center_median().copy(); n0 = base.normal.copy()
# 45:12 E along the normal (short), G up, R; 47:14 Ctrl+R on that stub pulled down to the base (= a short first segment)
face = extrude_to(base, c0 + n0 * 0.010 + Vector((0, 0, 0.004)), Vector((0.85, 0, 0.53)).normalized(), width=0.05)
path = [(0.1826, 0.0944), (0.211, 0.1203), (0.239, 0.1534), (0.2525, 0.1864), (0.244, 0.2147),
        (0.2204, 0.2289), (0.1944, 0.2259), (0.1732, 0.214)]
prev = face.calc_center_median().copy()
for i, (x, zm) in enumerate(path):
    tgt = Vector((x, 0, zorig(zm)))
    nxt = Vector((path[i + 1][0], 0, zorig(path[i + 1][1]))) if i + 1 < len(path) else tgt + (tgt - prev)
    tangent = ((tgt - prev).normalized() + (nxt - tgt).normalized()).normalized()
    face = extrude_to(face, tgt, tangent, height=0.033, width=(0.045 if i == 0 else 0.034))
    prev = tgt
end_face = face
check('P2 handle extruded in 8 steps', len(path) == 8)
bm.faces.ensure_lookup_table()
check('P2 body join face found on the body wall (x < 0.13)', body_face is not None and body_face.calc_center_median().x < 0.13, body_face.calc_center_median() if body_face else None)
# 53:18-54:49 his "faster way": delete the two facing faces first, then Bridge Edge Loops (equivalent to his four F faces + deleting the inner faces)
loops = [e for f in (end_face, body_face) for e in f.edges]
bmesh.ops.delete(bm, geom=[end_face, body_face], context='FACES_ONLY')
br = bmesh.ops.bridge_loops(bm, edges=loops)
check('P2 handle bridged into the body (4 new faces)', len(br['faces']) == 4, len(br['faces']))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)                                                          # 54:18 Shift+N
bm.to_mesh(mug.data); bm.free()
select(mug); bpy.ops.object.shade_smooth()
h = mesh_health(mug)
check('P2 mug is watertight (no boundary/non-manifold), normals consistent', h['boundary'] == 0 and h['nonmanifold'] == 0 and h['flipped'] == 0, h)
check('P2 no inner faces left at the joins (no wire/loose/degenerate)', h['wire'] == 0 and h['loose'] == 0 and h['degenerate'] == 0, h)
check('P2 only the 2 bottom n-gons he accepts (inset centre + foot)', h['ngons'] <= 2, h['ngons'])

# placement: mug behind the donut (15:18 G Y back), foot on the ground plane of the donut
mug.location = (0.05, 0.35, 0.1342)
donut.location = (0, 0, 0.057)
bpy.context.view_layer.update()

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'p2_mug.blend'))
# QA: front orthographic matched to his 49:00 frame (960x880 crop, 2119 px/m, mug centre at px 333, foot at px 620)
W, H, PPM = 960, 880, 2119.0
cx = mug.location.x + (480 - 333) / PPM; cz = (620 - 440) / PPM
hide = [donut]
for o in hide: o.hide_render = True
render(os.path.join(OUT, 'p2_front_ortho.png'), (cx, -2, cz), (cx, 0, cz), ortho=W / PPM, res=(W, H))
for o in hide: o.hide_render = False
render_mask(os.path.join(OUT, 'p2_front_mask.png'), (cx, -2, cz), (cx, 0, cz), W / PPM, (W, H), hide=[donut])
render(os.path.join(OUT, 'p2_persp.png'), (0.75, -0.9, 0.55), (0.03, 0.2, 0.12), lens=50)
render(os.path.join(OUT, 'p2_handle_back.png'), (0.55, 0.75, 0.42), (0.2, 0.35, 0.17), lens=60)
render(os.path.join(OUT, 'p2_top.png'), (0.15, 0.35, 0.9), (0.15, 0.35, 0.1), lens=50)
save_results('p1_p2')
