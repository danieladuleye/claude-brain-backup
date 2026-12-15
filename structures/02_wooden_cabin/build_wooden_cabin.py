import bpy
import bmesh
import math
import os
import numpy as np
from mathutils import Vector

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\structures\02_wooden_cabin"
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
    rng = np.random.default_rng(108)
    W, H = 512, 512
    yy, xx = np.mgrid[0:H, 0:W]
    u = xx / W
    v = yy / H

    # 1. Warm cedar/walnut log wood grain
    grain = np.sin(v * 38.0 + np.sin(u * 9.0) * 1.8) * 0.5 + 0.5
    fine = np.sin(v * 130.0 + rng.normal(0, 0.14, (H, W))) * 0.5 + 0.5
    blotch = np.sin(u * 14.0) * np.cos(v * 10.0) * 0.12
    t = np.clip(0.55 * grain + 0.30 * fine + 0.15 + blotch, 0, 1)
    log_tex = np.zeros((H, W, 4), dtype=np.float32)
    log_tex[..., 0] = 0.22 + 0.26 * t
    log_tex[..., 1] = 0.11 + 0.14 * t
    log_tex[..., 2] = 0.04 + 0.06 * t
    log_tex[..., 3] = 1.0
    img_log = make_packed_image("tex_log_wood", W, H, log_tex)

    # 2. Lighter weathered plank / door wood
    p_grain = np.sin(v * 52.0 + np.sin(u * 6.0) * 1.2) * 0.5 + 0.5
    p_fine = rng.normal(0, 0.03, (H, W))
    pt = np.clip(0.65 * p_grain + 0.25 + p_fine, 0, 1)
    plank_tex = np.zeros((H, W, 4), dtype=np.float32)
    plank_tex[..., 0] = 0.32 + 0.24 * pt
    plank_tex[..., 1] = 0.18 + 0.15 * pt
    plank_tex[..., 2] = 0.08 + 0.07 * pt
    plank_tex[..., 3] = 1.0
    img_plank = make_packed_image("tex_plank_wood", W, H, plank_tex)

    # 3. Shingle wood texture (varied warm cedar-amber)
    s_grain = np.sin(u * 40.0 + np.cos(v * 15.0)) * 0.5 + 0.5
    s_edge = np.clip(1.0 - np.abs(v - 0.5) * 0.4, 0.6, 1.0)
    st = np.clip(0.55 * s_grain + 0.30 * s_edge + rng.normal(0, 0.03, (H, W)), 0, 1)
    shingle_tex = np.zeros((H, W, 4), dtype=np.float32)
    shingle_tex[..., 0] = 0.30 + 0.22 * st
    shingle_tex[..., 1] = 0.16 + 0.13 * st
    shingle_tex[..., 2] = 0.07 + 0.06 * st
    shingle_tex[..., 3] = 1.0
    img_shingle = make_packed_image("tex_shingle", W, H, shingle_tex)

    # 4. Stone masonry (chimney + step)
    brick_rows = 8.0
    brick_cols = 4.0
    ri = np.floor(v * brick_rows)
    bu = (u * brick_cols + 0.5 * (ri % 2)) % 1.0
    bv = (v * brick_rows) % 1.0
    mortar = ((bu < 0.06) | (bu > 0.94) | (bv < 0.08)).astype(np.float32)
    s_var = 0.85 + 0.05 * ((ri * 7 + np.floor(u * brick_cols)) % 5)
    sn = np.clip((0.46 * s_var + rng.normal(0, 0.03, (H, W))) * (1.0 - 0.35 * mortar), 0.15, 0.85)
    stone_tex = np.zeros((H, W, 4), dtype=np.float32)
    stone_tex[..., 0] = sn * 0.95
    stone_tex[..., 1] = sn * 0.92
    stone_tex[..., 2] = sn * 0.88
    stone_tex[..., 3] = 1.0
    img_stone = make_packed_image("tex_stone", W, H, stone_tex)

    # 5. Dark wrought iron
    iron_n = np.clip(0.14 + rng.normal(0, 0.015, (H, W)), 0.08, 0.22)
    iron_tex = np.zeros((H, W, 4), dtype=np.float32)
    iron_tex[..., 0] = iron_n
    iron_tex[..., 1] = iron_n
    iron_tex[..., 2] = iron_n * 1.08
    iron_tex[..., 3] = 1.0
    img_iron = make_packed_image("tex_iron", W, H, iron_tex)

    # 6. Forest earth / moss ground
    g_n = np.clip(0.45 + 0.15 * np.sin(u * 18.0) * np.cos(v * 18.0) + rng.normal(0, 0.03, (H, W)), 0.2, 0.85)
    ground_tex = np.zeros((H, W, 4), dtype=np.float32)
    ground_tex[..., 0] = 0.18 * g_n
    ground_tex[..., 1] = 0.22 * g_n
    ground_tex[..., 2] = 0.10 * g_n
    ground_tex[..., 3] = 1.0
    img_ground = make_packed_image("tex_ground", W, H, ground_tex)

    # 7. Warm amber lantern/window glow
    rad = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2)
    gf = np.clip(1.0 - rad * 0.75, 0.5, 1.0)
    glow_tex = np.zeros((H, W, 4), dtype=np.float32)
    glow_tex[..., 0] = 1.0 * gf
    glow_tex[..., 1] = 0.65 * gf
    glow_tex[..., 2] = 0.20 * gf
    glow_tex[..., 3] = 1.0
    img_glow = make_packed_image("tex_glow", W, H, glow_tex)

    return {
        "log": img_log,
        "plank": img_plank,
        "shingle": img_shingle,
        "stone": img_stone,
        "iron": img_iron,
        "ground": img_ground,
        "glow": img_glow,
    }


def make_mat(name, image, roughness=0.65, metallic=0.0, emission_strength=0.0):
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


def add_bevel(obj, width=0.015, segments=1):
    bev = obj.modifiers.new("Bevel", "BEVEL")
    bev.width = width
    bev.segments = segments
    bev.profile = 0.5
    bev.limit_method = "ANGLE"
    bev.angle_limit = math.radians(30)


def create_oct_log(name, p1, p2, radius, mat, collection):
    v1 = Vector(p1)
    v2 = Vector(p2)
    mid = (v1 + v2) * 0.5
    diff = v2 - v1
    length = diff.length
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=radius, depth=length, location=mid)
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = Vector((0, 0, 1)).rotation_difference(diff.normalized()).to_euler()
    add_box_uv(obj)
    add_bevel(obj, width=0.012, segments=1)
    obj.data.materials.append(mat)
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def create_box(name, loc, size, mat, collection, rot=(0, 0, 0), bevel_w=0.015):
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


def build_cabin():
    clear_scene()
    setup_cycles_optix(samples=64, res_x=960, res_y=540)
    imgs = generate_textures()

    mat_log = make_mat("LogWood", imgs["log"], roughness=0.62)
    mat_plank = make_mat("PlankWood", imgs["plank"], roughness=0.65)
    mat_shingle = make_mat("Shingle", imgs["shingle"], roughness=0.60)
    mat_stone = make_mat("Stone", imgs["stone"], roughness=0.85)
    mat_iron = make_mat("Iron", imgs["iron"], roughness=0.35, metallic=0.85)
    mat_ground = make_mat("Ground", imgs["ground"], roughness=0.92)
    mat_glow = make_mat("Glow", imgs["glow"], roughness=0.20, emission_strength=7.0)

    col_cabin = bpy.data.collections.new("WoodenCabin")
    bpy.context.scene.collection.children.link(col_cabin)

    # Cabin dimensions (Front faces -Y)
    half_x = 1.55
    half_y = 1.85
    overhang = 0.24
    log_r = 0.125
    step_z = 0.21  # vertical spacing per full course on same wall
    door_half_w = 0.48
    door_h = 1.52

    # 1. Interlocking 8-sided Log Walls
    n_courses = 9
    for i in range(n_courses):
        z_fb = log_r + i * step_z
        z_lr = z_fb + step_z * 0.5

        # Front wall logs (-Y): split around doorway if below door_h
        if z_fb < door_h + 0.05:
            # Left segment
            create_oct_log(f"Log_FL_{i}", (-half_x - overhang, -half_y, z_fb), (-door_half_w, -half_y, z_fb), log_r, mat_log, col_cabin)
            # Right segment
            create_oct_log(f"Log_FR_{i}", (door_half_w, -half_y, z_fb), (half_x + overhang, -half_y, z_fb), log_r, mat_log, col_cabin)
        else:
            create_oct_log(f"Log_F_{i}", (-half_x - overhang, -half_y, z_fb), (half_x + overhang, -half_y, z_fb), log_r, mat_log, col_cabin)

        # Back wall logs (+Y)
        create_oct_log(f"Log_B_{i}", (-half_x - overhang, half_y, z_fb), (half_x + overhang, half_y, z_fb), log_r, mat_log, col_cabin)

        # Side walls (Left & Right) — skip highest course so gable roof sits cleanly
        if i < n_courses - 1:
            # Left wall (-X): split around small side window at z in [0.85, 1.45], y in [-0.35, 0.35]
            if 0.80 <= z_lr <= 1.45:
                create_oct_log(f"Log_LF_{i}", (-half_x, -half_y - overhang, z_lr), (-half_x, -0.35, z_lr), log_r, mat_log, col_cabin)
                create_oct_log(f"Log_LB_{i}", (-half_x, 0.35, z_lr), (-half_x, half_y + overhang, z_lr), log_r, mat_log, col_cabin)
            else:
                create_oct_log(f"Log_L_{i}", (-half_x, -half_y - overhang, z_lr), (-half_x, half_y + overhang, z_lr), log_r, mat_log, col_cabin)

            create_oct_log(f"Log_R_{i}", (half_x, -half_y - overhang, z_lr), (half_x, half_y + overhang, z_lr), log_r, mat_log, col_cabin)

    # Gable stepped logs (front & back, above eave z = n_courses * step_z)
    eave_z = log_r + (n_courses - 1) * step_z
    ridge_z = eave_z + 1.55
    gable_courses = 7
    for g in range(1, gable_courses):
        t = g / gable_courses
        gz = eave_z + t * (ridge_z - eave_z)
        gx = half_x * (1.0 - t) + 0.05
        if gx > 0.12:
            create_oct_log(f"Gable_F_{g}", (-gx, -half_y, gz), (gx, -half_y, gz), log_r, mat_log, col_cabin)
            create_oct_log(f"Gable_B_{g}", (-gx, half_y, gz), (gx, half_y, gz), log_r, mat_log, col_cabin)
    # Ridge purlin log
    create_oct_log("Ridge_Log", (0.0, -half_y - 0.38, ridge_z), (0.0, half_y + 0.38, ridge_z), log_r * 1.05, mat_log, col_cabin)

    # 2. Door Frame, Recessed Planked Door, Braces & Handle + Side Window
    create_box("DoorJamb_L", (-door_half_w + 0.04, -half_y, door_h * 0.5), (0.09, 0.24, door_h), mat_plank, col_cabin)
    create_box("DoorJamb_R", (door_half_w - 0.04, -half_y, door_h * 0.5), (0.09, 0.24, door_h), mat_plank, col_cabin)
    create_box("DoorHeader", (0.0, -half_y, door_h + 0.04), (door_half_w * 2 + 0.08, 0.26, 0.10), mat_plank, col_cabin)
    create_box("DoorStep", (0.0, -half_y - 0.22, 0.06), (1.15, 0.45, 0.12), mat_stone, col_cabin)

    # 4 vertical door planks
    for p in range(4):
        px = -0.30 + p * 0.20
        create_box(f"DoorPlank_{p}", (px, -half_y + 0.05, door_h * 0.5), (0.19, 0.06, door_h - 0.04), mat_plank, col_cabin, bevel_w=0.01)
    # Horizontal & diagonal braces on door exterior
    create_box("DoorBrace_Top", (0.0, -half_y + 0.01, 1.25), (0.76, 0.04, 0.11), mat_log, col_cabin, bevel_w=0.008)
    create_box("DoorBrace_Bot", (0.0, -half_y + 0.01, 0.32), (0.76, 0.04, 0.11), mat_log, col_cabin, bevel_w=0.008)
    create_box("DoorBrace_Diag", (0.0, -half_y + 0.01, 0.785), (0.09, 0.035, 1.02), mat_log, col_cabin, rot=(0, math.radians(36), 0), bevel_w=0.008)
    # Beveled block handle
    create_box("DoorHandle", (0.28, -half_y - 0.03, 0.78), (0.11, 0.08, 0.07), mat_iron, col_cabin, bevel_w=0.015)

    # Side window (left wall -X)
    create_box("SideWin_Frame_F", (-half_x, -0.35, 1.12), (0.24, 0.07, 0.68), mat_plank, col_cabin)
    create_box("SideWin_Frame_B", (-half_x, 0.35, 1.12), (0.24, 0.07, 0.68), mat_plank, col_cabin)
    create_box("SideWin_Glass", (-half_x + 0.04, 0.0, 1.12), (0.04, 0.66, 0.62), mat_glow, col_cabin, bevel_w=0)
    create_box("SideWin_Mullion_V", (-half_x - 0.02, 0.0, 1.12), (0.06, 0.045, 0.64), mat_plank, col_cabin, bevel_w=0.006)
    create_box("SideWin_Mullion_H", (-half_x - 0.02, 0.0, 1.12), (0.06, 0.64, 0.045), mat_plank, col_cabin, bevel_w=0.006)

    # 3. Roof Deck + Overlapping Shingle Courses + Ridge Cap
    slope_dx = half_x + 0.42
    slope_dz = ridge_z - (eave_z - 0.15)
    slope_len = math.hypot(slope_dx, slope_dz)
    slope_angle = math.atan2(slope_dz, slope_dx)
    roof_depth = half_y * 2 + 0.85

    # Roof sheathing boards underneath shingles
    for side, sgn in [("L", -1), ("R", 1)]:
        cx = sgn * slope_dx * 0.5
        cz = (eave_z - 0.15 + ridge_z) * 0.5 + 0.06
        create_box(
            f"RoofDeck_{side}",
            (cx, 0.0, cz),
            (slope_len, roof_depth, 0.08),
            mat_log,
            col_cabin,
            rot=(0, sgn * slope_angle, 0),
            bevel_w=0.01,
        )

    # Overlapping staggered shingles
    n_rows = 8
    n_cols = 11
    shingle_w = roof_depth / n_cols
    shingle_l = slope_len / (n_rows - 0.5) * 1.18
    for side, sgn in [("L", -1), ("R", 1)]:
        for r in range(n_rows):
            frac = (r + 0.45) / n_rows
            cx = sgn * slope_dx * (1.0 - frac)
            cz = (eave_z - 0.15) + slope_dz * frac + 0.12
            offset_y = (shingle_w * 0.5) if (r % 2 == 1) else 0.0
            for c in range(n_cols):
                cy = -roof_depth * 0.5 + (c + 0.5) * shingle_w + offset_y
                if abs(cy) > roof_depth * 0.52:
                    continue
                create_box(
                    f"Shingle_{side}_{r}_{c}",
                    (cx, cy, cz),
                    (shingle_l, shingle_w * 0.94, 0.045),
                    mat_shingle,
                    col_cabin,
                    rot=(0, sgn * (slope_angle - math.radians(3.5)), 0),
                    bevel_w=0.008,
                )

    # Ridge cap
    create_box("Roof_RidgeCap", (0.0, 0.0, ridge_z + 0.18), (0.28, roof_depth + 0.06, 0.14), mat_log, col_cabin, bevel_w=0.02)

    # 4. Stone Chimney with Flanged Cap (piercing right-back roof slope)
    create_box("Chimney_Shaft", (0.78, 0.72, 2.75), (0.44, 0.44, 2.40), mat_stone, col_cabin, bevel_w=0.02)
    create_box("Chimney_Collar", (0.78, 0.72, 3.88), (0.52, 0.52, 0.10), mat_stone, col_cabin, bevel_w=0.015)
    create_box("Chimney_Cap", (0.78, 0.72, 4.02), (0.64, 0.64, 0.11), mat_stone, col_cabin, bevel_w=0.02)

    # 5. Hanging Wall Lantern (front-right corner, matching end_02.png)
    lx, ly, lz = 1.25, -half_y - 0.28, 1.55
    create_box("Lantern_Bracket", (lx, -half_y - 0.14, lz + 0.25), (0.08, 0.34, 0.08), mat_iron, col_cabin, bevel_w=0.008)
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.13, depth=0.22, location=(lx, ly, lz))
    lan_glass = bpy.context.active_object
    lan_glass.name = "Lantern_Glass"
    add_box_uv(lan_glass)
    lan_glass.data.materials.append(mat_glow)
    for col in list(lan_glass.users_collection):
        col.objects.unlink(lan_glass)
    col_cabin.objects.link(lan_glass)

    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.17, depth=0.07, location=(lx, ly, lz + 0.13))
    lan_cap = bpy.context.active_object
    lan_cap.name = "Lantern_Cap"
    lan_cap.data.materials.append(mat_iron)
    for col in list(lan_cap.users_collection):
        col.objects.unlink(lan_cap)
    col_cabin.objects.link(lan_cap)

    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.14, depth=0.05, location=(lx, ly, lz - 0.12))
    lan_bot = bpy.context.active_object
    lan_bot.name = "Lantern_Base"
    lan_bot.data.materials.append(mat_iron)
    for col in list(lan_bot.users_collection):
        col.objects.unlink(lan_bot)
    col_cabin.objects.link(lan_bot)
    for k in range(4):
        ang = k * math.pi / 2.0 + math.pi / 4.0
        rx = lx + 0.125 * math.cos(ang)
        ry = ly + 0.125 * math.sin(ang)
        create_box(f"Lantern_Rib_{k}", (rx, ry, lz), (0.025, 0.025, 0.23), mat_iron, col_cabin, bevel_w=0.004)

    # Stacked firewood logs by front-left wall
    for row_i, (fx, fz) in enumerate([(-1.05, 0.08), (-0.85, 0.08), (-1.25, 0.08), (-0.95, 0.24), (-1.15, 0.24), (-1.05, 0.40)]):
        create_oct_log(f"Firewood_{row_i}", (fx, -half_y - 0.18, fz), (fx, -half_y - 0.56, fz), 0.085, mat_plank, col_cabin)

    # 6. Ground Diorama, Twilight Lighting & Camera
    col_env = bpy.data.collections.new("DioramaEnv")
    bpy.context.scene.collection.children.link(col_env)
    bpy.ops.mesh.primitive_circle_add(vertices=32, radius=9.0, fill_type="NGON", location=(0, 0, 0))
    gnd = bpy.context.active_object
    gnd.name = "ForestGround"
    add_box_uv(gnd)
    gnd.data.materials.append(mat_ground)
    for col in list(gnd.users_collection):
        col.objects.unlink(gnd)
    col_env.objects.link(gnd)

    world = bpy.data.worlds.new("TwilightWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.04, 0.08, 0.22, 1.0)
    bg.inputs["Strength"].default_value = 1.2

    # Cool twilight rim light
    moon = bpy.data.lights.new("TwilightKey", type="AREA")
    moon.energy = 320.0
    moon.color = (0.52, 0.70, 1.0)
    moon.size = 5.0
    moon_obj = bpy.data.objects.new("TwilightKey", moon)
    moon_obj.location = (-5.5, -5.0, 6.5)
    moon_obj.rotation_euler = (math.radians(52), 0, math.radians(-42))
    col_env.objects.link(moon_obj)

    # Soft cool fill from right so roof shingles & side logs read clearly
    fill = bpy.data.lights.new("TwilightFillR", type="AREA")
    fill.energy = 180.0
    fill.color = (0.48, 0.66, 1.0)
    fill.size = 6.0
    fill_obj = bpy.data.objects.new("TwilightFillR", fill)
    fill_obj.location = (6.5, -3.5, 5.5)
    fill_obj.rotation_euler = (math.radians(55), 0, math.radians(55))
    col_env.objects.link(fill_obj)

    # Warm lantern point light
    pl = bpy.data.lights.new("LanternLight", type="POINT")
    pl.energy = 110.0
    pl.color = (1.0, 0.56, 0.20)
    pl.shadow_soft_size = 0.22
    pl_obj = bpy.data.objects.new("LanternLight", pl)
    pl_obj.location = (lx, ly - 0.12, lz)
    col_env.objects.link(pl_obj)

    # Side window warm spill
    wl = bpy.data.lights.new("WindowSpill", type="POINT")
    wl.energy = 35.0
    wl.color = (1.0, 0.65, 0.25)
    wl.shadow_soft_size = 0.2
    wl_obj = bpy.data.objects.new("WindowSpill", wl)
    wl_obj.location = (-half_x - 0.25, 0.0, 1.12)
    col_env.objects.link(wl_obj)

    cam = bpy.data.cameras.new("MainCam")
    cam.lens = 38.0
    cam_obj = bpy.data.objects.new("MainCam", cam)
    cam_obj.location = (4.8, -8.4, 2.50)
    direction = Vector((0.0, 0.0, 1.85)) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col_env.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    render_path = os.path.join(OUT_DIR, f"render_{VERSION}.png")
    bpy.context.scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(OUT_DIR, "wooden_cabin.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    bpy.ops.object.select_all(action="DESELECT")
    for obj in col_cabin.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "wooden_cabin.glb")
    bpy.ops.export_scene.gltf(
        filepath=glb_path,
        use_selection=True,
        export_format="GLB",
        export_apply=True,
        export_image_format="AUTO",
    )
    print(f"DONE {VERSION}: {render_path}, {blend_path}, {glb_path}")


if __name__ == "__main__":
    build_cabin()
