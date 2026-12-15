"""Headless test for wheels.py.
blender -b --factory-startup --python test_wheels.py -- [outdir]
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import wheels  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "C:/Users/Eriol/AppData/Local/Temp/claude/s/229717714980/scratchpad/cuda/parts_out"
os.makedirs(OUT, exist_ok=True)

for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob)


def mat(name, col, metal=0.0, rough=0.5):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF") or next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    return m


M = {
    "paint": mat("paint", (0.6, 0.3, 0.05)),
    "black": mat("black", (0.02, 0.02, 0.02), rough=0.6),
    "chrome": mat("chrome", (0.9, 0.9, 0.92), 1.0, 0.15),
    "glass": mat("glass", (0.1, 0.12, 0.15), rough=0.05),
    "lamp": mat("lamp", (0.95, 0.95, 0.9)),
    "red": mat("red", (0.7, 0.02, 0.02)),
    "amber": mat("amber", (0.9, 0.45, 0.02)),
    "rubber": mat("rubber", (0.025, 0.025, 0.025), rough=0.85),
    "rim": mat("rim", (0.55, 0.56, 0.58), 0.8, 0.35),
    "white": mat("white", (0.9, 0.9, 0.9)),
    "dark": mat("dark", (0.03, 0.03, 0.035), rough=0.7),
}

coll = bpy.data.collections.new("Wheels")
bpy.context.scene.collection.children.link(coll)
objs = wheels.build(M, coll)
dg = bpy.context.evaluated_depsgraph_get()

# ---------------- checks ----------------
ok = True
report = []
per_wheel = {}
for ob in objs:
    me = ob.data
    mw = ob.matrix_world
    ws = [mw @ v.co for v in me.vertices]
    tris = sum(len(p.vertices) - 2 for p in me.polygons)
    tag = ob.name.split("_")[1]
    per_wheel[tag] = per_wheel.get(tag, 0) + tris
    xs = [abs(w.x) for w in ws]
    line = f"{ob.name}: verts={len(ws)} tris={tris} |x|=[{min(xs):.4f},{max(xs):.4f}] z=[{min(w.z for w in ws):.4f},{max(w.z for w in ws):.4f}]"
    if min(xs) < 0.68 - 1e-6 or max(xs) > 0.92 + 1e-6:
        ok = False
        line += "  FAIL x-range"
    if ob.name.startswith("Tyre"):
        mz = min(w.z for w in ws)
        if abs(mz) > 0.002:
            ok = False
            line += "  FAIL minz"
        # outward normals: signed volume must be positive
        bm = bmesh.new()
        bm.from_mesh(me)
        vol = bm.calc_volume(signed=True)
        nm = sum(1 for e in bm.edges if not e.is_manifold)
        bm.free()
        line += f" vol={vol:.5f} nonmanifold_edges={nm}"
        if vol <= 0 or nm:
            ok = False
            line += "  FAIL solid"
    else:
        # outer face direction: mean normal x of chrome cap faces
        side = 1 if ob.location.x > 0 else -1
        nx = sum(p.normal.x * p.area for p in me.polygons if p.center.x * side > 0.105)
        line += f" outward_nx={nx * side:+.5f}"
        if nx * side <= 0:
            ok = False
            line += "  FAIL facing"
    report.append(line)

# rim/tyre bead match (no gap): every tyre bead vertex has a rim vertex at the same spot
for tag in wheels.WHEELS:
    ty, rm = bpy.data.objects["Tyre_" + tag], bpy.data.objects["Rim_" + tag]
    rimv = [rm.matrix_world @ v.co for v in rm.data.vertices]
    bead = [ty.matrix_world @ v.co for v in ty.data.vertices
            if abs((v.co.y ** 2 + v.co.z ** 2) ** 0.5 - wheels.BEAD_R) < 1e-5]
    worst = max(min((b - r).length for r in rimv) for b in bead)
    report.append(f"bead {tag}: {len(bead)} bead verts, worst rim distance {worst * 1000:.4f} mm")
    if worst > 1e-5:
        ok = False
for tag, t in per_wheel.items():
    report.append(f"wheel {tag}: {t} tris {'OK' if t < 900 else 'FAIL'}")
    ok &= t < 900
report.append("ALL CHECKS " + ("PASS" if ok else "FAIL"))
txt = "\n".join(report)
print(txt)
with open(os.path.join(OUT, "wheels_checks.txt"), "w") as f:
    f.write(txt + "\n")

# ---------------- scene ----------------
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.view_settings.view_transform = "AgX"
sc.render.resolution_x, sc.render.resolution_y = 1000, 800
sc.render.film_transparent = False
w = bpy.data.worlds.new("w")
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs[0].default_value = (0.55, 0.6, 0.68, 1)
bg.inputs[1].default_value = 0.35
sc.world = w

bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
bpy.context.object.data.materials.append(mat("ground", (0.35, 0.35, 0.33), rough=0.9))

sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
sun.data.energy = 2.2
sun.rotation_euler = (math.radians(50), math.radians(15), math.radians(60))
sc.collection.objects.link(sun)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "AREA"))
fill.data.energy = 120
fill.data.size = 3
fill.location = (3, -2, 1.5)
sc.collection.objects.link(fill)
fill.rotation_euler = (Vector((0, 0, 0.3)) - fill.location).to_track_quat("-Z", "Y").to_euler()

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
sc.collection.objects.link(cam)
sc.camera = cam


def shoot(name, loc, target, lens=50, ortho=None):
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if ortho:
        cam.data.type = "ORTHO"
        cam.data.ortho_scale = ortho
    else:
        cam.data.type = "PERSP"
        cam.data.lens = lens
    sc.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    print("rendered", sc.render.filepath)


fr = Vector(wheels.WHEELS["FR"])
shoot("wheels_side_FR.png", fr + Vector((2.5, 0, 0.0)), fr, lens=85)
shoot("wheels_34_FR.png", fr + Vector((1.6, -1.4, 0.55)), fr, lens=60)
shoot("wheels_front.png", (0, -8, 1.0), (0, -1.4, 0.35), ortho=2.2)
shoot("wheels_all_34.png", (4.5, -4.0, 2.2), (0, 0, 0.3), lens=40)
