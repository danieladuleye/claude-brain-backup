import bpy
import bmesh
import math
import os
import numpy as np
from mathutils import Vector

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\structures\06_castle_keep"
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


def smooth_noise_2d(h, w, rng, octaves=(6, 14, 28)):
    acc = np.zeros((h, w), dtype=np.float32)
    weight = 1.0
    total_w = 0.0
    for grid in octaves:
        coarse = rng.uniform(0.0, 1.0, (grid, grid)).astype(np.float32)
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
    rng = np.random.default_rng(606)
    W, H = 512, 512
    yy, xx = np.mgrid[0:H, 0:W]
    u = xx / W
    v = yy / H

    # 1. Sun-bleached castle limestone masonry
    rows, cols = 10.0, 5.0
    ri = np.floor(v * rows)
    bu = (u * cols + 0.5 * (ri % 2)) % 1.0
    bv = (v * rows) % 1.0
    mortar = ((bu < 0.05) | (bu > 0.95) | (bv < 0.07)).astype(np.float32)
    svar = 0.86 + 0.04 * ((ri * 11 + np.floor(u * cols)) % 5)
    sn = np.clip((0.68 * svar + rng.normal(0, 0.025, (H, W))) * (1.0 - 0.28 * mortar), 0.25, 0.95)
    stone = np.stack([sn * 0.94, sn * 0.89, sn * 0.80, np.ones_like(sn)], axis=-1).astype(np.float32)

    # 2. Dark cliff rock
    rn = smooth_noise_2d(H, W, rng, (6, 12, 24))
    rt = np.clip(0.28 + 0.24 * rn + rng.normal(0, 0.02, (H, W)), 0.14, 0.65)
    rock = np.stack([rt * 0.88, rt * 0.84, rt * 0.82, np.ones_like(rt)], axis=-1).astype(np.float32)

    # 3. Heavy oak timber
    grain = np.sin(u * 2.0 * np.pi * 6.0 + smooth_noise_2d(H, W, rng, (6,)) * 2.5) * 0.5 + 0.5
    wt = np.clip(0.55 * grain + 0.30 + rng.normal(0, 0.025, (H, W)), 0.1, 1.0)
    timber = np.stack([0.20 + 0.18 * wt, 0.11 + 0.10 * wt, 0.05 + 0.05 * wt, np.ones_like(wt)], axis=-1).astype(np.float32)

    # 4. Slate-blue / royal roof tiles
    tt = np.clip(0.58 + 0.24 * smooth_noise_2d(H, W, rng, (8, 16)), 0.25, 0.92)
    roof = np.stack([0.20 * tt, 0.32 * tt, 0.52 * tt, np.ones_like(tt)], axis=-1).astype(np.float32)

    # 5. Royal heraldic banner (cobalt blue & gold trim)
    gold_edge = ((u < 0.12) | (u > 0.88)).astype(np.float32)
    banner = np.zeros((H, W, 4), dtype=np.float32)
    banner[..., 0] = 0.14 * (1 - gold_edge) + 0.88 * gold_edge
    banner[..., 1] = 0.34 * (1 - gold_edge) + 0.68 * gold_edge
    banner[..., 2] = 0.78 * (1 - gold_edge) + 0.18 * gold_edge
    banner[..., 3] = 1.0

    # 6. Pine foliage & smooth grass
    gn = smooth_noise_2d(H, W, rng, (6, 12, 24))
    gt = np.clip(0.45 + 0.25 * gn, 0.22, 0.85)
    pine = np.stack([0.12 * gt, 0.34 * gt, 0.12 * gt, np.ones_like(gt)], axis=-1).astype(np.float32)

    # 7. Dark reflective lake water
    wn = smooth_noise_2d(H, W, rng, (8, 16))
    wt_col = np.clip(0.35 + 0.25 * wn, 0.15, 0.75)
    water = np.stack([0.08 * wt_col, 0.20 * wt_col, 0.30 * wt_col, np.ones_like(wt_col)], axis=-1).astype(np.float32)

    # 8. Iron & Glow
    iv = np.clip(0.16 + rng.normal(0, 0.015, (H, W)), 0.08, 0.24)
    iron = np.stack([iv, iv, iv * 1.1, np.ones_like(iv)], axis=-1).astype(np.float32)

    rad = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2)
    gf = np.clip(1.0 - rad * 0.7, 0.5, 1.0)
    glow = np.stack([1.0 * gf, 0.70 * gf, 0.22 * gf, np.ones_like(gf)], axis=-1).astype(np.float32)

    return {
        "stone": make_packed_image("tex_ck_stone", W, H, stone),
        "rock": make_packed_image("tex_ck_rock", W, H, rock),
        "timber": make_packed_image("tex_ck_timber", W, H, timber),
        "roof": make_packed_image("tex_ck_roof", W, H, roof),
        "banner": make_packed_image("tex_ck_banner", W, H, banner),
        "pine": make_packed_image("tex_ck_pine", W, H, pine),
        "water": make_packed_image("tex_ck_water", W, H, water),
        "iron": make_packed_image("tex_ck_iron", W, H, iron),
        "glow": make_packed_image("tex_ck_glow", W, H, glow),
    }


def make_mat(name, image, roughness=0.72, metallic=0.0, emission_strength=0.0):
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


def add_bevel(obj, width=0.02, segments=1):
    bev = obj.modifiers.new("Bevel", "BEVEL")
    bev.width = width
    bev.segments = segments
    bev.profile = 0.5
    bev.limit_method = "ANGLE"
    bev.angle_limit = math.radians(30)


def create_box(name, loc, size, mat, col, rot=(0, 0, 0), bevel_w=0.02):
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
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def build_crenellated_tower(name, x, y, z_base, w, d, h, mats, col, has_spire=False):
    # Battered lower plinth + main tower shaft
    create_box(f"{name}_Plinth", (x, y, z_base + 0.5), (w + 0.28, d + 0.28, 1.0), mats["stone"], col, bevel_w=0.03)
    create_box(f"{name}_Shaft", (x, y, z_base + h * 0.5), (w, d, h), mats["stone"], col, bevel_w=0.025)
    # Corbelled parapet collar
    z_top = z_base + h
    create_box(f"{name}_Parapet", (x, y, z_top + 0.14), (w + 0.24, d + 0.24, 0.28), mats["stone"], col, bevel_w=0.02)
    # Merlons around perimeter
    mw = 0.34
    for sx in (-w * 0.5 - 0.02, 0.0, w * 0.5 + 0.02):
        create_box(f"{name}_MerlonF_{sx}", (x + sx, y - d * 0.5 - 0.02, z_top + 0.42), (mw, 0.22, 0.34), mats["stone"], col)
        create_box(f"{name}_MerlonB_{sx}", (x + sx, y + d * 0.5 + 0.02, z_top + 0.42), (mw, 0.22, 0.34), mats["stone"], col)
    create_box(f"{name}_MerlonL", (x - w * 0.5 - 0.02, y, z_top + 0.42), (0.22, mw, 0.34), mats["stone"], col)
    create_box(f"{name}_MerlonR", (x + w * 0.5 + 0.02, y, z_top + 0.42), (0.22, mw, 0.34), mats["stone"], col)

    # Glowing arrow-slit windows
    create_box(f"{name}_WinF", (x, y - d * 0.5 - 0.01, z_base + h * 0.62), (0.24, 0.06, 0.52), mats["glow"], col, bevel_w=0)
    create_box(f"{name}_WinS", (x - w * 0.5 - 0.01, y, z_base + h * 0.62), (0.06, 0.24, 0.52), mats["glow"], col, bevel_w=0)

    if has_spire:
        bpy.ops.mesh.primitive_cone_add(vertices=8, radius1=w * 0.72, radius2=0.08, depth=2.1, location=(x, y, z_top + 1.25))
        sp = bpy.context.active_object
        sp.name = f"{name}_Spire"
        add_box_uv(sp)
        sp.data.materials.append(mats["roof"])
        for c in list(sp.users_collection):
            c.objects.unlink(sp)
        col.objects.link(sp)
        create_box(f"{name}_Pole", (x, y, z_top + 2.65), (0.06, 0.06, 1.15), mats["timber"], col, bevel_w=0.005)
        create_box(f"{name}_Flag", (x + 0.42, y, z_top + 3.0), (0.80, 0.03, 0.36), mats["banner"], col, bevel_w=0.004)


def build_castle_keep():
    clear_scene()
    setup_cycles_optix(samples=64, res_x=960, res_y=540)
    imgs = generate_textures()

    mats = {
        "stone": make_mat("Stone", imgs["stone"], roughness=0.84),
        "rock": make_mat("Rock", imgs["rock"], roughness=0.90),
        "timber": make_mat("Timber", imgs["timber"], roughness=0.68),
        "roof": make_mat("Roof", imgs["roof"], roughness=0.58),
        "banner": make_mat("Banner", imgs["banner"], roughness=0.76),
        "pine": make_mat("Pine", imgs["pine"], roughness=0.88),
        "water": make_mat("Water", imgs["water"], roughness=0.10),
        "iron": make_mat("Iron", imgs["iron"], roughness=0.35, metallic=0.85),
        "glow": make_mat("Glow", imgs["glow"], roughness=0.20, emission_strength=7.0),
    }

    col_keep = bpy.data.collections.new("CastleKeep")
    bpy.context.scene.collection.children.link(col_keep)

    # 1. Rocky Cliff Island & Stone Approach Stairs
    cliff_blocks = [
        ((0.0, 0.8, 0.6), (7.8, 7.2, 2.2), (0.04, -0.03, 0.2)),
        ((-2.8, -0.4, 0.4), (3.6, 3.8, 1.8), (-0.1, 0.12, 0.7)),
        ((2.9, -0.2, 0.5), (3.4, 3.6, 1.9), (0.08, -0.1, -0.5)),
        ((-1.2, 2.4, 1.2), (5.5, 4.2, 2.6), (-0.05, 0.04, 0.1)),
    ]
    for i, (loc, sz, rot) in enumerate(cliff_blocks):
        create_box(f"CliffRock_{i}", loc, sz, mats["rock"], col_keep, rot=rot, bevel_w=0.22)

    # Wide stone stairs leading up from water to Gatehouse
    for si in range(6):
        create_box(f"ApproachStep_{si}", (0.0, -4.6 + si * 0.42, 0.10 + si * 0.22), (2.2 - si * 0.05, 0.52, 0.24), mats["stone"], col_keep, bevel_w=0.02)

    # 2. Twin-Towered Gatehouse + Arched Portcullis + Braziers
    build_crenellated_tower("GateTower_L", -1.45, -2.55, 1.15, 1.25, 1.25, 2.85, mats, col_keep, has_spire=False)
    build_crenellated_tower("GateTower_R", 1.45, -2.55, 1.15, 1.25, 1.25, 2.85, mats, col_keep, has_spire=False)
    # Gatehouse bridge & archway
    create_box("Gate_ArchBridge", (0.0, -2.55, 3.20), (1.85, 1.05, 0.85), mats["stone"], col_keep, bevel_w=0.025)
    create_box("Gate_Door", (0.0, -2.40, 1.95), (1.35, 0.16, 1.55), mats["timber"], col_keep, bevel_w=0.015)
    create_box("Gate_IronBar1", (0.0, -2.49, 2.25), (1.30, 0.04, 0.09), mats["iron"], col_keep, bevel_w=0.005)
    create_box("Gate_IronBar2", (0.0, -2.49, 1.65), (1.30, 0.04, 0.09), mats["iron"], col_keep, bevel_w=0.005)
    # Glowing gatehouse braziers
    for sx in (-0.82, 0.82):
        create_box(f"Brazier_{sx}", (sx, -3.22, 1.85), (0.22, 0.22, 0.22), mats["glow"], col_keep, bevel_w=0.03)

    # 3. Crenellated Curtain Walls & Flanking Bastion Towers
    create_box("Curtain_L", (-2.65, -0.65, 2.35), (0.75, 3.60, 2.30), mats["stone"], col_keep, rot=(0, 0, math.radians(-16)), bevel_w=0.025)
    create_box("Curtain_R", (2.65, -0.65, 2.35), (0.75, 3.60, 2.30), mats["stone"], col_keep, rot=(0, 0, math.radians(16)), bevel_w=0.025)
    for mi in range(3):
        my = -1.65 + mi * 1.0
        create_box(f"Curtain_MerlonL_{mi}", (-2.85 + mi * 0.25, my, 3.66), (0.38, 0.42, 0.34), mats["stone"], col_keep, rot=(0, 0, math.radians(-16)))
        create_box(f"Curtain_MerlonR_{mi}", (2.85 - mi * 0.25, my, 3.66), (0.38, 0.42, 0.34), mats["stone"], col_keep, rot=(0, 0, math.radians(16)))
    for gx in (-0.45, 0.45):
        create_box(f"Gate_Merlon_{gx}", (gx, -2.96, 3.78), (0.36, 0.22, 0.32), mats["stone"], col_keep)
    build_crenellated_tower("Bastion_L", -3.15, 1.15, 1.35, 1.45, 1.45, 3.45, mats, col_keep, has_spire=True)
    build_crenellated_tower("Bastion_R", 3.15, 1.15, 1.35, 1.45, 1.45, 3.45, mats, col_keep, has_spire=False)

    # 4. CENTRAL HERO KEEP CITADEL + Timber Hoarding + Closed Gables + Spire + Heraldic Banners
    # Main Keep block
    create_box("Keep_Main", (0.0, 1.45, 3.85), (3.60, 3.10, 4.60), mats["stone"], col_keep, bevel_w=0.03)
    # Overhanging timber hoarding / machicolation gallery near top of keep + corbel struts
    create_box("Keep_Hoarding", (0.0, 1.45, 5.55), (4.05, 3.55, 0.95), mats["timber"], col_keep, bevel_w=0.025)
    for cx in (-1.5, -0.5, 0.5, 1.5):
        create_box(f"Keep_Corbel_{cx}", (cx, -0.22, 4.95), (0.18, 0.32, 0.42), mats["timber"], col_keep, rot=(math.radians(28), 0, 0), bevel_w=0.012)
    # Closed gable triangles under Keep roof
    for gy in (-0.28, 3.18):
        bm_kg = bmesh.new()
        v1 = bm_kg.verts.new((-1.88, gy, 6.02))
        v2 = bm_kg.verts.new((1.88, gy, 6.02))
        v3 = bm_kg.verts.new((0.0, gy, 7.28))
        bm_kg.faces.new((v1, v2, v3) if gy < 1.45 else (v2, v1, v3))
        bmesh.ops.recalc_face_normals(bm_kg, faces=bm_kg.faces)
        kgm = bpy.data.meshes.new(f"Keep_Gable_{gy}")
        bm_kg.to_mesh(kgm)
        bm_kg.free()
        kgobj = bpy.data.objects.new(f"Keep_Gable_{gy}", kgm)
        col_keep.objects.link(kgobj)
        kgobj.modifiers.new("Sol", "SOLIDIFY").thickness = 0.14
        add_box_uv(kgobj)
        kgobj.data.materials.append(mats["timber"])

    # Pitched royal-blue Keep roof
    create_box("Keep_RoofL", (-0.98, 1.45, 6.65), (2.35, 3.85, 0.14), mats["roof"], col_keep, rot=(0, math.radians(-34), 0), bevel_w=0.02)
    create_box("Keep_RoofR", (0.98, 1.45, 6.65), (2.35, 3.85, 0.14), mats["roof"], col_keep, rot=(0, math.radians(34), 0), bevel_w=0.02)
    create_box("Keep_Ridge", (0.0, 1.45, 7.35), (0.32, 3.95, 0.22), mats["timber"], col_keep, bevel_w=0.02)

    # Tall Citadel Watch-Spire rising from back-left of Keep
    build_crenellated_tower("Citadel_Spire", -1.35, 2.25, 5.20, 1.40, 1.40, 3.20, mats, col_keep, has_spire=True)

    # Glowing Keep Windows + Prominent Heraldic Banners on Keep & Gatehouse
    for wx in (-0.95, 0.0, 0.95):
        create_box(f"Keep_Win_{wx}", (wx, -0.12, 4.45), (0.36, 0.08, 0.68), mats["glow"], col_keep, bevel_w=0)
    for bx in (-1.25, 1.25):
        create_box(f"Keep_Banner_{bx}", (bx, -0.60, 5.25), (0.58, 0.05, 1.35), mats["banner"], col_keep, bevel_w=0.008)
        create_box(f"Keep_BannerBar_{bx}", (bx, -0.60, 5.95), (0.74, 0.10, 0.10), mats["timber"], col_keep, bevel_w=0.01)
    create_box("Gate_Banner", (0.0, -3.10, 3.05), (0.68, 0.05, 1.15), mats["banner"], col_keep, bevel_w=0.008)
    create_box("Gate_BannerBar", (0.0, -3.10, 3.65), (0.84, 0.10, 0.10), mats["timber"], col_keep, bevel_w=0.01)

    # 5. Stylized Pine Trees on Cliff Ledges + Reflective Lake + Sunset/Twilight Lighting
    col_env = bpy.data.collections.new("DioramaEnv")
    bpy.context.scene.collection.children.link(col_env)
    for ti, (tx, ty, tz, sc) in enumerate([(-3.55, -1.55, 1.15, 1.1), (-4.05, -1.95, 1.05, 0.85), (3.45, -1.45, 1.20, 1.15), (3.95, -1.85, 1.05, 0.90)]):
        bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.48 * sc, radius2=0.05, depth=1.45 * sc, location=(tx, ty, tz + 0.70 * sc))
        tr = bpy.context.active_object
        tr.name = f"Pine_{ti}"
        add_box_uv(tr)
        tr.data.materials.append(mats["pine"])
        for c in list(tr.users_collection):
            c.objects.unlink(tr)
        col_env.objects.link(tr)

    create_box("LakeWater", (0.0, 0.0, -0.05), (64.0, 64.0, 0.10), mats["water"], col_env, bevel_w=0)

    world = bpy.data.worlds.new("CastleWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.14, 0.18, 0.28, 1.0)
    bg.inputs["Strength"].default_value = 1.25

    sun = bpy.data.lights.new("GoldenSun", type="AREA")
    sun.energy = 1800.0
    sun.color = (1.0, 0.78, 0.45)
    sun.size = 8.0
    sun_obj = bpy.data.objects.new("GoldenSun", sun)
    sun_obj.location = (10.5, -8.5, 10.5)
    sun_obj.rotation_euler = (math.radians(50), 0, math.radians(50))
    col_env.objects.link(sun_obj)

    rim = bpy.data.lights.new("CoolRim", type="AREA")
    rim.energy = 750.0
    rim.color = (0.48, 0.68, 1.0)
    rim.size = 8.0
    rim_obj = bpy.data.objects.new("CoolRim", rim)
    rim_obj.location = (-10.5, -4.0, 9.0)
    rim_obj.rotation_euler = (math.radians(55), 0, math.radians(-68))
    col_env.objects.link(rim_obj)

    for bx in (-0.82, 0.82):
        pl = bpy.data.lights.new(f"BrazierLight_{bx}", type="POINT")
        pl.energy = 85.0
        pl.color = (1.0, 0.58, 0.18)
        pl.shadow_soft_size = 0.25
        po = bpy.data.objects.new(f"BrazierLight_{bx}", pl)
        po.location = (bx, -3.55, 1.95)
        col_env.objects.link(po)

    cam = bpy.data.cameras.new("MainCam")
    cam.lens = 32.0
    cam_obj = bpy.data.objects.new("MainCam", cam)
    cam_obj.location = (8.2, -21.8, 8.2)
    direction = Vector((0.0, 0.6, 4.4)) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col_env.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    render_path = os.path.join(OUT_DIR, f"render_{VERSION}.png")
    bpy.context.scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(OUT_DIR, "castle_keep.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    bpy.ops.object.select_all(action="DESELECT")
    for obj in col_keep.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "castle_keep.glb")
    bpy.ops.export_scene.gltf(filepath=glb_path, use_selection=True, export_format="GLB", export_apply=True, export_image_format="AUTO")
    print(f"DONE {VERSION}: {render_path}, {blend_path}, {glb_path}")


if __name__ == "__main__":
    build_castle_keep()
