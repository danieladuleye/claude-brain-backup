import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector, Matrix

# Parse optional --tag v1|v2|v3
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
TAG = "v1"
if "--tag" in argv:
    TAG = argv[argv.index("--tag") + 1]

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\cars\01_stylized_compact_car"
os.makedirs(OUT_DIR, exist_ok=True)


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def setup_render(samples=96, res_x=1280, res_y=720):
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "OPTIX"
    prefs.get_devices()
    for dev in prefs.devices:
        dev.use = True
    scene.cycles.device = "GPU"
    scene.cycles.samples = samples
    scene.cycles.use_denoising = True
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 3
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 6
    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass


def make_material(name, base_color, metallic=0.0, roughness=0.4, coat=0.0,
                  emission=None, emission_strength=0.0, alpha=1.0, transmission=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    bsdf.inputs["Base Color"].default_value = (*base_color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = 0.08
    if emission is not None and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        mat.blend_method = "BLEND" if hasattr(mat, "blend_method") else "OPAQUE"
    if transmission > 0.0 and "Transmission Weight" in bsdf.inputs:
        bsdf.inputs["Transmission Weight"].default_value = transmission
    return mat


def create_mesh_obj(name, bm, mat=None, collection=None):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.normal_update()
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    if collection is None:
        bpy.context.scene.collection.objects.link(obj)
    else:
        collection.objects.link(obj)
    if mat is not None:
        obj.data.materials.append(mat)
    return obj


def set_smooth_with_bevel(obj, bevel_width=0.015, segments=2):
    for p in obj.data.polygons:
        p.use_smooth = True
    bev = obj.modifiers.new("Bevel", "BEVEL")
    bev.width = bevel_width
    bev.segments = segments
    bev.limit_method = "ANGLE"
    bev.angle_limit = math.radians(32.0)
    bev.use_clamp_overlap = True
    bev.harden_normals = False
    wn = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
    wn.keep_sharp = True


def build_body_shell(col, mats):
    """Build the compact car body with sloped cabin, wheel-arch cutouts, bumpers, and pierced windows."""
    # Dimensions (1 unit = 1m, Y+ = front, X+ = right, Z+ = up)
    half_w = 0.88
    y_front = 1.82
    y_rear = -1.78
    y_windshield_bot = 0.52
    y_windshield_top = 0.10
    y_rearwin_top = -0.95
    y_rearwin_bot = -1.35
    z_bot = 0.25
    z_belt = 0.82
    z_roof = 1.44
    roof_inset_x = 0.22

    bm = bmesh.new()

    # Cross-section stations along Y: rear -> rear_win_bot -> rear_win_top -> front_win_top -> front_win_bot -> front
    # Build lower hull as a clean 6-station lofted prism
    y_stations = [
        (y_rear,      half_w * 0.96, z_bot + 0.04, z_belt - 0.03),
        (y_rearwin_bot, half_w,      z_bot,        z_belt),
        (y_windshield_bot, half_w,   z_bot,        z_belt),
        (y_front,     half_w * 0.95, z_bot + 0.04, z_belt - 0.06),
    ]

    rings = []
    for y, hw, zb, zt in y_stations:
        v0 = bm.verts.new((-hw, y, zb))
        v1 = bm.verts.new(( hw, y, zb))
        v2 = bm.verts.new(( hw * 0.98, y, zt))
        v3 = bm.verts.new((-hw * 0.98, y, zt))
        rings.append([v0, v1, v2, v3])

    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for k in range(4):
            kn = (k + 1) % 4
            bm.faces.new((r0[k], r0[kn], r1[kn], r1[k]))

    # Cap front & rear
    bm.faces.new(reversed(rings[0]))
    bm.faces.new(rings[-1])

    # Add upper cabin as a separate clean manifold block joined via exact coordinates,
    # or build it directly on top of the beltline:
    # Cabin base sits on z_belt - 0.01 (slight overlap for clean union or standalone)
    body_lower = create_mesh_obj("Car_Body_Lower", bm, mats["paint"], col)

    # Cut wheel arches with boolean cylinders
    wheel_y_f = 1.12
    wheel_y_r = -1.08
    arch_r = 0.39
    arch_z = 0.33
    for idx, wy in enumerate([wheel_y_f, wheel_y_r]):
        bm_c = bmesh.new()
        bmesh.ops.create_cone(
            bm_c,
            cap_ends=True,
            cap_tris=False,
            segments=28,
            radius1=arch_r,
            radius2=arch_r,
            depth=2.2,
            matrix=Matrix.Rotation(math.radians(90), 4, "Y")
        )
        cutter = create_mesh_obj(f"_ArchCutter_{idx}", bm_c, None, col)
        cutter.location = (0.0, wy, arch_z)
        bpy.context.view_layer.update()

        mod = body_lower.modifiers.new(f"ArchBool_{idx}", "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = cutter
        with bpy.context.temp_override(object=body_lower, active_object=body_lower):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(cutter, do_unlink=True)

    # Cabin frame (with pierced window openings!)
    # Instead of solid glass faces, we build the A, B, C pillars and roof as clean solid geometry
    # so the interior is genuinely visible through the glass!
    bm_cab = bmesh.new()
    # Outer cabin shell (front-to-back)
    cab_y_fb = y_windshield_bot
    cab_y_ft = y_windshield_top
    cab_y_rt = y_rearwin_top
    cab_y_rb = y_rearwin_bot
    wb = half_w * 0.96
    wt = half_w - roof_inset_x

    # Let's build the cabin as a solid block first, then boolean-cut the window openings cleanly
    c_bot = [
        bm_cab.verts.new((-wb, cab_y_rb, z_belt - 0.02)),
        bm_cab.verts.new(( wb, cab_y_rb, z_belt - 0.02)),
        bm_cab.verts.new(( wb, cab_y_fb, z_belt - 0.02)),
        bm_cab.verts.new((-wb, cab_y_fb, z_belt - 0.02)),
    ]
    c_top = [
        bm_cab.verts.new((-wt, cab_y_rt, z_roof)),
        bm_cab.verts.new(( wt, cab_y_rt, z_roof)),
        bm_cab.verts.new(( wt, cab_y_ft, z_roof)),
        bm_cab.verts.new((-wt, cab_y_ft, z_roof)),
    ]
    bm_cab.faces.new(reversed(c_bot))
    bm_cab.faces.new(c_top)
    for k in range(4):
        kn = (k + 1) % 4
        bm_cab.faces.new((c_bot[k], c_bot[kn], c_top[kn], c_top[k]))

    cabin = create_mesh_obj("Car_Cabin", bm_cab, mats["paint"], col)

    # Hollow out interior of cabin using a scaled-down inner box boolean
    bm_in = bmesh.new()
    pad = 0.075
    ib = wb - pad
    it = wt - pad
    in_bot = [
        bm_in.verts.new((-ib, cab_y_rb + pad, z_belt - 0.05)),
        bm_in.verts.new(( ib, cab_y_rb + pad, z_belt - 0.05)),
        bm_in.verts.new(( ib, cab_y_fb - pad, z_belt - 0.05)),
        bm_in.verts.new((-ib, cab_y_fb - pad, z_belt - 0.05)),
    ]
    in_top = [
        bm_in.verts.new((-it, cab_y_rt + pad * 0.7, z_roof - 0.06)),
        bm_in.verts.new(( it, cab_y_rt + pad * 0.7, z_roof - 0.06)),
        bm_in.verts.new(( it, cab_y_ft - pad * 0.7, z_roof - 0.06)),
        bm_in.verts.new((-it, cab_y_ft - pad * 0.7, z_roof - 0.06)),
    ]
    bm_in.faces.new(reversed(in_bot))
    bm_in.faces.new(in_top)
    for k in range(4):
        kn = (k + 1) % 4
        bm_in.faces.new((in_bot[k], in_bot[kn], in_top[kn], in_top[k]))
    cab_hollow = create_mesh_obj("_CabHollow", bm_in, None, col)

    mod = cabin.modifiers.new("HollowCab", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = cab_hollow
    with bpy.context.temp_override(object=cabin, active_object=cabin):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cab_hollow, do_unlink=True)

    # Cut windshield & rear window openings aligned to the exact slope of the A and C pillars!
    wind_ang = math.atan2(cab_y_fb - cab_y_ft, z_roof - z_belt)
    rear_ang = -math.atan2(cab_y_rt - cab_y_rb, z_roof - z_belt)
    for w_name, y0, y1, ang in [
        ("WindshieldCut", cab_y_ft, cab_y_fb, wind_ang),
        ("RearWinCut",    cab_y_rb, cab_y_rt, rear_ang),
    ]:
        bm_wc = bmesh.new()
        bmesh.ops.create_cube(bm_wc, size=1.0)
        wcut = create_mesh_obj(w_name, bm_wc, None, col)
        wcut.scale = ((wt - 0.08) * 2.0, 0.36, 0.56)
        wcut.location = (0.0, (y0 + y1) * 0.5, (z_roof + z_belt) * 0.5)
        wcut.rotation_euler = (ang, 0.0, 0.0)
        bpy.context.view_layer.update()
        mod = cabin.modifiers.new(w_name, "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = wcut
        with bpy.context.temp_override(object=cabin, active_object=cabin):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(wcut, do_unlink=True)

    # Cut front & rear side windows (leaving B-pillar at y = -0.36)
    side_cuts = [
        ("FrontSideCut", -0.30, cab_y_fb - 0.16),
        ("RearSideCut",  cab_y_rb + 0.17, -0.44),
    ]
    for s_name, sy0, sy1 in side_cuts:
        bm_sc = bmesh.new()
        bmesh.ops.create_cube(bm_sc, size=1.0)
        scut = create_mesh_obj(s_name, bm_sc, None, col)
        scut.scale = (wb * 2.4, abs(sy1 - sy0), (z_roof - z_belt) - 0.18)
        scut.location = (0.0, (sy0 + sy1) * 0.5, (z_roof + z_belt) * 0.5)
        bpy.context.view_layer.update()
        mod = cabin.modifiers.new(s_name, "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = scut
        with bpy.context.temp_override(object=cabin, active_object=cabin):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(scut, do_unlink=True)

    set_smooth_with_bevel(body_lower, bevel_width=0.022, segments=2)
    set_smooth_with_bevel(cabin, bevel_width=0.006, segments=2)

    # Dark inner chassis underbody & half-cylinder wheel-well liners (stay above z=0.28!)
    bm_ub = bmesh.new()
    bmesh.ops.create_cube(bm_ub, size=1.0)
    under = create_mesh_obj("Chassis_Underbody", bm_ub, mats["interior_dark"], col)
    under.scale = (1.14, 3.20, 0.22)
    under.location = (0.0, 0.02, 0.39)

    for idx, wy in enumerate([wheel_y_f, wheel_y_r]):
        bm_ww = bmesh.new()
        # Upper semicircle arch liner only (angles 0..pi)
        segs_a = 16
        r_ww = 0.375
        hw_ww = 0.67
        v_left = []
        v_right = []
        for s in range(segs_a + 1):
            ang = math.pi * s / segs_a
            cy = wy + r_ww * math.cos(ang)
            cz = arch_z + r_ww * math.sin(ang)
            v_left.append(bm_ww.verts.new((-hw_ww, cy, cz)))
            v_right.append(bm_ww.verts.new(( hw_ww, cy, cz)))
        for s in range(segs_a):
            bm_ww.faces.new((v_left[s], v_right[s], v_right[s + 1], v_left[s + 1]))
        bm_ww.faces.new(v_left)
        bm_ww.faces.new(list(reversed(v_right)))
        ww = create_mesh_obj(f"WheelWell_Liner_{idx}", bm_ww, mats["interior_dark"], col)
        for p in ww.data.polygons:
            p.use_smooth = True

    # Exhaust pipe at rear left
    bm_ex = bmesh.new()
    bmesh.ops.create_cone(
        bm_ex, cap_ends=True, segments=16, radius1=0.032, radius2=0.032, depth=0.18,
        matrix=Matrix.Rotation(math.radians(90), 4, "X")
    )
    ex = create_mesh_obj("Exhaust_Pipe", bm_ex, mats["chrome"], col)
    ex.location = (-0.52, -1.82, 0.24)

    # Tinted glass panes inside the pierced cabin
    bm_gl = bmesh.new()
    gb = wb - 0.04
    gt = wt - 0.04
    g_bot = [
        bm_gl.verts.new((-gb, cab_y_rb + 0.03, z_belt + 0.03)),
        bm_gl.verts.new(( gb, cab_y_rb + 0.03, z_belt + 0.03)),
        bm_gl.verts.new(( gb, cab_y_fb - 0.03, z_belt + 0.03)),
        bm_gl.verts.new((-gb, cab_y_fb - 0.03, z_belt + 0.03)),
    ]
    g_top = [
        bm_gl.verts.new((-gt, cab_y_rt + 0.03, z_roof - 0.05)),
        bm_gl.verts.new(( gt, cab_y_rt + 0.03, z_roof - 0.05)),
        bm_gl.verts.new(( gt, cab_y_ft - 0.03, z_roof - 0.05)),
        bm_gl.verts.new((-gt, cab_y_ft - 0.03, z_roof - 0.05)),
    ]
    for k in range(4):
        kn = (k + 1) % 4
        bm_gl.faces.new((g_bot[k], g_bot[kn], g_top[kn], g_top[k]))
    glass_obj = create_mesh_obj("Car_Glass", bm_gl, mats["glass"], col)
    for p in glass_obj.data.polygons:
        p.use_smooth = True

    return body_lower, cabin, glass_obj


def build_interior(col, mats):
    """Build stylized interior: floor pan, dashboard, steering wheel, and 2 front + rear seats."""
    objs = []
    # Floor pan & dark cabin tub
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    floor = create_mesh_obj("Interior_Tub", bm, mats["interior_dark"], col)
    floor.scale = (1.42, 1.65, 0.08)
    floor.location = (0.0, -0.40, 0.58)
    objs.append(floor)

    # Dashboard
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    dash = create_mesh_obj("Interior_Dashboard", bm, mats["interior_dark"], col)
    dash.scale = (1.38, 0.34, 0.24)
    dash.location = (0.0, 0.28, 0.80)
    set_smooth_with_bevel(dash, 0.02, 2)
    objs.append(dash)

    # Steering column + wheel (left-hand drive: X = -0.34)
    bm_sc = bmesh.new()
    bmesh.ops.create_cone(bm_sc, cap_ends=True, segments=16, radius1=0.025, radius2=0.025, depth=0.22)
    col_obj = create_mesh_obj("Steering_Column", bm_sc, mats["interior_dark"], col)
    col_obj.location = (-0.34, 0.10, 0.88)
    col_obj.rotation_euler = (math.radians(65), 0, 0)
    objs.append(col_obj)

    bm_sw = bmesh.new()
    # Torus-like steering wheel ring from 16-segment circle + thickness
    segs = 20
    r_maj, r_min = 0.14, 0.018
    ring_verts = []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        ca, sa = math.cos(a), math.sin(a)
        sub = []
        for j in range(8):
            b = 2 * math.pi * j / 8
            r = r_maj + r_min * math.cos(b)
            z = r_min * math.sin(b)
            sub.append(bm_sw.verts.new((r * ca, z, r * sa)))
        ring_verts.append(sub)
    for i in range(segs):
        inext = (i + 1) % segs
        for j in range(8):
            jnext = (j + 1) % 8
            bm_sw.faces.new((ring_verts[i][j], ring_verts[inext][j],
                             ring_verts[inext][jnext], ring_verts[i][jnext]))
    sw_obj = create_mesh_obj("Steering_Wheel", bm_sw, mats["tire"], col)
    sw_obj.location = (-0.34, 0.02, 0.92)
    sw_obj.rotation_euler = (math.radians(22), 0, 0)
    for p in sw_obj.data.polygons:
        p.use_smooth = True
    objs.append(sw_obj)

    # 2 Front bucket seats + headrests
    for side, sx in [("L", -0.34), ("R", 0.34)]:
        for part, sc, loc, rot in [
            ("Base",     (0.40, 0.42, 0.10), (sx, -0.34, 0.66), (0, 0, 0)),
            ("Back",     (0.38, 0.10, 0.44), (sx, -0.54, 0.88), (math.radians(-14), 0, 0)),
            ("Headrest", (0.20, 0.09, 0.14), (sx, -0.60, 1.15), (math.radians(-10), 0, 0)),
        ]:
            bm_s = bmesh.new()
            bmesh.ops.create_cube(bm_s, size=1.0)
            seat = create_mesh_obj(f"Seat_{side}_{part}", bm_s, mats["seat"], col)
            seat.scale = sc
            seat.location = loc
            seat.rotation_euler = rot
            set_smooth_with_bevel(seat, 0.02, 2)
            objs.append(seat)

    # Rear bench
    for part, sc, loc, rot in [
        ("RearBench_Base", (1.28, 0.40, 0.10), (0.0, -0.96, 0.66), (0, 0, 0)),
        ("RearBench_Back", (1.26, 0.10, 0.40), (0.0, -1.14, 0.86), (math.radians(-12), 0, 0)),
    ]:
        bm_r = bmesh.new()
        bmesh.ops.create_cube(bm_r, size=1.0)
        rb = create_mesh_obj(part, bm_r, mats["seat"], col)
        rb.scale = sc
        rb.location = loc
        rb.rotation_euler = rot
        set_smooth_with_bevel(rb, 0.02, 2)
        objs.append(rb)

    return objs


def build_trim_and_lights(col, mats):
    """Bumpers, headlights + amber indicators, taillights, grille, license plates, side mirrors, door handles."""
    # Front & rear stylized bumpers
    for bname, y_pos, sy in [("Bumper_Front", 1.84, 0.14), ("Bumper_Rear", -1.80, 0.14)]:
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmp = create_mesh_obj(bname, bm, mats["bumper"], col)
        bmp.scale = (1.76, sy, 0.16)
        bmp.location = (0.0, y_pos, 0.34)
        set_smooth_with_bevel(bmp, 0.02, 2)

    # Front grille
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    grille = create_mesh_obj("Front_Grille", bm, mats["interior_dark"], col)
    grille.scale = (0.76, 0.04, 0.16)
    grille.location = (0.0, 1.82, 0.56)
    set_smooth_with_bevel(grille, 0.008, 2)

    # Headlights (main white + amber turn indicator outer)
    for side, sx in [("L", -0.64), ("R", 0.64)]:
        bm_hl = bmesh.new()
        bmesh.ops.create_cube(bm_hl, size=1.0)
        hl = create_mesh_obj(f"Headlight_{side}", bm_hl, mats["headlight"], col)
        hl.scale = (0.24, 0.05, 0.13)
        hl.location = (sx, 1.82, 0.61)
        set_smooth_with_bevel(hl, 0.008, 2)

        bm_ind = bmesh.new()
        bmesh.ops.create_cube(bm_ind, size=1.0)
        ind = create_mesh_obj(f"Indicator_Front_{side}", bm_ind, mats["amber"], col)
        ind.scale = (0.08, 0.055, 0.13)
        ind.location = (sx + (0.14 if sx > 0 else -0.14), 1.815, 0.61)
        set_smooth_with_bevel(ind, 0.008, 2)

    # Taillights (red + amber)
    for side, sx in [("L", -0.64), ("R", 0.64)]:
        bm_tl = bmesh.new()
        bmesh.ops.create_cube(bm_tl, size=1.0)
        tl = create_mesh_obj(f"Taillight_{side}", bm_tl, mats["taillight"], col)
        tl.scale = (0.26, 0.05, 0.13)
        tl.location = (sx, -1.78, 0.63)
        set_smooth_with_bevel(tl, 0.008, 2)

        bm_ti = bmesh.new()
        bmesh.ops.create_cube(bm_ti, size=1.0)
        ti = create_mesh_obj(f"Indicator_Rear_{side}", bm_ti, mats["amber"], col)
        ti.scale = (0.08, 0.055, 0.13)
        ti.location = (sx + (0.15 if sx > 0 else -0.15), -1.775, 0.63)
        set_smooth_with_bevel(ti, 0.008, 2)

    # Front & Rear License Plates
    for pname, y_pos, z_pos in [("Plate_Front", 1.89, 0.36), ("Plate_Rear", -1.85, 0.56)]:
        bm_p = bmesh.new()
        bmesh.ops.create_cube(bm_p, size=1.0)
        pl = create_mesh_obj(pname, bm_p, mats["plate"], col)
        pl.scale = (0.42, 0.03, 0.12)
        pl.location = (0.0, y_pos, z_pos)
        set_smooth_with_bevel(pl, 0.006, 2)

    # Side Mirrors
    for side, sx in [("L", -1.0), ("R", 1.0)]:
        bm_st = bmesh.new()
        bmesh.ops.create_cube(bm_st, size=1.0)
        stalk = create_mesh_obj(f"Mirror_Stalk_{side}", bm_st, mats["paint"], col)
        stalk.scale = (0.12, 0.04, 0.035)
        stalk.location = (sx * 0.90, 0.36, 0.88)

        bm_mh = bmesh.new()
        bmesh.ops.create_cube(bm_mh, size=1.0)
        mh = create_mesh_obj(f"Mirror_Head_{side}", bm_mh, mats["paint"], col)
        mh.scale = (0.14, 0.08, 0.10)
        mh.location = (sx * 0.99, 0.35, 0.91)
        set_smooth_with_bevel(mh, 0.012, 2)

    # Door Handles
    for side, sx in [("L", -0.88), ("R", 0.88)]:
        bm_dh = bmesh.new()
        bmesh.ops.create_cube(bm_dh, size=1.0)
        dh = create_mesh_obj(f"DoorHandle_{side}", bm_dh, mats["chrome"], col)
        dh.scale = (0.03, 0.13, 0.035)
        dh.location = (sx, -0.22, 0.72)
        set_smooth_with_bevel(dh, 0.006, 2)


def build_wheel(col, mats, name, loc, is_right=True):
    """Build a 24-segment stylized wheel with rubber tire, recessed rim, 8 radial spokes, and hubcap."""
    parent = bpy.data.objects.new(name, None)
    col.objects.link(parent)
    parent.location = loc
    sign = 1.0 if is_right else -1.0

    # Tire (toroidal-profiled cylinder via lathe / bmesh)
    bm_t = bmesh.new()
    segs = 28
    r_out = 0.32
    r_in = 0.21
    hw = 0.115
    prof = [
        (r_in, -hw * 0.85),
        (r_out - 0.02, -hw),
        (r_out, -hw * 0.75),
        (r_out,  hw * 0.75),
        (r_out - 0.02,  hw),
        (r_in,  hw * 0.85),
    ]
    rings = []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        ca, sa = math.cos(a), math.sin(a)
        sub = [bm_t.verts.new((px, r * ca, r * sa)) for (r, px) in prof]
        rings.append(sub)
    for i in range(segs):
        inext = (i + 1) % segs
        for k in range(len(prof)):
            knext = (k + 1) % len(prof)
            bm_t.faces.new((rings[i][k], rings[i][knext], rings[inext][knext], rings[inext][k]))
    tire = create_mesh_obj(f"{name}_Tire", bm_t, mats["tire"], col)
    for p in tire.data.polygons:
        p.use_smooth = True
    tire.parent = parent

    # Alloy Rim Barrel + Hub
    bm_r = bmesh.new()
    bmesh.ops.create_cone(
        bm_r, cap_ends=True, segments=24, radius1=0.215, radius2=0.215, depth=0.16,
        matrix=Matrix.Rotation(math.radians(90), 4, "Y")
    )
    rim = create_mesh_obj(f"{name}_Rim", bm_r, mats["chrome"], col)
    rim.location = (-sign * 0.015, 0, 0)
    for p in rim.data.polygons:
        p.use_smooth = True
    rim.parent = parent

    # 8 Spokes + Center Hubcap on outer face
    bm_sp = bmesh.new()
    for i in range(8):
        a = 2 * math.pi * i / 8
        m = (Matrix.Translation((sign * 0.075, 0, 0)) @
             Matrix.Rotation(a, 4, "X") @
             Matrix.Translation((0, 0.115, 0)) @
             Matrix.Diagonal((0.03, 0.15, 0.042, 1.0)))
        bmesh.ops.create_cube(bm_sp, size=1.0, matrix=m)
    # Hubcap
    bmesh.ops.create_cone(
        bm_sp, cap_ends=True, segments=16, radius1=0.065, radius2=0.055, depth=0.04,
        matrix=Matrix.Translation((sign * 0.085, 0, 0)) @ Matrix.Rotation(math.radians(90), 4, "Y")
    )
    spokes = create_mesh_obj(f"{name}_Spokes", bm_sp, mats["chrome"], col)
    set_smooth_with_bevel(spokes, 0.004, 1)
    spokes.parent = parent
    return parent


def setup_studio(col):
    """Periwinkle-blue studio backdrop and 3-point area lighting matching reference."""
    # World background
    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0.24, 0.34, 0.72, 1.0)
    bg.inputs["Strength"].default_value = 0.75

    # Ground plane
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=24.0)
    ground_mat = make_material("Studio_Ground", (0.26, 0.36, 0.78), roughness=0.72)
    ground = create_mesh_obj("Studio_Ground", bm, ground_mat, col)
    ground.location = (0, 0, 0)

    # Key light
    def add_area(name, loc, rot_deg, energy, size, color=(1.0, 1.0, 1.0)):
        ldata = bpy.data.lights.new(name=name, type="AREA")
        ldata.energy = energy
        ldata.size = size
        ldata.color = color
        lobj = bpy.data.objects.new(name, ldata)
        col.objects.link(lobj)
        lobj.location = loc
        lobj.rotation_euler = tuple(math.radians(a) for a in rot_deg)
        return lobj

    add_area("Key_Light", (4.5, 4.2, 5.2), (48, 0, 138), 900, 3.5, (1.0, 0.97, 0.94))
    add_area("Fill_Light", (-5.0, 2.5, 3.5), (55, 0, -115), 420, 4.5, (0.82, 0.90, 1.0))
    add_area("Rim_Light", (-2.5, -5.0, 3.8), (60, 0, -28), 550, 3.0, (0.95, 0.95, 1.0))


def render_angles(col, tag):
    cam_data = bpy.data.cameras.new("RenderCam")
    cam_data.lens = 50.0
    cam = bpy.data.objects.new("RenderCam", cam_data)
    col.objects.link(cam)
    bpy.context.scene.camera = cam

    target = Vector((0.0, 0.0, 0.72))
    views = [
        ("front34", Vector((4.60, 5.10, 2.75))),
        ("rear34",  Vector((-4.60, -5.10, 2.75))),
        ("side",    Vector((-6.20, 0.02, 1.25))),
    ]
    for vname, pos in views:
        cam.location = pos
        direction = target - cam.location
        cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
        bpy.context.scene.render.filepath = os.path.join(OUT_DIR, f"{tag}_{vname}.png")
        bpy.ops.render.render(write_still=True)


def main():
    clear_scene()
    setup_render(samples=96, res_x=1280, res_y=720)

    car_col = bpy.data.collections.new("Stylized_Compact_Car")
    bpy.context.scene.collection.children.link(car_col)
    studio_col = bpy.data.collections.new("Studio")
    bpy.context.scene.collection.children.link(studio_col)

    mats = {
        "paint":         make_material("Car_Paint_Purple", (0.24, 0.04, 0.80), metallic=0.18, roughness=0.22, coat=0.75),
        "glass":         make_material("Car_Glass", (0.58, 0.74, 0.92), roughness=0.06, alpha=0.36, transmission=0.55),
        "bumper":        make_material("Car_Bumper", (0.85, 0.87, 0.92), roughness=0.38),
        "tire":          make_material("Car_Tire", (0.04, 0.04, 0.045), roughness=0.78),
        "chrome":        make_material("Car_Chrome", (0.82, 0.84, 0.88), metallic=0.92, roughness=0.20),
        "headlight":     make_material("Car_Headlight", (0.98, 0.97, 0.90), roughness=0.1, emission=(1.0, 0.96, 0.85), emission_strength=3.5),
        "taillight":     make_material("Car_Taillight", (0.85, 0.04, 0.04), roughness=0.15, emission=(0.95, 0.05, 0.05), emission_strength=2.5),
        "amber":         make_material("Car_Amber", (0.95, 0.38, 0.02), roughness=0.18, emission=(1.0, 0.42, 0.02), emission_strength=1.5),
        "plate":         make_material("Car_Plate", (0.86, 0.68, 0.34), roughness=0.45),
        "interior_dark": make_material("Interior_Dark", (0.08, 0.08, 0.10), roughness=0.65),
        "seat":          make_material("Interior_Seat", (0.16, 0.14, 0.20), roughness=0.60),
    }

    build_body_shell(car_col, mats)
    build_interior(car_col, mats)
    build_trim_and_lights(car_col, mats)

    # 4 Wheels (touching ground Z=0.0 since radius=0.32 and Z=0.32)
    build_wheel(car_col, mats, "Wheel_FL", (-0.80,  1.12, 0.32), is_right=False)
    build_wheel(car_col, mats, "Wheel_FR", ( 0.80,  1.12, 0.32), is_right=True)
    build_wheel(car_col, mats, "Wheel_RL", (-0.80, -1.08, 0.32), is_right=False)
    build_wheel(car_col, mats, "Wheel_RR", ( 0.80, -1.08, 0.32), is_right=True)

    setup_studio(studio_col)
    render_angles(studio_col, TAG)

    # Pack & save .blend
    bpy.ops.file.pack_all()
    blend_path = os.path.join(OUT_DIR, "car_01_stylized_compact_car.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    # Export .glb (car collection only, exclude studio)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in car_col.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "car_01_stylized_compact_car.glb")
    bpy.ops.export_scene.gltf(filepath=glb_path, use_selection=True, export_format="GLB")
    print(f"DONE {TAG}: {blend_path} | {glb_path}")


if __name__ == "__main__":
    main()
