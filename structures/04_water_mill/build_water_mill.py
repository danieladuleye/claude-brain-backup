import bpy
import bmesh
import math
import os
import numpy as np
from mathutils import Vector

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\structures\04_water_mill"
os.makedirs(OUT_DIR, exist_ok=True)

VERSION = os.environ.get("BUILD_VERSION", "v1")


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def setup_cycles_optix(samples=64, res_x=960, res_y=540):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    for backend in ("OPTIX", "CUDA", "NONE"):
        try:
            prefs.compute_device_type = backend
            prefs.get_devices()
            if any(d.type != "CPU" for d in prefs.devices) or backend == "NONE":
                for d in prefs.devices:
                    d.use = True
                break
        except Exception:
            continue
    scene.cycles.device = "GPU" if prefs.compute_device_type != "NONE" else "CPU"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"


def make_packed_image(name, width, height, rgba_array):
    img = bpy.data.images.new(name, width=width, height=height, alpha=True)
    flat = np.clip(rgba_array, 0.0, 1.0).astype(np.float32).ravel()
    img.pixels.foreach_set(flat)
    img.pack()
    return img


def generate_textures():
    rng = np.random.default_rng(204)
    W, H = 512, 512
    yy, xx = np.mgrid[0:H, 0:W]
    u = xx / W
    v = yy / H

    # 1. Weathered mill timber
    grain = np.sin(u * 2.0 * np.pi * 7.0 + np.sin(v * 2.0 * np.pi * 2.0) * 1.4) * 0.5 + 0.5
    fine = rng.normal(0, 0.03, (H, W))
    wt = np.clip(0.55 * grain + 0.30 + fine, 0.1, 1.0)
    timber = np.zeros((H, W, 4), dtype=np.float32)
    timber[..., 0] = 0.23 + 0.20 * wt
    timber[..., 1] = 0.13 + 0.12 * wt
    timber[..., 2] = 0.06 + 0.06 * wt
    timber[..., 3] = 1.0

    # 2. Warm terracotta-cream plaster (seamless)
    p_low = np.sin(u * 2.0 * np.pi * 2.0) * np.cos(v * 2.0 * np.pi * 2.0) * 0.12
    pt = np.clip(0.76 + p_low + rng.normal(0, 0.03, (H, W)), 0.2, 1.0)
    plaster = np.zeros((H, W, 4), dtype=np.float32)
    plaster[..., 0] = 0.78 * pt
    plaster[..., 1] = 0.52 * pt
    plaster[..., 2] = 0.36 * pt
    plaster[..., 3] = 1.0

    # 3. Mossy river stone masonry (seamless)
    rows, cols = 8.0, 4.0
    ri = np.floor(v * rows)
    bu = (u * cols + 0.5 * (ri % 2)) % 1.0
    bv = (v * rows) % 1.0
    mortar = ((bu < 0.06) | (bu > 0.94) | (bv < 0.08)).astype(np.float32)
    svar = 0.85 + 0.04 * ((ri * 7 + np.floor(u * cols)) % 5)
    sn = np.clip((0.48 * svar + rng.normal(0, 0.03, (H, W))) * (1.0 - 0.32 * mortar), 0.15, 0.85)
    stone = np.zeros((H, W, 4), dtype=np.float32)
    stone[..., 0] = sn * 0.88
    stone[..., 1] = sn * 0.92
    stone[..., 2] = sn * 0.86
    stone[..., 3] = 1.0

    # 4. Warm cedar/terracotta roof shingles
    st = np.clip(0.55 + 0.25 * np.sin(u * 2.0 * np.pi * 6.0) + rng.normal(0, 0.03, (H, W)), 0.2, 0.95)
    shingle = np.zeros((H, W, 4), dtype=np.float32)
    shingle[..., 0] = 0.44 * st
    shingle[..., 1] = 0.20 * st
    shingle[..., 2] = 0.12 * st
    shingle[..., 3] = 1.0

    # 5. Stylized flowing water
    rip = np.sin(v * 2.0 * np.pi * 6.0 + np.sin(u * 2.0 * np.pi * 3.0) * 1.5) * 0.5 + 0.5
    foam = np.clip((rip - 0.82) * 5.0, 0, 1)
    water = np.zeros((H, W, 4), dtype=np.float32)
    water[..., 0] = 0.12 + 0.55 * foam
    water[..., 1] = 0.48 + 0.38 * foam
    water[..., 2] = 0.72 + 0.24 * foam
    water[..., 3] = 1.0

    # 6. Grass bank (organic multi-frequency noise)
    gn = (
        0.52
        + 0.10 * np.sin(u * 2.0 * np.pi * 2.0 + v * 2.0 * np.pi * 1.0)
        + 0.07 * np.cos(v * 2.0 * np.pi * 3.0 - u * 2.0 * np.pi * 2.0)
        + rng.normal(0, 0.04, (H, W))
    )
    gt = np.clip(gn, 0.2, 0.95)
    grass = np.zeros((H, W, 4), dtype=np.float32)
    grass[..., 0] = 0.20 * gt
    grass[..., 1] = 0.42 * gt
    grass[..., 2] = 0.14 * gt
    grass[..., 3] = 1.0

    # 7. Iron & Glow
    iron_v = np.clip(0.15 + rng.normal(0, 0.015, (H, W)), 0.08, 0.25)
    iron = np.stack([iron_v, iron_v, iron_v * 1.08, np.ones_like(iron_v)], axis=-1).astype(np.float32)

    rad = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2)
    gf = np.clip(1.0 - rad * 0.7, 0.5, 1.0)
    glow = np.stack([1.0 * gf, 0.70 * gf, 0.22 * gf, np.ones_like(gf)], axis=-1).astype(np.float32)

    return {
        "timber": make_packed_image("tex_mill_timber", W, H, timber),
        "plaster": make_packed_image("tex_mill_plaster", W, H, plaster),
        "stone": make_packed_image("tex_mill_stone", W, H, stone),
        "shingle": make_packed_image("tex_mill_shingle", W, H, shingle),
        "water": make_packed_image("tex_mill_water", W, H, water),
        "grass": make_packed_image("tex_mill_grass", W, H, grass),
        "iron": make_packed_image("tex_mill_iron", W, H, iron),
        "glow": make_packed_image("tex_mill_glow", W, H, glow),
    }


def make_mat(name, image, roughness=0.68, metallic=0.0, emission_strength=0.0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = image
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    if emission_strength > 0.0:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mat


def add_box_uv(obj):
    mesh = obj.data
    if not mesh.uv_layers:
        mesh.uv_layers.new(name="UVMap")
    uv_layer = mesh.uv_layers.active.data
    for poly in mesh.polygons:
        n = poly.normal
        ax, ay, az = abs(n.x), abs(n.y), abs(n.z)
        for loop_idx in poly.loop_indices:
            v = mesh.vertices[mesh.loops[loop_idx].vertex_index].co
            if az >= ax and az >= ay:
                uv_layer[loop_idx].uv = (v.x * 0.5 + 0.5, v.y * 0.5 + 0.5)
            elif ax >= ay and ax >= az:
                uv_layer[loop_idx].uv = (v.y * 0.5 + 0.5, v.z * 0.5 + 0.5)
            else:
                uv_layer[loop_idx].uv = (v.x * 0.5 + 0.5, v.z * 0.5 + 0.5)


def add_bevel(obj, width=0.018, segments=1):
    bev = obj.modifiers.new("Bevel", "BEVEL")
    bev.width = width
    bev.segments = segments
    bev.profile = 0.5
    bev.limit_method = "ANGLE"
    bev.angle_limit = math.radians(30)


def create_box(name, loc, size, mat, collection, rot=(0, 0, 0), bevel_w=0.018):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.rotation_euler = rot
    obj.location = loc
    add_box_uv(obj)
    if bevel_w > 0:
        add_bevel(obj, width=bevel_w, segments=1)
    obj.data.materials.append(mat)
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def create_beam(name, p1, p2, tx, ty, mat, collection, bevel_w=0.016):
    v1, v2 = Vector(p1), Vector(p2)
    mid = (v1 + v2) * 0.5
    diff = v2 - v1
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (tx, ty, diff.length)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.rotation_euler = Vector((0, 0, 1)).rotation_difference(diff.normalized()).to_euler()
    obj.location = mid
    add_box_uv(obj)
    if bevel_w > 0:
        add_bevel(obj, width=bevel_w, segments=1)
    obj.data.materials.append(mat)
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def create_cyl(name, loc, radius, depth, mat, collection, verts=12, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    add_box_uv(obj)
    obj.data.materials.append(mat)
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def build_water_mill():
    clear_scene()
    setup_cycles_optix(samples=64, res_x=960, res_y=540)
    imgs = generate_textures()

    mat_timber = make_mat("Timber", imgs["timber"], roughness=0.68)
    mat_plaster = make_mat("Plaster", imgs["plaster"], roughness=0.84)
    mat_stone = make_mat("Stone", imgs["stone"], roughness=0.85)
    mat_shingle = make_mat("Shingle", imgs["shingle"], roughness=0.65)
    mat_water = make_mat("Water", imgs["water"], roughness=0.14)
    mat_grass = make_mat("Grass", imgs["grass"], roughness=0.90)
    mat_iron = make_mat("Iron", imgs["iron"], roughness=0.35, metallic=0.85)
    mat_glow = make_mat("Glow", imgs["glow"], roughness=0.22, emission_strength=6.5)

    col_mill = bpy.data.collections.new("WaterMill")
    bpy.context.scene.collection.children.link(col_mill)

    # 1. Stone Foundation Base + Main Mill House + Lower Side Annex
    # Main wing: x in [-1.5, 1.5], y in [-1.6, 1.6], stone base z in [0.0, 0.95], upper z in [0.95, 2.75]
    create_box("StoneBase_Main", (0.0, 0.0, 0.45), (3.15, 3.35, 1.05), mat_stone, col_mill, bevel_w=0.03)
    # Lower right annex: x in [1.5, 3.0], y in [-1.15, 1.25], z in [0.0, 2.05]
    create_box("StoneBase_Annex", (2.25, 0.05, 0.38), (1.60, 2.45, 0.85), mat_stone, col_mill, bevel_w=0.03)

    # Upper plaster walls (main & annex) with boolean-pierced doorway & windows
    main_wall = create_box("MainWall", (0.0, 0.0, 1.85), (2.92, 3.12, 1.80), mat_plaster, col_mill, bevel_w=0.0)
    annex_wall = create_box("AnnexWall", (2.22, 0.05, 1.40), (1.46, 2.26, 1.25), mat_plaster, col_mill, bevel_w=0.0)

    # Cutters for main front window (x=-0.55, y=-1.56, z=1.85), door (x=0.65, y=-1.56, z=1.30), annex window (x=2.22, y=-1.13, z=1.45)
    cut_w1 = create_box("Cut_W1", (-0.55, -1.55, 1.85), (0.68, 0.35, 0.72), mat_plaster, col_mill, bevel_w=0)
    cut_door = create_box("Cut_Door", (0.65, -1.55, 1.38), (0.76, 0.35, 1.32), mat_plaster, col_mill, bevel_w=0)
    for c in (cut_w1, cut_door):
        m = main_wall.modifiers.new(f"B_{c.name}", "BOOLEAN")
        m.operation = "DIFFERENCE"
        m.solver = "EXACT"
        m.object = c
    bpy.context.view_layer.objects.active = main_wall
    for c in (cut_w1, cut_door):
        bpy.ops.object.modifier_apply(modifier=f"B_{c.name}")
        bpy.data.objects.remove(c, do_unlink=True)
    add_box_uv(main_wall)

    cut_w2 = create_box("Cut_W2", (2.22, -1.10, 1.48), (0.58, 0.35, 0.62), mat_plaster, col_mill, bevel_w=0)
    m2 = annex_wall.modifiers.new("B_W2", "BOOLEAN")
    m2.operation = "DIFFERENCE"
    m2.solver = "EXACT"
    m2.object = cut_w2
    bpy.context.view_layer.objects.active = annex_wall
    bpy.ops.object.modifier_apply(modifier="B_W2")
    bpy.data.objects.remove(cut_w2, do_unlink=True)
    add_box_uv(annex_wall)

    # Timber framing posts & horizontal belt beams
    for cx in (-1.46, 1.46):
        for cy in (-1.56, 1.56):
            create_beam(f"Post_{cx}_{cy}", (cx, cy, 0.90), (cx, cy, 2.75), 0.18, 0.18, mat_timber, col_mill)
    create_beam("Belt_Front", (-1.58, -1.56, 0.96), (1.58, -1.56, 0.96), 0.16, 0.20, mat_timber, col_mill)
    create_beam("Belt_Top_F", (-1.58, -1.56, 2.74), (1.58, -1.56, 2.74), 0.16, 0.20, mat_timber, col_mill)
    create_beam("Belt_Left", (-1.48, -1.62, 0.96), (-1.48, 1.62, 0.96), 0.18, 0.16, mat_timber, col_mill)

    # Annex timber posts
    for cy in (-1.13, 1.23):
        create_beam(f"AnnexPost_{cy}", (2.94, cy, 0.75), (2.94, cy, 2.02), 0.15, 0.15, mat_timber, col_mill)
    create_beam("AnnexBelt", (1.48, -1.13, 0.80), (3.02, -1.13, 0.80), 0.14, 0.16, mat_timber, col_mill)

    # 2. Pierced Windows & Recessed Door
    # Main front window
    create_box("Win1_Glass", (-0.55, -1.46, 1.85), (0.66, 0.04, 0.70), mat_glow, col_mill, bevel_w=0)
    create_box("Win1_Frame", (-0.55, -1.58, 1.48), (0.80, 0.14, 0.08), mat_timber, col_mill)
    create_box("Win1_Top", (-0.55, -1.58, 2.22), (0.80, 0.14, 0.08), mat_timber, col_mill)
    create_box("Win1_MulV", (-0.55, -1.52, 1.85), (0.045, 0.06, 0.70), mat_timber, col_mill, bevel_w=0.006)
    create_box("Win1_MulH", (-0.55, -1.52, 1.85), (0.68, 0.06, 0.045), mat_timber, col_mill, bevel_w=0.006)

    # Annex window
    create_box("Win2_Glass", (2.22, -1.03, 1.48), (0.56, 0.04, 0.60), mat_glow, col_mill, bevel_w=0)
    create_box("Win2_Sill", (2.22, -1.15, 1.16), (0.68, 0.14, 0.07), mat_timber, col_mill)
    create_box("Win2_MulV", (2.22, -1.08, 1.48), (0.04, 0.06, 0.60), mat_timber, col_mill, bevel_w=0.006)
    create_box("Win2_MulH", (2.22, -1.08, 1.48), (0.56, 0.06, 0.04), mat_timber, col_mill, bevel_w=0.006)

    # Recessed Door
    create_box("DoorFrame_L", (0.27, -1.56, 1.38), (0.10, 0.14, 1.34), mat_timber, col_mill)
    create_box("DoorFrame_R", (1.03, -1.56, 1.38), (0.10, 0.14, 1.34), mat_timber, col_mill)
    create_box("DoorFrame_T", (0.65, -1.56, 2.04), (0.86, 0.16, 0.10), mat_timber, col_mill)
    for p in range(4):
        px = 0.38 + p * 0.18
        create_box(f"DoorPlank_{p}", (px, -1.46, 1.36), (0.17, 0.05, 1.28), mat_timber, col_mill, bevel_w=0.008)
    create_cyl("DoorKnob", (0.90, -1.51, 1.34), 0.04, 0.05, mat_iron, col_mill, verts=10, rot=(math.radians(90), 0, 0))

    # 3. Gable Triangles, Swept Shingled Roofs & Crooked Stone Chimney
    # Main gable prisms
    bm_g = bmesh.new()
    for yv in (-1.52, 1.52):
        v1 = bm_g.verts.new((-1.46, yv, 2.75))
        v2 = bm_g.verts.new((1.46, yv, 2.75))
        v3 = bm_g.verts.new((0.0, yv, 4.35))
        bm_g.faces.new((v1, v2, v3) if yv < 0 else (v2, v1, v3))
    bmesh.ops.recalc_face_normals(bm_g, faces=bm_g.faces)
    gm = bpy.data.meshes.new("Gables")
    bm_g.to_mesh(gm)
    bm_g.free()
    gobj = bpy.data.objects.new("Gables", gm)
    col_mill.objects.link(gobj)
    sol_g = gobj.modifiers.new("Solidify", "SOLIDIFY")
    sol_g.thickness = 0.10
    add_box_uv(gobj)
    gobj.data.materials.append(mat_plaster)

    # Half-timbered gable struts + attic hoist beam + small round loft window
    create_beam("Gable_Collar", (-0.82, -1.54, 3.45), (0.82, -1.54, 3.45), 0.12, 0.14, mat_timber, col_mill)
    create_beam("Gable_StrutL", (-0.52, -1.54, 2.75), (-0.82, -1.54, 3.42), 0.11, 0.13, mat_timber, col_mill)
    create_beam("Gable_StrutR", (0.52, -1.54, 2.75), (0.82, -1.54, 3.42), 0.11, 0.13, mat_timber, col_mill)
    create_beam("Hoist_Beam", (0.0, -1.48, 4.02), (0.0, -2.02, 4.02), 0.12, 0.12, mat_timber, col_mill)
    create_cyl("AtticWin_Glass", (0.0, -1.56, 3.12), 0.22, 0.06, mat_glow, col_mill, verts=16, rot=(math.radians(90), 0, 0))
    bpy.ops.mesh.primitive_torus_add(major_segments=18, minor_segments=8, major_radius=0.24, minor_radius=0.045, location=(0.0, -1.58, 3.12), rotation=(math.radians(90), 0, 0))
    aw_f = bpy.context.active_object
    aw_f.name = "AtticWin_Frame"
    add_box_uv(aw_f)
    aw_f.data.materials.append(mat_timber)
    for col in list(aw_f.users_collection):
        col.objects.unlink(aw_f)
    col_mill.objects.link(aw_f)
    create_box("AtticWin_MulV", (0.0, -1.60, 3.12), (0.035, 0.06, 0.44), mat_timber, col_mill, bevel_w=0.005)
    create_box("AtticWin_MulH", (0.0, -1.60, 3.12), (0.44, 0.06, 0.035), mat_timber, col_mill, bevel_w=0.005)

    # Main roof slopes + staggered oversized shingles
    slope_dx = 1.92
    slope_dz = 1.72
    slope_len = math.hypot(slope_dx, slope_dz)
    slope_ang = math.atan2(slope_dz, slope_dx)
    roof_d = 3.85
    for side, sgn in [("L", -1), ("R", 1)]:
        cx = sgn * slope_dx * 0.5
        cz = 2.66 + slope_dz * 0.5
        create_box(f"MainRoofDeck_{side}", (cx, 0.0, cz), (slope_len, roof_d, 0.09), mat_timber, col_mill, rot=(0, sgn * slope_ang, 0), bevel_w=0.01)
        for r in range(6):
            frac = (r + 0.45) / 6.0
            sx = sgn * slope_dx * (1.0 - frac)
            sz = 2.66 + slope_dz * frac + 0.08
            off = 0.22 if r % 2 == 1 else 0.0
            for c in range(8):
                sy = -roof_d * 0.5 + (c + 0.5) * (roof_d / 8.0) + off
                if abs(sy) > roof_d * 0.51:
                    continue
                create_box(f"MShingle_{side}_{r}_{c}", (sx, sy, sz), (slope_len / 5.2, roof_d / 8.3, 0.055), mat_shingle, col_mill, rot=(0, sgn * (slope_ang - math.radians(4.0)), 0), bevel_w=0.01)
    create_box("MainRidge", (0.0, 0.0, 4.46), (0.26, roof_d + 0.12, 0.16), mat_timber, col_mill, bevel_w=0.02)

    # Annex lean-to roof (sloping down to +X)
    create_box("AnnexRoof", (2.28, 0.05, 2.15), (1.85, 2.75, 0.10), mat_shingle, col_mill, rot=(0, math.radians(24), 0), bevel_w=0.02)

    # Crooked Stone Chimney (right-back of main roof)
    chim_pts = [(0.68, 0.85, 2.60), (0.78, 0.88, 3.85), (0.64, 0.84, 4.95)]
    for i in range(len(chim_pts) - 1):
        create_beam(f"Chim_{i}", chim_pts[i], chim_pts[i + 1], 0.44 - i * 0.04, 0.44 - i * 0.04, mat_stone, col_mill, bevel_w=0.025)
    create_box("Chim_Cap", (0.64, 0.84, 5.00), (0.56, 0.56, 0.12), mat_stone, col_mill, bevel_w=0.02)

    # 4. HERO RADIAL WATERWHEEL (Left side x = -1.98, center z = 1.05, radius = 1.15)
    wx, wy, wz = -2.02, 0.0, 1.05
    wheel_r = 1.12
    # Axle + Iron hub bands
    create_cyl("Wheel_Axle", (-1.75, wy, wz), 0.13, 1.15, mat_timber, col_mill, verts=10, rot=(0, math.radians(90), 0))
    create_cyl("Wheel_HubBand", (wx, wy, wz), 0.17, 0.28, mat_iron, col_mill, verts=10, rot=(0, math.radians(90), 0))

    n_spokes = 10
    for k in range(n_spokes):
        ang = k * (2.0 * math.pi / n_spokes)
        ca, sa = math.cos(ang), math.sin(ang)
        # Radial spoke
        sy = wy + (wheel_r * 0.48) * ca
        sz = wz + (wheel_r * 0.48) * sa
        create_box(f"Wheel_Spoke_{k}", (wx, sy, sz), (0.09, 0.09, wheel_r * 0.96), mat_timber, col_mill, rot=(ang + math.pi * 0.5, 0, 0), bevel_w=0.01)

        # Outer & inner rim segments (left & right wheel cheeks)
        ang_mid = ang + math.pi / n_spokes
        for cheek_x in (wx - 0.24, wx + 0.24):
            ry = wy + wheel_r * math.cos(ang_mid)
            rz = wz + wheel_r * math.sin(ang_mid)
            seg_len = 2.0 * wheel_r * math.sin(math.pi / n_spokes) * 1.05
            create_box(f"Wheel_Rim_{k}_{cheek_x:.2f}", (cheek_x, ry, rz), (0.08, seg_len, 0.16), mat_timber, col_mill, rot=(ang_mid + math.pi * 0.5, 0, 0), bevel_w=0.01)

        # Angled paddle bucket between cheeks
        py = wy + (wheel_r - 0.08) * math.cos(ang)
        pz = wz + (wheel_r - 0.08) * math.sin(ang)
        create_box(f"Wheel_Paddle_{k}", (wx, py, pz), (0.46, 0.045, 0.28), mat_timber, col_mill, rot=(ang + math.radians(25), 0, 0), bevel_w=0.008)

    # Wooden Millrace Flume / Water Trough feeding top of waterwheel
    create_box("Flume_Bot", (wx, 1.75, 2.32), (0.52, 2.85, 0.07), mat_timber, col_mill, rot=(math.radians(-6), 0, 0), bevel_w=0.01)
    create_box("Flume_SideL", (wx - 0.24, 1.75, 2.45), (0.06, 2.85, 0.24), mat_timber, col_mill, rot=(math.radians(-6), 0, 0), bevel_w=0.008)
    create_box("Flume_SideR", (wx + 0.24, 1.75, 2.45), (0.06, 2.85, 0.24), mat_timber, col_mill, rot=(math.radians(-6), 0, 0), bevel_w=0.008)
    create_box("Flume_Water", (wx, 1.75, 2.40), (0.40, 2.80, 0.08), mat_water, col_mill, rot=(math.radians(-6), 0, 0), bevel_w=0.0)
    # Flume support trestle posts + falling water cascade onto wheel paddles
    create_beam("Flume_PostL", (wx - 0.22, 2.45, 0.0), (wx - 0.22, 2.45, 2.38), 0.11, 0.11, mat_timber, col_mill)
    create_beam("Flume_PostR", (wx + 0.22, 2.45, 0.0), (wx + 0.22, 2.45, 2.38), 0.11, 0.11, mat_timber, col_mill)
    create_box("Waterfall_Cascade", (wx, 0.18, 1.92), (0.36, 0.12, 0.85), mat_water, col_mill, rot=(math.radians(22), 0, 0), bevel_w=0.02)
    create_box("Wheel_Splash", (wx, -0.35, 0.05), (0.65, 0.85, 0.10), mat_water, col_mill, bevel_w=0.03)

    # 5. Wooden Deck on Pilings + Railing + Barrels + Hanging Lantern
    create_box("Deck_Floor", (0.65, -2.05, 0.70), (2.30, 1.05, 0.10), mat_timber, col_mill)
    for px in (-0.38, 0.65, 1.68):
        create_beam(f"Deck_Pile_{px}", (px, -2.48, 0.0), (px, -2.48, 1.48), 0.11, 0.11, mat_timber, col_mill)
    create_beam("Deck_Rail", (-0.42, -2.48, 1.42), (1.72, -2.48, 1.42), 0.09, 0.09, mat_timber, col_mill)

    # Wooden deck steps (right side) + grain sacks
    for si in range(3):
        create_box(f"Deck_Step_{si}", (1.92 + si * 0.22, -2.05, 0.55 - si * 0.18), (0.28, 0.90, 0.12), mat_timber, col_mill, bevel_w=0.012)
    for gi, (gx, gy, gz) in enumerate([(1.05, -2.18, 0.92), (0.85, -2.25, 0.90)]):
        create_box(f"GrainSack_{gi}", (gx, gy, gz), (0.26, 0.22, 0.34), mat_plaster, col_mill, rot=(0.1, -0.15, gi * 0.6), bevel_w=0.06)

    # Two stylized wooden barrels on deck / ground
    for bi, (bx, by, bz) in enumerate([(1.35, -2.05, 0.98), (2.75, -1.45, 0.26)]):
        create_cyl(f"Barrel_{bi}", (bx, by, bz), 0.20, 0.50, mat_timber, col_mill, verts=12)
        create_cyl(f"Barrel_Band_{bi}", (bx, by, bz + 0.12), 0.21, 0.05, mat_iron, col_mill, verts=12)

    # Caged Hanging Lantern next to door
    lx, ly, lz = 1.25, -1.78, 1.82
    create_box("Lantern_Arm", (lx, -1.64, lz + 0.22), (0.07, 0.30, 0.07), mat_timber, col_mill, bevel_w=0.008)
    create_cyl("Lantern_Glass", (lx, ly, lz), 0.11, 0.20, mat_glow, col_mill, verts=6)
    create_cyl("Lantern_Cap", (lx, ly, lz + 0.12), 0.15, 0.06, mat_iron, col_mill, verts=6)
    for k in range(4):
        ang = k * math.pi / 2.0 + math.pi / 4.0
        create_box(f"Lantern_Rib_{k}", (lx + 0.105 * math.cos(ang), ly + 0.105 * math.sin(ang), lz), (0.02, 0.02, 0.21), mat_iron, col_mill, bevel_w=0.003)

    # 6. River Channel & Grassy Bank Diorama + Lighting + Camera
    col_env = bpy.data.collections.new("DioramaEnv")
    bpy.context.scene.collection.children.link(col_env)
    create_box("RiverWater", (-2.45, 0.0, -0.05), (2.40, 12.0, 0.10), mat_water, col_env, bevel_w=0)
    create_box("GrassBank_R", (2.60, 0.0, 0.0), (7.80, 12.0, 0.30), mat_grass, col_env, bevel_w=0.04)
    create_box("GrassBank_L", (-5.40, 0.0, 0.0), (3.50, 12.0, 0.35), mat_grass, col_env, bevel_w=0.04)

    # Stylized mossy river boulders along stream bank
    for rbi, (rx, ry, rs) in enumerate([(-1.25, -2.35, 0.38), (-1.18, -3.50, 0.48), (-3.72, -1.80, 0.55), (-3.68, 1.40, 0.44), (2.95, -2.10, 0.42)]):
        create_box(f"RiverRock_{rbi}", (rx, ry, rs * 0.35), (rs * 1.3, rs * 1.1, rs * 0.8), mat_stone, col_env, rot=(0.15, -0.1, rbi * 0.8), bevel_w=0.07)

    world = bpy.data.worlds.new("MillWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.04, 0.08, 0.18, 1.0)
    bg.inputs["Strength"].default_value = 1.25

    key = bpy.data.lights.new("SunRim", type="AREA")
    key.energy = 420.0
    key.color = (0.68, 0.82, 1.0)
    key.size = 5.5
    key_obj = bpy.data.objects.new("SunRim", key)
    key_obj.location = (-6.5, -5.5, 7.5)
    key_obj.rotation_euler = (math.radians(50), 0, math.radians(-48))
    col_env.objects.link(key_obj)

    fill = bpy.data.lights.new("FillR", type="AREA")
    fill.energy = 200.0
    fill.color = (0.52, 0.70, 1.0)
    fill.size = 6.0
    fill_obj = bpy.data.objects.new("FillR", fill)
    fill_obj.location = (7.0, -5.0, 5.5)
    fill_obj.rotation_euler = (math.radians(55), 0, math.radians(50))
    col_env.objects.link(fill_obj)

    pl = bpy.data.lights.new("LanternLight", type="POINT")
    pl.energy = 110.0
    pl.color = (1.0, 0.62, 0.22)
    pl.shadow_soft_size = 0.22
    pl_obj = bpy.data.objects.new("LanternLight", pl)
    pl_obj.location = (lx, ly - 0.15, lz)
    col_env.objects.link(pl_obj)

    cam = bpy.data.cameras.new("MainCam")
    cam.lens = 35.0
    cam_obj = bpy.data.objects.new("MainCam", cam)
    cam_obj.location = (-6.2, -9.2, 3.35)
    direction = Vector((0.35, -0.2, 1.85)) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col_env.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    render_path = os.path.join(OUT_DIR, f"render_{VERSION}.png")
    bpy.context.scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(OUT_DIR, "water_mill.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    bpy.ops.object.select_all(action="DESELECT")
    for obj in col_mill.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "water_mill.glb")
    bpy.ops.export_scene.gltf(filepath=glb_path, use_selection=True, export_format="GLB", export_apply=True, export_image_format="AUTO")
    print(f"DONE {VERSION}: {render_path}, {blend_path}, {glb_path}")


if __name__ == "__main__":
    build_water_mill()
