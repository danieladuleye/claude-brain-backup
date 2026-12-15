import bpy
import bmesh
import math
import os
import numpy as np
from mathutils import Vector, Euler

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\structures\01_simple_house"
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
    rng = np.random.default_rng(42)
    W, H = 512, 512
    yy, xx = np.mgrid[0:H, 0:W]
    u = xx / W
    v = yy / H

    # 1. Weathered warm timber wood grain
    grain = np.sin(u * 45.0 + np.sin(v * 8.0) * 1.6) * 0.5 + 0.5
    fine = np.sin(u * 140.0 + rng.normal(0, 0.15, (H, W))) * 0.5 + 0.5
    knot = np.exp(-(((u - 0.35) * 6) ** 2 + ((v - 0.6) * 3) ** 2)) * 0.35
    w_t = np.clip(0.55 * grain + 0.25 * fine + 0.20 * (1.0 - v * 0.2) - knot, 0, 1)
    timber = np.zeros((H, W, 4), dtype=np.float32)
    timber[..., 0] = 0.24 + 0.20 * w_t
    timber[..., 1] = 0.14 + 0.13 * w_t
    timber[..., 2] = 0.07 + 0.07 * w_t
    timber[..., 3] = 1.0
    img_timber = make_packed_image("tex_timber", W, H, timber)

    # 2. Warm mottled plaster (seamless/tileable)
    noise_low = np.sin(u * 2.0 * np.pi * 2.0) * np.cos(v * 2.0 * np.pi * 2.0) * 0.5 + 0.5
    noise_hi = rng.normal(0.0, 0.03, (H, W))
    p_t = np.clip(0.76 + 0.14 * noise_low + noise_hi, 0, 1)
    plaster = np.zeros((H, W, 4), dtype=np.float32)
    plaster[..., 0] = 0.72 * p_t + 0.10
    plaster[..., 1] = 0.63 * p_t + 0.08
    plaster[..., 2] = 0.48 * p_t + 0.05
    plaster[..., 3] = 1.0
    img_plaster = make_packed_image("tex_plaster", W, H, plaster)

    # 3. Stylized terracotta / slate roof shingles
    rows = 12.0
    cols = 8.0
    row_idx = np.floor(v * rows)
    u_shift = (u * cols + 0.5 * (row_idx % 2)) % 1.0
    v_local = (v * rows) % 1.0
    tile_id = (row_idx * 13 + np.floor(u * cols + 0.5 * (row_idx % 2))) % 7
    tile_var = 0.85 + 0.04 * tile_id
    seam = ((v_local < 0.07) | (u_shift < 0.05) | (u_shift > 0.95)).astype(np.float32)
    roof = np.zeros((H, W, 4), dtype=np.float32)
    shade = tile_var * (1.0 - 0.35 * seam) * (0.85 + 0.15 * v_local)
    roof[..., 0] = np.clip(0.42 * shade, 0, 1)
    roof[..., 1] = np.clip(0.16 * shade, 0, 1)
    roof[..., 2] = np.clip(0.11 * shade, 0, 1)
    roof[..., 3] = 1.0
    img_roof = make_packed_image("tex_roof", W, H, roof)

    # 4. Stylized stone / brick
    s_noise = np.sin(u * 20.0 + np.cos(v * 18.0)) * 0.08 + rng.normal(0, 0.03, (H, W))
    s_t = np.clip(0.50 + s_noise, 0.2, 0.85)
    stone = np.zeros((H, W, 4), dtype=np.float32)
    stone[..., 0] = s_t * 0.88
    stone[..., 1] = s_t * 0.84
    stone[..., 2] = s_t * 0.78
    stone[..., 3] = 1.0
    img_stone = make_packed_image("tex_stone", W, H, stone)

    # 5. Stylized grassy hillock
    g_noise = np.sin(u * 25.0) * np.sin(v * 23.0) * 0.06 + rng.normal(0, 0.025, (H, W))
    g_t = np.clip(0.55 + g_noise, 0.2, 0.95)
    grass = np.zeros((H, W, 4), dtype=np.float32)
    grass[..., 0] = 0.16 * g_t
    grass[..., 1] = 0.34 * g_t
    grass[..., 2] = 0.10 * g_t
    grass[..., 3] = 1.0
    img_grass = make_packed_image("tex_grass", W, H, grass)

    # 6. Warm glowing amber glass
    rad = np.sqrt((u - 0.5) ** 2 + (v - 0.5) ** 2)
    g_fall = np.clip(1.0 - rad * 0.8, 0.45, 1.0)
    glow = np.zeros((H, W, 4), dtype=np.float32)
    glow[..., 0] = 1.0 * g_fall
    glow[..., 1] = 0.72 * g_fall
    glow[..., 2] = 0.24 * g_fall
    glow[..., 3] = 1.0
    img_glow = make_packed_image("tex_glow", W, H, glow)

    return {
        "timber": img_timber,
        "plaster": img_plaster,
        "roof": img_roof,
        "stone": img_stone,
        "grass": img_grass,
        "glow": img_glow,
    }


def make_textured_mat(name, image, roughness=0.72, metallic=0.0, emission_strength=0.0):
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


def add_bevel(obj, width=0.025, segments=1):
    bev = obj.modifiers.new(name="Bevel", type="BEVEL")
    bev.width = width
    bev.segments = segments
    bev.profile = 0.5
    bev.limit_method = "ANGLE"
    bev.angle_limit = math.radians(30)


def create_beam(name, p1, p2, thickness_x, thickness_y, mat, collection, bevel_w=0.025):
    v1 = Vector(p1)
    v2 = Vector(p2)
    mid = (v1 + v2) * 0.5
    diff = v2 - v1
    length = diff.length
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0))
    obj = bpy.context.active_object
    obj.name = name
    obj.scale = (thickness_x, thickness_y, length)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    rot_quat = Vector((0, 0, 1)).rotation_difference(diff.normalized())
    obj.rotation_euler = rot_quat.to_euler()
    obj.location = mid
    add_box_uv(obj)
    add_bevel(obj, width=bevel_w, segments=1)
    obj.data.materials.append(mat)
    for col in list(obj.users_collection):
        col.objects.unlink(obj)
    collection.objects.link(obj)
    return obj


def create_box(name, loc, size, mat, collection, rot=(0, 0, 0), bevel_w=0.02):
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


def build_cottage():
    clear_scene()
    setup_cycles_optix(samples=64, res_x=960, res_y=540)
    imgs = generate_textures()

    mat_timber = make_textured_mat("Timber", imgs["timber"], roughness=0.78)
    mat_plaster = make_textured_mat("Plaster", imgs["plaster"], roughness=0.88)
    mat_roof = make_textured_mat("Roof", imgs["roof"], roughness=0.72)
    mat_stone = make_textured_mat("Stone", imgs["stone"], roughness=0.85)
    mat_grass = make_textured_mat("Grass", imgs["grass"], roughness=0.92)
    mat_glow = make_textured_mat("Glow", imgs["glow"], roughness=0.25, emission_strength=6.5)
    mat_iron = make_textured_mat("Iron", imgs["stone"], roughness=0.35, metallic=0.85)

    col_house = bpy.data.collections.new("SimpleHouse")
    bpy.context.scene.collection.children.link(col_house)

    # Dimensions (Front faces -Y)
    # Splayed cottage: narrower at base (x = +-1.35), wider at eaves (x = +-1.60, z = 2.15), ridge at z = 4.35
    y_f = -1.45
    y_b = 1.45

    # 1. Timber Frame Skeleton (splayed corner posts, tie beams, rafters, collar beam, gable struts)
    posts = [
        ("Post_FL", (-1.30, y_f, 0.0), (-1.55, y_f, 2.20)),
        ("Post_FR", (1.30, y_f, 0.0), (1.55, y_f, 2.20)),
        ("Post_BL", (-1.30, y_b, 0.0), (-1.55, y_b, 2.20)),
        ("Post_BR", (1.30, y_b, 0.0), (1.55, y_b, 2.20)),
    ]
    for nm, a, b in posts:
        create_beam(nm, a, b, 0.22, 0.22, mat_timber, col_house)

    # Horizontal tie beams & wall plates
    beams = [
        ("Tie_Front", (-1.62, y_f, 2.18), (1.62, y_f, 2.18), 0.20, 0.22),
        ("Tie_Back", (-1.62, y_b, 2.18), (1.62, y_b, 2.18), 0.20, 0.22),
        ("Plate_Left", (-1.55, y_f - 0.12, 2.18), (-1.55, y_b + 0.12, 2.18), 0.20, 0.20),
        ("Plate_Right", (1.55, y_f - 0.12, 2.18), (1.55, y_b + 0.12, 2.18), 0.20, 0.20),
        # Gable rafters (front & back)
        ("Rafter_FL", (-1.62, y_f, 2.18), (0.05, y_f, 4.30), 0.20, 0.22),
        ("Rafter_FR", (1.62, y_f, 2.18), (0.05, y_f, 4.30), 0.20, 0.22),
        ("Rafter_BL", (-1.62, y_b, 2.18), (0.05, y_b, 4.30), 0.20, 0.22),
        ("Rafter_BR", (1.62, y_b, 2.18), (0.05, y_b, 4.30), 0.20, 0.22),
        # Collar beam & diagonal gable struts (front)
        ("Collar_Front", (-0.82, y_f, 3.22), (0.88, y_f, 3.22), 0.14, 0.18),
        ("Strut_FL", (-0.55, y_f, 2.20), (-0.85, y_f, 3.18), 0.13, 0.16),
        ("Strut_FR", (0.60, y_f, 2.20), (0.90, y_f, 3.18), 0.13, 0.16),
    ]
    for nm, a, b, tx, ty in beams:
        create_beam(nm, a, b, tx, ty, mat_timber, col_house)

    # 2. Recessed Plaster Wall Body (tapered prism matching splayed posts, with pierced openings)
    bm = bmesh.new()
    # Bottom ring z=0, Eave ring z=2.18, Ridge z=4.22 (slightly inset from timber)
    v_fl_b = bm.verts.new((-1.26, y_f + 0.04, 0.0))
    v_fr_b = bm.verts.new((1.26, y_f + 0.04, 0.0))
    v_br_b = bm.verts.new((1.26, y_b - 0.04, 0.0))
    v_bl_b = bm.verts.new((-1.26, y_b - 0.04, 0.0))

    v_fl_e = bm.verts.new((-1.50, y_f + 0.04, 2.18))
    v_fr_e = bm.verts.new((1.50, y_f + 0.04, 2.18))
    v_br_e = bm.verts.new((1.50, y_b - 0.04, 2.18))
    v_bl_e = bm.verts.new((-1.50, y_b - 0.04, 2.18))

    v_f_r = bm.verts.new((0.05, y_f + 0.04, 4.22))
    v_b_r = bm.verts.new((0.05, y_b - 0.04, 4.22))

    bm.faces.new((v_fl_b, v_fr_b, v_br_b, v_bl_b))  # bottom
    bm.faces.new((v_fl_b, v_fl_e, v_fr_e, v_fr_b))  # front lower
    bm.faces.new((v_fl_e, v_f_r, v_fr_e))           # front gable
    bm.faces.new((v_br_b, v_br_e, v_bl_e, v_bl_b))  # back lower
    bm.faces.new((v_br_e, v_b_r, v_bl_e))           # back gable
    bm.faces.new((v_bl_b, v_bl_e, v_fl_e, v_fl_b))  # left
    bm.faces.new((v_fr_b, v_fr_e, v_br_e, v_br_b))  # right
    bm.faces.new((v_fl_e, v_bl_e, v_b_r, v_f_r))    # roof slope L
    bm.faces.new((v_fr_e, v_f_r, v_b_r, v_br_e))    # roof slope R
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    wall_mesh = bpy.data.meshes.new("PlasterWalls")
    bm.to_mesh(wall_mesh)
    bm.free()
    wall_obj = bpy.data.objects.new("PlasterWalls", wall_mesh)
    col_house.objects.link(wall_obj)
    add_box_uv(wall_obj)
    wall_obj.data.materials.append(mat_plaster)

    # Boolean cutters to pierce Doorway, Arched Ground Window, and Circular Gable Window
    cutters = []
    # Doorway cutter (x=0.38, w=0.82, h=1.42)
    c_door = create_box("Cut_Door", (0.38, y_f + 0.12, 0.71), (0.82, 0.36, 1.42), mat_plaster, col_house, bevel_w=0)
    cutters.append(c_door)
    # Arched window cutter (x=-0.56, z=0.98)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.28, depth=0.36, location=(-0.56, y_f + 0.12, 1.08), rotation=(math.radians(90), 0, 0))
    c_win_top = bpy.context.active_object
    c_win_top.name = "Cut_Win_Arch"
    c_win_bot = create_box("Cut_Win_Box", (-0.56, y_f + 0.12, 0.86), (0.56, 0.36, 0.44), mat_plaster, col_house, bevel_w=0)
    cutters.extend([c_win_top, c_win_bot])
    # Circular gable window cutter (x=0.05, z=2.82, r=0.27)
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=0.27, depth=0.36, location=(0.05, y_f + 0.12, 2.82), rotation=(math.radians(90), 0, 0))
    c_gable = bpy.context.active_object
    c_gable.name = "Cut_Gable_Win"
    cutters.append(c_gable)

    for c in cutters:
        mod = wall_obj.modifiers.new(name=f"Bool_{c.name}", type="BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = c
    bpy.context.view_layer.objects.active = wall_obj
    for c in cutters:
        bpy.ops.object.modifier_apply(modifier=f"Bool_{c.name}")
        bpy.data.objects.remove(c, do_unlink=True)

    # 3. Recessed Planked Door + Frame + Knob
    create_box("DoorFrame_L", (-0.05, y_f + 0.01, 0.72), (0.12, 0.14, 1.46), mat_timber, col_house)
    create_box("DoorFrame_R", (0.81, y_f + 0.01, 0.72), (0.12, 0.14, 1.46), mat_timber, col_house)
    create_box("DoorFrame_Top", (0.38, y_f + 0.01, 1.45), (0.98, 0.16, 0.12), mat_timber, col_house)
    for i in range(4):
        px = 0.08 + i * 0.20
        create_box(f"DoorPlank_{i}", (px, y_f + 0.12, 0.70), (0.185, 0.06, 1.38), mat_timber, col_house, bevel_w=0.012)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.045, location=(0.68, y_f + 0.06, 0.68))
    knob = bpy.context.active_object
    knob.name = "DoorKnob"
    knob.data.materials.append(mat_iron)
    for col in list(knob.users_collection):
        col.objects.unlink(knob)
    col_house.objects.link(knob)

    # 4. Glowing Pierced Windows + Mullions + Sill
    # Arched ground window frame + mullions + sill
    create_box("Win_Glass_Ground", (-0.56, y_f + 0.14, 0.94), (0.52, 0.04, 0.62), mat_glow, col_house, bevel_w=0)
    create_box("Win_Sill_Ground", (-0.56, y_f - 0.02, 0.62), (0.68, 0.22, 0.09), mat_stone, col_house)
    create_box("Win_Frame_L", (-0.85, y_f + 0.03, 0.86), (0.07, 0.12, 0.46), mat_timber, col_house, bevel_w=0.01)
    create_box("Win_Frame_R", (-0.27, y_f + 0.03, 0.86), (0.07, 0.12, 0.46), mat_timber, col_house, bevel_w=0.01)
    create_box("Win_Mullion_V", (-0.56, y_f + 0.09, 0.96), (0.045, 0.07, 0.64), mat_timber, col_house, bevel_w=0.008)
    create_box("Win_Mullion_H", (-0.56, y_f + 0.09, 0.96), (0.52, 0.07, 0.045), mat_timber, col_house, bevel_w=0.008)

    # Circular attic gable window
    bpy.ops.mesh.primitive_cylinder_add(vertices=18, radius=0.25, depth=0.05, location=(0.05, y_f + 0.12, 2.82), rotation=(math.radians(90), 0, 0))
    gw = bpy.context.active_object
    gw.name = "GableWin_Glass"
    add_box_uv(gw)
    gw.data.materials.append(mat_glow)
    for col in list(gw.users_collection):
        col.objects.unlink(gw)
    col_house.objects.link(gw)
    # Circular frame ring via torus
    bpy.ops.mesh.primitive_torus_add(major_segments=20, minor_segments=8, major_radius=0.28, minor_radius=0.055, location=(0.05, y_f + 0.03, 2.82), rotation=(math.radians(90), 0, 0))
    gr = bpy.context.active_object
    gr.name = "GableWin_Frame"
    add_box_uv(gr)
    gr.data.materials.append(mat_timber)
    for col in list(gr.users_collection):
        col.objects.unlink(gr)
    col_house.objects.link(gr)
    create_box("GableWin_Mullion_V", (0.05, y_f + 0.07, 2.82), (0.045, 0.07, 0.52), mat_timber, col_house, bevel_w=0.008)
    create_box("GableWin_Mullion_H", (0.05, y_f + 0.07, 2.82), (0.52, 0.07, 0.045), mat_timber, col_house, bevel_w=0.008)

    # 5. Exposed Accent Bricks on Front Plaster
    bricks = [
        ((-0.65, y_f + 0.02, 1.85), (0.34, 0.09, 0.14)),
        ((-0.42, y_f + 0.02, 1.72), (0.28, 0.09, 0.13)),
        ((-0.78, y_f + 0.02, 1.65), (0.24, 0.09, 0.12)),
        ((0.98, y_f + 0.02, 0.95), (0.30, 0.09, 0.14)),
        ((-0.35, y_f + 0.02, 0.25), (0.34, 0.09, 0.13)),
    ]
    for i, (loc, sz) in enumerate(bricks):
        create_box(f"Brick_{i}", loc, sz, mat_stone, col_house, bevel_w=0.015)

    # 6. Swept Asymmetric Roof (curved swoop on left eave + thick ridge)
    # Build roof as clean subdivided quad mesh with swooping lower left eave
    bm_r = bmesh.new()
    # Profile X, Z from left eave -> ridge -> right eave
    prof = [
        (-2.35, 1.78),  # swooped-out left eave
        (-1.62, 2.26),  # left wall plate
        (-0.82, 3.28),  # mid left slope
        (0.05, 4.46),   # peak ridge
        (0.95, 3.30),   # mid right slope
        (1.88, 2.08),   # right eave
    ]
    y_rows = [y_f - 0.42, y_f + 0.10, 0.0, y_b - 0.10, y_b + 0.42]
    grid = []
    for yi, yv in enumerate(y_rows):
        row_v = []
        # Subtle organic ridge lift at front/back
        sag = -0.06 if yi == 2 else (0.04 if yi in (0, 4) else 0.0)
        for xi, (xv, zv) in enumerate(prof):
            row_v.append(bm_r.verts.new((xv, yv, zv + sag)))
        grid.append(row_v)

    for yi in range(len(y_rows) - 1):
        for xi in range(len(prof) - 1):
            bm_r.faces.new((grid[yi][xi], grid[yi][xi + 1], grid[yi + 1][xi + 1], grid[yi + 1][xi]))
    bmesh.ops.recalc_face_normals(bm_r, faces=bm_r.faces)
    roof_mesh = bpy.data.meshes.new("Roof")
    bm_r.to_mesh(roof_mesh)
    bm_r.free()
    roof_obj = bpy.data.objects.new("Roof", roof_mesh)
    col_house.objects.link(roof_obj)
    sol = roof_obj.modifiers.new("Solidify", "SOLIDIFY")
    sol.thickness = 0.14
    sol.offset = 1.0
    add_bevel(roof_obj, width=0.02, segments=1)
    add_box_uv(roof_obj)
    roof_obj.data.materials.append(mat_roof)

    # Ridge cap beam
    create_beam("Roof_Ridge", (0.05, y_f - 0.48, 4.52), (0.05, y_b + 0.48, 4.52), 0.24, 0.24, mat_timber, col_house)

    # 7. Tall Crooked Chimney (left side)
    chim_pts = [
        (-1.42, 0.25, 0.0),
        (-1.55, 0.25, 1.40),
        (-1.35, 0.25, 2.75),
        (-1.12, 0.25, 4.10),
        (-1.18, 0.25, 5.15),
    ]
    for i in range(len(chim_pts) - 1):
        w = 0.42 - i * 0.03
        create_beam(f"Chimney_Seg_{i}", chim_pts[i], chim_pts[i + 1], w, w, mat_stone, col_house, bevel_w=0.025)
    create_box("Chimney_Cap", (-1.18, 0.25, 5.20), (0.46, 0.46, 0.14), mat_stone, col_house, bevel_w=0.02)

    # 8. Hanging Bracket Lantern (above door) + Garden Path Lantern
    create_beam("Lantern_Bracket", (0.38, y_f + 0.02, 1.98), (0.38, y_f - 0.42, 1.98), 0.12, 0.12, mat_timber, col_house)
    create_beam("Lantern_Hook", (0.38, y_f - 0.36, 1.96), (0.38, y_f - 0.36, 1.80), 0.04, 0.04, mat_iron, col_house, bevel_w=0.005)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.14, depth=0.24, location=(0.38, y_f - 0.36, 1.66))
    lan = bpy.context.active_object
    lan.name = "WallLantern_Glass"
    add_box_uv(lan)
    lan.data.materials.append(mat_glow)
    for col in list(lan.users_collection):
        col.objects.unlink(lan)
    col_house.objects.link(lan)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.19, radius2=0.04, depth=0.12, location=(0.38, y_f - 0.36, 1.81))
    lcap = bpy.context.active_object
    lcap.name = "WallLantern_Cap"
    lcap.data.materials.append(mat_iron)
    for col in list(lcap.users_collection):
        col.objects.unlink(lcap)
    col_house.objects.link(lcap)
    create_box("WallLantern_Bot", (0.38, y_f - 0.36, 1.53), (0.24, 0.24, 0.04), mat_iron, col_house, bevel_w=0.006)
    for k in range(6):
        ang = k * math.pi / 3.0
        rx = 0.38 + 0.135 * math.cos(ang)
        ry = (y_f - 0.36) + 0.135 * math.sin(ang)
        create_box(f"WallLantern_Rib_{k}", (rx, ry, 1.66), (0.024, 0.024, 0.24), mat_iron, col_house, bevel_w=0.003)

    # Garden path lantern on right (curved shepherd hook + cage)
    create_beam("PathLantern_Post", (1.28, y_f - 0.55, 0.0), (1.35, y_f - 0.65, 0.72), 0.05, 0.05, mat_iron, col_house, bevel_w=0.005)
    create_beam("PathLantern_Arm", (1.35, y_f - 0.65, 0.72), (1.52, y_f - 0.72, 0.68), 0.04, 0.04, mat_iron, col_house, bevel_w=0.005)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.08, depth=0.14, location=(1.52, y_f - 0.72, 0.56))
    plan = bpy.context.active_object
    plan.name = "PathLantern_Glass"
    add_box_uv(plan)
    plan.data.materials.append(mat_glow)
    for col in list(plan.users_collection):
        col.objects.unlink(plan)
    col_house.objects.link(plan)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.11, radius2=0.02, depth=0.07, location=(1.52, y_f - 0.72, 0.65))
    pcap = bpy.context.active_object
    pcap.name = "PathLantern_Cap"
    pcap.data.materials.append(mat_iron)
    for col in list(pcap.users_collection):
        col.objects.unlink(pcap)
    col_house.objects.link(pcap)

    # 9. Stepping Stones & Grassy Hillock
    stones = [
        ((0.36, y_f - 0.42, 0.02), (0.48, 0.34, 0.06), (0, 0, 0.08)),
        ((0.46, y_f - 0.90, 0.00), (0.52, 0.38, 0.06), (0, 0, -0.10)),
        ((0.88, y_f - 0.85, -0.01), (0.34, 0.26, 0.05), (0, 0, 0.15)),
    ]
    for i, (loc, sz, rot) in enumerate(stones):
        create_box(f"SteppingStone_{i}", loc, sz, mat_stone, col_house, rot=rot, bevel_w=0.015)

    # Grassy Hillock (separate diorama collection so GLB can export clean house or full diorama)
    col_env = bpy.data.collections.new("DioramaEnv")
    bpy.context.scene.collection.children.link(col_env)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, radius=7.5, location=(0.0, 0.0, -7.25))
    hill = bpy.context.active_object
    hill.name = "GrassyHill"
    hill.scale = (1.1, 1.0, 0.98)
    add_box_uv(hill)
    hill.data.materials.append(mat_grass)
    for col in list(hill.users_collection):
        col.objects.unlink(hill)
    col_env.objects.link(hill)

    # 10. Evening Stylized Lighting & Camera (matching Grant Abbitt's end_02.png angle)
    world = bpy.data.worlds.new("NightWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    w_nt = world.node_tree
    bg = w_nt.nodes["Background"]
    bg.inputs["Color"].default_value = (0.022, 0.045, 0.095, 1.0)
    bg.inputs["Strength"].default_value = 1.1

    # Cool moonlight rim/key from upper left-back
    sun_data = bpy.data.lights.new("MoonKey", type="AREA")
    sun_data.energy = 260.0
    sun_data.color = (0.55, 0.72, 1.0)
    sun_data.size = 4.0
    sun_obj = bpy.data.objects.new("MoonKey", sun_data)
    sun_obj.location = (-5.5, -4.5, 6.5)
    sun_obj.rotation_euler = (math.radians(52), 0, math.radians(-42))
    col_env.objects.link(sun_obj)

    # Warm point lights at wall lantern & path lantern
    for nm, loc, en in [
        ("Light_WallLantern", (0.38, y_f - 0.55, 1.62), 65.0),
        ("Light_PathLantern", (1.52, y_f - 0.85, 0.56), 28.0),
        ("Light_WindowGlow", (-0.56, y_f - 0.35, 0.95), 18.0),
    ]:
        ldata = bpy.data.lights.new(nm, type="POINT")
        ldata.energy = en
        ldata.color = (1.0, 0.72, 0.30)
        ldata.shadow_soft_size = 0.25
        lobj = bpy.data.objects.new(nm, ldata)
        lobj.location = loc
        col_env.objects.link(lobj)

    # Stylized grass tufts near cottage base & path lantern
    tufts = [
        (-1.45, y_f - 0.15, 0.06, 0.22),
        (-1.25, y_f - 0.32, 0.04, 0.18),
        (1.65, y_f - 0.55, 0.03, 0.19),
        (1.18, y_f - 0.38, 0.04, 0.15),
    ]
    for idx, (tx, ty, tz, th) in enumerate(tufts):
        for blade in (-0.25, 0.0, 0.25):
            create_box(f"GrassTuft_{idx}_{blade:.1f}", (tx + blade * 0.15, ty, tz + th * 0.5), (0.06, 0.05, th), mat_grass, col_env, rot=(0.15, blade, idx * 0.7), bevel_w=0.005)

    # Camera (subtle 3/4 angle matching Grant Abbitt's end_02.png)
    cam_data = bpy.data.cameras.new("MainCam")
    cam_data.lens = 35.0
    cam_obj = bpy.data.objects.new("MainCam", cam_data)
    cam_obj.location = (2.35, -10.5, 2.35)
    direction = Vector((-0.10, 0.0, 2.25)) - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    col_env.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj

    # Render
    render_path = os.path.join(OUT_DIR, f"render_{VERSION}.png")
    bpy.context.scene.render.filepath = render_path
    bpy.ops.render.render(write_still=True)

    # Save packed .blend
    blend_path = os.path.join(OUT_DIR, "simple_house.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    # Export game-ready .glb (SimpleHouse collection only, or all meshes)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in col_house.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "simple_house.glb")
    bpy.ops.export_scene.gltf(
        filepath=glb_path,
        use_selection=True,
        export_format="GLB",
        export_apply=True,
        export_image_format="AUTO",
    )
    print(f"DONE {VERSION}: {render_path}, {blend_path}, {glb_path}")


if __name__ == "__main__":
    build_cottage()
