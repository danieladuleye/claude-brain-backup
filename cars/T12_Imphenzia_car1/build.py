"""Imphenzia '10 cars in 10 minutes' car 1, followed in the tutorial's own order (0:52 -> 4:00), measured from 1920x1080 frames.
Scale: the tutorial's own Add Duplicate readout (wheel move 2.501 m = 454 px) -> 181.5 px/m in the side view, 120.5 px/m in the front/top views.
Axes: length X (front at -X), width Y, height Z, ground z=0, centred.  blender -b --python build.py -- out.blend
"""
import bpy, bmesh, math, sys
from mathutils import Vector

OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else 'car1.blend'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
col = bpy.data.collections.new('CAR'); sc.collection.children.link(col)

# ---- measured numbers (metres) ----
BL, BW = 4.0, 2.02            # body slab length, width
BZ0, BZ1 = 0.31, 1.00         # slab bottom / top above ground
CB0, CB1 = -0.64, 1.13        # cabin base x (front, rear)
CT0, CT1 = -0.34, 0.78        # cabin top x
CTOP = 2.164                  # cabin top height
CWT = 1.20                    # cabin top width
WX, WR, WZ = 1.25, 0.41, 0.39  # wheel x offset, radius (10-gon, flat on top), centre height
WY0, WY1 = 0.64, 1.01         # tyre inner/outer y
AR = 0.50                     # arch cutter radius

PAL = {'body': (0.28, 0.42, 0.16), 'glass': (0.35, 0.60, 0.82), 'bumper': (0.55, 0.55, 0.57), 'plate': (0.92, 0.92, 0.92),
       'head': (0.95, 0.80, 0.12), 'ind': (0.95, 0.45, 0.08), 'mirror': (0.28, 0.42, 0.16), 'handle': (0.62, 0.62, 0.64),
       'tyre': (0.04, 0.04, 0.045), 'rim': (0.55, 0.55, 0.58), 'spoke': (0.06, 0.06, 0.07)}
MATS = {}
for k, c in PAL.items():
    m = bpy.data.materials.new(k); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = 0.85
    m.diffuse_color = (*c, 1); MATS[k] = m


def mk(name, bm, mats):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for k in mats: me.materials.append(MATS[k])
    ob = bpy.data.objects.new(name, me); col.objects.link(ob); return ob


def box(bm, x0, x1, y0, y1, z0, z1):
    vs = [bm.verts.new((x, y, z)) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]
    for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 2, 6, 4), (1, 5, 7, 3), (0, 4, 5, 1), (2, 3, 7, 6)):
        bm.faces.new([vs[i] for i in f])


def sym_boxes(name, mat, specs):
    """specs: (x0,x1,y0,y1,z0,z1) on the +Y side; mirrored to -Y like the tutorial's Mirror modifier (clipping + merge 0.001)."""
    bm = bmesh.new()
    for s in specs:
        if s[2] == 0:
            box(bm, s[0], s[1], -s[3], s[3], s[4], s[5])
        else:
            box(bm, s[0], s[1], s[2], s[3], s[4], s[5])
            box(bm, s[0], s[1], -s[3], -s[2], s[4], s[5])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mk(name, bm, [mat])


# ---- 0:52 cube -> scaled to a long slab (X), 0:59 raised into place ----
bm = bmesh.new(); box(bm, -BL / 2, BL / 2, -BW / 2, BW / 2, BZ0, BZ1)
# 1:03 Edge > Subdivide with cuts at the cabin base, then slide: bisect the slab at both cabin-base planes
for px in (CB0, CB1):
    g = bm.verts[:] + bm.edges[:] + bm.faces[:]
    bmesh.ops.bisect_plane(bm, geom=g, plane_co=(px, 0, 0), plane_no=(1, 0, 0), dist=1e-5)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
# select the middle top face, E extrude up, scale in -> trapezoid cabin
top = [f for f in bm.faces if f.normal.z > 0.9 and CB0 + 0.01 < f.calc_center_median().x < CB1 - 0.01][0]
r = bmesh.ops.extrude_face_region(bm, geom=[top])
nv = [e for e in r['geom'] if isinstance(e, bmesh.types.BMVert)]
bmesh.ops.delete(bm, geom=[top], context='FACES_ONLY')
for v in nv:
    xs = CT0 if v.co.x < (CB0 + CB1) / 2 else CT1
    v.co = Vector((xs, math.copysign(CWT / 2, v.co.y), CTOP))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
body = mk('Body', bm, ['body', 'glass'])
body.data.update()

# ---- 1:14 wheel-house cutters: 10-gon cylinders (R Y 90), duplicated to the other axle/side, then Boolean difference (1:31) ----
cb = bmesh.new()
for sx in (-WX, WX):
    for sy in (1, -1):
        bmesh.ops.create_cone(cb, cap_ends=True, segments=10, radius1=AR, radius2=AR, depth=0.62 + 0.40,
                              matrix=__import__('mathutils').Matrix.Translation((sx, sy * (0.66 + 0.51), WZ)) @
                              __import__('mathutils').Matrix.Rotation(math.radians(90), 4, 'X') @
                              __import__('mathutils').Matrix.Rotation(math.radians(18), 4, 'Z'))
cut = mk('Cutter', cb, ['body']); sc.collection.objects  # not rendered
bpy.context.view_layer.objects.active = body
for o in bpy.context.selected_objects: o.select_set(False)
body.select_set(True)
md = body.modifiers.new('Arches', 'BOOLEAN'); md.operation = 'DIFFERENCE'; md.object = cut; md.solver = 'EXACT'
bpy.ops.object.modifier_apply(modifier='Arches')
bpy.data.objects.remove(cut)

# window insets (2:40): inset + push in the cabin faces, tag glass
bm = bmesh.new(); bm.from_mesh(body.data); bm.faces.ensure_lookup_table()
cab = [f for f in bm.faces if f.calc_center_median().z > BZ1 + 0.05 and f.normal.z < 0.7 and f.material_index == 0]
res = bmesh.ops.inset_individual(bm, faces=cab, thickness=0.11, depth=-0.03, use_even_offset=True)
for f in cab:
    f.material_index = 1
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(body.data); bm.free()
# body shading: smooth + marked flat (hard-surface: everything flat)
for p in body.data.polygons: p.use_smooth = False

# ---- 1:51 bumpers, lights, plate, mirrors, handle ----
BX = BL / 2
bump = sym_boxes('Bumpers', 'bumper', [(-BX - 0.03, -BX + 0.09, 0.0, 1.08, 0.25, 0.40), (BX - 0.09, BX + 0.03, 0.0, 1.08, 0.25, 0.40)])
heads = sym_boxes('Lights', 'head', [(-BX - 0.015, -BX + 0.02, 0.77, 0.94, 0.80, 0.98), (BX - 0.02, BX + 0.015, 0.77, 0.94, 0.80, 0.98)])
inds = sym_boxes('Indicators', 'ind', [(-BX - 0.03, -BX + 0.09, 0.95, 1.00, 0.78, 0.96), (BX - 0.09, BX + 0.03, 0.95, 1.00, 0.78, 0.96)])
bm = bmesh.new()
for sx in (-1, 1):
    box(bm, sx * (BX + 0.015) - 0.02, sx * (BX + 0.015) + 0.02, -0.28, 0.28, 0.48, 0.65)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
plate = mk('Plates', bm, ['plate'])
mir = sym_boxes('Mirrors', 'mirror', [(-0.79, -0.59, 0.93, 1.29, 1.03, 1.16)])
hand = sym_boxes('Handles', 'handle', [(-0.07, 0.19, 1.00, 1.04, 0.70, 0.77)])
# the body shell is slightly narrower than the mirrors' root: mirrors are sunk 0.08 into the body side so they touch it
# ---- 3:12 wheels: 10-gon cylinder, inset ring (tyre), hub, wedges ----
def wheel(name, cx, sy):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=WR, radius2=WR, depth=WY1 - WY0,
                          matrix=__import__('mathutils').Matrix.Rotation(math.radians(90), 4, 'X') @ __import__('mathutils').Matrix.Rotation(math.radians(18), 4, 'Z'))
    for v in bm.verts:
        v.co = Vector((v.co.x + cx, v.co.y * 1.0 + sy * (WY0 + WY1) / 2, v.co.z + WZ))
    outer = [f for f in bm.faces if len(f.verts) == 10 and f.normal.y * sy > 0.9][0]
    outer.normal_update()
    r = bmesh.ops.inset_region(bm, faces=[outer], thickness=0.10, depth=0.0, use_even_offset=True)
    inner = [f for f in r['faces']][0] if r['faces'] else outer
    # rim sunk in (E extrude in)
    r2 = bmesh.ops.extrude_discrete_faces(bm, faces=[outer])
    for f in r2['faces']:
        for v in f.verts: v.co.y -= sy * 0.06
        f.material_index = 1
    # wedges: poke the rim face -> 10 triangles, alternate rim/spoke colours
    rf = r2['faces'][0]
    pk = bmesh.ops.poke(bm, faces=[rf], offset=0.0)
    cv = [v for v in bm.verts if abs(v.co.x - cx) < 1e-6 and abs(v.co.z - WZ) < 1e-6 and abs(v.co.y - (sy * (WY0 + WY1) / 2 + sy * ((WY1 - WY0) / 2 - 0.06))) < 1e-4]
    for v in cv: v.co.y += sy * 0.03
    tris = list(cv[0].link_faces) if cv else []
    for i, f in enumerate(tris):
        f.material_index = 1 if i % 2 == 0 else 2
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mk(name, bm, ['tyre', 'rim', 'spoke'])


wheels = [wheel(f'Wheel_{n}', x, s) for n, (x, s) in enumerate(((-WX, 1), (-WX, -1), (WX, 1), (WX, -1)))]
# UVs: smart project every part (colour comes from the per-role materials, so the unwrap only has to be valid)
for o in col.objects:
    for x in bpy.context.selected_objects: x.select_set(False)
    bpy.context.view_layer.objects.active = o; o.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(66), island_margin=0.02)
    bpy.ops.object.mode_set(mode='OBJECT')
# ---- ground at z=0 and origin at the base centre ----
for o in col.objects:
    o.select_set(False)
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=OUT)
tot = sum(len(o.data.polygons) for o in col.objects)
import mathutils
pts = [o.matrix_world @ Vector(c) for o in col.objects for c in o.bound_box]
print('BUILT', OUT, 'objs', len(col.objects), 'faces', tot,
      'dims', [round(max(p[i] for p in pts) - min(p[i] for p in pts), 3) for i in range(3)],
      'zmin', round(min(p.z for p in pts), 3))
