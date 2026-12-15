import bpy
import bmesh
import math
import os
import numpy as np
from mathutils import Vector

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\structures\07_stylized_biome_kit"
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
    rng = np.random.default_rng(707)
    W, H = 512, 512
    yy, xx = np.mgrid[0:H, 0:W]
    u = xx / W
    v = yy / H

    # 1. Smooth Ghibli Grass (zero grid/checker artifacts)
    gn = smooth_noise_2d(H, W, rng, (6, 12, 24))
    gt = np.clip(0.55 + 0.30 * gn + rng.normal(0, 0.015, (H, W)), 0.25, 0.95)
    grass = np.stack([0.22 * gt, 0.52 * gt, 0.18 * gt, np.ones_like(gt)], axis=-1).astype(np.float32)

    # 2. Lush Foliage Canopy (vibrant lime-to-emerald gradient)
    fn = smooth_noise_2d(H, W, rng, (6, 12, 24))
    ft = np.clip(0.50 + 0.35 * fn + 0.15 * v, 0.2, 1.0)
    foliage = np.stack([0.20 * ft + 0.08 * v, 0.58 * ft + 0.12 * v, 0.16 * ft, np.ones_like(ft)], axis=-1).astype(np.float32)

    # 3. Soil / Earth Underside
    sn = smooth_noise_2d(H, W, rng, (6, 14))
    st = np.clip(0.45 + 0.25 * sn, 0.2, 0.85)
    soil = np.stack([0.36 * st, 0.22 * st, 0.12 * st, np.ones_like(st)], axis=-1).astype(np.float32)

    # 4. Warm Bark & Bridge Wood
    grain = np.sin(u * 2.0 * np.pi * 7.0 + smooth_noise_2d(H, W, rng, (6,)) * 2.5) * 0.5 + 0.5
    wt = np.clip(0.55 * grain + 0.30 + rng.normal(0, 0.02, (H, W)), 0.1, 1.0)
    wood = np.stack([0.24 + 0.20 * wt, 0.14 + 0.12 * wt, 0.07 + 0.06 * wt, np.ones_like(wt)], axis=-1).astype(np.float32)

    # 5. Cliff Stone
    rn = smooth_noise_2d(H, W, rng, (6, 14, 28))
    rt = np.clip(0.42 + 0.28 * rn + rng.normal(0, 0.02, (H, W)), 0.2, 0.85)
    stone = np.stack([rt * 0.85, rt * 0.88, rt * 0.94, np.ones_like(rt)], axis=-1).astype(np.float32)

    # 6. Hemp Rope
    rp = np.sin((u + v) * 2.0 * np.pi * 14.0) * 0.12 + 0.65
    rope = np.stack([0.74 * rp, 0.60 * rp, 0.38 * rp, np.ones_like(rp)], axis=-1).astype(np.float32)

    # 7. Stylized Teal Stream Water
    wn = smooth_noise_2d(H, W, rng, (8, 16))
    foam = np.clip((wn - 0.68) * 3.5, 0, 1)
    water = np.zeros((H, W, 4), dtype=np.float32)
    water[..., 0] = 0.10 + 0.55 * foam
    water[..., 1] = 0.58 + 0.32 * foam
    water[..., 2] = 0.72 + 0.24 * foam
    water[..., 3] = 1.0

    # 8. Cyan Rune Crystal Glow & Warm Campfire Glow
    cy_f = np.clip(0.65 + 0.35 * v, 0.4, 1.0)
    crystal = np.stack([0.18 * cy_f, 0.88 * cy_f, 1.0 * cy_f, np.ones_like(cy_f)], axis=-1).astype(np.float32)

    rad = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2)
    ff = np.clip(1.0 - rad * 0.7, 0.5, 1.0)
    fire = np.stack([1.0 * ff, 0.55 * ff, 0.12 * ff, np.ones_like(ff)], axis=-1).astype(np.float32)

    return {
        "grass": make_packed_image("tex_bio_grass", W, H, grass),
        "foliage": make_packed_image("tex_bio_foliage", W, H, foliage),
        "soil": make_packed_image("tex_bio_soil", W, H, soil),
        "wood": make_packed_image("tex_bio_wood", W, H, wood),
        "stone": make_packed_image("tex_bio_stone", W, H, stone),
        "rope": make_packed_image("tex_bio_rope", W, H, rope),
        "water": make_packed_image("tex_bio_water", W, H, water),
        "crystal": make_packed_image("tex_bio_crystal", W, H, crystal),
        "fire": make_packed_image("tex_bio_fire", W, H, fire),
    }


def make_mat(name, image, roughness=0.75, metallic=0.0, emission_strength=0.0):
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


def create_beam(name, p1, p2, tx, ty, mat, col, bevel_w=0.015):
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
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)
    return obj


def build_stylized_tree(prefix, base_loc, scale, lean_x, mats, col):
    bx, by, bz = base_loc
    # Multi-segment wind-swept trunk
    pts = [
        (bx, by, bz),
        (bx + lean_x * 0.25 * scale, by + 0.1 * scale, bz + 1.0 * scale),
        (bx + lean_x * 0.70 * scale, by - 0.1 * scale, bz + 2.1 * scale),
        (bx + lean_x * 1.15 * scale, by + 0.05 * scale, bz + 3.0 * scale),
    ]
    for i in range(len(pts) - 1):
        w = (0.32 - i * 0.07) * scale
        create_beam(f"{prefix}_Trunk_{i}", pts[i], pts[i + 1], w, w, mats["wood"], col, bevel_w=0.02)

    # Flared root buttresses
    for ri, ang in enumerate((0.4, 2.2, 4.1)):
        rx = bx + 0.38 * scale * math.cos(ang)
        ry = by + 0.38 * scale * math.sin(ang)
        create_beam(f"{prefix}_Root_{ri}", (rx, ry, bz), (bx, by, bz + 0.55 * scale), 0.15 * scale, 0.15 * scale, mats["wood"], col, bevel_w=0.015)

    # Forked branches + fluffy Ghibli foliage clusters
    top = pts[-1]
    create_beam(f"{prefix}_BranchL", (top[0], top[1], top[2] - 0.35 * scale), (top[0] - 0.72 * scale, top[1] - 0.25 * scale, top[2] + 0.15 * scale), 0.13 * scale, 0.13 * scale, mats["wood"], col)
    create_beam(f"{prefix}_BranchR", (top[0], top[1], top[2] - 0.25 * scale), (top[0] + 0.68 * scale, top[1] + 0.30 * scale, top[2] + 0.20 * scale), 0.12 * scale, 0.12 * scale, mats["wood"], col)
    clusters = [
        (top[0], top[1], top[2] + 0.45 * scale, 1.15 * scale),
        (top[0] - 0.85 * scale, top[1] - 0.35 * scale, top[2] + 0.15 * scale, 0.85 * scale),
        (top[0] + 0.80 * scale, top[1] + 0.40 * scale, top[2] + 0.20 * scale, 0.80 * scale),
        (top[0] + 0.20 * scale, top[1] - 0.75 * scale, top[2] + 0.05 * scale, 0.72 * scale),
        (top[0] - 0.25 * scale, top[1] + 0.65 * scale, top[2] + 0.65 * scale, 0.78 * scale),
    ]
    for ci, (cx, cy, cz, cr) in enumerate(clusters):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=cr, location=(cx, cy, cz))
        fl = bpy.context.active_object
        fl.name = f"{prefix}_Canopy_{ci}"
        fl.scale = (1.12, 1.08, 0.78)
        bpy.ops.object.shade_smooth()
        add_box_uv(fl)
        fl.data.materials.append(mats["foliage"])
        for c in list(fl.users_collection):
            c.objects.unlink(fl)
        col.objects.link(fl)


def build_biome_kit():
    clear_scene()
    setup_cycles_optix(samples=64, res_x=960, res_y=540)
    imgs = generate_textures()

    mats = {
        "grass": make_mat("Grass", imgs["grass"], roughness=0.88),
        "foliage": make_mat("Foliage", imgs["foliage"], roughness=0.80),
        "soil": make_mat("Soil", imgs["soil"], roughness=0.92),
        "wood": make_mat("Wood", imgs["wood"], roughness=0.70),
        "stone": make_mat("Stone", imgs["stone"], roughness=0.84),
        "rope": make_mat("Rope", imgs["rope"], roughness=0.88),
        "water": make_mat("Water", imgs["water"], roughness=0.12),
        "crystal": make_mat("Crystal", imgs["crystal"], roughness=0.18, emission_strength=5.5),
        "fire": make_mat("Fire", imgs["fire"], roughness=0.20, emission_strength=8.0),
    }

    col_kit = bpy.data.collections.new("BiomeKit")
    bpy.context.scene.collection.children.link(col_kit)

    # 1. Layered Isometric Diorama Base (Left & Right grassy banks + stream channel)
    create_box("Soil_Base", (0.0, 0.0, -0.38), (11.2, 8.8, 0.65), mats["soil"], col_kit, bevel_w=0.04)
    create_box("Grass_BankL", (-3.25, 0.0, 0.0), (4.6, 8.7, 0.28), mats["grass"], col_kit, bevel_w=0.05)
    create_box("Grass_BankR", (3.25, 0.0, 0.0), (4.6, 8.7, 0.28), mats["grass"], col_kit, bevel_w=0.05)
    create_box("Stream_Water", (0.0, 0.0, -0.10), (2.2, 8.65, 0.12), mats["water"], col_kit, bevel_w=0.0)

    # 2. Wind-Swept Ghibli Trees (Left bank hero tree + Right bank companion tree)
    build_stylized_tree("HeroTree_L", (-3.1, 1.8, 0.10), 1.15, 0.65, mats, col_kit)
    build_stylized_tree("CompTree_R", (3.7, 2.5, 0.10), 0.90, -0.45, mats, col_kit)

    # Stylized low-poly bushes & mushrooms near tree roots
    for bi, (bx, by, br) in enumerate([(-2.1, 2.2, 0.48), (-3.8, 0.5, 0.42), (2.2, 2.6, 0.44), (4.2, -0.8, 0.38)]):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=br, location=(bx, by, 0.22))
        b_obj = bpy.context.active_object
        b_obj.name = f"Bush_{bi}"
        b_obj.scale = (1.2, 1.1, 0.75)
        bpy.ops.object.shade_smooth()
        add_box_uv(b_obj)
        b_obj.data.materials.append(mats["foliage"])
        for c in list(b_obj.users_collection):
            c.objects.unlink(b_obj)
        col_kit.objects.link(b_obj)

    # 3. Layered Mossy Cliff Boulders + Glowing Rune Crystals + Rune Obelisk
    cliff_specs = [
        ((-4.2, 2.8, 0.55), (1.8, 1.5, 1.1), (0.08, -0.1, 0.3)),
        ((-4.5, 1.5, 0.35), (1.3, 1.4, 0.7), (-0.1, 0.12, 0.8)),
        ((-3.6, 3.1, 0.95), (1.0, 0.9, 0.65), (0.14, 0.08, -0.5)),
        ((4.1, 2.6, 0.65), (1.9, 1.6, 1.3), (-0.06, 0.08, -0.4)),
        ((4.4, 1.2, 0.38), (1.2, 1.3, 0.75), (0.1, -0.05, 0.2)),
        ((3.6, 3.1, 1.10), (1.1, 1.0, 0.70), (-0.12, -0.08, 0.6)),
    ]
    for ci, (loc, sz, rot) in enumerate(cliff_specs):
        create_box(f"CliffBoulder_{ci}", loc, sz, mats["stone"], col_kit, rot=rot, bevel_w=0.14)
        # Mossy grass cap on boulder top
        create_box(f"BoulderMoss_{ci}", (loc[0], loc[1], loc[2] + sz[2] * 0.45), (sz[0] * 0.85, sz[1] * 0.85, 0.14), mats["grass"], col_kit, rot=rot, bevel_w=0.04)

    # Rune Obelisk + Glowing Cyan Crystal Cluster on Right Cliff
    create_box("Rune_Obelisk", (3.4, 0.8, 1.05), (0.55, 0.55, 1.95), mats["stone"], col_kit, rot=(0.04, -0.06, 0.25), bevel_w=0.05)
    create_box("Rune_GlowBand", (3.4, 0.8, 1.35), (0.58, 0.58, 0.14), mats["crystal"], col_kit, rot=(0.04, -0.06, 0.25), bevel_w=0.01)

    crystals = [
        ((2.65, 1.05, 0.55), 0.18, 1.15, (0.25, -0.35, 0.2)),
        ((2.95, 1.25, 0.42), 0.14, 0.82, (-0.30, -0.20, 0.8)),
        ((2.45, 0.85, 0.36), 0.12, 0.68, (0.35, 0.25, -0.3)),
    ]
    for k, (cloc, cr, ch, crot) in enumerate(crystals):
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=cr, radius2=0.02, depth=ch, location=cloc, rotation=crot)
        cr_obj = bpy.context.active_object
        cr_obj.name = f"RuneCrystal_{k}"
        add_box_uv(cr_obj)
        cr_obj.data.materials.append(mats["crystal"])
        for c in list(cr_obj.users_collection):
            c.objects.unlink(cr_obj)
        col_kit.objects.link(cr_obj)

    # 4. Rope-and-Plank Suspension Footbridge spanning the stream (y = -0.3)
    by = -0.30
    # 4 Anchor posts (2 per bank)
    for px in (-1.35, 1.35):
        for py_off in (-0.52, 0.52):
            create_beam(f"BridgePost_{px}_{py_off}", (px, by + py_off, 0.05), (px, by + py_off, 1.05), 0.12, 0.12, mats["wood"], col_kit)

    # 9 Slightly arched weathered wooden planks
    n_planks = 9
    for pi in range(n_planks):
        t = pi / (n_planks - 1)
        px = -1.20 + t * 2.40
        arch_z = 0.22 + math.sin(t * math.pi) * 0.16
        tilt = (0.5 - t) * 0.10
        create_box(f"BridgePlank_{pi}", (px, by, arch_z), (0.24, 1.05, 0.06), mats["wood"], col_kit, rot=(0, tilt, 0), bevel_w=0.01)

    # Catenary Rope Handrails & Hangers
    for py_off in (-0.52, 0.52):
        n_seg = 6
        for si in range(n_seg):
            t0, t1 = si / n_seg, (si + 1) / n_seg
            x0, x1 = -1.35 + t0 * 2.70, -1.35 + t1 * 2.70
            z0 = 0.98 - math.sin(t0 * math.pi) * 0.22
            z1 = 0.98 - math.sin(t1 * math.pi) * 0.22
            create_beam(f"BridgeRope_{py_off}_{si}", (x0, by + py_off, z0), (x1, by + py_off, z1), 0.04, 0.04, mats["rope"], col_kit, bevel_w=0.004)
            if si > 0:
                plank_z = 0.22 + math.sin(t0 * math.pi) * 0.16
                create_beam(f"RopeHanger_{py_off}_{si}", (x0, by + py_off, z0), (x0, by + py_off, plank_z), 0.028, 0.028, mats["rope"], col_kit, bevel_w=0.003)

    # 5. Campfire (Left-front bank) + Wooden Signpost (Right-front bank)
    cfx, cfy = -2.35, -2.05
    for si in range(8):
        ang = si * (2.0 * math.pi / 8.0)
        create_box(f"CampStone_{si}", (cfx + 0.42 * math.cos(ang), cfy + 0.42 * math.sin(ang), 0.18), (0.20, 0.18, 0.14), mats["stone"], col_kit, rot=(0, 0, ang), bevel_w=0.03)
    for li, ang in enumerate((0.2, 1.25, 2.3)):
        create_beam(f"CampLog_{li}", (cfx - 0.32 * math.cos(ang), cfy - 0.32 * math.sin(ang), 0.16), (cfx + 0.32 * math.cos(ang), cfy + 0.32 * math.sin(ang), 0.26), 0.10, 0.10, mats["wood"], col_kit)
    bpy.ops.mesh.primitive_cone_add(vertices=7, radius1=0.22, radius2=0.02, depth=0.46, location=(cfx, cfy, 0.40))
    flm = bpy.context.active_object
    flm.name = "Campfire_Flame"
    add_box_uv(flm)
    flm.data.materials.append(mats["fire"])
    for c in list(flm.users_collection):
        c.objects.unlink(flm)
    col_kit.objects.link(flm)
    # Campfire log bench & wooden crate
    create_beam("CampBench", (cfx - 1.1, cfy - 0.55, 0.22), (cfx - 0.75, cfy + 0.55, 0.22), 0.22, 0.22, mats["wood"], col_kit)
    create_box("CampCrate", (cfx - 1.15, cfy + 0.75, 0.34), (0.45, 0.45, 0.42), mats["wood"], col_kit, rot=(0, 0, 0.35), bevel_w=0.02)

    # Stylized grass tufts around campfire & tree roots
    for gi, (gx, gy) in enumerate([(-2.8, -1.6), (-1.7, -2.5), (1.9, -1.5), (3.1, -2.3)]):
        for bl in (-0.22, 0.0, 0.22):
            create_box(f"BiomeGrass_{gi}_{bl:.1f}", (gx + bl * 0.14, gy, 0.22), (0.05, 0.04, 0.26), mats["foliage"], col_kit, rot=(0.15, bl, gi * 0.7), bevel_w=0.004)

    # Wooden Signpost + Capped Hanging Lantern
    sx, sy = 2.45, -1.95
    create_beam("Sign_Post", (sx, sy, 0.05), (sx, sy, 1.62), 0.11, 0.11, mats["wood"], col_kit)
    create_box("Sign_Board1", (sx + 0.18, sy, 1.34), (0.68, 0.05, 0.22), mats["wood"], col_kit, rot=(0, 0, math.radians(-12)), bevel_w=0.01)
    create_box("Sign_Board2", (sx - 0.15, sy - 0.04, 1.04), (0.62, 0.05, 0.20), mats["wood"], col_kit, rot=(0, 0, math.radians(15)), bevel_w=0.01)
    create_box("Sign_Lantern", (sx + 0.45, sy - 0.08, 1.12), (0.14, 0.14, 0.18), mats["fire"], col_kit, bevel_w=0.01)
    create_box("Sign_LanternCap", (sx + 0.45, sy - 0.08, 1.23), (0.19, 0.19, 0.06), mats["wood"], col_kit, bevel_w=0.008)

    # Stepping stones & stylized grass tufts
    for sti, (stx, sty) in enumerate([(-0.35, -2.1), (0.35, -2.5), (-0.25, 2.2), (0.40, 2.6)]):
        create_box(f"StepStone_{sti}", (stx, sty, -0.02), (0.45, 0.38, 0.14), mats["stone"], col_kit, rot=(0, 0, sti * 0.7), bevel_w=0.04)

    # 6. Studio-Grade Ghibli/Twilight Lighting & Camera
    col_env = bpy.data.collections.new("DioramaEnv")
    bpy.context.scene.collection.children.link(col_env)

    world = bpy.data.worlds.new("BiomeWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.05, 0.09, 0.19, 1.0)
    bg.inputs["Strength"].default_value = 1.3

    sun = bpy.data.lights.new("WarmSun", type="AREA")
    sun.energy = 1100.0
    sun.color = (1.0, 0.86, 0.65)
    sun.size = 7.0
    sun_obj = bpy.data.objects.new("WarmSun", sun)
    sun_obj.location = (-7.5, -8.5, 9.5)
    sun_obj.rotation_euler = (math.radians(48), 0, math.radians(-38))
    col_env.objects.link(sun_obj)

    rim = bpy.data.lights.new("CoolRim", type="AREA")
    rim.energy = 480.0
    rim.color = (0.48, 0.74, 1.0)
    rim.size = 7.0
    rim_obj = bpy.data.objects.new("CoolRim", rim)
    rim_obj.location = (8.5, 6.5, 8.0)
    rim_obj.rotation_euler = (math.radians(52), 0, math.radians(130))
    col_env.objects.link(rim_obj)

    for nm, loc, col_rgb, en in [
        ("CampLight", (cfx, cfy, 0.65), (1.0, 0.55, 0.16), 110.0),
        ("CrystalLight", (2.65, 1.05, 0.95), (0.20, 0.85, 1.0), 85.0),
    ]:
        pl = bpy.data.lights.new(nm, type="POINT")
        pl.energy = en
        pl.color = col_rgb
        pl.shadow_soft_size = 0.25
        po = bpy.data.objects.new(nm, pl)
        po.location = loc
        col_env.objects.link(po)

    cam = bpy.data.cameras.new("MainCam")
    cam.lens = 35.0
    cam_obj = bpy.data.objects.new("MainCam", cam)
    cam_obj.location = (-6.2, -12.6, 7.2)
    direction = Vector((0.0, 0.2, 1.15)) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col_env.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    render_path = os.path.join(OUT_DIR, f"render_{VERSION}.png")
    bpy.context.scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(OUT_DIR, "stylized_biome_kit.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    bpy.ops.object.select_all(action="DESELECT")
    for obj in col_kit.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "stylized_biome_kit.glb")
    bpy.ops.export_scene.gltf(filepath=glb_path, use_selection=True, export_format="GLB", export_apply=True, export_image_format="AUTO")
    print(f"DONE {VERSION}: {render_path}, {blend_path}, {glb_path}")


if __name__ == "__main__":
    build_biome_kit()
