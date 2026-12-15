import bpy
import bmesh
import math
import os
import numpy as np
from mathutils import Vector

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\structures\03_medieval_watchtower"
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
    rng = np.random.default_rng(303)
    W, H = 512, 512
    yy, xx = np.mgrid[0:H, 0:W]
    u = xx / W
    v = yy / H

    # 1. Cool-warm weathered castle stone (seamless)
    rows, cols = 10.0, 5.0
    ri = np.floor(v * rows)
    bu = (u * cols + 0.5 * (ri % 2)) % 1.0
    bv = (v * rows) % 1.0
    mortar = ((bu < 0.05) | (bu > 0.95) | (bv < 0.07)).astype(np.float32)
    svar = 0.85 + 0.04 * ((ri * 11 + np.floor(u * cols)) % 5)
    sn = np.clip((0.55 * svar + rng.normal(0, 0.03, (H, W))) * (1.0 - 0.30 * mortar), 0.18, 0.92)
    stone = np.stack([sn * 0.86, sn * 0.87, sn * 0.92, np.ones_like(sn)], axis=-1).astype(np.float32)

    # 2. Dark weathered oak timber
    grain = np.sin(u * 2.0 * np.pi * 6.0 + np.sin(v * 2.0 * np.pi * 2.0) * 1.4) * 0.5 + 0.5
    wt = np.clip(0.55 * grain + 0.30 + rng.normal(0, 0.03, (H, W)), 0.1, 1.0)
    timber = np.stack([0.20 + 0.18 * wt, 0.12 + 0.10 * wt, 0.06 + 0.05 * wt, np.ones_like(wt)], axis=-1).astype(np.float32)

    # 3. Warm cream-ochre wattle & daub plaster
    pt = np.clip(0.76 + 0.08 * np.sin(u * 2.0 * np.pi * 3.0) + rng.normal(0, 0.03, (H, W)), 0.25, 0.95)
    plaster = np.stack([0.82 * pt, 0.72 * pt, 0.54 * pt, np.ones_like(pt)], axis=-1).astype(np.float32)

    # 4. Warm terracotta roof tiles (Polygon Runway orange-terracotta)
    tt = np.clip(0.68 + 0.16 * np.sin(v * 2.0 * np.pi * 4.0) + rng.normal(0, 0.03, (H, W)), 0.25, 0.98)
    roof = np.stack([0.76 * tt, 0.32 * tt, 0.16 * tt, np.ones_like(tt)], axis=-1).astype(np.float32)

    # 5. Grassy cliff mound (organic multi-freq noise)
    gn = (
        0.52
        + 0.10 * np.sin(u * 2.0 * np.pi * 2.0 + v * 2.0 * np.pi)
        + 0.07 * np.cos(v * 2.0 * np.pi * 5.0 - u * 2.0 * np.pi * 3.0)
        + rng.normal(0, 0.035, (H, W))
    )
    gt = np.clip(gn, 0.2, 0.95)
    grass = np.stack([0.22 * gt, 0.44 * gt, 0.14 * gt, np.ones_like(gt)], axis=-1).astype(np.float32)

    # 6. Rock (mortarless mottled stone for boulders), Iron, Banner Blue, Glow
    rk = np.clip(0.45 + 0.14 * np.sin(u * 2.0 * np.pi * 2.0) * np.cos(v * 2.0 * np.pi * 2.0) + rng.normal(0, 0.04, (H, W)), 0.2, 0.85)
    rock = np.stack([rk * 0.85, rk * 0.87, rk * 0.90, np.ones_like(rk)], axis=-1).astype(np.float32)

    iv = np.clip(0.16 + rng.normal(0, 0.015, (H, W)), 0.08, 0.25)
    iron = np.stack([iv, iv, iv * 1.1, np.ones_like(iv)], axis=-1).astype(np.float32)

    bv_tex = np.clip(0.65 + 0.12 * np.sin(u * 2.0 * np.pi * 4.0) + rng.normal(0, 0.02, (H, W)), 0.3, 0.95)
    banner = np.stack([0.15 * bv_tex, 0.38 * bv_tex, 0.76 * bv_tex, np.ones_like(bv_tex)], axis=-1).astype(np.float32)

    rad = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2)
    gf = np.clip(1.0 - rad * 0.75, 0.5, 1.0)
    glow = np.stack([1.0 * gf, 0.72 * gf, 0.24 * gf, np.ones_like(gf)], axis=-1).astype(np.float32)

    return {
        "stone": make_packed_image("tex_wt_stone", W, H, stone),
        "timber": make_packed_image("tex_wt_timber", W, H, timber),
        "plaster": make_packed_image("tex_wt_plaster", W, H, plaster),
        "roof": make_packed_image("tex_wt_roof", W, H, roof),
        "grass": make_packed_image("tex_wt_grass", W, H, grass),
        "rock": make_packed_image("tex_wt_rock", W, H, rock),
        "iron": make_packed_image("tex_wt_iron", W, H, iron),
        "banner": make_packed_image("tex_wt_banner", W, H, banner),
        "glow": make_packed_image("tex_wt_glow", W, H, glow),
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


def create_tapered_prism(name, rings, sides, mat, collection, bevel_w=0.02):
    """Build a multi-ring radial prism from [(z, radius, offset_x, offset_y), ...]."""
    bm = bmesh.new()
    vert_rings = []
    for z, r, ox, oy in rings:
        ring = []
        for s in range(sides):
            ang = s * (2.0 * math.pi / sides) + math.pi / sides
            ring.append(bm.verts.new((r * math.cos(ang) + ox, r * math.sin(ang) + oy, z)))
        vert_rings.append(ring)

    bm.faces.new(list(reversed(vert_rings[0])))
    for ri in range(len(vert_rings) - 1):
        r0, r1 = vert_rings[ri], vert_rings[ri + 1]
        for s in range(sides):
            sn = (s + 1) % sides
            bm.faces.new((r0[s], r0[sn], r1[sn], r1[s]))
    bm.faces.new(vert_rings[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    add_box_uv(obj)
    if bevel_w > 0:
        add_bevel(obj, width=bevel_w, segments=1)
    obj.data.materials.append(mat)
    return obj


def build_watchtower():
    clear_scene()
    setup_cycles_optix(samples=64, res_x=960, res_y=540)
    imgs = generate_textures()

    mat_stone = make_mat("Stone", imgs["stone"], roughness=0.84)
    mat_timber = make_mat("Timber", imgs["timber"], roughness=0.68)
    mat_plaster = make_mat("Plaster", imgs["plaster"], roughness=0.86)
    mat_roof = make_mat("Roof", imgs["roof"], roughness=0.62)
    mat_grass = make_mat("Grass", imgs["grass"], roughness=0.90)
    mat_rock = make_mat("Rock", imgs["rock"], roughness=0.88)
    mat_iron = make_mat("Iron", imgs["iron"], roughness=0.35, metallic=0.85)
    mat_banner = make_mat("Banner", imgs["banner"], roughness=0.78)
    mat_glow = make_mat("Glow", imgs["glow"], roughness=0.22, emission_strength=6.5)

    col_tower = bpy.data.collections.new("Watchtower")
    bpy.context.scene.collection.children.link(col_tower)

    sides = 10

    # 1. Tier 1: Flared Stone Foundation + Cornice + Tapered Stone Shaft
    create_tapered_prism(
        "Stone_Base",
        [(0.0, 1.72, 0.0, 0.0), (1.35, 1.28, 0.0, 0.0), (1.45, 1.38, 0.0, 0.0), (1.58, 1.36, 0.0, 0.0)],
        sides,
        mat_stone,
        col_tower,
        bevel_w=0.025,
    )
    shaft_obj = create_tapered_prism(
        "Stone_Shaft",
        [(1.55, 1.22, 0.0, 0.0), (2.85, 1.15, 0.03, -0.02), (4.05, 1.10, 0.05, -0.03)],
        sides,
        mat_stone,
        col_tower,
        bevel_w=0.02,
    )

    # Protruding stylized stone bricks on shaft & base
    rng = np.random.default_rng(77)
    for bi in range(18):
        ang = rng.uniform(0, 2.0 * math.pi)
        bz = rng.uniform(0.35, 3.75)
        br = 1.48 if bz < 1.35 else 1.16
        # Skip front door zone
        if bz < 1.45 and -2.2 < ang < -0.9:
            continue
        bx = br * math.cos(ang)
        by = br * math.sin(ang)
        create_box(f"StoneBrick_{bi}", (bx, by, bz), (0.28, 0.16, 0.14), mat_stone, col_tower, rot=(0, 0, ang + math.pi * 0.5), bevel_w=0.015)

    # Heavy Arched Wooden Door at base front (-Y), standing proud of flared base
    create_box("Door_ArchFrame", (0.0, -1.58, 0.65), (0.90, 0.30, 1.24), mat_stone, col_tower, bevel_w=0.025)
    for p in range(4):
        px = -0.24 + p * 0.16
        create_box(f"Door_Plank_{p}", (px, -1.68, 0.62), (0.15, 0.06, 1.08), mat_timber, col_tower, bevel_w=0.01)
    create_box("Door_Strap1", (0.0, -1.72, 0.88), (0.64, 0.03, 0.08), mat_iron, col_tower, bevel_w=0.005)
    create_box("Door_Strap2", (0.0, -1.72, 0.35), (0.64, 0.03, 0.08), mat_iron, col_tower, bevel_w=0.005)

    # 2. Tier 2: Overhanging Timber-Framed Watch Gallery (z = 4.00 .. 5.25)
    # 10 angled timber corbel struts supporting the overhang
    for s in range(sides):
        ang = s * (2.0 * math.pi / sides) + math.pi / sides
        ca, sa = math.cos(ang), math.sin(ang)
        create_beam(f"Corbel_{s}", (1.08 * ca + 0.05, 1.08 * sa - 0.03, 3.55), (1.38 * ca + 0.05, 1.38 * sa - 0.03, 4.05), 0.13, 0.13, mat_timber, col_tower)
        # Vertical corner posts of watch gallery
        create_beam(f"GalleryPost_{s}", (1.38 * ca + 0.05, 1.38 * sa - 0.03, 4.02), (1.42 * ca + 0.05, 1.42 * sa - 0.03, 5.25), 0.14, 0.14, mat_timber, col_tower)

    # Gallery plaster core & timber sill/top ring
    create_tapered_prism(
        "Gallery_Plaster",
        [(4.02, 1.34, 0.05, -0.03), (5.25, 1.38, 0.05, -0.03)],
        sides,
        mat_plaster,
        col_tower,
        bevel_w=0.015,
    )
    create_tapered_prism("Gallery_Sill", [(3.98, 1.44, 0.05, -0.03), (4.10, 1.44, 0.05, -0.03)], sides, mat_timber, col_tower, bevel_w=0.015)
    create_tapered_prism("Gallery_TopPlate", [(5.15, 1.46, 0.05, -0.03), (5.28, 1.46, 0.05, -0.03)], sides, mat_timber, col_tower, bevel_w=0.015)

    # Pointed-Arch Lattice Windows (on shaft + gallery)
    win_specs = [
        ("Win_Shaft_F", (0.04, -1.16, 2.75), 0.0),
        ("Win_Shaft_L", (-1.14, -0.02, 2.85), math.radians(-90)),
        ("Win_Gal_F", (0.05, -1.39, 4.62), 0.0),
        ("Win_Gal_L", (-1.33, -0.03, 4.62), math.radians(-90)),
        ("Win_Gal_R", (1.42, -0.03, 4.62), math.radians(90)),
    ]
    for nm, loc, rz in win_specs:
        # Build 4-bar outer frame + recessed glowing glass + mullions in local rotated space
        # Local X = width, Local Y = outward normal (-Y when rz=0), Local Z = height
        ca, sa = math.cos(rz), math.sin(rz)
        def loc_off(lx, ly, lz):
            return (loc[0] + lx * ca - ly * sa, loc[1] + lx * sa + ly * ca, loc[2] + lz)

        create_box(f"{nm}_Glass", loc_off(0.0, 0.03, 0.0), (0.36, 0.06, 0.54), mat_glow, col_tower, rot=(0, 0, rz), bevel_w=0)
        create_box(f"{nm}_FrameL", loc_off(-0.21, -0.02, 0.0), (0.08, 0.14, 0.66), mat_timber, col_tower, rot=(0, 0, rz), bevel_w=0.012)
        create_box(f"{nm}_FrameR", loc_off(0.21, -0.02, 0.0), (0.08, 0.14, 0.66), mat_timber, col_tower, rot=(0, 0, rz), bevel_w=0.012)
        create_box(f"{nm}_FrameT", loc_off(0.0, -0.02, 0.29), (0.50, 0.15, 0.09), mat_timber, col_tower, rot=(0, 0, rz), bevel_w=0.012)
        create_box(f"{nm}_FrameB", loc_off(0.0, -0.02, -0.29), (0.52, 0.17, 0.09), mat_stone, col_tower, rot=(0, 0, rz), bevel_w=0.012)
        create_box(f"{nm}_MulV", loc_off(0.0, -0.01, 0.0), (0.04, 0.07, 0.54), mat_timber, col_tower, rot=(0, 0, rz), bevel_w=0.005)
        create_box(f"{nm}_MulH", loc_off(0.0, -0.01, 0.0), (0.36, 0.07, 0.04), mat_timber, col_tower, rot=(0, 0, rz), bevel_w=0.005)

    # 3. Tier 3: Concave Conical Spire + Chunky Overlapping Shingles + Flagpole
    spire_rings = [
        (5.22, 1.58, 0.05, -0.03),
        (5.85, 1.12, 0.05, -0.03),
        (6.55, 0.72, 0.04, -0.02),
        (7.35, 0.36, 0.02, -0.01),
        (8.15, 0.12, 0.0, 0.0),
    ]
    create_tapered_prism("Spire_Core", spire_rings, sides, mat_roof, col_tower, bevel_w=0.01)

    # 5 radial tiers of chunky staggered overlapping roof shingles
    tier_params = [
        (5.32, 1.62, 0.72, 0.65, 52),
        (5.95, 1.22, 0.56, 0.62, 42),
        (6.62, 0.84, 0.42, 0.58, 34),
        (7.28, 0.50, 0.28, 0.52, 26),
        (7.80, 0.26, 0.16, 0.42, 18),
    ]
    for ti, (tz, tr, tw, tl, tilt_deg) in enumerate(tier_params):
        phase = (math.pi / sides) if (ti % 2 == 1) else 0.0
        for s in range(sides):
            ang = s * (2.0 * math.pi / sides) + phase
            sx = tr * math.cos(ang) + 0.05 * (1.0 - ti * 0.2)
            sy = tr * math.sin(ang) - 0.03 * (1.0 - ti * 0.2)
            # Rotate tile to face outward along ang and tilt inward
            create_box(
                f"SpireShingle_{ti}_{s}",
                (sx, sy, tz),
                (0.08, tw, tl),
                mat_roof,
                col_tower,
                rot=(0, math.radians(-tilt_deg), ang),
                bevel_w=0.015,
            )

    # Finial cap + Flagpole + Banner
    create_box("Spire_Finial", (0.0, 0.0, 8.22), (0.30, 0.30, 0.24), mat_stone, col_tower, bevel_w=0.02)
    create_beam("Flagpole", (0.0, 0.0, 8.25), (0.0, 0.0, 9.55), 0.06, 0.06, mat_timber, col_tower, bevel_w=0.006)
    create_box("Pennant_Flag", (0.48, 0.0, 9.25), (0.92, 0.03, 0.42), mat_banner, col_tower, rot=(0, 0, math.radians(-8)), bevel_w=0.005)

    # Caged Hanging Lantern beside base door + vertical gallery banner
    lx, ly, lz = 0.74, -1.80, 1.25
    create_box("Lantern_Arm", (lx, -1.60, lz + 0.18), (0.06, 0.36, 0.06), mat_iron, col_tower, bevel_w=0.006)
    create_box("Gallery_Banner", (-0.85, -1.24, 3.65), (0.48, 0.04, 1.05), mat_banner, col_tower, rot=(0, 0, math.radians(-22)), bevel_w=0.008)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.10, depth=0.18, location=(lx, ly, lz))
    lg = bpy.context.active_object
    lg.name = "Lantern_Glass"
    add_box_uv(lg)
    lg.data.materials.append(mat_glow)
    for col in list(lg.users_collection):
        col.objects.unlink(lg)
    col_tower.objects.link(lg)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.14, radius2=0.02, depth=0.09, location=(lx, ly, lz + 0.12))
    lc = bpy.context.active_object
    lc.name = "Lantern_Cap"
    lc.data.materials.append(mat_iron)
    for col in list(lc.users_collection):
        col.objects.unlink(lc)
    col_tower.objects.link(lc)

    # 4. Rocky Hillock Diorama + Portfolio 3-Point Lighting + Camera
    col_env = bpy.data.collections.new("DioramaEnv")
    bpy.context.scene.collection.children.link(col_env)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=6.5, location=(0.0, 0.0, -6.25))
    hill = bpy.context.active_object
    hill.name = "RockyMound"
    add_box_uv(hill)
    hill.data.materials.append(mat_grass)
    for col in list(hill.users_collection):
        col.objects.unlink(hill)
    col_env.objects.link(hill)

    # Stylized boulders & grass tufts around base
    for bi, (bx, by, bs) in enumerate([(-2.1, -1.1, 0.55), (2.0, -0.8, 0.48), (-1.8, 1.5, 0.65)]):
        create_box(f"Boulder_{bi}", (bx, by, bs * 0.32), (bs * 1.4, bs * 1.1, bs * 0.8), mat_rock, col_env, rot=(0.2, -0.15, bi * 0.9), bevel_w=0.10)
    for gi, (gx, gy) in enumerate([(-1.75, -1.45), (1.65, -1.35), (-0.95, -1.95)]):
        for bl in (-0.22, 0.0, 0.22):
            create_box(f"WT_Grass_{gi}_{bl:.1f}", (gx + bl * 0.15, gy, 0.12), (0.06, 0.05, 0.26), mat_grass, col_env, rot=(0.15, bl, gi * 0.8), bevel_w=0.005)

    world = bpy.data.worlds.new("TowerWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes["Background"]
    bg.inputs["Color"].default_value = (0.045, 0.075, 0.17, 1.0)
    bg.inputs["Strength"].default_value = 1.25

    key = bpy.data.lights.new("WarmSunKey", type="AREA")
    key.energy = 680.0
    key.color = (1.0, 0.84, 0.62)
    key.size = 6.0
    key_obj = bpy.data.objects.new("WarmSunKey", key)
    key_obj.location = (7.5, -7.5, 9.0)
    key_obj.rotation_euler = (math.radians(48), 0, math.radians(42))
    col_env.objects.link(key_obj)

    rim = bpy.data.lights.new("CoolRimL", type="AREA")
    rim.energy = 360.0
    rim.color = (0.48, 0.68, 1.0)
    rim.size = 6.0
    rim_obj = bpy.data.objects.new("CoolRimL", rim)
    rim_obj.location = (-7.5, -3.0, 7.5)
    rim_obj.rotation_euler = (math.radians(55), 0, math.radians(-68))
    col_env.objects.link(rim_obj)

    pl = bpy.data.lights.new("LanternLight", type="POINT")
    pl.energy = 90.0
    pl.color = (1.0, 0.62, 0.22)
    pl.shadow_soft_size = 0.22
    pl_obj = bpy.data.objects.new("LanternLight", pl)
    pl_obj.location = (lx, ly - 0.15, lz)
    col_env.objects.link(pl_obj)

    cam = bpy.data.cameras.new("MainCam")
    cam.lens = 32.0
    cam_obj = bpy.data.objects.new("MainCam", cam)
    cam_obj.location = (-6.5, -16.5, 6.2)
    direction = Vector((0.0, 0.0, 4.4)) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col_env.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    render_path = os.path.join(OUT_DIR, f"render_{VERSION}.png")
    bpy.context.scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)

    blend_path = os.path.join(OUT_DIR, "medieval_watchtower.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    bpy.ops.object.select_all(action="DESELECT")
    for obj in col_tower.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "medieval_watchtower.glb")
    bpy.ops.export_scene.gltf(filepath=glb_path, use_selection=True, export_format="GLB", export_apply=True, export_image_format="AUTO")
    print(f"DONE {VERSION}: {render_path}, {blend_path}, {glb_path}")


if __name__ == "__main__":
    build_watchtower()
