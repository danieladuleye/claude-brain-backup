# R01 - stylized flat rock ("stylizedrock68" from the 70 Stylized Rocks pack in Daniel's showcase export).
# Rebuilt by hand from measurements of the reference, not imported.
#
# What the reference taught me:
#   - 19 points, 34 flat-shaded tris. Two rings: a low rim (8 points, 0.07-0.42 studs up)
#     and a raised top (10 points, 0.69-1.22 up) that leans one way, plus one pivot point
#     in the middle of the underside that the bottom fans round.
#   - Mostly convex, but two top facets fold in a little, so it's hand-placed, not a hull.
#   - Texture is a 32x32 light-grey speckle (2x2 clusters, faint blue/beige tints),
#     Roblox samples it bilinearly (soft speckle). The normal map is the same speckle.
#   - The whole 70 Stylized Rocks pack shares this one texture (rock70's).
#   - Texture is the raw speckle (mean 0.84); Roblox multiplies the part's Color 0.94 on top,
#     so set MeshPart.Color to 240,240,240 in Studio rather than baking it in.
#   - Units are studs. 1 Blender unit = 1 stud, so it drops back into Studio at the same size.
#
# blender --background --factory-startup --python build_rock68.py

import bpy, bmesh, os, math, random
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "rebuild")
os.makedirs(OUT, exist_ok=True)

# measured off the reference (studs, Z up, origin at the middle of the footprint on the ground)
RIM = {   # low outer ring
    0: (-0.72, 2.60, 0.42), 4: (2.41, 2.15, 0.37), 12: (2.88, 1.64, 0.32), 14: (3.00, -0.73, 0.08),
    13: (1.64, -2.81, 0.07), 15: (-2.65, -2.27, 0.11), 17: (-3.00, 0.41, 0.30), 16: (-2.52, 2.00, 0.42),
}
TOP = {   # raised, faceted top
    1: (-2.09, 2.81, 0.93), 3: (-1.70, 2.47, 1.22), 2: (2.58, 1.71, 0.85), 5: (2.67, 1.84, 0.69),
    11: (2.85, -0.61, 0.99), 10: (1.67, -2.52, 0.71), 9: (-1.34, -2.28, 1.08), 6: (-2.88, -2.23, 0.69),
    7: (-2.58, -1.12, 0.94), 8: (-2.80, 0.18, 0.85),
}
PIVOT = {18: (0.0, -0.10, 0.0)}

# faces read off the reference wireframe, wound outward
FACES = [
    (0, 1, 2), (1, 3, 2), (4, 2, 5), (4, 0, 2), (6, 7, 8), (8, 3, 1), (7, 6, 9), (9, 10, 11), (11, 2, 3),
    (8, 7, 9), (11, 3, 8), (11, 8, 9), (4, 5, 12), (11, 13, 14), (11, 10, 13), (2, 11, 14), (2, 12, 5),
    (2, 14, 12), (15, 13, 6), (10, 9, 6), (13, 10, 6), (16, 1, 0), (13, 17, 18), (13, 18, 14), (18, 17, 0),
    (18, 0, 14), (4, 14, 0), (4, 12, 14), (17, 16, 0), (13, 15, 17), (17, 15, 6), (6, 8, 17), (16, 17, 1),
    (17, 8, 1),
]

TEX_PX = 32
UV_PER_STUD = 0.072  # reference shows ~14 texels across the 6-stud top: 2.3 texels per stud


def speckle(seed, size=TEX_PX):
    """Light stone speckle: 2x2 clusters over single-pixel grain, slight cool/warm tint."""
    rng = np.random.default_rng(seed)
    big = rng.normal(0, 1, (size // 4, size // 4)).repeat(4, 0).repeat(4, 1)
    coarse = rng.normal(0, 1, (size // 2, size // 2)).repeat(2, 0).repeat(2, 1)
    fine = rng.normal(0, 1, (size, size))
    lum = 0.835 + 0.035 * big + 0.03 * coarse + 0.015 * fine
    hi = rng.random((size, size)) < 0.05          # the odd near-white flake
    lum = np.where(hi, 0.99, lum)
    tint = rng.normal(0, 1, (size, size))
    r = lum - 0.012 * np.clip(tint, -2, 2)
    g = lum
    b = lum + 0.02 * np.clip(tint, -2, 2)
    img = np.clip(np.stack([r, g, b, np.ones_like(lum)], -1), 0, 1)
    return img, lum


def to_image(name, arr, noncolor=False):
    h, w = arr.shape[:2]
    im = bpy.data.images.new(name, w, h, alpha=True)
    if noncolor:   # set before the pixels, switching it afterwards wipes the buffer
        im.colorspace_settings.name = 'Non-Color'
    im.pixels.foreach_set(arr.astype(np.float32).ravel())
    im.filepath_raw = os.path.join(OUT, name + ".png")
    im.file_format = 'PNG'
    im.save()
    return im


def normal_from_height(h, strength=2.5):
    gy, gx = np.gradient(h)
    n = np.stack([-gx * strength, -gy * strength, np.ones_like(h)], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return np.concatenate([n * 0.5 + 0.5, np.ones(h.shape + (1,))], -1)


def build():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    pts = {**RIM, **TOP, **PIVOT}
    bm = bmesh.new()
    vmap = {i: bm.verts.new(p) for i, p in sorted(pts.items())}
    for f in FACES:
        bm.faces.new([vmap[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    # UVs like the reference: the upward facets share one top-down projection, so the
    # speckle runs on across them; the steep rim faces get their own plane each.
    uv = bm.loops.layers.uv.new("UVMap")
    rng = random.Random(68)
    for f in bm.faces:
        n = f.normal
        if n.z > 0.5:
            for l in f.loops:
                p = l.vert.co
                l[uv].uv = (p.x * UV_PER_STUD + 0.31, p.y * UV_PER_STUD + 0.47)
            continue
        t = (n.cross((0, 0, 1)) if abs(n.z) < 0.95 else n.cross((0, 1, 0))).normalized()
        b = n.cross(t)
        o = (rng.random(), rng.random())
        for l in f.loops:
            p = l.vert.co
            l[uv].uv = (p.dot(t) * UV_PER_STUD + o[0], p.dot(b) * UV_PER_STUD + o[1])

    me = bpy.data.meshes.new("SM_StylizedRock68")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("SM_StylizedRock68", me)
    bpy.context.scene.collection.objects.link(ob)

    col, lum = speckle(68)
    d = to_image("T_StylizedRock68_diff", col)
    n = to_image("T_StylizedRock68_nmap", normal_from_height(lum), noncolor=True)

    m = bpy.data.materials.new("M_StylizedRock68")
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Roughness"].default_value = 0.85
    td = nt.nodes.new('ShaderNodeTexImage'); td.image = d; td.interpolation = 'Linear'   # Roblox filters textures bilinearly
    tn = nt.nodes.new('ShaderNodeTexImage'); tn.image = n; tn.interpolation = 'Linear'
    nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 0.6
    nt.links.new(td.outputs['Color'], bsdf.inputs['Base Color'])   # straight in, so the OBJ/FBX exporters write it
    nt.links.new(tn.outputs['Color'], nm.inputs['Color'])
    nt.links.new(nm.outputs['Normal'], bsdf.inputs['Normal'])
    me.materials.append(m)

    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "R01_StylizedRock68.blend"))
    bpy.ops.wm.obj_export(filepath=os.path.join(OUT, "SM_StylizedRock68.obj"), export_materials=True,
                          path_mode='RELATIVE', forward_axis='NEGATIVE_Z', up_axis='Y')
    print("BUILT faces", len(me.polygons), "verts", len(me.vertices))


if __name__ == "__main__":
    build()
