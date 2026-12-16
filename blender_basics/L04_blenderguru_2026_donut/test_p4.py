"""L04 part 4 (1:30:13-2:03:46): the plate, Lattice Deform Selected (new in 5.0) for a lumpy donut, EEVEE + ray tracing,
first materials (Principled BSDF, subsurface), the table plane. Loads out/p3_icing.blend.
Values from his frames: Circle r 0.2 / 32 verts (90:55); plate Solidify 0.01 offset 1 (98:25); lattice resolution 4x4x3 (103:50);
icing roughness 0.311 (114:50); subsurface weight 1, radius 1/1/1 (118:30); camera display size 0.24 (119:05)."""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, 'p3_icing.blend'))
random.seed(11)
sc = bpy.context.scene
donut = bpy.data.objects['Donut']; icing = bpy.data.objects['Icing']; mug = bpy.data.objects['Mug']

# ---------------- plate (90:15-98:28) ----------------
bpy.ops.mesh.primitive_circle_add(vertices=32, radius=0.2, fill_type='NGON')
plate = bpy.context.object; plate.name = 'Plate'
bm = bmesh.new(); bm.from_mesh(plate.data)
bm.faces.ensure_lookup_table(); f = bm.faces[0]
r = bmesh.ops.extrude_face_region(bm, geom=[f])                      # E (along the normal = up)
top = [g for g in r['geom'] if isinstance(g, bmesh.types.BMFace)][0]
bmesh.ops.translate(bm, vec=(0, 0, 0.018), verts=top.verts)
ring = list(top.verts)
bmesh.ops.delete(bm, geom=[top], context='FACES_ONLY')                # X > Only the top face (it intersects)
def ring_extrude(verts, dz=0.0, scale=1.0):
    edges = [e for e in bm.edges if all(v in verts for v in e.verts)]
    r = bmesh.ops.extrude_edge_only(bm, edges=edges)
    nv = [x for x in r['geom'] if isinstance(x, bmesh.types.BMVert)]
    for v in nv:
        v.co.x *= scale; v.co.y *= scale; v.co.z += dz
    return nv
for v in ring:                                                        # Alt+click the loop, S out: slanted wall
    v.co.x *= 1.3; v.co.y *= 1.3
rim = ring_extrude(ring, 0.0, 1.13)                                   # E, right-click cancels the move, S out: flat rim
lip = ring_extrude(rim, 0.006, 1.0)                                   # E Z up: the little lip
bm.verts.ensure_lookup_table()
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)               # M > By Distance (his fix for a cancelled extrude)
bm.faces.ensure_lookup_table()
mid = min(bm.faces, key=lambda f: abs(f.calc_center_median().z) + f.calc_center_median().xy.length)
bmesh.ops.inset_region(bm, faces=[mid], thickness=0.17)               # inset far in: the subdivision pinch hides under the donut
for z in (0.004,):                                                    # Ctrl+R pulled toward the floor edge to sharpen it
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z), plane_no=(0, 0, 1), dist=1e-6)
bm.to_mesh(plate.data); bm.free()
so = plate.modifiers.new('Solidify', 'SOLIDIFY'); so.thickness = 0.01; so.offset = 1.0   # Solidify first, then subdiv
su = plate.modifiers.new('Subdivision', 'SUBSURF'); su.levels = 2; su.render_levels = 2
select(plate); bpy.ops.object.shade_smooth()
h = mesh_health(plate)
check('P4 plate: one open surface (single rim boundary), no doubles/loose', h['loose'] == 0 and h['wire'] == 0 and h['nonmanifold'] == 0, h)
check('P4 plate stack Solidify > Subdivision', [m.type for m in plate.modifiers] == ['SOLIDIFY', 'SUBSURF'])

# measured, not guessed: plate's lowest evaluated point 0.5 mm above the table (no coplanar z-fighting), then raycast the plate
# floor under the donut ring and drop donut + icing so the donut's lowest point rests on it
from mathutils.bvhtree import BVHTree
def ev_minz(o):
    dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg); m = e.to_mesh()
    z = min((e.matrix_world @ v.co).z for v in m.vertices); e.to_mesh_clear(); return z
bpy.context.view_layer.update()
plate.location.z += 0.0005 - ev_minz(plate)
bpy.context.view_layer.update()
ptree = BVHTree.FromObject(plate, bpy.context.evaluated_depsgraph_get())
hit = ptree.ray_cast(Vector((0.157, 0, 1)) - plate.location * 0 , Vector((0, 0, -1)))
floor_z = hit[0].z
dz = floor_z - ev_minz(donut)
for o in (donut, icing):
    o.location.z += dz
bpy.context.view_layer.update()

# ---------------- lattice deform selected (98:58-105:34) ----------------
for x in bpy.context.selected_objects: x.select_set(False)
donut.select_set(True); icing.select_set(True); bpy.context.view_layer.objects.active = donut
try:
    bpy.ops.object.lattice_add_to_selected()
    lat = bpy.context.object if bpy.context.object.type == 'LATTICE' else [o for o in bpy.data.objects if o.type == 'LATTICE'][0]
    how = 'operator'
except Exception as e:                                                 # fallback: same result by hand
    bb = [donut.matrix_world @ Vector(c) for c in donut.bound_box]
    lo = Vector((min(p.x for p in bb), min(p.y for p in bb), min(p.z for p in bb))); hi = Vector((max(p.x for p in bb), max(p.y for p in bb), max(p.z for p in bb)))
    lat = bpy.data.objects.new('Lattice', bpy.data.lattices.new('Lattice')); sc.collection.objects.link(lat)
    lat.location = (lo + hi) / 2; lat.scale = (hi - lo) * 1.02
    for o in (donut, icing):
        m = o.modifiers.new('Lattice', 'LATTICE'); m.object = lat
    how = f'manual ({e.__class__.__name__})'
check('P4 lattice added over donut + icing', lat is not None and all(any(m.type == 'LATTICE' for m in o.modifiers) for o in (donut, icing)), how)
lat.data.points_u, lat.data.points_v, lat.data.points_w = 4, 4, 3           # resolution 4/4/3: a middle row in W
pts = lat.data.points
for p in pts:
    u, v, w = p.co.x, p.co.y, p.co.z                                     # local -0.5..0.5
    if abs(w) < 1e-6:                                                    # middle row scaled in: fried-donut waist (less puffy)
        p.co_deform.x *= 0.93; p.co_deform.y *= 0.93
    else:                                                                # a few raised puffy spots top and bottom
        p.co_deform.z += random.uniform(-0.04, 0.08) * (1 if w > 0 else -0.5)
bpy.context.view_layer.update()
for o in (donut, icing):                                                 # apply on both, delete the lattice
    select(o); bpy.ops.object.modifier_apply(modifier=[m.name for m in o.modifiers if m.type == 'LATTICE'][0])
bpy.data.objects.remove(lat)
check('P4 lattice applied to both and deleted', not any(o.type == 'LATTICE' for o in bpy.data.objects) and not donut.modifiers and not icing.modifiers)

# ---------------- render setup (106:04-113:14) ----------------
sc.render.engine = 'BLENDER_EEVEE'
sc.eevee.use_raytracing = True                                       # 110:42: off by default, he says always turn it on
check('P4 EEVEE with ray tracing on', sc.render.engine == 'BLENDER_EEVEE' and sc.eevee.use_raytracing)
if 'Light' not in bpy.data.objects:                                 # the default point light he keeps (I removed it in part 1 by mistake)
    L = bpy.data.objects.new('Light', bpy.data.lights.new('Light', 'POINT')); sc.collection.objects.link(L)
    L.location = (4.0762, 1.0055, 5.9039); L.data.energy = 1000
cam = sc.camera
cam.data.display_size = 0.24                                         # viewport display only
mug.location = (0.47, 0.16, 0.1342)
cam.location = (0.22, -1.45, 0.86)
cam.rotation_euler = (Vector((0.22, 0.08, 0.03)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.lens = 50

# ---------------- materials (113:45-119:18) ----------------
def principled(name, color, rough, sss=0.0, sss_scale=0.05):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1); b.inputs['Roughness'].default_value = rough
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss              # 0 or 1, not in between (his rule)
        b.inputs['Subsurface Radius'].default_value = (1, 1, 1)        # default 1/0.2/0.1 is red, for skin; food = white
        b.inputs['Subsurface Scale'].default_value = sss_scale
    return m
def srgb(c):
    return tuple(((x / 255) / 12.92) if x / 255 <= 0.04045 else (((x / 255) + 0.055) / 1.055) ** 2.4 for x in c)
icing.data.materials.clear(); icing.data.materials.append(principled('Icing', srgb((232, 142, 214)), 0.311, sss=1.0, sss_scale=0.02))
donut.data.materials.clear(); donut.data.materials.append(principled('Donut', srgb((196, 140, 86)), 0.5, sss=1.0, sss_scale=0.05))
mug.data.materials.clear(); mug.data.materials.append(principled('Mug', srgb((14, 14, 14)), 0.08))          # never 100 % black
plate.data.materials.clear(); plate.data.materials.append(principled('Plate', srgb((235, 235, 235)), 0.3))
check('P4 materials: icing pink glossy w/ subsurface, near-black mug', icing.active_material.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value == 1.0)

# ---------------- table (119:48-120:53) ----------------
bpy.ops.mesh.primitive_plane_add(size=2.6, location=(0.2, 0.3, 0)); table = bpy.context.object; table.name = 'Table'
table.data.materials.append(principled('Table', srgb((200, 200, 200)), 0.6))
dg = bpy.context.evaluated_depsgraph_get(); pe = plate.evaluated_get(dg)
pmin = min((pe.matrix_world @ v.co).z for v in pe.to_mesh().vertices); pe.to_mesh_clear()
check('P4 table under the plate with a gap (no coplanar z-fighting)', 0 < pmin - table.location.z < 0.002, f'gap {pmin - table.location.z:.5f}')

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'p4_materials.blend'))
sc.eevee.taa_render_samples = 64
sc.render.engine = 'BLENDER_EEVEE'
old = sc.camera
sc.render.resolution_x, sc.render.resolution_y = 960, 540
sc.render.filepath = os.path.join(OUT, 'p4_render_eevee.png'); bpy.ops.render.render(write_still=True)
check('P4 EEVEE render written', os.path.exists(sc.render.filepath))
save_results('p4')
