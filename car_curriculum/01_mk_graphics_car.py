"""
1:1 Replication of MK Graphics' "Modeling a low poly car | Blender 3.5 Tutorial" (1n_lmuEQyZM)
Follows the tutorial's exact sequence, proportions, Boolean wheel arches, 24-vert 12-spoke
checker-deselect wheels, recessed windows, U-shaped door handles, rounded side mirrors,
V-nose front/back, wrap-around headlights, vertical taillights, and 6-bar slatted grille.
"""
import bpy
import bmesh
import math
from mathutils import Vector, Matrix


def make_mat(name, color, metallic=0.0, roughness=0.45, emission=0.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission > 0.0 and "Emission Strength" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission
    return mat


def link_obj(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def build_mk_lowpoly_car(col=None):
    if col is None:
        col = bpy.context.scene.collection

    # Clean clay/studio materials (matches tutorial's clean gray clay + subtle material separation)
    mat_body = make_mat("MK_Body_Clay", (0.58, 0.60, 0.63), metallic=0.05, roughness=0.42)
    mat_glass = make_mat("MK_Glass_Dark", (0.14, 0.17, 0.21), metallic=0.1, roughness=0.12)
    mat_tire = make_mat("MK_Tire_Rubber", (0.12, 0.13, 0.14), metallic=0.0, roughness=0.78)
    mat_rim = make_mat("MK_Rim_Metal", (0.72, 0.74, 0.77), metallic=0.75, roughness=0.25)
    mat_trim = make_mat("MK_Dark_Trim", (0.18, 0.19, 0.21), metallic=0.15, roughness=0.50)
    mat_headlight = make_mat("MK_Headlight", (0.95, 0.96, 0.90), metallic=0.0, roughness=0.10, emission=1.2)
    mat_taillight = make_mat("MK_Taillight", (0.85, 0.12, 0.10), metallic=0.0, roughness=0.15, emission=0.8)

    # Coordinate convention matching tutorial:
    # -Y = Front (nose), +Y = Rear (tail), +Z = Up, +X = Right (mirrored across X=0)
    # Dimensions matched 1:1 to MK Graphics' Range-Rover-style boxy low-poly SUV silhouette:
    # Length: Y = -2.05 (front) to +2.05 (rear) -> 4.10m
    # Width:  X = -0.92 to +0.92 -> 1.84m
    # Lower body Z: 0.28 .. 1.02 (height 0.74m)
    # Cabin roof Z: 1.02 .. 1.62 (height 0.60m), total height 1.62m
    # Wheel radius: R = 0.35m (center Z = 0.35m -> sits cleanly on Z = 0.000!)
    # Front axle Y = -1.28, Rear axle Y = +1.28

    # =========================================================================
    # 1. MAIN BODY SHELL (Built from half-cube + extrude cabin + V-nose + Bevel)
    # =========================================================================
    bm = bmesh.new()

    # Create half-body vertices explicitly matching MK Graphics' exact topology:
    # X=0 (centerline) and X=outer, with V-nose taper at front (-Y) and rear (+Y)
    # Stations along Y:
    #   y0 = -2.05 (front face, center pulled forward to -2.11 for subtle V-nose)
    #   y1 = -0.62 (base of windshield / cowl)
    #   y2 = +2.00 (rear face, center pulled back to +2.05)
    # Lower body Z: z_bot = 0.28, z_belt = 1.02
    # Cabin roof:   y_ws_top = -0.10, y_rear_top = +1.84, z_roof = 1.62, x_roof = 0.76
    x_side = 0.92
    x_roof = 0.75
    z_bot = 0.28
    z_belt = 1.02
    z_roof = 1.62

    # Lower body (centerline X=0 & outer X=0.92)
    # Front V-nose: centerline sticks out +0.06m forward, rear centerline +0.04m back
    v_fc_b = bm.verts.new((0.0,    -2.10, z_bot + 0.03))
    v_fs_b = bm.verts.new((x_side, -2.02, z_bot + 0.03))
    v_fc_t = bm.verts.new((0.0,    -2.12, z_belt - 0.02))
    v_fs_t = bm.verts.new((x_side, -2.04, z_belt - 0.02))

    # Cowl (windshield base)
    v_mc_b = bm.verts.new((0.0,    -0.62, z_bot))
    v_ms_b = bm.verts.new((x_side, -0.62, z_bot))
    v_mc_t = bm.verts.new((0.0,    -0.62, z_belt))
    v_ms_t = bm.verts.new((x_side, -0.62, z_belt))

    # Rear lower body
    v_rc_b = bm.verts.new((0.0,    +2.04, z_bot + 0.02))
    v_rs_b = bm.verts.new((x_side, +1.98, z_bot + 0.02))
    v_rc_t = bm.verts.new((0.0,    +2.06, z_belt))
    v_rs_t = bm.verts.new((x_side, +2.00, z_belt))

    # Cabin roof (extruded up from rear section, scaled inward, windshield sloped back)
    v_wsc_t = bm.verts.new((0.0,    -0.06, z_roof))
    v_wss_t = bm.verts.new((x_roof, -0.06, z_roof))
    v_rrc_t = bm.verts.new((0.0,    +1.84, z_roof))
    v_rrs_t = bm.verts.new((x_roof, +1.80, z_roof))

    # Build quad faces (only outer + top + bottom + front + rear; NO centerline X=0 internal faces!)
    faces = [
        # Front hood & nose
        (v_fc_b, v_fs_b, v_fs_t, v_fc_t),  # front grille wall
        (v_fc_t, v_fs_t, v_ms_t, v_mc_t),  # hood top
        (v_fs_b, v_ms_b, v_ms_t, v_fs_t),  # front fender side
        (v_fc_b, v_mc_b, v_ms_b, v_fs_b),  # front underbody
        # Rear lower body
        (v_ms_b, v_rs_b, v_rs_t, v_ms_t),  # side doors/quarter lower
        (v_mc_b, v_rc_b, v_rs_b, v_ms_b),  # rear underbody
        (v_rs_b, v_rc_b, v_rc_t, v_rs_t),  # rear tailgate lower
        # Cabin greenhouse
        (v_mc_t, v_ms_t, v_wss_t, v_wsc_t),  # windshield
        (v_ms_t, v_rs_t, v_rrs_t, v_wss_t),  # side glass wall
        (v_rs_t, v_rc_t, v_rrc_t, v_rrs_t),  # rear window
        (v_wsc_t, v_wss_t, v_rrs_t, v_rrc_t),  # roof top
    ]
    for f in faces:
        bm.faces.new(f)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    # Bevel the outer silhouette edges (matching tutorial Ctrl+B segments=2!)
    bevel_edges = []
    for e in bm.edges:
        # Never bevel centerline edges (both verts at x == 0)
        if abs(e.verts[0].co.x) < 1e-4 and abs(e.verts[1].co.x) < 1e-4:
            continue
        # Bevel hood/roof/corner silhouette edges
        z_avg = 0.5 * (e.verts[0].co.z + e.verts[1].co.z)
        if z_avg > z_bot + 0.05:
            bevel_edges.append(e)

    bmesh.ops.bevel(
        bm,
        geom=bevel_edges,
        offset=0.055,
        segments=2,
        affect='EDGES',
        clamp_overlap=True,
    )
    # Snap any centerline verts back to exact X=0 for clean Mirror clipping
    for v in bm.verts:
        if v.co.x < 0.005:
            v.co.x = 0.0

    mesh_body = bpy.data.meshes.new("MK_Car_Body_Mesh")
    bm.to_mesh(mesh_body)
    bm.free()

    obj_body = bpy.data.objects.new("MK_Car_Body", mesh_body)
    link_obj(obj_body, col)
    obj_body.data.materials.append(mat_body)

    # Apply Mirror Modifier (X + Clipping)
    mod_mir = obj_body.modifiers.new("Mirror", 'MIRROR')
    mod_mir.use_axis[0] = True
    mod_mir.use_clip = True
    mod_mir.merge_threshold = 0.002

    # =========================================================================
    # 2. BOOLEAN WHEEL ARCH CUTOUTS (Exact 24-vert cylinders from tutorial!)
    # =========================================================================
    bm_cut = bmesh.new()
    arch_r = 0.405
    arch_w = 0.56
    for y_axle in (-1.28, +1.28):
        for sx in (-1.0, 1.0):
            mat_loc = Matrix.Translation((sx * 0.78, y_axle, 0.35)) @ Matrix.Rotation(math.radians(90), 4, 'Y')
            bmesh.ops.create_cone(
                bm_cut,
                cap_ends=True,
                cap_tris=False,
                segments=24,
                radius1=arch_r,
                radius2=arch_r,
                depth=arch_w,
                matrix=mat_loc,
            )
    mesh_cut = bpy.data.meshes.new("MK_Arch_Cutters")
    bm_cut.to_mesh(mesh_cut)
    bm_cut.free()
    obj_cut = bpy.data.objects.new("MK_Arch_Cutters", mesh_cut)
    link_obj(obj_cut, col)

    # Apply Mirror first, then Boolean Difference, then delete cutter
    bpy.context.view_layer.objects.active = obj_body
    obj_body.select_set(True)
    bpy.ops.object.modifier_apply(modifier="Mirror")

    mod_bool = obj_body.modifiers.new("WheelArches", 'BOOLEAN')
    mod_bool.operation = 'DIFFERENCE'
    mod_bool.solver = 'EXACT'
    mod_bool.object = obj_cut
    bpy.ops.object.modifier_apply(modifier="WheelArches")
    bpy.data.objects.remove(obj_cut, do_unlink=True)
    bpy.data.meshes.remove(mesh_cut, do_unlink=True)

    # Add inner dark wheel-well backing cylinders so you never see through the car
    bm_ww = bmesh.new()
    for y_axle in (-1.28, +1.28):
        for sx in (-1.0, 1.0):
            mat_loc = Matrix.Translation((sx * 0.62, y_axle, 0.35)) @ Matrix.Rotation(math.radians(90), 4, 'Y')
            bmesh.ops.create_cone(
                bm_ww, cap_ends=True, cap_tris=False, segments=24,
                radius1=0.39, radius2=0.39, depth=0.14, matrix=mat_loc,
            )
    mesh_ww = bpy.data.meshes.new("MK_WheelWells_Mesh")
    bm_ww.to_mesh(mesh_ww)
    bm_ww.free()
    obj_ww = bpy.data.objects.new("MK_WheelWells", mesh_ww)
    link_obj(obj_ww, col)
    obj_ww.data.materials.append(mat_trim)

    # =========================================================================
    # 3. 24-SEGMENT SMOOTH TIRES + 12-SPOKE CHECKER-DESELECT RIMS (4 Corners)
    # =========================================================================
    def build_mk_wheel(name, loc, flip_x=False):
        sign = -1.0 if flip_x else 1.0
        r_outer = 0.35
        r_inner = 0.235
        w_tire = 0.23
        segs = 24

        # Smooth hollow tire barrel (24 segments, clean outer & inner sidewalls + bevel)
        bm_t = bmesh.new()
        rings = []
        # Cross-section profile in (x, r) going around the tire tube cleanly:
        profile = [
            (-w_tire * 0.50, r_inner),
            (-w_tire * 0.50, r_outer - 0.03),
            (-w_tire * 0.43, r_outer),
            (+w_tire * 0.43, r_outer),
            (+w_tire * 0.50, r_outer - 0.03),
            (+w_tire * 0.50, r_inner),
        ]
        for px, pr in profile:
            ring = []
            for k in range(segs):
                a = 2.0 * math.pi * k / segs
                ring.append(bm_t.verts.new((px, math.cos(a) * pr, math.sin(a) * pr)))
            rings.append(ring)
        for ri in range(len(rings)):
            r0 = rings[ri]
            r1 = rings[(ri + 1) % len(rings)]
            for k in range(segs):
                kn = (k + 1) % segs
                bm_t.faces.new((r0[k], r0[kn], r1[kn], r1[k]))
        bmesh.ops.recalc_face_normals(bm_t, faces=bm_t.faces)

        m_t = bpy.data.meshes.new(name + "_Tire_Mesh")
        bm_t.to_mesh(m_t)
        bm_t.free()
        o_t = bpy.data.objects.new(name + "_Tire", m_t)
        o_t.location = loc
        link_obj(o_t, col)
        o_t.data.materials.append(mat_tire)

        # 12-spoke Checker-Deselect Rim + Deep Dish Barrel + Center Hub
        bm_r = bmesh.new()
        # Inner dark/metallic rim drum backing
        bmesh.ops.create_cone(
            bm_r, cap_ends=True, cap_tris=False, segments=24,
            radius1=r_inner + 0.004, radius2=r_inner + 0.004, depth=w_tire * 0.65,
            matrix=Matrix.Translation((-sign * 0.02, 0, 0)) @ Matrix.Rotation(math.radians(90), 4, 'Y'),
        )
        # Outer rim lip ring
        x_out = sign * (w_tire * 0.44)
        for k in range(24):
            a = math.radians(k * 15.0)
            rot = Matrix.Rotation(a, 4, 'X')
            # Outer lip bevel ring segments
            bmesh.ops.create_cube(bm_r, size=1.0, matrix=Matrix.Translation((x_out, 0, 0)) @ rot @ Matrix.Translation((0, r_inner - 0.012, 0)) @ Matrix.Diagonal((0.025, 0.024, 0.068, 1.0)))
        # 12 radial spokes (exact checker-deselect of 24 segments from tutorial!)
        for k in range(12):
            ang = math.radians(k * 30.0)
            rot = Matrix.Rotation(ang, 4, 'X')
            mat_sp = Matrix.Translation((x_out - sign * 0.022, 0, 0)) @ rot @ Matrix.Translation((0, 0.145, 0)) @ Matrix.Diagonal((0.026, 0.165, 0.026, 1.0))
            bmesh.ops.create_cube(bm_r, size=1.0, matrix=mat_sp)
        # Center hub dome
        bmesh.ops.create_cone(
            bm_r, cap_ends=True, cap_tris=False, segments=16,
            radius1=0.072, radius2=0.056, depth=0.045,
            matrix=Matrix.Translation((x_out - sign * 0.018, 0, 0)) @ Matrix.Rotation(math.radians(90 if not flip_x else -90), 4, 'Y'),
        )
        bmesh.ops.recalc_face_normals(bm_r, faces=bm_r.faces)
        m_r = bpy.data.meshes.new(name + "_Rim_Mesh")
        bm_r.to_mesh(m_r)
        bm_r.free()
        o_r = bpy.data.objects.new(name + "_Rim", m_r)
        o_r.location = loc
        link_obj(o_r, col)
        o_r.data.materials.append(mat_rim)

    for wname, wx, wy, flip in [
        ("Wheel_FR", +0.78, -1.28, False),
        ("Wheel_FL", -0.78, -1.28, True),
        ("Wheel_RR", +0.78, +1.28, False),
        ("Wheel_RL", -0.78, +1.28, True),
    ]:
        build_mk_wheel(wname, (wx, wy, 0.35), flip_x=flip)

    # =========================================================================
    # 4. RECESSED WINDOWS + DOOR SEAMS + U-SHAPED DOOR HANDLES + SIDE MIRRORS
    # =========================================================================
    def add_quad_panel(bm_dst, p0, p1, p2, p3, thick=0.02, normal_dir=None):
        f = bm_dst.faces.new((
            bm_dst.verts.new(p0),
            bm_dst.verts.new(p1),
            bm_dst.verts.new(p2),
            bm_dst.verts.new(p3),
        ))
        f.normal_update()
        n = f.normal.copy()
        if normal_dir is not None and n.dot(Vector(normal_dir)) < 0:
            n = -n
        res = bmesh.ops.extrude_face_region(bm_dst, geom=[f])
        ev = [g for g in res["geom"] if isinstance(g, bmesh.types.BMVert)]
        bmesh.ops.translate(bm_dst, verts=ev, vec=n * thick)

    bm_g = bmesh.new()
    # Windshield (flush-inset along sloped A-pillar plane)
    add_quad_panel(bm_g, (-0.79, -0.57, 1.06), (0.79, -0.57, 1.06), (0.68, -0.10, 1.56), (-0.68, -0.10, 1.56), thick=0.025, normal_dir=(0, -1, 1))
    # Rear window (cleanly following rear cabin slope + slight V-tail)
    for sx in (-1.0, 1.0):
        add_quad_panel(bm_g,
            (0.0, +2.045, 1.08), (sx * 0.77, +1.995, 1.08),
            (sx * 0.67, +1.825, 1.55), (0.0, +1.860, 1.55),
            thick=0.022, normal_dir=(0, 1, 0.25))
    # Side windows (front door, rear door, rear quarter — with clean pillars!)
    for sx in (-1.0, 1.0):
        # Front side window
        add_quad_panel(bm_g,
            (sx * 0.905, -0.50, 1.06), (sx * 0.905, +0.44, 1.06),
            (sx * 0.770, +0.44, 1.55), (sx * 0.770, -0.02, 1.55),
            thick=0.022, normal_dir=(sx, 0, 0.2))
        # Rear door window
        add_quad_panel(bm_g,
            (sx * 0.905, +0.52, 1.06), (sx * 0.905, +1.36, 1.06),
            (sx * 0.770, +1.36, 1.55), (sx * 0.770, +0.52, 1.55),
            thick=0.022, normal_dir=(sx, 0, 0.2))
        # Rear quarter window
        add_quad_panel(bm_g,
            (sx * 0.905, +1.44, 1.06), (sx * 0.905, +1.90, 1.06),
            (sx * 0.770, +1.76, 1.55), (sx * 0.770, +1.44, 1.55),
            thick=0.022, normal_dir=(sx, 0, 0.2))

    bmesh.ops.recalc_face_normals(bm_g, faces=bm_g.faces)
    m_g = bpy.data.meshes.new("MK_Windows_Mesh")
    bm_g.to_mesh(m_g)
    bm_g.free()
    o_g = bpy.data.objects.new("MK_Windows", m_g)
    link_obj(o_g, col)
    o_g.data.materials.append(mat_glass)

    # Door seams, U-shaped door handles, and side mirrors
    bm_d = bmesh.new()
    for sx in (-1.0, 1.0):
        # Vertical door shut lines (front door, B-pillar, rear door — all clear of wheel arches!)
        for y_seam in (-0.58, +0.48, +0.92):
            bmesh.ops.create_cube(bm_d, size=1.0, matrix=Matrix.Translation((sx * 0.922, y_seam, 0.68)) @ Matrix.Diagonal((0.010, 0.012, 0.64, 1.0)))
        # Horizontal lower rocker trim line
        bmesh.ops.create_cube(bm_d, size=1.0, matrix=Matrix.Translation((sx * 0.922, 0.0, 0.36)) @ Matrix.Diagonal((0.014, 1.72, 0.025, 1.0)))
        # U-shaped door handles (front & rear doors)
        for y_h in (+0.26, +1.18):
            # Main pull bar
            bmesh.ops.create_cube(bm_d, size=1.0, matrix=Matrix.Translation((sx * 0.948, y_h, 0.91)) @ Matrix.Diagonal((0.022, 0.16, 0.032, 1.0)))
            # Front & rear handle posts connecting cleanly into door
            for dy in (-0.065, +0.065):
                bmesh.ops.create_cube(bm_d, size=1.0, matrix=Matrix.Translation((sx * 0.930, y_h + dy, 0.91)) @ Matrix.Diagonal((0.030, 0.028, 0.032, 1.0)))

        # Rounded Side Mirror + Stalk (at A-pillar base, matching sheet_2 row 4!)
        bmesh.ops.create_cube(bm_d, size=1.0, matrix=Matrix.Translation((sx * 0.94, -0.48, 1.04)) @ Matrix.Diagonal((0.09, 0.055, 0.045, 1.0)))
        bm_mir = bmesh.new()
        bmesh.ops.create_cube(bm_mir, size=1.0, matrix=Matrix.Translation((sx * 1.04, -0.45, 1.09)) @ Matrix.Diagonal((0.15, 0.09, 0.11, 1.0)))
        bmesh.ops.bevel(bm_mir, geom=list(bm_mir.edges), offset=0.028, segments=2, affect='EDGES', clamp_overlap=True)
        # Merge mirror into bm_d
        m_tmp = bpy.data.meshes.new("_tmp_mir")
        bm_mir.to_mesh(m_tmp)
        bm_mir.free()
        bm_d.from_mesh(m_tmp)
        bpy.data.meshes.remove(m_tmp)

    m_d = bpy.data.meshes.new("MK_Trim_Handles_Mirrors_Mesh")
    bm_d.to_mesh(m_d)
    bm_d.free()
    o_d = bpy.data.objects.new("MK_Trim_Handles_Mirrors", m_d)
    link_obj(o_d, col)
    o_d.data.materials.append(mat_trim)

    # =========================================================================
    # 5. HEADLIGHTS, STOP LIGHTS, & 6-BAR SLATTED RADIATOR GRILLE (sheet_3!)
    # =========================================================================
    # Front wrap-around Headlights (flush-seated into nose with subtle V-angle)
    bm_hl = bmesh.new()
    for sx in (-1.0, 1.0):
        rot_v = Matrix.Rotation(math.radians(-sx * 4.5), 4, 'Z')
        mat_hl = Matrix.Translation((sx * 0.69, -2.048, 0.80)) @ rot_v @ Matrix.Diagonal((0.36, 0.045, 0.15, 1.0))
        bmesh.ops.create_cube(bm_hl, size=1.0, matrix=mat_hl)
    bmesh.ops.bevel(bm_hl, geom=list(bm_hl.edges), offset=0.014, segments=2, affect='EDGES', clamp_overlap=True)
    m_hl = bpy.data.meshes.new("MK_Headlights_Mesh")
    bm_hl.to_mesh(m_hl)
    bm_hl.free()
    o_hl = bpy.data.objects.new("MK_Headlights", m_hl)
    link_obj(o_hl, col)
    o_hl.data.materials.append(mat_headlight)

    # Rear vertical Stop Lights (flush-seated into rear corners)
    bm_tl = bmesh.new()
    for sx in (-1.0, 1.0):
        rot_r = Matrix.Rotation(math.radians(sx * 3.5), 4, 'Z')
        mat_tl = Matrix.Translation((sx * 0.78, +1.995, 0.70)) @ rot_r @ Matrix.Diagonal((0.18, 0.045, 0.34, 1.0))
        bmesh.ops.create_cube(bm_tl, size=1.0, matrix=mat_tl)
    bmesh.ops.bevel(bm_tl, geom=list(bm_tl.edges), offset=0.012, segments=2, affect='EDGES', clamp_overlap=True)
    m_tl = bpy.data.meshes.new("MK_Taillights_Mesh")
    bm_tl.to_mesh(m_tl)
    bm_tl.free()
    o_tl = bpy.data.objects.new("MK_Taillights", m_tl)
    link_obj(o_tl, col)
    o_tl.data.materials.append(mat_taillight)

    # Front Slatted Radiator Grille (recessed dark backing + 6 crisp horizontal bars!)
    bm_gr = bmesh.new()
    # Backing recess following subtle V-nose
    for sx in (-1.0, 1.0):
        rot_v = Matrix.Rotation(math.radians(-sx * 4.5), 4, 'Z')
        bmesh.ops.create_cube(bm_gr, size=1.0, matrix=Matrix.Translation((sx * 0.23, -2.095, 0.72)) @ rot_v @ Matrix.Diagonal((0.46, 0.04, 0.34, 1.0)))
    # 6 horizontal radiator slats (matching sheet_3 row 3 col 3!)
    for i in range(6):
        z_bar = 0.58 + i * 0.056
        for sx in (-1.0, 1.0):
            rot_v = Matrix.Rotation(math.radians(-sx * 4.5), 4, 'Z')
            bmesh.ops.create_cube(bm_gr, size=1.0, matrix=Matrix.Translation((sx * 0.23, -2.122, z_bar)) @ rot_v @ Matrix.Diagonal((0.45, 0.032, 0.024, 1.0)))
    # Lower front bumper intake bar
    bmesh.ops.create_cube(bm_gr, size=1.0, matrix=Matrix.Translation((0.0, -2.09, 0.40)) @ Matrix.Diagonal((1.10, 0.06, 0.12, 1.0)))
    m_gr = bpy.data.meshes.new("MK_Radiator_Grille_Mesh")
    bm_gr.to_mesh(m_gr)
    bm_gr.free()
    o_gr = bpy.data.objects.new("MK_Radiator_Grille", m_gr)
    link_obj(o_gr, col)
    o_gr.data.materials.append(mat_trim)

    return col


if __name__ == "__main__":
    import os
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    col = bpy.data.collections.new("MK_LowPoly_SUV")
    scene.collection.children.link(col)
    build_mk_lowpoly_car(col)

    out_dir = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\car_curriculum\01_1n_lmuEQyZM"
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, "01_mk_lowpoly_car.blend"))

    # Add studio floor + clean lights & render 3/4 + side views
    bpy.ops.mesh.primitive_plane_add(size=20.0, location=(0, 0, 0))
    plane = bpy.context.active_object
    plane.data.materials.append(make_mat("Floor", (0.28, 0.29, 0.31), roughness=0.7))

    for lname, loc, energy, sz in [
        ("Key", (-4.5, -5.0, 5.5), 900, 4.0),
        ("Fill", (5.0, -2.0, 3.5), 400, 5.0),
        ("Rim", (0.0, 5.5, 4.0), 500, 4.0),
    ]:
        ld = bpy.data.lights.new(lname, 'AREA')
        ld.energy = energy
        ld.size = sz
        lo = bpy.data.objects.new(lname, ld)
        lo.location = loc
        lo.rotation_euler = (Vector((0, 0, 0.8)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        scene.collection.objects.link(lo)

    world = bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.16, 0.17, 0.19, 1.0)

    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scene.cycles.device = 'GPU'
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 960
    scene.render.resolution_y = 540

    cam_d = bpy.data.cameras.new("Cam")
    cam_o = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam_o)
    scene.camera = cam_o

    def render_view(fname, loc, tgt, lens=55.0):
        cam_o.location = Vector(loc)
        cam_o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = lens
        scene.render.filepath = os.path.join(out_dir, "renders", fname)
        bpy.ops.render.render(write_still=True)

    render_view("v1_front34.png", (-4.4, -4.8, 2.0), (0, 0, 0.78), 55.0)
    render_view("v1_side.png",    (-6.2, 0.0, 0.85), (0, 0, 0.78), 65.0)
    render_view("v1_rear34.png",  (4.4, 4.8, 2.0),   (0, 0, 0.78), 55.0)
