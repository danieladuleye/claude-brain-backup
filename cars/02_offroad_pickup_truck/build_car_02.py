import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector, Matrix

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
TAG = "v1"
if "--tag" in argv:
    TAG = argv[argv.index("--tag") + 1]

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\cars\02_offroad_pickup_truck"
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
        bsdf.inputs["Coat Roughness"].default_value = 0.10
    if emission is not None and "Emission Color" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*emission, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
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
    wn = obj.modifiers.new("WeightedNormal", "WEIGHTED_NORMAL")
    wn.keep_sharp = True


def add_box(col, mats, name, scale, loc, mat_key, rot=(0, 0, 0), bevel=0.012):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    obj = create_mesh_obj(name, bm, mats[mat_key], col)
    obj.scale = scale
    obj.location = loc
    obj.rotation_euler = rot
    if bevel > 0:
        set_smooth_with_bevel(obj, bevel, 2)
    return obj


def add_tube_segment(bm, p0, p1, radius=0.032, segs=12):
    v0 = Vector(p0)
    v1 = Vector(p1)
    d = v1 - v0
    length = d.length
    if length < 1e-5:
        return
    mid = (v0 + v1) * 0.5
    quat = d.normalized().to_track_quat("Z", "Y")
    mat = Matrix.Translation(mid) @ quat.to_matrix().to_4x4()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segs, radius1=radius, radius2=radius, depth=length, matrix=mat)


def build_chassis_and_cab(col, mats):
    """Build ladder chassis, separate 4x4 cab with pierced windows, hood, and wheel-arch cutouts."""
    # Ladder frame rails
    for side, sx in [("L", -0.48), ("R", 0.48)]:
        add_box(col, mats, f"Chassis_Rail_{side}", (0.10, 4.35, 0.14), (sx, 0.0, 0.44), "frame", bevel=0.008)
    for cy in [1.95, 0.90, -0.15, -1.20, -2.05]:
        add_box(col, mats, f"Chassis_Cross_{cy:.1f}", (0.96, 0.10, 0.12), (0.0, cy, 0.44), "frame", bevel=0.006)

    # Front lower cab + engine bay (y = -0.10 to 2.15)
    half_w = 0.94
    z_bot = 0.48
    z_belt = 1.18
    bm_cab_low = bmesh.new()
    stations = [
        (-0.10, half_w,        z_bot,        z_belt),
        ( 1.05, half_w,        z_bot,        z_belt),
        ( 2.15, half_w * 0.94, z_bot + 0.04, z_belt - 0.04),
    ]
    rings = []
    for y, hw, zb, zt in stations:
        rings.append([
            bm_cab_low.verts.new((-hw, y, zb)),
            bm_cab_low.verts.new(( hw, y, zb)),
            bm_cab_low.verts.new(( hw * 0.98, y, zt)),
            bm_cab_low.verts.new((-hw * 0.98, y, zt)),
        ])
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for k in range(4):
            kn = (k + 1) % 4
            bm_cab_low.faces.new((r0[k], r0[kn], r1[kn], r1[k]))
    bm_cab_low.faces.new(reversed(rings[0]))
    bm_cab_low.faces.new(rings[-1])
    cab_low = create_mesh_obj("Cab_Lower", bm_cab_low, mats["paint"], col)

    # Raised center hood bulge (Defender/4x4 style)
    add_box(col, mats, "Cab_Hood_Bulge", (1.20, 1.05, 0.07), (0.0, 1.56, 1.19), "paint", bevel=0.015)

    # Boolean cut front wheel arches (y = 1.42, arch_r = 0.50, arch_z = 0.46)
    bm_c = bmesh.new()
    bmesh.ops.create_cone(
        bm_c, cap_ends=True, cap_tris=False, segments=28,
        radius1=0.50, radius2=0.50, depth=2.3,
        matrix=Matrix.Rotation(math.radians(90), 4, "Y")
    )
    cutter = create_mesh_obj("_FrontArchCut", bm_c, None, col)
    cutter.location = (0.0, 1.42, 0.46)
    bpy.context.view_layer.update()
    mod = cab_low.modifiers.new("FrontArchBool", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = cutter
    with bpy.context.temp_override(object=cab_low, active_object=cab_low):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cutter, do_unlink=True)
    set_smooth_with_bevel(cab_low, 0.020, 2)

    # Upper cab (y = -0.10 to 0.96, z = 1.16 to 1.84) with pierced windows
    z_roof = 1.84
    wb = half_w * 0.96
    wt = half_w * 0.84
    cab_y_rb = -0.10
    cab_y_rt = -0.02
    cab_y_fb = 0.98
    cab_y_ft = 0.72

    bm_up = bmesh.new()
    u_bot = [
        bm_up.verts.new((-wb, cab_y_rb, z_belt - 0.02)),
        bm_up.verts.new(( wb, cab_y_rb, z_belt - 0.02)),
        bm_up.verts.new(( wb, cab_y_fb, z_belt - 0.02)),
        bm_up.verts.new((-wb, cab_y_fb, z_belt - 0.02)),
    ]
    u_top = [
        bm_up.verts.new((-wt, cab_y_rt, z_roof)),
        bm_up.verts.new(( wt, cab_y_rt, z_roof)),
        bm_up.verts.new(( wt, cab_y_ft, z_roof)),
        bm_up.verts.new((-wt, cab_y_ft, z_roof)),
    ]
    bm_up.faces.new(reversed(u_bot))
    bm_up.faces.new(u_top)
    for k in range(4):
        kn = (k + 1) % 4
        bm_up.faces.new((u_bot[k], u_bot[kn], u_top[kn], u_top[k]))
    cab_up = create_mesh_obj("Cab_Upper", bm_up, mats["paint"], col)

    # Hollow cab upper
    bm_hin = bmesh.new()
    pad = 0.08
    ib, it = wb - pad, wt - pad
    h_bot = [
        bm_hin.verts.new((-ib, cab_y_rb + pad, z_belt - 0.06)),
        bm_hin.verts.new(( ib, cab_y_rb + pad, z_belt - 0.06)),
        bm_hin.verts.new(( ib, cab_y_fb - pad, z_belt - 0.06)),
        bm_hin.verts.new((-ib, cab_y_fb - pad, z_belt - 0.06)),
    ]
    h_top = [
        bm_hin.verts.new((-it, cab_y_rt + pad, z_roof - 0.06)),
        bm_hin.verts.new(( it, cab_y_rt + pad, z_roof - 0.06)),
        bm_hin.verts.new(( it, cab_y_ft - pad, z_roof - 0.06)),
        bm_hin.verts.new((-it, cab_y_ft - pad, z_roof - 0.06)),
    ]
    bm_hin.faces.new(reversed(h_bot))
    bm_hin.faces.new(h_top)
    for k in range(4):
        kn = (k + 1) % 4
        bm_hin.faces.new((h_bot[k], h_bot[kn], h_top[kn], h_top[k]))
    cab_h = create_mesh_obj("_CabHollow", bm_hin, None, col)
    mod = cab_up.modifiers.new("Hollow", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = cab_h
    with bpy.context.temp_override(object=cab_up, active_object=cab_up):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cab_h, do_unlink=True)

    # Cut windshield, rear window, and side windows
    wind_ang = math.atan2(cab_y_fb - cab_y_ft, z_roof - z_belt)
    cuts = [
        ("WindCut",  ((wt - 0.09) * 2, 0.35, 0.56), (0.0, (cab_y_fb + cab_y_ft) * 0.5, (z_roof + z_belt) * 0.5 + 0.02), (wind_ang, 0, 0)),
        ("RearCut",  ((wt - 0.12) * 2, 0.35, 0.44), (0.0, cab_y_rb, (z_roof + z_belt) * 0.5 + 0.02), (0, 0, 0)),
        ("SideCut",  (wb * 2.4, 0.62, 0.46),        (0.0, 0.36, (z_roof + z_belt) * 0.5 + 0.02), (0, 0, 0)),
    ]
    for cname, sc, loc, rot in cuts:
        bm_wc = bmesh.new()
        bmesh.ops.create_cube(bm_wc, size=1.0)
        wc = create_mesh_obj(cname, bm_wc, None, col)
        wc.scale = sc
        wc.location = loc
        wc.rotation_euler = rot
        bpy.context.view_layer.update()
        mod = cab_up.modifiers.new(cname, "BOOLEAN")
        mod.operation = "DIFFERENCE"
        mod.solver = "EXACT"
        mod.object = wc
        with bpy.context.temp_override(object=cab_up, active_object=cab_up):
            bpy.ops.object.modifier_apply(modifier=mod.name)
        bpy.data.objects.remove(wc, do_unlink=True)

    set_smooth_with_bevel(cab_up, 0.010, 2)

    # Tinted glass inside cab
    bm_gl = bmesh.new()
    gb, gt = wb - 0.04, wt - 0.04
    g_bot = [
        bm_gl.verts.new((-gb, cab_y_rb + 0.03, z_belt + 0.03)),
        bm_gl.verts.new(( gb, cab_y_rb + 0.03, z_belt + 0.03)),
        bm_gl.verts.new(( gb, cab_y_fb - 0.03, z_belt + 0.03)),
        bm_gl.verts.new((-gb, cab_y_fb - 0.03, z_belt + 0.03)),
    ]
    g_top = [
        bm_gl.verts.new((-gt, cab_y_rt + 0.03, z_roof - 0.04)),
        bm_gl.verts.new(( gt, cab_y_rt + 0.03, z_roof - 0.04)),
        bm_gl.verts.new(( gt, cab_y_ft - 0.03, z_roof - 0.04)),
        bm_gl.verts.new((-gt, cab_y_ft - 0.03, z_roof - 0.04)),
    ]
    for k in range(4):
        kn = (k + 1) % 4
        bm_gl.faces.new((g_bot[k], g_bot[kn], g_top[kn], g_top[k]))
    glass = create_mesh_obj("Cab_Glass", bm_gl, mats["glass"], col)
    for p in glass.data.polygons:
        p.use_smooth = True

    # Interior (seats, dash, steering wheel)
    add_box(col, mats, "Cab_Floor", (1.56, 0.90, 0.08), (0.0, 0.35, 0.88), "interior_dark", bevel=0.01)
    add_box(col, mats, "Cab_Dash", (1.54, 0.28, 0.24), (0.0, 0.74, 1.12), "interior_dark", bevel=0.02)
    for side, sx in [("L", -0.38), ("R", 0.38)]:
        add_box(col, mats, f"Cab_SeatBase_{side}", (0.44, 0.42, 0.10), (sx, 0.32, 0.96), "seat", bevel=0.02)
        add_box(col, mats, f"Cab_SeatBack_{side}", (0.42, 0.10, 0.46), (sx, 0.12, 1.22), "seat", rot=(math.radians(-12), 0, 0), bevel=0.02)
        add_box(col, mats, f"Cab_Headrest_{side}", (0.22, 0.09, 0.14), (sx, 0.06, 1.50), "seat", rot=(math.radians(-10), 0, 0), bevel=0.02)

    # Steering wheel
    bm_sw = bmesh.new()
    for i in range(20):
        a = 2 * math.pi * i / 20
        p0 = (0.15 * math.cos(a), 0, 0.15 * math.sin(a))
        a2 = 2 * math.pi * ((i + 1) % 20) / 20
        p1 = (0.15 * math.cos(a2), 0, 0.15 * math.sin(a2))
        add_tube_segment(bm_sw, p0, p1, radius=0.018, segs=8)
    sw = create_mesh_obj("Cab_SteeringWheel", bm_sw, mats["tire"], col)
    sw.location = (-0.38, 0.56, 1.24)
    sw.rotation_euler = (math.radians(24), 0, 0)
    for p in sw.data.polygons:
        p.use_smooth = True


def build_cargo_bed_and_tailgate(col, mats):
    """Build separate open cargo bed with inner floor, wheel-well humps, and dropped tailgate."""
    y_f = -0.18
    y_r = -2.18
    half_w = 0.94
    z_bot = 0.48
    z_top = 1.18
    wall_t = 0.12

    # Outer bed block
    bm_bed = bmesh.new()
    bmesh.ops.create_cube(bm_bed, size=1.0)
    bed = create_mesh_obj("Cargo_Bed", bm_bed, mats["paint"], col)
    bed.scale = (half_w * 2.0, y_f - y_r, z_top - z_bot)
    bed.location = (0.0, (y_f + y_r) * 0.5, (z_bot + z_top) * 0.5)
    with bpy.context.temp_override(object=bed, active_object=bed):
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

    # Hollow out open bed interior + rear tailgate opening
    bm_cut = bmesh.new()
    bmesh.ops.create_cube(bm_cut, size=1.0)
    cut = create_mesh_obj("_BedCut", bm_cut, None, col)
    cut.scale = ((half_w - wall_t) * 2.0, (y_f - y_r) - wall_t + 0.25, (z_top - z_bot) + 0.10)
    cut.location = (0.0, (y_f + y_r) * 0.5 - 0.16, (z_bot + z_top) * 0.5 + 0.16)
    bpy.context.view_layer.update()
    mod = bed.modifiers.new("HollowBed", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = cut
    with bpy.context.temp_override(object=bed, active_object=bed):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(cut, do_unlink=True)

    # Cut rear wheel arches
    bm_ac = bmesh.new()
    bmesh.ops.create_cone(
        bm_ac, cap_ends=True, cap_tris=False, segments=28,
        radius1=0.50, radius2=0.50, depth=2.3,
        matrix=Matrix.Rotation(math.radians(90), 4, "Y")
    )
    ac = create_mesh_obj("_RearArchCut", bm_ac, None, col)
    ac.location = (0.0, -1.28, 0.46)
    bpy.context.view_layer.update()
    mod = bed.modifiers.new("RearArchBool", "BOOLEAN")
    mod.operation = "DIFFERENCE"
    mod.solver = "EXACT"
    mod.object = ac
    with bpy.context.temp_override(object=bed, active_object=bed):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(ac, do_unlink=True)
    set_smooth_with_bevel(bed, 0.018, 2)

    # Dark bedliner floor + inner wheel-well humps
    add_box(col, mats, "Bed_Liner_Floor", (1.64, 1.88, 0.04), (0.0, -1.20, 0.62), "trim_black", bevel=0.005)
    for side, sx in [("L", -0.72), ("R", 0.72)]:
        add_box(col, mats, f"Bed_WheelHump_{side}", (0.24, 0.72, 0.24), (sx, -1.28, 0.74), "trim_black", bevel=0.025)

    # Dropped Tailgate (hinged at y = -2.18, z = 0.62, tilted open ~82 deg!)
    bm_tg = bmesh.new()
    bmesh.ops.create_cube(bm_tg, size=1.0)
    tg = create_mesh_obj("Dropped_Tailgate", bm_tg, mats["paint"], col)
    tg.scale = ((half_w - wall_t) * 2.0 - 0.02, 0.09, 0.54)
    # Center of dropped tailgate extending backward along -Y
    tg.location = (0.0, -2.47, 0.58)
    tg.rotation_euler = (math.radians(-85), 0.0, 0.0)
    set_smooth_with_bevel(tg, 0.012, 2)

    # Tailgate inner dark liner + support cables
    add_box(col, mats, "Tailgate_Liner", (1.58, 0.46, 0.03), (0.0, -2.47, 0.62), "trim_black", rot=(math.radians(5), 0, 0), bevel=0.005)
    bm_cab = bmesh.new()
    for sx in [-0.80, 0.80]:
        add_tube_segment(bm_cab, (sx, -2.16, 1.05), (sx, -2.56, 0.64), radius=0.008, segs=8)
    create_mesh_obj("Tailgate_Cables", bm_cab, mats["chrome"], col)

    # Rollbar in cargo bed + 4 roof spotlights!
    bm_rb = bmesh.new()
    # Main hoop just behind cab
    add_tube_segment(bm_rb, (-0.78, -0.34, 0.62), (-0.78, -0.34, 1.98), 0.042, 12)
    add_tube_segment(bm_rb, ( 0.78, -0.34, 0.62), ( 0.78, -0.34, 1.98), 0.042, 12)
    add_tube_segment(bm_rb, (-0.78, -0.34, 1.98), ( 0.78, -0.34, 1.98), 0.042, 12)
    # Rear diagonal kickers landing cleanly on bed floor
    add_tube_segment(bm_rb, (-0.78, -0.34, 1.88), (-0.78, -1.15, 0.62), 0.036, 12)
    add_tube_segment(bm_rb, ( 0.78, -0.34, 1.88), ( 0.78, -1.15, 0.62), 0.036, 12)
    # Cross brace
    add_tube_segment(bm_rb, (-0.78, -0.34, 1.32), ( 0.78, -0.34, 1.32), 0.030, 10)
    rb = create_mesh_obj("Rollbar", bm_rb, mats["trim_black"], col)
    for p in rb.data.polygons:
        p.use_smooth = True

    # Red Jerrycan in cargo bed (front-left corner)
    add_box(col, mats, "Cargo_Jerrycan", (0.20, 0.34, 0.42), (-0.56, -0.62, 0.85), "red_accent", bevel=0.015)
    # Spare tire lying angled in cargo bed
    spare = build_offroad_wheel(col, mats, "Cargo_SpareWheel", (0.28, -1.25, 0.78), is_right=True)
    spare.rotation_euler = (0.0, math.radians(82), math.radians(12))
    spare.scale = (0.85, 0.85, 0.85)

    # 4 Roof Spotlights on Rollbar
    for idx, sx in enumerate([-0.52, -0.18, 0.18, 0.52]):
        bm_sp = bmesh.new()
        bmesh.ops.create_cone(
            bm_sp, cap_ends=True, segments=18, radius1=0.085, radius2=0.065, depth=0.10,
            matrix=Matrix.Rotation(math.radians(90), 4, "X")
        )
        sp = create_mesh_obj(f"Spotlight_Housing_{idx}", bm_sp, mats["trim_black"], col)
        sp.location = (sx, -0.30, 2.08)
        for p in sp.data.polygons:
            p.use_smooth = True

        bm_sl = bmesh.new()
        bmesh.ops.create_cone(
            bm_sl, cap_ends=True, segments=18, radius1=0.072, radius2=0.072, depth=0.02,
            matrix=Matrix.Rotation(math.radians(90), 4, "X")
        )
        sl = create_mesh_obj(f"Spotlight_Lens_{idx}", bm_sl, mats["headlight"], col)
        sl.location = (sx, -0.245, 2.08)


def build_offroad_details(col, mats):
    """Fender flares, side steps, front bull-bar bumper, grille, headlights, taillights, mirrors, wheel-well liners."""
    # Wheel-well half-cylinder liners (outer fender strips only so cargo bed floor stays flat!)
    for idx, wy in enumerate([1.42, -1.28]):
        for side, x0, x1 in [("L", -0.90, -0.58), ("R", 0.58, 0.90)]:
            bm_ww = bmesh.new()
            segs_a = 18
            r_ww = 0.485
            vl, vr = [], []
            for s in range(segs_a + 1):
                ang = math.pi * s / segs_a
                cy = wy + r_ww * math.cos(ang)
                cz = 0.46 + r_ww * math.sin(ang)
                vl.append(bm_ww.verts.new((x0, cy, cz)))
                vr.append(bm_ww.verts.new((x1, cy, cz)))
            for s in range(segs_a):
                bm_ww.faces.new((vl[s], vr[s], vr[s + 1], vl[s + 1]))
            bm_ww.faces.new(vl)
            bm_ww.faces.new(list(reversed(vr)))
            ww = create_mesh_obj(f"WheelWell_Liner_{idx}_{side}", bm_ww, mats["interior_dark"], col)
            for p in ww.data.polygons:
                p.use_smooth = True

    # Exhaust pipe at rear left
    bm_ex = bmesh.new()
    bmesh.ops.create_cone(
        bm_ex, cap_ends=True, segments=16, radius1=0.042, radius2=0.042, depth=0.25,
        matrix=Matrix.Rotation(math.radians(90), 4, "X")
    )
    ex = create_mesh_obj("Exhaust_Pipe", bm_ex, mats["chrome"], col)
    ex.location = (-0.58, -2.22, 0.36)

    # Trapezoidal / arched matte-black fender flares (4 corners)
    for idx, wy in enumerate([1.42, -1.28]):
        for side, sx in [("L", -0.94), ("R", 0.94)]:
            bm_ff = bmesh.new()
            segs_f = 12
            r_in, r_out = 0.49, 0.56
            w_flare = 0.085
            sign = 1.0 if sx > 0 else -1.0
            v_in0, v_in1, v_out0, v_out1 = [], [], [], []
            for s in range(segs_f + 1):
                ang = math.radians(15) + math.radians(150) * s / segs_f
                ca, sa = math.cos(ang), math.sin(ang)
                v_in0.append(bm_ff.verts.new((sx - sign * 0.01, wy + r_in * ca, 0.46 + r_in * sa)))
                v_in1.append(bm_ff.verts.new((sx + sign * w_flare, wy + r_in * ca, 0.46 + r_in * sa)))
                v_out0.append(bm_ff.verts.new((sx - sign * 0.01, wy + r_out * ca, 0.46 + r_out * sa)))
                v_out1.append(bm_ff.verts.new((sx + sign * w_flare, wy + r_out * ca, 0.46 + r_out * sa)))
            for s in range(segs_f):
                bm_ff.faces.new((v_out0[s], v_out1[s], v_out1[s + 1], v_out0[s + 1]))
                bm_ff.faces.new((v_in1[s], v_in0[s], v_in0[s + 1], v_in1[s + 1]))
                bm_ff.faces.new((v_in1[s], v_out1[s], v_out1[s + 1], v_in1[s + 1]))
            ff = create_mesh_obj(f"FenderFlare_{idx}_{side}", bm_ff, mats["trim_black"], col)
            set_smooth_with_bevel(ff, 0.008, 1)

    # Tubular Side Steps / Rock Sliders (under cab doors)
    bm_ss = bmesh.new()
    for sx in [-0.96, 0.96]:
        in_x = sx * 0.72
        add_tube_segment(bm_ss, (sx,  0.76, 0.40), (sx, -0.04, 0.40), 0.032, 12)
        add_tube_segment(bm_ss, (in_x, 0.76, 0.48), (sx,  0.76, 0.40), 0.028, 10)
        add_tube_segment(bm_ss, (in_x, -0.04, 0.48), (sx, -0.04, 0.40), 0.028, 10)
    ss = create_mesh_obj("Side_Steps", bm_ss, mats["trim_black"], col)
    for p in ss.data.polygons:
        p.use_smooth = True

    # Front Heavy Steel Bumper + Tubular Bull-Bar + Tow Hooks
    add_box(col, mats, "Front_Bumper", (1.96, 0.22, 0.18), (0.0, 2.24, 0.56), "trim_black", bevel=0.015)
    add_box(col, mats, "Rear_Bumper",  (1.94, 0.18, 0.16), (0.0, -2.24, 0.50), "trim_black", bevel=0.015)
    for side, sx in [("L", -0.45), ("R", 0.45)]:
        add_box(col, mats, f"TowHook_{side}", (0.06, 0.10, 0.06), (sx, 2.35, 0.52), "red_accent", bevel=0.008)

    bm_bb = bmesh.new()
    add_tube_segment(bm_bb, (-0.52, 2.28, 0.64), (-0.48, 2.34, 1.08), 0.028, 12)
    add_tube_segment(bm_bb, ( 0.52, 2.28, 0.64), ( 0.48, 2.34, 1.08), 0.028, 12)
    add_tube_segment(bm_bb, (-0.48, 2.34, 1.08), ( 0.48, 2.34, 1.08), 0.028, 12)
    add_tube_segment(bm_bb, (-0.50, 2.31, 0.88), ( 0.50, 2.31, 0.88), 0.022, 10)
    bb = create_mesh_obj("Front_BullBar", bm_bb, mats["trim_black"], col)
    for p in bb.data.polygons:
        p.use_smooth = True

    # Slatted Front Grille + Round Headlights + Amber Indicators
    add_box(col, mats, "Grille_Frame", (0.94, 0.06, 0.36), (0.0, 2.15, 0.90), "trim_black", bevel=0.010)
    for gz in [0.78, 0.84, 0.90, 0.96, 1.02]:
        add_box(col, mats, f"Grille_Slat_{gz:.2f}", (0.86, 0.07, 0.024), (0.0, 2.17, gz), "chrome", bevel=0.004)

    for side, sx in [("L", -0.68), ("R", 0.68)]:
        bm_hl = bmesh.new()
        bmesh.ops.create_cone(
            bm_hl, cap_ends=True, segments=20, radius1=0.11, radius2=0.11, depth=0.05,
            matrix=Matrix.Rotation(math.radians(90), 4, "X")
        )
        hl = create_mesh_obj(f"Headlight_{side}", bm_hl, mats["headlight"], col)
        hl.location = (sx, 2.16, 0.92)
        for p in hl.data.polygons:
            p.use_smooth = True

        add_box(col, mats, f"Indicator_F_{side}", (0.07, 0.05, 0.07), (sx + (0.14 if sx > 0 else -0.14), 2.15, 0.82), "amber", bevel=0.006)
        add_box(col, mats, f"Taillight_{side}", (0.10, 0.05, 0.22), (sx + (0.16 if sx > 0 else -0.16), -2.18, 0.86), "taillight", bevel=0.008)

    # Side Mirrors + Door Handles + License Plates + Windshield Wipers
    for side, sx in [("L", -1.0), ("R", 1.0)]:
        add_box(col, mats, f"Mirror_Arm_{side}", (0.14, 0.035, 0.035), (sx * 0.97, 0.78, 1.24), "trim_black", bevel=0.005)
        add_box(col, mats, f"Mirror_Head_{side}", (0.08, 0.08, 0.16), (sx * 1.05, 0.78, 1.28), "trim_black", bevel=0.012)
        add_box(col, mats, f"DoorHandle_{side}", (0.035, 0.14, 0.035), (sx * 0.95, 0.15, 1.06), "trim_black", bevel=0.006)
    add_box(col, mats, "Plate_Front", (0.42, 0.03, 0.12), (0.0, 2.35, 0.56), "plate", bevel=0.005)
    add_box(col, mats, "Plate_Rear",  (0.42, 0.03, 0.12), (0.0, -2.33, 0.50), "plate", bevel=0.005)
    for wx in [-0.30, 0.25]:
        add_box(col, mats, f"Wiper_{wx:.2f}", (0.36, 0.02, 0.02), (wx, 0.96, 1.21), "trim_black", rot=(0, math.radians(-18), math.radians(15)), bevel=0.003)


def build_offroad_wheel(col, mats, name, loc, is_right=True):
    """Chunky all-terrain treaded tire (24 radial lugs) + 10-spoke off-road rim + brake disc/caliper."""
    parent = bpy.data.objects.new(name, None)
    col.objects.link(parent)
    parent.location = loc
    sign = 1.0 if is_right else -1.0

    # Tire carcass
    bm_t = bmesh.new()
    segs = 28
    r_out, r_in, hw = 0.425, 0.25, 0.145
    prof = [
        (r_in, -hw * 0.85),
        (r_out - 0.03, -hw),
        (r_out, -hw * 0.75),
        (r_out,  hw * 0.75),
        (r_out - 0.03,  hw),
        (r_in,  hw * 0.85),
    ]
    rings = []
    for i in range(segs):
        a = 2 * math.pi * i / segs
        ca, sa = math.cos(a), math.sin(a)
        rings.append([bm_t.verts.new((px, r * ca, r * sa)) for (r, px) in prof])
    for i in range(segs):
        inext = (i + 1) % segs
        for k in range(len(prof)):
            knext = (k + 1) % len(prof)
            bm_t.faces.new((rings[i][k], rings[i][knext], rings[inext][knext], rings[inext][k]))
    tire = create_mesh_obj(f"{name}_Tire", bm_t, mats["tire"], col)
    for p in tire.data.polygons:
        p.use_smooth = True
    tire.parent = parent

    # 22 Chunky off-road tread lug blocks around circumference
    bm_lug = bmesh.new()
    n_lugs = 22
    for i in range(n_lugs):
        a = 2 * math.pi * i / n_lugs
        for offset_x in [-0.065, 0.065]:
            a_off = a + (0.07 if offset_x > 0 else 0.0)
            m = (Matrix.Rotation(a_off, 4, "X") @
                 Matrix.Translation((offset_x, 0.432, 0.0)) @
                 Matrix.Diagonal((0.10, 0.028, 0.065, 1.0)))
            bmesh.ops.create_cube(bm_lug, size=1.0, matrix=m)
    lugs = create_mesh_obj(f"{name}_Treads", bm_lug, mats["tire"], col)
    set_smooth_with_bevel(lugs, 0.004, 1)
    lugs.parent = parent

    # Multi-spoke off-road alloy rim + hub
    bm_r = bmesh.new()
    bmesh.ops.create_cone(
        bm_r, cap_ends=True, segments=24, radius1=0.255, radius2=0.255, depth=0.18,
        matrix=Matrix.Rotation(math.radians(90), 4, "Y")
    )
    rim = create_mesh_obj(f"{name}_RimBarrel", bm_r, mats["rim_dark"], col)
    rim.location = (-sign * 0.02, 0, 0)
    for p in rim.data.polygons:
        p.use_smooth = True
    rim.parent = parent

    bm_sp = bmesh.new()
    for i in range(10):
        a = 2 * math.pi * i / 10
        m = (Matrix.Translation((sign * 0.085, 0, 0)) @
             Matrix.Rotation(a, 4, "X") @
             Matrix.Translation((0, 0.145, 0)) @
             Matrix.Diagonal((0.035, 0.18, 0.036, 1.0)))
        bmesh.ops.create_cube(bm_sp, size=1.0, matrix=m)
    bmesh.ops.create_cone(
        bm_sp, cap_ends=True, segments=16, radius1=0.075, radius2=0.065, depth=0.06,
        matrix=Matrix.Translation((sign * 0.10, 0, 0)) @ Matrix.Rotation(math.radians(90), 4, "Y")
    )
    spokes = create_mesh_obj(f"{name}_Spokes", bm_sp, mats["chrome"], col)
    set_smooth_with_bevel(spokes, 0.004, 1)
    spokes.parent = parent
    return parent


def setup_studio(col):
    world = bpy.data.worlds.new("OffroadWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0.14, 0.18, 0.24, 1.0)
    bg.inputs["Strength"].default_value = 0.65

    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=28.0)
    ground_mat = make_material("Studio_Floor", (0.20, 0.23, 0.28), roughness=0.72)
    create_mesh_obj("Studio_Floor", bm, ground_mat, col)

    def add_area(name, loc, rot_deg, energy, size, color=(1.0, 1.0, 1.0)):
        ldata = bpy.data.lights.new(name=name, type="AREA")
        ldata.energy = energy
        ldata.size = size
        ldata.color = color
        lobj = bpy.data.objects.new(name, ldata)
        col.objects.link(lobj)
        lobj.location = loc
        lobj.rotation_euler = tuple(math.radians(a) for a in rot_deg)

    add_area("Key_Light",  (5.5, 5.0, 6.2),  (48, 0, 138),  1300, 4.0, (1.0, 0.96, 0.90))
    add_area("Fill_Light", (-5.5, 3.0, 4.0), (55, 0, -115), 520,  5.0, (0.78, 0.88, 1.0))
    add_area("Rim_Light",  (-3.0, -5.8, 4.2), (62, 0, -28), 750,  3.5, (1.0, 0.94, 0.85))


def render_angles(col, tag):
    cam_data = bpy.data.cameras.new("RenderCam")
    cam_data.lens = 50.0
    cam = bpy.data.objects.new("RenderCam", cam_data)
    col.objects.link(cam)
    bpy.context.scene.camera = cam

    target = Vector((0.0, -0.10, 0.95))
    views = [
        ("front34", Vector((5.60, 6.10, 3.15))),
        ("rear34",  Vector((-5.60, -6.10, 3.15))),
        ("side",    Vector((-8.80, -0.10, 1.35))),
    ]
    for vname, pos in views:
        cam.location = pos
        cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
        bpy.context.scene.render.filepath = os.path.join(OUT_DIR, f"{tag}_{vname}.png")
        bpy.ops.render.render(write_still=True)


def main():
    clear_scene()
    setup_render(samples=96, res_x=1280, res_y=720)

    car_col = bpy.data.collections.new("Offroad_Pickup_Truck")
    bpy.context.scene.collection.children.link(car_col)
    studio_col = bpy.data.collections.new("Studio")
    bpy.context.scene.collection.children.link(studio_col)

    mats = {
        "paint":         make_material("Truck_SandTan", (0.68, 0.54, 0.34), metallic=0.12, roughness=0.28, coat=0.50),
        "trim_black":    make_material("Trim_MatteBlack", (0.04, 0.04, 0.045), roughness=0.58),
        "frame":         make_material("Chassis_Steel", (0.06, 0.06, 0.07), metallic=0.55, roughness=0.50),
        "glass":         make_material("Cab_Glass", (0.50, 0.68, 0.82), roughness=0.06, alpha=0.38, transmission=0.55),
        "tire":          make_material("Tire_Rubber", (0.035, 0.035, 0.04), roughness=0.82),
        "rim_dark":      make_material("Rim_Gunmetal", (0.14, 0.15, 0.17), metallic=0.85, roughness=0.28),
        "chrome":        make_material("Chrome_Alloy", (0.82, 0.84, 0.88), metallic=0.92, roughness=0.20),
        "headlight":     make_material("Headlight_LED", (1.0, 0.97, 0.90), roughness=0.08, emission=(1.0, 0.96, 0.86), emission_strength=4.5),
        "taillight":     make_material("Taillight_Red", (0.88, 0.04, 0.04), roughness=0.14, emission=(0.95, 0.05, 0.05), emission_strength=2.8),
        "amber":         make_material("Amber_Light", (0.95, 0.38, 0.02), roughness=0.18, emission=(1.0, 0.42, 0.02), emission_strength=1.8),
        "red_accent":    make_material("TowHook_Red", (0.78, 0.06, 0.05), roughness=0.35),
        "plate":         make_material("Plate_Yellow", (0.86, 0.68, 0.30), roughness=0.45),
        "interior_dark": make_material("Interior_Dark", (0.07, 0.07, 0.08), roughness=0.68),
        "seat":          make_material("Interior_Seat", (0.18, 0.14, 0.11), roughness=0.62),
    }

    build_chassis_and_cab(car_col, mats)
    build_cargo_bed_and_tailgate(car_col, mats)
    build_offroad_details(car_col, mats)

    # 4 Chunky Offroad Wheels (radius ~0.445 with lugs, touching ground Z=0.0)
    build_offroad_wheel(car_col, mats, "Wheel_FL", (-0.88,  1.42, 0.445), is_right=False)
    build_offroad_wheel(car_col, mats, "Wheel_FR", ( 0.88,  1.42, 0.445), is_right=True)
    build_offroad_wheel(car_col, mats, "Wheel_RL", (-0.88, -1.28, 0.445), is_right=False)
    build_offroad_wheel(car_col, mats, "Wheel_RR", ( 0.88, -1.28, 0.445), is_right=True)

    setup_studio(studio_col)
    render_angles(studio_col, TAG)

    bpy.ops.file.pack_all()
    blend_path = os.path.join(OUT_DIR, "car_02_offroad_pickup_truck.blend")
    bpy.ops.wm.save_as_mainfile(filepath=blend_path)

    bpy.ops.object.select_all(action="DESELECT")
    for obj in car_col.objects:
        obj.select_set(True)
    glb_path = os.path.join(OUT_DIR, "car_02_offroad_pickup_truck.glb")
    bpy.ops.export_scene.gltf(filepath=glb_path, use_selection=True, export_format="GLB")
    print(f"DONE {TAG}: {blend_path} | {glb_path}")


if __name__ == "__main__":
    main()
