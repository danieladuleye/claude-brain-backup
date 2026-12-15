"""Headless test for tail.py.

blender -b --factory-startup --python test_tail.py -- [out_dir]
Builds a stand-in body block with the recessed tail opening, runs tail.build,
checks bounds/tri counts/normals, renders an ortho rear view and a 3/4 close-up.
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tail  # noqa: E402

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
OUT = argv[0] if argv else 'C:/Users/Eriol/AppData/Local/Temp/claude/s/229717714980/scratchpad/cuda/parts_out'
os.makedirs(OUT, exist_ok=True)

for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob)
scn = bpy.context.scene
coll = scn.collection


def mat(name, col, metal=0.0, rough=0.5, emit=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    b.inputs['Base Color'].default_value = (*col, 1)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = 0.6
    return m


M = {
    'paint': mat('paint', (0.33, 0.45, 0.36), 0, 0.35),
    'black': mat('black', (0.01, 0.01, 0.01), 0, 0.6),
    'chrome': mat('chrome', (0.62, 0.63, 0.66), 1.0, 0.22),
    'glass': mat('glass', (0.05, 0.07, 0.08), 0, 0.05),
    'lamp': mat('lamp', (0.9, 0.9, 0.85), 0, 0.2),
    'red': mat('red', (0.55, 0.02, 0.02), 0, 0.15, emit=(0.4, 0.0, 0.0)),
    'amber': mat('amber', (0.8, 0.4, 0.02), 0, 0.2),
    'rubber': mat('rubber', (0.02, 0.02, 0.02), 0, 0.9),
    'rim': mat('rim', (0.6, 0.6, 0.6), 1.0, 0.3),
    'white': mat('white', (0.95, 0.95, 0.93), 0, 0.4, emit=(0.5, 0.5, 0.5)),
    'dark': mat('dark', (0.05, 0.05, 0.05), 0, 0.5),
}

# ---- stand-in body: box with the recessed opening, black back face ------
bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1.0)
for v in bm.verts:
    v.co = Vector((v.co.x * 1.90, 2.2425 + v.co.y * 0.485, 0.625 + v.co.z * 0.65))
me = bpy.data.meshes.new('Body')
bm.to_mesh(me)
bm.free()
body = bpy.data.objects.new('Body', me)
coll.objects.link(body)
me.materials.append(M['paint'])
me.materials.append(M['black'])
cut_me = bpy.data.meshes.new('Cut')
bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1.0)
for v in bm.verts:
    v.co = Vector((v.co.x * 1.80, 2.4725 + v.co.y * 0.035, 0.665 + v.co.z * 0.22))
bm.to_mesh(cut_me)
bm.free()
cut = bpy.data.objects.new('Cut', cut_me)
coll.objects.link(cut)
mod = body.modifiers.new('cut', 'BOOLEAN')
mod.operation = 'DIFFERENCE'
mod.object = cut
mod.solver = 'EXACT'
bpy.context.view_layer.objects.active = body
bpy.ops.object.modifier_apply(modifier='cut')
bpy.data.objects.remove(cut)
for p in body.data.polygons:
    c = p.center
    if abs(c.y - 2.455) < 1e-4 and p.normal.y > 0.9:
        p.material_index = 1

# ---- build the part --------------------------------------------------------
objs = tail.build(M, coll)

# ---- checks ---------------------------------------------------------------
EPS = 1e-6
ok = True
total = 0
print('=== TAIL CHECKS ===')
for ob in objs:
    me = ob.data
    me.calc_loop_triangles()
    tris = len(me.loop_triangles)
    total += tris
    ws = [ob.matrix_world @ v.co for v in me.vertices]
    xs, ys, zs = [w.x for w in ws], [w.y for w in ws], [w.z for w in ws]
    bx = (min(xs), max(xs), min(ys), max(ys), min(zs), max(zs))
    inside = (bx[0] >= -0.90 - EPS and bx[1] <= 0.90 + EPS and bx[2] >= 2.455 - EPS
              and bx[3] <= 2.482 + EPS and bx[4] >= 0.555 - EPS and bx[5] <= 0.775 + EPS)
    seated = abs(bx[2] - 2.455) < EPS
    ngons = sum(1 for p in me.polygons if len(p.vertices) > 4)
    # outward normals: for a closed box set, the -Y (back) faces sit at y=2.455
    back_bad = sum(1 for p in me.polygons
                   if abs(p.center.y - 2.455) < EPS and p.normal.y > -0.99)
    ok &= inside and seated and ngons == 0 and back_bad == 0
    print(f'{ob.name:12s} tris={tris:4d} x[{bx[0]:+.3f},{bx[1]:+.3f}] '
          f'y[{bx[2]:.4f},{bx[3]:.4f}] z[{bx[4]:.3f},{bx[5]:.3f}] '
          f'inside={inside} seated={seated} ngons={ngons} back_normal_bad={back_bad} '
          f'mats={[m.name for m in me.materials]}')
# mirror symmetry of the taillights
L = sorted((round(-v.co.x, 6), round(v.co.y, 6), round(v.co.z, 6))
           for v in bpy.data.objects['Taillight_L'].data.vertices)
R = sorted((round(v.co.x, 6), round(v.co.y, 6), round(v.co.z, 6))
           for v in bpy.data.objects['Taillight_R'].data.vertices)
sym = L == R
ok &= sym and total < 1500
print(f'TOTAL tris={total} (<1500: {total < 1500})  taillights mirror-symmetric={sym}')
print('ALL CHECKS', 'PASS' if ok else 'FAIL')

# ---- render -------------------------------------------------------------
for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try:
        scn.render.engine = eng
        break
    except TypeError:
        pass
scn.view_settings.view_transform = 'AgX'
scn.render.resolution_x, scn.render.resolution_y = 1400, 600
w = bpy.data.worlds.new('W')
w.use_nodes = True
w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.55, 0.57, 0.6, 1)
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
scn.world = w
sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN'))
sun.data.energy = 3.0
sun.rotation_euler = (math.radians(-60), math.radians(20), math.radians(160))
coll.objects.link(sun)

cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam'))
coll.objects.link(cam)
scn.camera = cam


def look(cam, loc, target):
    cam.location = loc
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()


cam.data.type = 'ORTHO'
cam.data.ortho_scale = 2.0
look(cam, (0, 6.0, 0.665), (0, 0, 0.665))
scn.render.filepath = os.path.join(OUT, 'tail_rear_ortho.png')
bpy.ops.render.render(write_still=True)

cam.data.type = 'PERSP'
cam.data.lens = 50
scn.render.resolution_x, scn.render.resolution_y = 1200, 800
look(cam, (-1.55, 3.85, 1.05), (-0.45, 2.47, 0.66))
scn.render.filepath = os.path.join(OUT, 'tail_34_closeup.png')
bpy.ops.render.render(write_still=True)
print('RENDERS', OUT)
