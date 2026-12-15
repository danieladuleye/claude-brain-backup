"""
Progressive replication of Enpix "Best Way To Model A Car In Blender" (fbgJKel2i0E)
Ford Mustang GT 2017 hood, built the way the video does it:
  Stage 1 (00:00-04:00): place the vertex lines on the blueprint hood edge + centre line, mirror modifier
  Stage 2 (04:00-07:30): fill the quads with F row by row, extrude to the headlight corner
  Stage 3 (07:30-09:00): loop cuts, then inset faces for the two hood vents and push them down
Units are metres. Car faces -Y, nose at y=0 here, cowl at y=1.30.
"""
import bpy
import bmesh
import math
from mathutils import Vector

ROWS = 7   # along the hood, nose -> cowl
COLS = 5   # across the half hood, centre -> edge


def hood_point(i, j):
    t = i / (ROWS - 1)          # 0 nose, 1 cowl
    s = j / (COLS - 1)          # 0 centre, 1 edge
    y = 1.30 * t
    half_w = 0.50 + 0.17 * (t ** 0.8)
    x = half_w * s
    # side profile: nose is low, hood rises to the cowl with a soft bump in the middle
    z_centre = 0.60 + 0.34 * (t ** 0.9) + 0.025 * math.sin(t * math.pi)
    # Mustang raised centre power bulge (j=0..1 ridge)
    bulge = 0.032 * max(0.0, 1.0 - (s / 0.42) ** 2) * math.sin(t * math.pi) ** 0.7
    # crown across the width, edges sit lower than the centre line
    z = z_centre + bulge - 0.055 * (s ** 2) - 0.02 * (1 - t) * (s ** 2)
    # nose rounds off toward the grille
    if t < 0.14:
        z -= (0.14 - t) * 0.38
    # headlight-corner fender wrap-down (outer edge curves down at the front corner)
    if j == COLS - 1 and t < 0.45:
        wrap = (1.0 - t / 0.45) ** 1.4
        z -= 0.055 * wrap
        x += 0.025 * wrap
    return Vector((x, y, z))


def make_mats():
    clay = bpy.data.materials.get("Hood_Clay") or bpy.data.materials.new("Hood_Clay")
    clay.use_nodes = True
    b = clay.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.78, 0.62, 0.12, 1)
    b.inputs["Roughness"].default_value = 0.35
    b.inputs["Metallic"].default_value = 0.2
    dark = bpy.data.materials.get("Hood_Vent") or bpy.data.materials.new("Hood_Vent")
    dark.use_nodes = True
    d = dark.node_tree.nodes["Principled BSDF"]
    d.inputs["Base Color"].default_value = (0.02, 0.02, 0.025, 1)
    d.inputs["Roughness"].default_value = 0.7
    return clay, dark


def build_hood(col, stage=3):
    clay, dark = make_mats()
    bm = bmesh.new()

    if stage == 1:
        # Only place the outline + centre line vertices (matching the video's first 4 minutes)
        pts_map = {}
        for i in range(ROWS):
            for j in range(COLS):
                if j in (0, COLS - 1) or i in (0, ROWS - 1):
                    pts_map[(i, j)] = bm.verts.new(hood_point(i, j))
        for j in (0, COLS - 1):
            for i in range(ROWS - 1):
                bm.edges.new((pts_map[(i, j)], pts_map[(i + 1, j)]))
        for i in (0, ROWS - 1):
            for j in range(COLS - 1):
                bm.edges.new((pts_map[(i, j)], pts_map[(i, j + 1)]))
    else:
        grid = [[bm.verts.new(hood_point(i, j)) for j in range(COLS)] for i in range(ROWS)]
        for i in range(ROWS - 1):
            for j in range(COLS - 1):
                f = bm.faces.new((grid[i][j], grid[i][j + 1], grid[i + 1][j + 1], grid[i + 1][j]))
                f.material_index = 0
        if stage >= 3:
            # vents: second column in, rows 2-4 (one long face strip, same as the video's inset)
            # faces were created row-major with (COLS-1) per row, so index them directly
            bm.faces.ensure_lookup_table()
            per_row = COLS - 1
            targets = [bm.faces[i * per_row + 1] for i in (2, 3)]
            bmesh.ops.inset_region(bm, faces=targets, thickness=0.018, depth=0.0, use_even_offset=True)
            # the original faces become the inset centre: dark colour and pushed below the surface
            for f in targets:
                f.material_index = 1
                for v in f.verts:
                    v.co.z -= 0.022
    bm.normal_update()
    if stage > 1:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    m = bpy.data.meshes.new(f"MustangHood_S{stage}")
    bm.to_mesh(m)
    bm.free()
    for p in m.polygons:
        p.use_smooth = False
    o = bpy.data.objects.new(f"MustangHood_S{stage}", m)
    o.data.materials.append(clay)
    o.data.materials.append(dark)
    col.objects.link(o)
    mod = o.modifiers.new("Mirror", 'MIRROR')
    mod.use_axis = (True, False, False)
    mod.use_clip = True
    mod.use_mirror_merge = True
    if stage == 1:
        # the video starts with bare vertices and edges, so show them as little balls and rods
        # (a mesh with no faces doesn't render). Done on both halves to match the mirror modifier.
        o.modifiers.clear()
        o.hide_render = True
        for sx in (1, -1):
            for e in m.edges:
                a = m.vertices[e.vertices[0]].co.copy(); c = m.vertices[e.vertices[1]].co.copy()
                a.x *= sx; c.x *= sx
                mid = (a + c) * 0.5
                d = c - a
                rod = bpy.data.meshes.new("rod")
                rb = bmesh.new()
                bmesh.ops.create_cube(rb, size=1.0)
                for rv in rb.verts:
                    rv.co.x *= 0.012; rv.co.y *= 0.012; rv.co.z *= d.length
                rb.to_mesh(rod); rb.free()
                ro = bpy.data.objects.new("rod", rod)
                ro.location = mid
                ro.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
                ro.data.materials.append(clay)
                col.objects.link(ro)
            for v in m.vertices:
                sp = bpy.data.meshes.new("dot")
                sb = bmesh.new()
                bmesh.ops.create_icosphere(sb, subdivisions=1, radius=0.02)
                sb.to_mesh(sp); sb.free()
                so = bpy.data.objects.new("dot", sp)
                so.location = Vector((v.co.x * sx, v.co.y, v.co.z))
                so.data.materials.append(dark)
                col.objects.link(so)
    return o
