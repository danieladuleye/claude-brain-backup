import bpy
import bmesh
import math
import os
import numpy as np
from mathutils import Vector

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\structures\05_modular_kit"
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


def smooth_noise_2d(h, w, rng, octaves=(8, 16, 32)):
    """Generate seamless multi-octave smooth noise without any sin*cos grid artifacts."""
    acc = np.zeros((h, w), dtype=np.float32)
    weight = 1.0
    total_w = 0.0
    for grid in octaves:
        coarse = rng.uniform(0.0, 1.0, (grid, grid)).astype(np.float32)
        # Bilinear periodic upsample
        yy = np.linspace(0, grid, h, endpoint=False)
        xx = np.linspace(0, grid, w, endpoint=False)
        y0 = np.floor(yy).astype(int) % grid
        x0 = np.floor(xx).astype(int) % grid
        y1 = (y0 + 1) % grid
        x1 = (x0 + 1) % grid
        fy = (yy - np.floor(yy))[:, None]
        fx = (xx - np.floor(xx))[None, :]
        c00 = coarse[np.ix_(y0, x0)]
        c01 = coarse[np.ix_(y0, x1)]
        c10 = coarse[np.ix_(y1, x0)]
        c11 = coarse[np.ix_(y1, x1)]
        interp = (c00 * (1 - fx) + c01 * fx) * (1 - fy) + (c10 * (1 - fx) + c11 * fx) * fy
        acc += interp * weight
        total_w += weight
        weight *= 0.5
    return acc / total_w


def generate_textures():
    rng = np.random.default_rng(505)
    W, H = 512, 512
    yy, xx = np.mgrid[0:H, 0:W]
    u = xx / W
    v = yy / H

    # 1. Weathered timber
    grain = np.sin(u * 2.0 * np.pi * 6.0 + smooth_noise_2d(H, W, rng, (6,)) * 3.0) * 0.5 + 0.5
    wt = np.clip(0.55 * grain + 0.30 + rng.normal(0, 0.025, (H, W)), 0.1, 1.0)
    timber = np.stack([0.22 + 0.20 * wt, 0.13 + 0.12 * wt, 0.06 + 0.06 * wt, np.ones_like(wt)], axis=-1).astype(np.float32)

    # 2. Warm cream plaster
    pn = smooth_noise_2d(H, W, rng, (6, 14))
    pt = np.clip(0.72 + 0.18 * pn + rng.normal(0, 0.02, (H, W)), 0.3, 0.96)
    plaster = np.stack([0.85 * pt, 0.75 * pt, 0.58 * pt, np.ones_like(pt)], axis=-1).astype(np.float32)

    # 3. Stone masonry
    rows, cols = 8.0, 4.0
    ri = np.floor(v * rows)
    bu = (u * cols + 0.5 * (ri % 2)) % 1.0
    bv = (v * rows) % 1.0
    mortar = ((bu < 0.06) | (bu > 0.94) | (bv < 0.08)).astype(np.float32)
    svar = 0.85 + 0.04 * ((ri * 7 + np.floor(u * cols)) % 5)
    sn = np.clip((0.52 * svar + rng.normal(0, 0.025, (H, W))) * (1.0 - 0.30 * mortar), 0.18, 0.88)
    stone = np.stack([sn * 0.88, sn * 0.88, sn * 0.90, np.ones_like(sn)], axis=-1).astype(np.float32)

    # 4. Terracotta roof shingles
    rn = smooth_noise_2d(H, W, rng, (8, 16))
    rt = np.clip(0.62 + 0.24 * rn + rng.normal(0, 0.02, (H, W)), 0.25, 0.95)
    roof = np.stack([0.62 * rt, 0.25 * rt, 0.14 * rt, np.ones_like(rt)], axis=-1).astype(np.float32)

    # 5. Striped fabric awning (crimson & cream)
    stripe = (np.floor(u * 8.0) % 2 == 0).astype(np.float32)
    awning = np.zeros((H, W, 4), dtype=np.float32)
    awning[..., 0] = 0.65 * stripe + 0.82 * (1.0 - stripe)
    awning[..., 1] = 0.16 * stripe + 0.74 * (1.0 - stripe)
    awning[..., 2] = 0.14 * stripe + 0.62 * (1.0 - stripe)
    awning[..., 3] = 1.0

    # 6. Smooth organic grass (ZERO grid/checker pattern!)
    gn = smooth_noise_2d(H, W, rng, (6, 12, 24))
    gt = np.clip(0.42 + 0.28 * gn + rng.normal(0, 0.015, (H, W)), 0.20, 0.85)
    grass = np.stack([0.18 * gt, 0.36 * gt, 0.14 * gt, np.ones_like(gt)], axis=-1).astype(np.float32)

    # 7. Iron & Glow
    iv = np.clip(0.16 + rng.normal(0, 0.015, (H, W)), 0.08, 0.24)
    iron = np.stack([iv, iv, iv * 1.08, np.ones_like(iv)], axis=-1).astype(np.float32)

    rad = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2)
    gf = np.clip(1.0 - rad * 0.7, 0.5, 1.0)
    glow = np.stack([1.0 * gf, 0.72 * gf, 0.24 * gf, np.ones_like(gf)], axis=-1).astype(np.float32)

    return {
        "timber": make_packed_image("tex_mk_timber", W, H, timber),
        "plaster": make_packed_image("tex_mk_plaster", W, H, plaster),
        "stone": make_packed_image("tex_mk_stone", W, H, stone),
        "roof": make_packed_image("tex_mk_roof", W, H, roof),
        "awning": make_packed_image("tex_mk_awning", W, H, awning),
        "grass": make_packed_image("tex_mk_grass", W, H, grass),
        "iron": make_packed_image("tex_mk_iron", W, H, iron),
        "glow": make_packed_image("tex_mk_glow", W, H, glow),
    }


def make_mat(name, image, roughness=0.70, metallic=0.0, emission_strength=0.0):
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


def create_box(name, loc, size, mat, parent_col, rot=(0, 0, 0), bevel_w=0.015):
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
    parent_col.objects.link(obj)
    return obj


def make_module_parent(name, origin, rot_z, col):
    empty = bpy.data.objects.new(name, None)
    empty.empty_display_type = "PLAIN_AXES"
    empty.empty_display_size = 0.25
    empty.location = origin
    empty.rotation_euler = (0, 0, rot_z)
    col.objects.link(empty)
    return empty


def attach(objs, parent):
    for o in objs:
        o.parent = parent


# --- 2.0m x 2.0m GRID-SNAPPED MODULAR KIT BUILDERS ---

def spawn_wall_stone(prefix, origin, rot_z, mats, col):
    p = make_module_parent(prefix, origin, rot_z, col)
    o1 = create_box(f"{prefix}_Stone", (0, 0, 0.96), (2.0, 0.24, 1.92), mats["stone"], col, bevel_w=0.02)
    o2 = create_box(f"{prefix}_Plate", (0, 0, 1.95), (2.02, 0.28, 0.10), mats["timber"], col, bevel_w=0.012)
    attach([o1, o2], p)
    return p


def spawn_wall_plaster(prefix, origin, rot_z, mats, col):
    p = make_module_parent(prefix, origin, rot_z, col)
    objs = [
        create_box(f"{prefix}_Plaster", (0, 0, 1.0), (1.96, 0.18, 1.92), mats["plaster"], col, bevel_w=0.008),
        create_box(f"{prefix}_BotBeam", (0, 0, 0.06), (2.0, 0.24, 0.12), mats["timber"], col),
        create_box(f"{prefix}_TopBeam", (0, 0, 1.94), (2.0, 0.24, 0.12), mats["timber"], col),
        create_box(f"{prefix}_MidPost", (0, 0, 1.0), (0.12, 0.22, 1.80), mats["timber"], col),
        create_box(f"{prefix}_BraceL", (-0.48, 0, 1.0), (0.10, 0.21, 1.95), mats["timber"], col, rot=(0, math.radians(28), 0)),
        create_box(f"{prefix}_BraceR", (0.48, 0, 1.0), (0.10, 0.21, 1.95), mats["timber"], col, rot=(0, math.radians(-28), 0)),
    ]
    attach(objs, p)
    return p


def spawn_wall_window(prefix, origin, rot_z, mats, col, has_awning=True, is_stone=False):
    p = make_module_parent(prefix, origin, rot_z, col)
    wall_mat = mats["stone"] if is_stone else mats["plaster"]
    wall = create_box(f"{prefix}_Wall", (0, 0, 1.0), (1.96, 0.20, 1.92), wall_mat, col, bevel_w=0.01)
    cut = create_box(f"{prefix}_Cut", (0, 0, 1.08), (0.76, 0.40, 0.82), wall_mat, col, bevel_w=0)
    m = wall.modifiers.new("BoolWin", "BOOLEAN")
    m.operation = "DIFFERENCE"
    m.solver = "EXACT"
    m.object = cut
    bpy.context.view_layer.objects.active = wall
    bpy.ops.object.modifier_apply(modifier="BoolWin")
    bpy.data.objects.remove(cut, do_unlink=True)
    add_box_uv(wall)

    objs = [
        wall,
        create_box(f"{prefix}_TopBeam", (0, 0, 1.94), (2.0, 0.24, 0.12), mats["timber"], col),
        create_box(f"{prefix}_BotBeam", (0, 0, 0.06), (2.0, 0.24, 0.12), mats["timber"], col),
        create_box(f"{prefix}_Glass", (0, 0.03, 1.08), (0.72, 0.05, 0.78), mats["glow"], col, bevel_w=0),
        create_box(f"{prefix}_WinSill", (0, -0.05, 0.65), (0.90, 0.26, 0.09), mats["timber"], col),
        create_box(f"{prefix}_WinHead", (0, -0.03, 1.50), (0.90, 0.24, 0.09), mats["timber"], col),
        create_box(f"{prefix}_WinFL", (-0.39, -0.02, 1.08), (0.09, 0.22, 0.84), mats["timber"], col),
        create_box(f"{prefix}_WinFR", (0.39, -0.02, 1.08), (0.09, 0.22, 0.84), mats["timber"], col),
        create_box(f"{prefix}_MulV", (0, -0.02, 1.08), (0.045, 0.08, 0.78), mats["timber"], col, bevel_w=0.005),
        create_box(f"{prefix}_MulH", (0, -0.02, 1.08), (0.74, 0.08, 0.045), mats["timber"], col, bevel_w=0.005),
    ]
    if has_awning:
        objs.append(create_box(f"{prefix}_Awning", (0, -0.34, 1.48), (0.96, 0.56, 0.06), mats["awning"], col, rot=(math.radians(-28), 0, 0), bevel_w=0.01))
    attach(objs, p)
    return p


def spawn_wall_door(prefix, origin, rot_z, mats, col):
    p = make_module_parent(prefix, origin, rot_z, col)
    wall = create_box(f"{prefix}_Wall", (0, 0, 1.0), (1.96, 0.22, 1.92), mats["stone"], col, bevel_w=0.012)
    cut = create_box(f"{prefix}_Cut", (0, 0, 0.74), (0.86, 0.42, 1.48), mats["stone"], col, bevel_w=0)
    m = wall.modifiers.new("BoolDoor", "BOOLEAN")
    m.operation = "DIFFERENCE"
    m.solver = "EXACT"
    m.object = cut
    bpy.context.view_layer.objects.active = wall
    bpy.ops.object.modifier_apply(modifier="BoolDoor")
    bpy.data.objects.remove(cut, do_unlink=True)
    add_box_uv(wall)

    objs = [
        wall,
        create_box(f"{prefix}_TopBeam", (0, 0, 1.94), (2.0, 0.26, 0.12), mats["timber"], col),
        create_box(f"{prefix}_JambL", (-0.45, -0.02, 0.75), (0.11, 0.26, 1.50), mats["timber"], col),
        create_box(f"{prefix}_JambR", (0.45, -0.02, 0.75), (0.11, 0.26, 1.50), mats["timber"], col),
        create_box(f"{prefix}_Header", (0, -0.02, 1.50), (1.02, 0.28, 0.12), mats["timber"], col),
    ]
    for i in range(4):
        objs.append(create_box(f"{prefix}_Plank_{i}", (-0.27 + i * 0.18, 0.06, 0.72), (0.17, 0.06, 1.40), mats["timber"], col, bevel_w=0.008))
    objs.append(create_box(f"{prefix}_Handle", (0.28, -0.01, 0.72), (0.09, 0.07, 0.06), mats["iron"], col, bevel_w=0.01))
    attach(objs, p)
    return p


def spawn_corner_pillar(prefix, origin, mats, col):
    p = make_module_parent(prefix, origin, 0, col)
    o = create_box(f"{prefix}_Post", (0, 0, 1.0), (0.28, 0.28, 2.02), mats["timber"], col, bevel_w=0.02)
    attach([o], p)
    return p


def spawn_roof_bay(prefix, origin, rot_z, mats, col, has_dormer=False):
    p = make_module_parent(prefix, origin, rot_z, col)
    objs = [
        create_box(f"{prefix}_SlopeF", (0, -1.25, 0.88), (2.02, 2.75, 0.12), mats["roof"], col, rot=(math.radians(38), 0, 0), bevel_w=0.015),
        create_box(f"{prefix}_SlopeB", (0, 1.25, 0.88), (2.02, 2.75, 0.12), mats["roof"], col, rot=(math.radians(-38), 0, 0), bevel_w=0.015),
        create_box(f"{prefix}_Ridge", (0, 0, 1.78), (2.04, 0.24, 0.16), mats["timber"], col, bevel_w=0.018),
    ]
    if has_dormer:
        objs.extend([
            create_box(f"{prefix}_DormBody", (0, -1.05, 0.92), (0.72, 0.85, 0.70), mats["plaster"], col, bevel_w=0.01),
            create_box(f"{prefix}_DormGlass", (0, -1.49, 0.92), (0.44, 0.05, 0.44), mats["glow"], col, bevel_w=0),
            create_box(f"{prefix}_DormMulV", (0, -1.52, 0.92), (0.04, 0.05, 0.44), mats["timber"], col, bevel_w=0.004),
            create_box(f"{prefix}_DormMulH", (0, -1.52, 0.92), (0.44, 0.05, 0.04), mats["timber"], col, bevel_w=0.004),
            create_box(f"{prefix}_DormRoofL", (-0.22, -1.08, 1.38), (0.56, 0.98, 0.08), mats["roof"], col, rot=(0, math.radians(-38), 0), bevel_w=0.01),
            create_box(f"{prefix}_DormRoofR", (0.22, -1.08, 1.38), (0.56, 0.98, 0.08), mats["roof"], col, rot=(0, math.radians(38), 0), bevel_w=0.01),
        ])
    attach(objs, p)
    return p


def spawn_deck_stairs(prefix, origin, mats, col):
    p = make_module_parent(prefix, origin, 0, col)
    objs = [
        create_box(f"{prefix}_Deck", (0, 0, 0.16), (2.0, 1.15, 0.12), mats["timber"], col),
        create_box(f"{prefix}_PostL", (-0.90, -0.50, 0.50), (0.10, 0.10, 0.95), mats["timber"], col),
        create_box(f"{prefix}_PostR", (0.90, -0.50, 0.50), (0.10, 0.10, 0.95), mats["timber"], col),
        create_box(f"{prefix}_Rail", (0, -0.50, 0.94), (1.92, 0.09, 0.09), mats["timber"], col),
    ]
    attach(objs, p)
    return p


def build_modular_kit():
    clear_scene()
    setup_cycles_optix(samples=64, res_x=960, res_y=540)
    imgs = generate_textures()

    mats = {
        "timber": make_mat("Timber", imgs["timber"], roughness=0.68),
        "plaster": make_mat("Plaster", imgs["plaster"], roughness=0.86),
        "stone": make_mat("Stone", imgs["stone"], roughness=0.85),
        "roof": make_mat("Roof", imgs["roof"], roughness=0.64),
        "awning": make_mat("Awning", imgs["awning"], roughness=0.82),
        "grass": make_mat("Grass", imgs["grass"], roughness=0.92),
        "iron": make_mat("Iron", imgs["iron"], roughness=0.35, metallic=0.85),
        "glow": make_mat("Glow", imgs["glow"], roughness=0.22, emission_strength=6.5),
    }

    col_kit = bpy.data.collections.new("ModularKit")
    bpy.context.scene.collection.children.link(col_kit)

    # 1. ASSEMBLED 2-STORY MEDIEVAL TAVERN (Left/Center: x in [-5.0, -1.0], y in [-2.0, 2.0])
    ox, oy = -3.0, 0.0
    # Ground Floor (2x2 bays = 4m x 4m, centered at ox, oy)
    spawn_wall_door("Asm_F_Door", (ox - 1.0, oy - 2.0, 0.0), 0.0, mats, col_kit)
    spawn_wall_window("Asm_F_Win", (ox + 1.0, oy - 2.0, 0.0), 0.0, mats, col_kit, has_awning=True, is_stone=True)
    spawn_wall_stone("Asm_L_1", (ox - 2.0, oy - 1.0, 0.0), math.radians(-90), mats, col_kit)
    spawn_wall_stone("Asm_L_2", (ox - 2.0, oy + 1.0, 0.0), math.radians(-90), mats, col_kit)
    spawn_wall_window("Asm_R_Win", (ox + 2.0, oy - 1.0, 0.0), math.radians(90), mats, col_kit, has_awning=False, is_stone=True)
    spawn_wall_stone("Asm_R_2", (ox + 2.0, oy + 1.0, 0.0), math.radians(90), mats, col_kit)
    spawn_wall_stone("Asm_B_1", (ox - 1.0, oy + 2.0, 0.0), math.radians(180), mats, col_kit)
    spawn_wall_stone("Asm_B_2", (ox + 1.0, oy + 2.0, 0.0), math.radians(180), mats, col_kit)
    for cx in (ox - 2.0, ox + 2.0):
        for cy in (oy - 2.0, oy + 2.0):
            spawn_corner_pillar(f"Asm_P1_{cx}_{cy}", (cx, cy, 0.0), mats, col_kit)

    # 2nd Floor (z = 2.0)
    spawn_wall_window("Asm_2F_WinL", (ox - 1.0, oy - 2.0, 2.0), 0.0, mats, col_kit, has_awning=True, is_stone=False)
    spawn_wall_window("Asm_2F_WinR", (ox + 1.0, oy - 2.0, 2.0), 0.0, mats, col_kit, has_awning=True, is_stone=False)
    spawn_wall_plaster("Asm_2L_1", (ox - 2.0, oy - 1.0, 2.0), math.radians(-90), mats, col_kit)
    spawn_wall_plaster("Asm_2L_2", (ox - 2.0, oy + 1.0, 2.0), math.radians(-90), mats, col_kit)
    spawn_wall_window("Asm_2R_Win", (ox + 2.0, oy - 1.0, 2.0), math.radians(90), mats, col_kit, has_awning=False, is_stone=False)
    spawn_wall_plaster("Asm_2R_2", (ox + 2.0, oy + 1.0, 2.0), math.radians(90), mats, col_kit)
    spawn_wall_plaster("Asm_2B_1", (ox - 1.0, oy + 2.0, 2.0), math.radians(180), mats, col_kit)
    spawn_wall_plaster("Asm_2B_2", (ox + 1.0, oy + 2.0, 2.0), math.radians(180), mats, col_kit)
    for cx in (ox - 2.0, ox + 2.0):
        for cy in (oy - 2.0, oy + 2.0):
            spawn_corner_pillar(f"Asm_P2_{cx}_{cy}", (cx, cy, 2.0), mats, col_kit)

    # Pitched Roof with Dormers (z = 4.0) + Gable Triangles
    spawn_roof_bay("Asm_RoofL", (ox - 1.0, oy, 4.0), 0.0, mats, col_kit, has_dormer=True)
    spawn_roof_bay("Asm_RoofR", (ox + 1.0, oy, 4.0), 0.0, mats, col_kit, has_dormer=True)
    # Gable triangles at x = ox - 2.0 and ox + 2.0
    for gx in (ox - 1.95, ox + 1.95):
        bm_g = bmesh.new()
        v1 = bm_g.verts.new((gx, oy - 1.98, 4.0))
        v2 = bm_g.verts.new((gx, oy + 1.98, 4.0))
        v3 = bm_g.verts.new((gx, oy, 5.72))
        bm_g.faces.new((v1, v2, v3) if gx > ox else (v2, v1, v3))
        bmesh.ops.recalc_face_normals(bm_g, faces=bm_g.faces)
        gm = bpy.data.meshes.new(f"Asm_Gable_{gx}")
        bm_g.to_mesh(gm)
        bm_g.free()
        gobj = bpy.data.objects.new(f"Asm_Gable_{gx}", gm)
        col_kit.objects.link(gobj)
        gobj.modifiers.new("Sol", "SOLIDIFY").thickness = 0.12
        add_box_uv(gobj)
        gobj.data.materials.append(mats["plaster"])

    # Porch Deck in front of Door + Steps + Hanging Lantern
    spawn_deck_stairs("Asm_Deck", (ox - 1.0, oy - 2.65, 0.0), mats, col_kit)
    for si in range(3):
        create_box(f"Asm_Step_{si}", (ox - 1.0, oy - 3.35 - si * 0.25, 0.14 - si * 0.06), (1.10, 0.28, 0.08), mats["timber"], col_kit, bevel_w=0.01)
    create_box("Asm_Lantern_Arm", (ox - 0.35, oy - 2.20, 1.82), (0.07, 0.32, 0.07), mats["iron"], col_kit, bevel_w=0.006)
    create_box("Asm_Lantern_Glow", (ox - 0.35, oy - 2.34, 1.66), (0.14, 0.14, 0.20), mats["glow"], col_kit, bevel_w=0.01)

    # 2. MODULAR KIT BREAKDOWN LINEUP (Right: x in [1.4, 8.8], staggered clearly for camera)
    spawn_wall_stone("Kit_01_Stone", (1.6, -2.2, 0.0), 0.0, mats, col_kit)
    spawn_wall_door("Kit_02_Door", (4.0, -2.2, 0.0), 0.0, mats, col_kit)
    spawn_wall_window("Kit_03_WinAwning", (6.4, -2.2, 0.0), 0.0, mats, col_kit, has_awning=True, is_stone=False)
    spawn_corner_pillar("Kit_07_Pillar", (8.2, -2.2, 0.0), mats, col_kit)
    spawn_wall_plaster("Kit_04_Timber", (1.6, 2.7, 0.0), 0.0, mats, col_kit)
    spawn_roof_bay("Kit_05_RoofDormer", (4.4, 2.7, 0.0), 0.0, mats, col_kit, has_dormer=True)
    spawn_deck_stairs("Kit_06_Deck", (7.4, 2.5, 0.0), mats, col_kit)

    # Assembled house chimney
    create_box("Asm_Chimney", (ox + 1.2, oy + 0.8, 5.45), (0.48, 0.48, 1.45), mats["stone"], col_kit, bevel_w=0.02)
    create_box("Asm_ChimneyCap", (ox + 1.2, oy + 0.8, 6.20), (0.62, 0.62, 0.14), mats["stone"], col_kit, bevel_w=0.02)

    # 3. Ground Plane & Portfolio Lighting + Camera
    col_env = bpy.data.collections.new("DioramaEnv")
    bpy.context.scene.collection.children.link(col_env)
    create_box("GroundPad", (2.0, 0.0, -0.15), (20.0, 14.0, 0.30), mats["grass"], col_env, bevel_w=0.04)

    world = bpy.data.worlds.new("KitWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.045, 0.08, 0.18, 1.0)
    bg.inputs["Strength"].default_value = 1.3

    key = bpy.data.lights.new("WarmKey", type="AREA")
    key.energy = 950.0
    key.color = (1.0, 0.88, 0.72)
    key.size = 8.0
    key_obj = bpy.data.objects.new("WarmKey", key)
    key_obj.location = (-5.5, -10.5, 9.5)
    key_obj.rotation_euler = (math.radians(48), 0, math.radians(-22))
    col_env.objects.link(key_obj)

    rim = bpy.data.lights.new("CoolRim", type="AREA")
    rim.energy = 500.0
    rim.color = (0.50, 0.72, 1.0)
    rim.size = 8.0
    rim_obj = bpy.data.objects.new("CoolRim", rim)
    rim_obj.location = (9.5, 5.5, 8.5)
    rim_obj.rotation_euler = (math.radians(52), 0, math.radians(135))
    col_env.objects.link(rim_obj)

    cam = bpy.data.cameras.new("MainCam")
    cam.lens = 34.0
    cam_obj = bpy.data.objects.new("MainCam", cam)
    cam_obj.location = (2.0, -17.4, 9.6)
    direction = Vector((1.7, 0.3, 2.1)) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col_env.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    render_path = os.path.join(OUT_DIR, f"render_{VERSION}.png")
    bpy.context.scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(OUT_DIR, "modular_kit.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    bpy.ops.object.select_all(action="DESELECT")
    for obj in col_kit.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "modular_kit.glb")
    bpy.ops.export_scene.gltf(filepath=glb_path, use_selection=True, export_format="GLB", export_apply=True, export_image_format="AUTO")
    print(f"DONE {VERSION}: {render_path}, {blend_path}, {glb_path}")


if __name__ == "__main__":
    build_modular_kit()
