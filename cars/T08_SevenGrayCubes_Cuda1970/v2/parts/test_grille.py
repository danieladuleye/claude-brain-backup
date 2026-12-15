"""Headless test for grille.py.

blender -b --factory-startup --python test_grille.py -- [out_dir]
Builds the part on a stand-in body block, checks bounds, renders front ortho
and a 3/4 close-up with EEVEE + AgX.
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib
import grille
importlib.reload(grille)

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "C:/Users/Eriol/AppData/Local/Temp/claude/s/229717714980/scratchpad/cuda/parts_out"
os.makedirs(OUT, exist_ok=True)

# --- clean scene ---------------------------------------------------------------
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
scene = bpy.context.scene


def mat(name, col, metal=0.0, rough=0.5, emit=None):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*col, 1)
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = 0.12
    return m


M = {
    "paint": mat("paint", (0.55, 0.02, 0.02), 0.0, 0.35),
    "black": mat("black", (0.01, 0.01, 0.01), 0.0, 0.6),
    "chrome": mat("chrome", (0.9, 0.9, 0.92), 1.0, 0.12),
    "glass": mat("glass", (0.1, 0.12, 0.14), 0.0, 0.05),
    "lamp": mat("lamp", (0.75, 0.78, 0.8), 0.0, 0.05, emit=(0.95, 0.93, 0.85)),
    "red": mat("red", (0.6, 0.0, 0.0)),
    "amber": mat("amber", (0.9, 0.45, 0.0)),
    "rubber": mat("rubber", (0.02, 0.02, 0.02), 0.0, 0.9),
    "rim": mat("rim", (0.6, 0.6, 0.6), 1.0, 0.3),
    "white": mat("white", (0.9, 0.9, 0.9)),
    "dark": mat("dark", (0.05, 0.05, 0.05)),
}

coll = bpy.data.collections.new("Grille_Test")
scene.collection.children.link(coll)

# --- stand-in body block with recessed opening --------------------------------
YF, YB, YR = -2.215, -1.8, -2.175
BX, BZ0, BZ1 = 0.9, 0.3, 0.9
OX, OZ0, OZ1 = 0.84, 0.585, 0.785
bm = bmesh.new()


def V(x, y, z):
    return bm.verts.new((x, y, z))


def F(vs, mi=0):
    bm.faces.new(vs).material_index = mi


# front face as a frame of quads around the opening (outer grid 4x4 points)
xs, zs = [-BX, -OX, OX, BX], [BZ0, OZ0, OZ1, BZ1]
g = [[V(x, YF, z) for x in xs] for z in zs]
for i in range(3):
    for j in range(3):
        if i == 1 and j == 1:
            continue  # the hole
        F([g[i][j], g[i][j + 1], g[i + 1][j + 1], g[i + 1][j]])
# recess walls (paint) from front face to back plane
r = [V(-OX, YR, OZ0), V(OX, YR, OZ0), V(OX, YR, OZ1), V(-OX, YR, OZ1)]
h = [g[1][1], g[1][2], g[2][2], g[2][1]]
for k in range(4):
    a, b = h[k], h[(k + 1) % 4]
    c, d = r[(k + 1) % 4], r[k]
    F([b, a, d, c])
F([r[0], r[1], r[2], r[3]], 1)  # black back plane, faces -y
# rest of block
c = [g[0][0], g[0][3], g[3][3], g[3][0]]
bk = [V(-BX, YB, BZ0), V(BX, YB, BZ0), V(BX, YB, BZ1), V(-BX, YB, BZ1)]
for k in range(4):
    a, b = c[k], c[(k + 1) % 4]
    F([a, bk[k], bk[(k + 1) % 4], b])
F([bk[3], bk[2], bk[1], bk[0]])
bm.normal_update()
me = bpy.data.meshes.new("Body")
bm.to_mesh(me)
bm.free()
me.materials.append(M["paint"])
me.materials.append(M["black"])
body = bpy.data.objects.new("BodyStandIn", me)
coll.objects.link(body)

# --- build part ---------------------------------------------------------------
objs = grille.build(M, coll)
names = sorted(o.name for o in objs)
assert names == ["Grille", "Headlight_L", "Headlight_R"], names

dg = bpy.context.evaluated_depsgraph_get()
total = 0
for o in objs:
    t = sum(len(p.vertices) - 2 for p in o.data.polygons)
    ng = sum(1 for p in o.data.polygons if len(p.vertices) > 4)
    total += t
    print(f"[TRIS] {o.name}: {t} tris, {len(o.data.polygons)} faces, ngons={ng}, "
          f"mats={[m.name for m in o.data.materials]}")
print(f"[TRIS] total {total}")
assert total < 2500

bad = grille.check_bounds(objs)
print("[BOUNDS]", "OK" if not bad else bad[:20])
assert not bad

# symmetry check of headlights
L, R = bpy.data.objects["Headlight_L"], bpy.data.objects["Headlight_R"]
sl = sorted((round(-v.co.x, 5), round(v.co.y, 5), round(v.co.z, 5)) for v in L.data.vertices)
sr = sorted((round(v.co.x, 5), round(v.co.y, 5), round(v.co.z, 5)) for v in R.data.vertices)
print("[SYM] headlights mirror:", sl == sr)
G = bpy.data.objects["Grille"]
gv = set((round(v.co.x, 5), round(v.co.y, 5), round(v.co.z, 5)) for v in G.data.vertices)
print("[SYM] grille mirror:", all((-x, y, z) in gv for x, y, z in gv))

# normals: every front-facing cap must face -y (check faces that are planar in y)
wrong = 0
for o in objs:
    for p in o.data.polygons:
        if p.normal.y > 0.9:
            wrong += 1
print("[NORMALS] faces pointing into the car:", wrong)

# loose parts check (each connected island must touch the back plane)
for o in objs:
    bm = bmesh.new()
    bm.from_mesh(o.data)
    seen, islands = set(), 0
    floating = 0
    for v in bm.verts:
        if v.index in seen:
            continue
        islands += 1
        stack, ymax = [v], -9
        seen.add(v.index)
        while stack:
            x = stack.pop()
            ymax = max(ymax, x.co.y)
            for e in x.link_edges:
                w = e.other_vert(x)
                if w.index not in seen:
                    seen.add(w.index)
                    stack.append(w)
        if abs(ymax - grille.Y_BACK) > 1e-6:
            floating += 1
    bm.free()
    print(f"[ISLANDS] {o.name}: {islands} islands, {floating} not touching back plane")

# --- render setup -----------------------------------------------------------
for eng in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
    try:
        scene.render.engine = eng
        break
    except TypeError:
        pass
scene.view_settings.view_transform = "AgX"
try:
    scene.view_settings.look = "AgX - Medium High Contrast"
except TypeError:
    pass
scene.render.film_transparent = False
world = bpy.data.worlds.new("W")
scene.world = world
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
# simple sky gradient so chrome has something to reflect
nt = world.node_tree
tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB")
ramp.color_ramp.elements[0].color = (0.25, 0.24, 0.22, 1)
ramp.color_ramp.elements[0].position = 0.45
ramp.color_ramp.elements[1].color = (0.7, 0.78, 0.9, 1)
ramp.color_ramp.elements[1].position = 0.6
nt.links.new(tc.outputs["Generated"], sep.inputs[0])
nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0

sun = bpy.data.objects.new("Sun", bpy.data.lights.new("Sun", "SUN"))
sun.data.energy = 2.0
sun.rotation_euler = (math.radians(55), 0, math.radians(-25))
coll.objects.link(sun)
area = bpy.data.objects.new("Key", bpy.data.lights.new("Key", "AREA"))
area.data.energy = 60
area.data.size = 2.0
area.location = (0.8, -4.0, 1.6)
area.rotation_euler = (math.radians(70), 0, math.radians(10))
coll.objects.link(area)


def look_at(ob, target):
    d = Vector(target) - ob.location
    ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
coll.objects.link(cam)
scene.camera = cam


def render(path, rx, ry):
    scene.render.resolution_x, scene.render.resolution_y = rx, ry
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    print("[RENDER]", path)


# front ortho
cam.data.type = "ORTHO"
cam.data.ortho_scale = 1.9
cam.location = (0, -6, 0.685)
cam.rotation_euler = (math.radians(90), 0, 0)
render(os.path.join(OUT, "grille_front.png"), 1600, 480)

# 3/4 close-up
cam.data.type = "PERSP"
cam.data.lens = 50
cam.location = (1.35, -3.55, 1.05)
look_at(cam, (0.45, -2.2, 0.68))
render(os.path.join(OUT, "grille_34.png"), 1280, 800)

# tight headlight close-up
cam.location = (1.05, -2.75, 0.82)
look_at(cam, (0.70, -2.2, 0.68))
render(os.path.join(OUT, "grille_headlight.png"), 1000, 700)
print("[DONE]")
