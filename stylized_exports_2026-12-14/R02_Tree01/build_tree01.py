# R02 - stylized low-poly tree ("Leaf9" + "Trunk52", Trees #1 in CATALOG.md).
# Rebuilt by hand from measurements of the reference, not imported.
#
# What the reference taught me:
#   - Canopy = a UV sphere with 8 segments x 6 rings (42 points, 80 tris), stretched to
#     11.4 x 10.3 x 18.7 studs and every point nudged by hand so no two facets match.
#     Sits from 12.6 to 31.3 studs up, off-centre over the trunk.
#   - Trunk = a 4-sided post in two sections (3 rings): 1.2 studs wide at the ground,
#     0.8 at the bend (12 up, kinked 1 stud sideways), 0.5 at the top (25.5 up), capped.
#   - Both are flat-shaded. Colour comes from the part Color (Kd) times a greyscale texture,
#     exactly like Studio: leaves green 0.17/0.51/0.11, trunk tan 0.29/0.19/0.11.
#   - Leaf texture: 128x2048 sheet in four 512 px sections of 64 px cells: light raised
#     squares, X grooves, dark squares, light/dark checker; on a 0.50 ground, with a bevel normal map. UVs ~0.117 per stud with
#     Smart-UV-style islands, so the squares squash into the thin stripes you see in Studio.
#   - Trunk texture: 256x256 white with ~35 lens-shaped bark dashes; UVs are one front
#     projection (u from x, v from height, 0.032 per stud), so the dashes run across the trunk.
#
# blender --background --factory-startup --python build_tree01.py
import bpy, bmesh, os, sys, math
import numpy as np
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
import roblox_mtl

OUT = os.path.join(HERE, "rebuild")
os.makedirs(OUT, exist_ok=True)

CANOPY_PTS = [(3.2, -0.65, 13.64), (4.4, 2.76, 15.52), (4.32, -0.06, 16.03), (5.18, 1.75, 21.94), (5.69, -1.81, 22.09),
              (4.95, -3.1, 16.05), (5.3, -0.32, 27.93), (4.15, 3.01, 27.66), (3.33, 3.83, 20.76), (3.48, -3.67, 22.33),
              (3.59, -2.49, 25.01), (1.87, -3.87, 27.16), (1.98, -0.52, 30.25), (-1.96, -3.34, 31.25), (-3.58, -0.42, 31.34),
              (-0.03, 0.56, 30.55), (2.57, 1.63, 28.36), (-0.73, 3.06, 29.58), (-4.31, 3.02, 27.65), (-3.96, -3.07, 14.39),
              (-1.06, -4.98, 15.04), (-3.44, -4.95, 22.89), (0.51, -4.45, 17.92), (1.69, -2.42, 13.48), (-1.84, -5.14, 26.84),
              (0.52, -4.32, 21.96), (-5.18, -0.36, 27.16), (-3.44, -2.94, 25.66), (-5.69, -2.07, 21.73), (-5.42, 0.21, 14.61),
              (-2.61, 3.95, 22.2), (-2.64, 5.14, 25.77), (-4.96, 1.67, 21.11), (-3.59, 2.5, 16.93), (0.28, -0.52, 12.6),
              (0.82, 2.39, 13.41), (2.03, 4.6, 16.17), (-2.52, 1.82, 13.11), (-1.55, -1.5, 12.89), (0.03, 4.4, 21.55),
              (-1.28, 3.98, 16.29), (1.93, 3.66, 26.0)]
CANOPY_FACES = [(0, 1, 2), (2, 1, 3), (2, 3, 4), (5, 2, 4), (4, 3, 6), (0, 2, 5), (3, 7, 6), (3, 8, 7), (3, 1, 8), (9, 10, 11),
                (11, 10, 12), (13, 11, 12), (14, 13, 15), (16, 17, 15), (17, 18, 14), (17, 14, 15), (13, 12, 15), (12, 16, 15),
                (12, 6, 16), (6, 7, 16), (19, 20, 21), (22, 5, 9), (23, 5, 22), (9, 5, 4), (9, 4, 10), (4, 6, 10), (10, 6, 12),
                (24, 11, 13), (25, 9, 11), (25, 11, 24), (21, 25, 24), (22, 9, 25), (21, 20, 25), (20, 22, 25), (23, 22, 20),
                (26, 27, 14), (28, 27, 26), (14, 27, 13), (28, 21, 27), (27, 24, 13), (21, 24, 27), (19, 21, 28), (29, 19, 28),
                (30, 18, 31), (30, 32, 18), (33, 32, 30), (33, 29, 32), (32, 29, 28), (32, 28, 26), (32, 26, 18), (18, 26, 14),
                (34, 35, 0), (0, 35, 1), (35, 36, 1), (23, 0, 5), (34, 0, 23), (34, 37, 35), (37, 34, 38), (29, 37, 38),
                (29, 38, 19), (38, 20, 19), (38, 23, 20), (34, 23, 38), (1, 36, 8), (39, 30, 31), (39, 40, 30), (36, 40, 39),
                (36, 39, 8), (8, 39, 41), (8, 41, 7), (39, 31, 41), (41, 31, 17), (16, 41, 17), (7, 41, 16), (31, 18, 17),
                (35, 37, 40), (35, 40, 36), (37, 33, 40), (40, 33, 30), (33, 37, 29)]
TRUNK_PTS = [(0.65, 0.34, 25.52), (0.3, 0.2, 25.56), (0.79, -0.01, 25.52), (0.44, -0.14, 25.56),       # top ring
             (-0.06, 0.41, 0.06), (1.11, -0.1, 0.0), (0.27, -0.43, 0.01), (0.78, 0.73, 0.05),          # ground ring
             (-1.1, -0.17, 12.04), (-0.88, -0.74, 12.04), (-0.31, -0.51, 12.05), (-0.54, 0.06, 12.05)]  # bend ring
TRUNK_FACES = [(0, 1, 2), (2, 1, 3), (4, 5, 6), (5, 4, 7), (8, 6, 9), (6, 8, 4), (9, 3, 8), (1, 8, 3), (3, 10, 2), (10, 3, 9),
               (6, 10, 9), (10, 6, 5), (4, 8, 11), (11, 7, 4), (8, 1, 11), (0, 11, 1), (2, 11, 0), (11, 2, 10), (10, 5, 11),
               (5, 7, 11)]

LEAF_KD = (0.170138, 0.511398, 0.108711, 1)
TRUNK_KD = (0.288816, 0.186989, 0.108711, 1)
LEAF_KS = (0.0106753, 0.0320877, 0.00682109)   # Studio export: almost no highlight
TRUNK_KS = (0.114394, 0.0740621, 0.0430581)
LEAF_UV_PER_STUD = 0.125
TRUNK_UV_PER_STUD = 0.0316


# ---------- textures ----------
def leaf_tile():
    """128x2048 sheet, measured off the export: four 512 px sections of 64 px cells.
    A light raised squares | B X-shaped grooves (corner to near-centre) | C dark squares | D light/dark checker."""
    yy, xx = np.mgrid[0:64, 0:64] + 0.5
    q = np.maximum(np.abs(np.stack([xx - 32, yy - 32])) - (15 - 5), 0)
    d = np.sqrt((q ** 2).sum(0)) - 5                             # px from the square's edge, minus = inside
    light = np.interp(d, [-3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5], [0.54, 0.52, 0.42, 0.42, 0.45, 0.48, 0.50])
    dark = np.interp(d, [-7, -5.5, -4.5, -3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5],
                     [0.38, 0.35, 0.34, 0.33, 0.32, 0.36, 0.41, 0.45, 0.48, 0.50])
    sq_h = np.clip(-d / 3.0, 0, 1)                               # raised plateau, 3 px bevel

    # X block: 128x128, a capsule from each corner towards the centre, stopping short of it
    by, bx = np.mgrid[0:128, 0:128] + 0.5
    dist = np.full((128, 128), 99.0)
    for (ax, ay), (cx, cy) in (((6, 6), (55, 55)), ((122, 6), (73, 55)), ((6, 122), (55, 73)), ((122, 122), (73, 73))):
        vx, vy = cx - ax, cy - ay
        t = np.clip(((bx - ax) * vx + (by - ay) * vy) / (vx * vx + vy * vy), 0, 1)
        dist = np.minimum(dist, np.hypot(bx - ax - t * vx, by - ay - t * vy))
    xl = np.interp(dist, [0, 1, 2, 3, 4, 5, 6, 7], [0.18, 0.22, 0.26, 0.36, 0.43, 0.43, 0.46, 0.50])
    xh = -np.clip(1 - dist / 6.0, 0, 1)                          # sunken groove

    def cells(pattern):                                         # 8 rows x 2 cols of cells
        rows_l, rows_h = [], []
        for r in range(8):
            ls, hs = [], []
            for c in range(2):
                kind = pattern(r, c)
                ls.append(light if kind == 'L' else dark); hs.append(sq_h)
            rows_l.append(np.hstack(ls)); rows_h.append(np.hstack(hs))
        return np.vstack(rows_l), np.vstack(rows_h)

    A = cells(lambda r, c: 'L')
    B = (np.tile(xl, (4, 1)), np.tile(xh, (4, 1)))
    C = cells(lambda r, c: 'D')
    D = cells(lambda r, c: 'L' if (r + c) % 2 == 0 else 'D')
    diff = np.vstack([A[0], B[0], C[0], D[0]])
    h = np.vstack([A[1], B[1], C[1], D[1]])
    return diff, h


def bark():
    rng = np.random.default_rng(52)
    s = 256
    lum = np.ones((s, s))
    yy, xx = np.mgrid[0:s, 0:s] + 0.5
    for _ in range(46):
        y0, x0 = rng.uniform(0, s), rng.uniform(0, s)
        ln = float(np.clip(rng.lognormal(3.3, 0.55), 6, 82))
        th = rng.uniform(0.9, 1.7)
        for dx in (-s, 0, s):                                 # wrap so the tile repeats cleanly
            u = (xx - x0 - dx) / (ln / 2)
            w = th * np.sqrt(np.clip(1 - u ** 2, 0, 1))       # lens: fat middle, pointed ends
            m = np.clip(1.2 * (w - np.abs(yy - y0)) / max(th, 1e-3) + 0.25, 0, 1) * (np.abs(u) < 1)
            lum = np.minimum(lum, 1 - m * rng.uniform(0.75, 1.0))
    return np.clip(lum, 0, 1)


def normal_from_height(h, strength):
    gy, gx = np.gradient(h)
    n = np.stack([-gx * strength, gy * strength, np.ones_like(h)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return n * 0.5 + 0.5


def save_png(name, rgb, noncolor=False):
    h, w = rgb.shape[:2]
    if rgb.ndim == 2:
        rgb = np.stack([rgb] * 3, -1)
    arr = np.concatenate([rgb, np.ones((h, w, 1))], -1)[::-1]       # Blender rows run bottom-up
    im = bpy.data.images.new(name, w, h, alpha=True)
    if noncolor:
        im.colorspace_settings.name = 'Non-Color'
    im.pixels.foreach_set(arr.astype(np.float32).ravel())
    im.filepath_raw = os.path.join(OUT, name + ".png")
    im.file_format = 'PNG'
    im.save()
    return im


def material(name, kd, diff, nmap=None, nstrength=1.0):
    m = bpy.data.materials.new(name)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = kd                 # the part Color, as Studio stores it
    b.inputs["Roughness"].default_value = 1.0            # Ns 0 in the export
    b.inputs["Specular IOR Level"].default_value = 0.05
    t = nt.nodes.new('ShaderNodeTexImage'); t.image = diff
    nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
    if nmap:
        tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = nmap
        nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = nstrength
        nt.links.new(tn.outputs['Color'], nm.inputs['Color'])
        nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m


# ---------- meshes ----------
def mesh(name, pts, faces):
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in pts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def leaf_uvs(bm):
    """Smart-UV-style: faces grouped by facing direction, each group projected flat."""
    uv = bm.loops.layers.uv.new("UVMap")
    axes = [Vector(a) for a in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    offs = {i: ((i * 0.37) % 1, (i * 0.61) % 1) for i in range(6)}
    for f in bm.faces:
        k = max(range(6), key=lambda i: f.normal.dot(axes[i]))
        a = axes[k]
        t = (a.cross(Vector((0, 0, 1))) if abs(a.z) < 0.5 else Vector((1, 0, 0))).normalized()
        b = a.cross(t)
        for l in f.loops:
            p = l.vert.co
            l[uv].uv = (p.dot(t) * LEAF_UV_PER_STUD + offs[k][0], p.dot(b) * LEAF_UV_PER_STUD + offs[k][1])


def trunk_uvs(bm):
    """One front projection, like Project From View in the front viewport."""
    uv = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        for l in f.loops:
            p = l.vert.co
            l[uv].uv = (0.61 - p.x * 0.0356, 0.105 + p.z * TRUNK_UV_PER_STUD)


def obj_from(bm, name, mat):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = False
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def build():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    ld, lh = leaf_tile()
    leaf_mat = material("M_Tree01_Leaf", LEAF_KD, save_png("T_Tree01_Leaf_diff", ld),
                        save_png("T_Tree01_Leaf_nmap", normal_from_height(lh, 6.0), noncolor=True))
    trunk_mat = material("M_Tree01_Trunk", TRUNK_KD, save_png("T_Tree01_Trunk_diff", bark()))

    bm = mesh("SM_Tree01_Leaf", CANOPY_PTS, CANOPY_FACES); leaf_uvs(bm)
    leaf = obj_from(bm, "SM_Tree01_Leaf", leaf_mat)
    bm = mesh("SM_Tree01_Trunk", TRUNK_PTS, TRUNK_FACES); trunk_uvs(bm)
    trunk = obj_from(bm, "SM_Tree01_Trunk", trunk_mat)

    # OBJ first (texture wired straight in, Kd carries the colour, like Studio's own export)
    bpy.ops.wm.obj_export(filepath=os.path.join(OUT, "SM_Tree01.obj"), export_materials=True,
                          path_mode='RELATIVE', forward_axis='NEGATIVE_Z', up_axis='Y')
    roblox_mtl.write_kd(os.path.join(OUT, "SM_Tree01.mtl"), {"M_Tree01_Leaf": LEAF_KD, "M_Tree01_Trunk": TRUNK_KD},
                         {"M_Tree01_Leaf": LEAF_KS, "M_Tree01_Trunk": TRUNK_KS})
    roblox_mtl.fix_materials()                               # then show it the Studio way in the .blend
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "R02_Tree01.blend"))
    print("BUILT leaf", len(leaf.data.polygons), "trunk", len(trunk.data.polygons))


if __name__ == "__main__":
    build()
