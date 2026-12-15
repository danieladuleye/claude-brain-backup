"""
1:1 Progressive Stage-by-Stage Replication of CG Geek's
"Low Poly Vehicles | Easy Beginner | Blender Tutorial" (Zkg7Ol2jEjs)
Flat-shaded low-poly Mustang-inspired Hotrod Red Sports Car.

Dimensions (standard Blender meters, centered X=0, ground Z=0, facing -Y):
  Length = 4.56m (Y = -2.28 .. +2.28), Width = 1.88m (X = -0.94 .. +0.94),
  Height = 1.32m, Wheelbase = 2.72m (Front axle Y = -1.38, Rear axle Y = +1.34)

Progressive stages:
  Stage 1: Mirrored cube-extruded silhouette (sheet_01 -> sheet_02 top)
  Stage 2: Carved wheel arches, front grille + lower intake, recessed headlights & windows (sheet_02 bottom -> sheet_03 mid)
  Stage 3: 16-sided tires + 8-spoke checker-deselect alloy rims + side mirrors (sheet_03 bottom -> sheet_04 top)
  Stage 4: Hotrod Red glossy flat-shaded paint, matte black grille/tires, tinted glass, glowing lights (sheet_04 bottom)
"""
import bpy
import bmesh
import math
from mathutils import Vector, Matrix


def make_mat(name, color, metallic=0.0, roughness=0.35, coat=0.0, emission=0.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if "Coat Weight" in bsdf.inputs and coat > 0.0:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = 0.08
    if emission > 0.0 and "Emission Strength" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission
    return mat


def link_obj(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def set_flat(mesh):
    for p in mesh.polygons:
        p.use_smooth = False


def build_wheel_8spoke(name, loc, radius, width, mat_tire, mat_rim, mat_hub, col):
    """CG Geek 16-sided tire + recessed rim + 8-spoke checker-deselect wheel (sheet_03 row 4)."""
    bm = bmesh.new()
    segs = 16
    hw = width * 0.5
    r_out = radius
    r_side = radius * 0.96
    r_rim = radius * 0.68
    r_inner = radius * 0.60
    r_hub = radius * 0.22

    # Tire profile rings (X is axle, outer face at +hw if loc.x > 0 else -hw; build facing +X then flip/mirror)
    # Build centered at origin with outer face at +hw, inner face at -hw
    profile = [
        (-hw,        r_rim),
        (-hw,        r_side),
        (-hw * 0.85, r_out),
        ( hw * 0.85, r_out),
        ( hw,        r_side),
        ( hw,        r_rim),
        ( hw * 0.52, r_inner),
        (-hw * 0.55, r_inner),
    ]
    rings = []
    for x, r in profile:
        ring = []
        for i in range(segs):
            a = (2.0 * math.pi * i) / segs
            ring.append(bm.verts.new((x, math.cos(a) * r, math.sin(a) * r)))
        rings.append(ring)

    # Connect rings (tire = mat 0, rim barrel = mat 1)
    for ri in range(len(rings)):
        r0 = rings[ri]
        r1 = rings[(ri + 1) % len(rings)]
        mat_idx = 0 if ri <= 4 else 1
        for i in range(segs):
            ni = (i + 1) % segs
            f = bm.faces.new((r0[i], r0[ni], r1[ni], r1[i]))
            f.material_index = mat_idx

    # Outer rim recessed backing disc + 8 spokes (checker-deselect style from sheet_03 row 4 col 3)
    hub_back = []
    hub_front = []
    for i in range(segs):
        a = (2.0 * math.pi * i) / segs
        hub_back.append(bm.verts.new((hw * 0.35, math.cos(a) * r_hub, math.sin(a) * r_hub)))
        hub_front.append(bm.verts.new((hw * 0.72, math.cos(a) * r_hub * 0.78, math.sin(a) * r_hub * 0.78)))

    # Backing disc behind spokes
    r_barrel = rings[6]
    for i in range(segs):
        ni = (i + 1) % segs
        f = bm.faces.new((r_barrel[i], r_barrel[ni], hub_back[ni], hub_back[i]))
        f.material_index = 2  # dark brake/backing

    # Hub cap
    for i in range(segs):
        ni = (i + 1) % segs
        f = bm.faces.new((hub_back[i], hub_back[ni], hub_front[ni], hub_front[i]))
        f.material_index = 1
    f_cap = bm.faces.new(hub_front)
    f_cap.material_index = 1

    # 8 extruded alloy spokes (every 2nd segment around the 16-seg rim)
    for s in range(8):
        a0 = (2.0 * math.pi * (s * 2)) / segs
        a1 = (2.0 * math.pi * (s * 2 + 0.55)) / segs
        x_in = hw * 0.45
        x_out = hw * 0.80
        v0 = bm.verts.new((x_in,  math.cos(a0) * r_hub * 0.85, math.sin(a0) * r_hub * 0.85))
        v1 = bm.verts.new((x_in,  math.cos(a1) * r_hub * 0.85, math.sin(a1) * r_hub * 0.85))
        v2 = bm.verts.new((x_in,  math.cos(a1) * (r_rim * 0.96), math.sin(a1) * (r_rim * 0.96)))
        v3 = bm.verts.new((x_in,  math.cos(a0) * (r_rim * 0.96), math.sin(a0) * (r_rim * 0.96)))
        v4 = bm.verts.new((x_out, math.cos(a0) * r_hub * 0.80, math.sin(a0) * r_hub * 0.80))
        v5 = bm.verts.new((x_out, math.cos(a1) * r_hub * 0.80, math.sin(a1) * r_hub * 0.80))
        v6 = bm.verts.new((x_out, math.cos(a1) * (r_rim * 0.92), math.sin(a1) * (r_rim * 0.92)))
        v7 = bm.verts.new((x_out, math.cos(a0) * (r_rim * 0.92), math.sin(a0) * (r_rim * 0.92)))
        for quad in [
            (v4, v5, v6, v7),
            (v0, v4, v7, v3),
            (v1, v2, v6, v5),
            (v3, v7, v6, v2),
        ]:
            f = bm.faces.new(quad)
            f.material_index = 1

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m = bpy.data.meshes.new(name)
    bm.to_mesh(m)
    bm.free()
    set_flat(m)

    o = bpy.data.objects.new(name, m)
    o.location = Vector(loc)
    if loc[0] < 0:
        o.scale.x = -1.0
    o.data.materials.append(mat_tire)
    o.data.materials.append(mat_rim)
    o.data.materials.append(mat_hub)
    link_obj(o, col)
    return o


def build_cggeek_sportscar(col=None, stage=4):
    if col is None:
        col = bpy.context.scene.collection

    # Materials: Clay in stages 1-3, CG Geek Hotrod Red glossy low-poly in stage 4
    if stage < 4:
        mat_paint = make_mat("CGG_Clay", (0.64, 0.65, 0.67), metallic=0.0, roughness=0.45)
        mat_glass = make_mat("CGG_Glass_Clay", (0.34, 0.37, 0.40), metallic=0.0, roughness=0.25)
        mat_black = make_mat("CGG_Black_Clay", (0.20, 0.21, 0.23), metallic=0.0, roughness=0.55)
        mat_head  = make_mat("CGG_Head_Clay", (0.82, 0.84, 0.86), metallic=0.0, roughness=0.20)
        mat_tail  = make_mat("CGG_Tail_Clay", (0.45, 0.25, 0.25), metallic=0.0, roughness=0.25)
        mat_tire  = make_mat("CGG_Tire_Clay", (0.25, 0.26, 0.28), metallic=0.0, roughness=0.70)
        mat_rim   = make_mat("CGG_Rim_Clay", (0.72, 0.74, 0.76), metallic=0.2, roughness=0.35)
    else:
        mat_paint = make_mat("CGG_HotrodRed", (0.86, 0.045, 0.018), metallic=0.18, roughness=0.20, coat=0.90)
        mat_glass = make_mat("CGG_DarkGlass", (0.04, 0.05, 0.07), metallic=0.12, roughness=0.08, coat=0.92)
        mat_black = make_mat("CGG_GrilleBlack", (0.03, 0.03, 0.035), metallic=0.05, roughness=0.60)
        mat_head  = make_mat("CGG_Headlight", (0.98, 0.99, 1.0), metallic=0.0, roughness=0.08, emission=4.5)
        mat_tail  = make_mat("CGG_Taillight", (0.96, 0.04, 0.02), metallic=0.0, roughness=0.10, emission=3.4)
        mat_tire  = make_mat("CGG_TireRubber", (0.045, 0.045, 0.05), metallic=0.0, roughness=0.78)
        mat_rim   = make_mat("CGG_AlloyRim", (0.76, 0.78, 0.82), metallic=0.88, roughness=0.20)

    mat_hub = make_mat("CGG_BrakeDark", (0.08, 0.08, 0.09), metallic=0.4, roughness=0.6)

    # =========================================================================
    # BODY SHELL (Mirrored along X=0, flat-shaded low-poly Mustang coupe)
    # Cross-section stations along Y (front = -2.28, rear = +2.28):
    #   Each station defines right half (+X) profile from bottom-center -> sill -> belt -> roof-edge -> roof-center
    # =========================================================================
    # (y, x_bot, z_bot, x_mid, z_mid, x_belt, z_belt, x_top, z_top, z_ctr_top)
    if stage == 1:
        # Pure Stage 1 blockout (matches sheet_02 top-right / row 3 col 2: crisp faceted cube extrusions, no wheel cuts yet)
        stations = [
            (-2.28, 0.74, 0.24, 0.82, 0.48, 0.76, 0.74, 0.50, 0.76, 0.78),  # Front bumper nose
            (-1.98, 0.82, 0.22, 0.90, 0.50, 0.84, 0.80, 0.56, 0.82, 0.84),  # Front fender tip
            (-1.38, 0.86, 0.22, 0.94, 0.54, 0.88, 0.86, 0.62, 0.88, 0.90),  # Front axle
            (-0.76, 0.86, 0.22, 0.92, 0.54, 0.88, 0.90, 0.66, 0.92, 0.94),  # Base of windshield / cowl
            (-0.18, 0.86, 0.22, 0.92, 0.56, 0.88, 0.94, 0.60, 1.30, 1.32),  # Top of windshield (A-pillar)
            ( 0.46, 0.86, 0.22, 0.92, 0.56, 0.88, 0.96, 0.58, 1.31, 1.33),  # Roof peak (B-pillar)
            ( 1.24, 0.86, 0.22, 0.94, 0.58, 0.88, 0.98, 0.64, 1.02, 1.04),  # Fastback rear glass base
            ( 1.88, 0.84, 0.26, 0.92, 0.60, 0.84, 0.96, 0.60, 0.98, 0.99),  # Rear quarter / trunk
            ( 2.26, 0.76, 0.30, 0.84, 0.62, 0.76, 0.94, 0.52, 0.95, 0.96),  # Rear tail fascia
        ]
    else:
        # Stage 2+: Higher-fidelity station grid with sculpted wheel-arch cutouts, tucked lower nose, and crisp waistline
        stations = [
            (-2.28, 0.70, 0.22, 0.80, 0.46, 0.74, 0.72, 0.48, 0.74, 0.77),  # 0: Front nose tip
            (-2.06, 0.78, 0.21, 0.88, 0.48, 0.82, 0.78, 0.54, 0.80, 0.83),  # 1: Front bumper corner
            (-1.82, 0.84, 0.21, 0.93, 0.50, 0.86, 0.82, 0.58, 0.84, 0.87),  # 2: Front arch start
            (-1.62, 0.86, 0.56, 0.95, 0.68, 0.88, 0.85, 0.60, 0.86, 0.89),  # 3: Front arch rising
            (-1.38, 0.86, 0.72, 0.95, 0.74, 0.88, 0.87, 0.62, 0.88, 0.91),  # 4: Front arch apex
            (-1.14, 0.86, 0.56, 0.95, 0.68, 0.88, 0.88, 0.63, 0.89, 0.92),  # 5: Front arch falling
            (-0.96, 0.84, 0.21, 0.91, 0.52, 0.87, 0.90, 0.64, 0.91, 0.94),  # 6: Front arch end / fender back
            (-0.68, 0.83, 0.21, 0.90, 0.53, 0.87, 0.91, 0.66, 0.92, 0.95),  # 7: Windshield base (cowl)
            (-0.14, 0.83, 0.21, 0.90, 0.55, 0.88, 0.94, 0.59, 1.30, 1.33),  # 8: A-pillar / roof front
            ( 0.48, 0.83, 0.21, 0.91, 0.56, 0.88, 0.96, 0.57, 1.31, 1.34),  # 9: Roof peak / B-pillar
            ( 0.90, 0.84, 0.21, 0.93, 0.57, 0.89, 0.98, 0.62, 1.15, 1.18),  # 10: Rear arch start / fastback slope
            ( 1.10, 0.86, 0.56, 0.96, 0.70, 0.90, 0.99, 0.64, 1.07, 1.10),  # 11: Rear arch rising
            ( 1.34, 0.86, 0.72, 0.96, 0.76, 0.90, 1.00, 0.65, 1.02, 1.05),  # 12: Rear arch apex
            ( 1.58, 0.86, 0.56, 0.96, 0.70, 0.89, 0.99, 0.64, 1.00, 1.02),  # 13: Rear arch falling
            ( 1.78, 0.84, 0.25, 0.92, 0.58, 0.86, 0.97, 0.61, 0.99, 1.01),  # 14: Rear arch end / quarter
            ( 2.12, 0.80, 0.28, 0.88, 0.60, 0.80, 0.95, 0.56, 0.97, 0.99),  # 15: Rear corner
            ( 2.28, 0.72, 0.30, 0.82, 0.62, 0.74, 0.93, 0.50, 0.95, 0.97),  # 16: Rear tail fascia
        ]

    bm = bmesh.new()
    rings = []
    for st in stations:
        y, xb, zb, xm, zm, xbl, zbl, xt, zt, zc = st
        # 6 vertices across the right half-section (bottom-center -> sill -> mid-flare -> beltline -> roof-edge -> roof-center)
        v0 = bm.verts.new((0.0, y, zb))
        v1 = bm.verts.new((xb,  y, zb))
        v2 = bm.verts.new((xm,  y, zm))
        v3 = bm.verts.new((xbl, y, zbl))
        v4 = bm.verts.new((xt,  y, zt))
        v5 = bm.verts.new((0.0, y, zc))
        rings.append((v0, v1, v2, v3, v4, v5))

    # Stitch body bands
    for i in range(len(rings) - 1):
        r0 = rings[i]
        r1 = rings[i + 1]
        for j in range(5):
            f = bm.faces.new((r0[j], r0[j + 1], r1[j + 1], r1[j]))
            f.material_index = 0
            # Assign glass to windshield, side windows, and fastback rear glass in stage >= 2
            if stage >= 2:
                # Windshield: station 7->8, top band (j==4)
                if i == 7 and j == 4:
                    f.material_index = 1
                # Side windows: stations 7->8, 8->9, 9->10, 10->11 (j==3 is belt->roof-edge)
                if i in (7, 8, 9, 10) and j == 3:
                    f.material_index = 1
                # Fastback rear glass: stations 9->10 and 10->11 (j==4)
                if i in (9, 10) and j == 4:
                    f.material_index = 1

    # Cap front nose (ring 0) with recessed upper grille, lower air dam, and angled headlights in stage >= 2
    r_front = rings[0]
    for j in range(5):
        pass
    # Build clean front fascia quads from center (X=0) to outer corner
    f_front_lo = bm.faces.new((r_front[0], r_front[1], r_front[2], bm.verts.new((0.0, -2.28, 0.46))))
    v_fc_mid = [v for v in f_front_lo.verts if abs(v.co.x) < 1e-4 and abs(v.co.z - 0.46) < 1e-4][0]
    v_fc_belt = bm.verts.new((0.0, -2.28, 0.72))
    f_front_mid = bm.faces.new((v_fc_mid, r_front[2], r_front[3], v_fc_belt))
    f_front_top = bm.faces.new((v_fc_belt, r_front[3], r_front[4], r_front[5]))
    for f in (f_front_lo, f_front_mid, f_front_top):
        f.material_index = 0

    # Cap rear fascia (ring -1)
    r_rear = rings[-1]
    v_rc_mid = bm.verts.new((0.0, 2.28, 0.62))
    v_rc_belt = bm.verts.new((0.0, 2.28, 0.93))
    f_rear_lo = bm.faces.new((r_rear[0], v_rc_mid, r_rear[2], r_rear[1]))
    f_rear_mid = bm.faces.new((v_rc_mid, v_rc_belt, r_rear[3], r_rear[2]))
    f_rear_top = bm.faces.new((v_rc_belt, r_rear[5], r_rear[4], r_rear[3]))
    for f in (f_rear_lo, f_rear_mid, f_rear_top):
        f.material_index = 0

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m_body = bpy.data.meshes.new("CGG_SportsCar_Body")
    bm.to_mesh(m_body)
    bm.free()
    set_flat(m_body)

    obj_body = bpy.data.objects.new("CGG_SportsCar_Body", m_body)
    obj_body.data.materials.append(mat_paint)  # 0
    obj_body.data.materials.append(mat_glass)  # 1
    obj_body.data.materials.append(mat_black)  # 2
    obj_body.data.materials.append(mat_head)   # 3
    obj_body.data.materials.append(mat_tail)   # 4
    link_obj(obj_body, col)

    mm = obj_body.modifiers.new("Mirror", 'MIRROR')
    mm.use_axis = (True, False, False)
    mm.use_clip = True

    # =========================================================================
    # STAGE 2+: RECESSED FRONT GRILLE, LOWER AIR DAM, ANGLED HEADLIGHTS,
    #           REAR TAILLIGHT PANEL, LOWER DIFFUSER & WHEEL WELL BACKERS
    # =========================================================================
    if stage >= 2:
        def add_box(name, size, loc, rot=(0, 0, 0), mat=mat_black, mirror=False):
            sides = [("", 1.0)] if not mirror else [("_R", 1.0), ("_L", -1.0)]
            objs = []
            for sfx, sx in sides:
                bm2 = bmesh.new()
                bmesh.ops.create_cube(bm2, size=1.0)
                for v in bm2.verts:
                    v.co.x *= size[0]
                    v.co.y *= size[1]
                    v.co.z *= size[2]
                m2 = bpy.data.meshes.new(name + sfx)
                bm2.to_mesh(m2)
                bm2.free()
                set_flat(m2)
                o2 = bpy.data.objects.new(name + sfx, m2)
                o2.location = Vector((loc[0] * sx, loc[1], loc[2]))
                o2.rotation_euler = (
                    math.radians(rot[0]),
                    math.radians(rot[1] * sx),
                    math.radians(rot[2] * sx),
                )
                o2.data.materials.append(mat)
                link_obj(o2, col)
                objs.append(o2)
            return objs

        # Wide Mustang-style hexagonal upper grille (recessed matte black)
        add_box("CGG_UpperGrille", (0.80, 0.08, 0.16), (0.0, -2.265, 0.59), rot=(-8, 0, 0), mat=mat_black)
        # Lower front bumper air dam intake (sheet_03 row 1 col 3 & sheet_04 row 3)
        add_box("CGG_LowerAirDam", (1.14, 0.08, 0.14), (0.0, -2.26, 0.32), rot=(-4, 0, 0), mat=mat_black)
        # Front chin splitter lip
        add_box("CGG_FrontSplitter", (1.42, 0.14, 0.04), (0.0, -2.24, 0.21), mat=mat_black)

        # Swept angular headlights (both L & R properly mirrored around X=0!)
        add_box("CGG_Headlight", (0.36, 0.14, 0.12), (0.58, -2.22, 0.64), rot=(-6, -4, -14), mat=mat_head, mirror=True)
        # Lower fog/vent slots on bumper corners
        add_box("CGG_FrontFogVent", (0.16, 0.08, 0.10), (0.64, -2.22, 0.36), rot=(0, 0, -14), mat=mat_black, mirror=True)

        # Rear matte black decklid panel + glowing red Mustang-style taillights (both L & R!)
        add_box("CGG_RearPanel", (1.40, 0.06, 0.18), (0.0, 2.265, 0.78), rot=(8, 0, 0), mat=mat_black)
        add_box("CGG_Taillight", (0.36, 0.08, 0.13), (0.52, 2.275, 0.79), rot=(8, 0, 8), mat=mat_tail, mirror=True)
        # Rear lower diffuser + dual exhaust tips (both L & R!)
        add_box("CGG_RearDiffuser", (1.36, 0.12, 0.16), (0.0, 2.24, 0.36), mat=mat_black)
        add_box("CGG_ExhaustTip", (0.11, 0.18, 0.08), (0.46, 2.28, 0.34), mat=mat_rim, mirror=True)

        # Exact vertex-to-vertex red A-pillar, roof-rail, and fastback C-pillar frames (100% flush with glass edges!)
        def add_strut(name, p0, p1, w=0.055, h=0.045, mat=mat_paint):
            for sfx, sx in (("_R", 1.0), ("_L", -1.0)):
                a = Vector((p0[0] * sx, p0[1], p0[2]))
                b = Vector((p1[0] * sx, p1[1], p1[2]))
                mid = (a + b) * 0.5
                d = b - a
                length = d.length
                bm_s = bmesh.new()
                bmesh.ops.create_cube(bm_s, size=1.0)
                for v in bm_s.verts:
                    v.co.x *= w
                    v.co.y *= h
                    v.co.z *= length + 0.02
                m_s = bpy.data.meshes.new(name + sfx)
                bm_s.to_mesh(m_s)
                bm_s.free()
                set_flat(m_s)
                o_s = bpy.data.objects.new(name + sfx, m_s)
                o_s.location = mid
                o_s.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
                o_s.data.materials.append(mat)
                link_obj(o_s, col)

        add_strut("CGG_APillar",  (0.66, -0.68, 0.92), (0.59, -0.14, 1.30), w=0.06, h=0.045)
        add_strut("CGG_RoofRail", (0.59, -0.14, 1.30), (0.57,  0.48, 1.31), w=0.055, h=0.045)
        add_strut("CGG_CPillar",  (0.57,  0.48, 1.31), (0.64,  1.10, 1.07), w=0.07, h=0.05)

        # Dark inner wheel-well housings so you never see daylight through the arches
        add_box("CGG_WheelWell_Front", (1.56, 0.82, 0.56), (0.0, -1.38, 0.46), mat=mat_black)
        add_box("CGG_WheelWell_Rear",  (1.58, 0.82, 0.56), (0.0,  1.34, 0.46), mat=mat_black)

    # =========================================================================
    # STAGE 3+: 16-SIDED TIRES + 8-SPOKE CHECKER-DESELECT ALLOY RIMS + MIRRORS
    # =========================================================================
    if stage >= 3:
        wheel_r = 0.34
        wheel_w = 0.25
        for wname, wx, wy in [
            ("CGG_Wheel_FL", -0.82, -1.38),
            ("CGG_Wheel_FR",  0.82, -1.38),
            ("CGG_Wheel_RL", -0.83,  1.34),
            ("CGG_Wheel_RR",  0.83,  1.34),
        ]:
            build_wheel_8spoke(wname, (wx, wy, wheel_r), wheel_r, wheel_w, mat_tire, mat_rim, mat_hub, col)

        # Sculpted low-poly side mirrors (sheet_04 row 1 col 4 & row 2 col 1)
        for side, sx in (("R", 1.0), ("L", -1.0)):
            # Stalk
            bm_m = bmesh.new()
            bmesh.ops.create_cube(bm_m, size=1.0)
            for v in bm_m.verts:
                v.co.x *= 0.12
                v.co.y *= 0.06
                v.co.z *= 0.04
            m_st = bpy.data.meshes.new(f"CGG_MirrorStalk_{side}")
            bm_m.to_mesh(m_st)
            bm_m.free()
            set_flat(m_st)
            o_st = bpy.data.objects.new(f"CGG_MirrorStalk_{side}", m_st)
            o_st.location = Vector((sx * 0.88, -0.50, 0.94))
            o_st.rotation_euler = (0.0, math.radians(-18 * sx), math.radians(-15 * sx))
            o_st.data.materials.append(mat_black)
            link_obj(o_st, col)

            # Angled Mirror Cap (hotrod red in stage 4!)
            bm_c = bmesh.new()
            bmesh.ops.create_cube(bm_c, size=1.0)
            for v in bm_c.verts:
                v.co.x *= 0.18
                v.co.y *= 0.11
                v.co.z *= 0.09
                if v.co.y < 0:
                    v.co.z *= 0.72
            m_cp = bpy.data.meshes.new(f"CGG_MirrorCap_{side}")
            bm_c.to_mesh(m_cp)
            bm_c.free()
            set_flat(m_cp)
            o_cp = bpy.data.objects.new(f"CGG_MirrorCap_{side}", m_cp)
            o_cp.location = Vector((sx * 0.97, -0.49, 0.98))
            o_cp.rotation_euler = (0.0, math.radians(-10 * sx), math.radians(-18 * sx))
            o_cp.data.materials.append(mat_paint)
            link_obj(o_cp, col)

        # =====================================================================
        # STAGE 4 BONUS: REAL VEHICLE DRIVING RIG & ANIMATION (Frames 1-60)
        #   - CGG_Rig_Root: master vehicle root (keeps car planted at its X offset)
        #   - CGG_Body_Suspension: all body/trim/mirror parts parented here ->
        #       engine idle micro-vibe + acceleration squat + S-turn body roll + brake dive
        #   - CGG_Steer_FL / CGG_Steer_FR: front steering knuckles (Z-axis yaw +-24 deg)
        #   - CGG_Wheel_FL/FR/RL/RR: continuous X-axis forward wheel spin (2 full rotations / 60f)
        # =====================================================================
        if stage == 4:
            root = bpy.data.objects.new("CGG_Rig_Root", None)
            root.empty_display_type = 'ARROWS'
            root.empty_display_size = 0.6
            link_obj(root, col)

            body_rig = bpy.data.objects.new("CGG_Body_Suspension", None)
            body_rig.empty_display_type = 'PLAIN_AXES'
            body_rig.empty_display_size = 0.4
            body_rig.location = Vector((0.0, 0.0, 0.42))
            body_rig.parent = root
            link_obj(body_rig, col)

            wheel_names = {"CGG_Wheel_FL", "CGG_Wheel_FR", "CGG_Wheel_RL", "CGG_Wheel_RR"}
            wheels = {}
            for o in list(col.objects):
                if o in (root, body_rig):
                    continue
                if o.name in wheel_names:
                    wheels[o.name] = o
                else:
                    # Parent body, trim, lights, pillars, mirrors to suspension pivot keeping world transform
                    o.parent = body_rig
                    o.location = o.location - body_rig.location

            # Front steering knuckles + wheel parenting
            steer_pivots = {}
            for wname, wobj in wheels.items():
                if wname in ("CGG_Wheel_FL", "CGG_Wheel_FR"):
                    sp = bpy.data.objects.new(wname.replace("Wheel", "Steer"), None)
                    sp.empty_display_type = 'SINGLE_ARROW'
                    sp.empty_display_size = 0.35
                    sp.location = wobj.location.copy()
                    sp.parent = root
                    link_obj(sp, col)
                    wobj.parent = sp
                    wobj.location = Vector((0.0, 0.0, 0.0))
                    steer_pivots[wname] = sp
                else:
                    wobj.parent = root

            # Keyframe 60-frame looping driving showcase (24 fps):
            # 1-15: Launch (rear squat pitch +2.5 deg) -> 15-30: Left turn (steer +22 deg, body roll right +3.5 deg)
            # -> 30-45: Right turn (steer -22 deg, body roll left -3.5 deg) -> 45-55: Brake dive (pitch -3.0 deg) -> 60: settle
            scene = bpy.context.scene
            scene.frame_start = 1
            scene.frame_end = 60

            # 1. Continuous wheel spin (negative X rotation rolls forward toward -Y)
            for wobj in wheels.values():
                wobj.rotation_mode = 'XYZ'
                wobj.rotation_euler.x = 0.0
                wobj.keyframe_insert(data_path="rotation_euler", index=0, frame=1)
                wobj.rotation_euler.x = -math.radians(720.0)
                wobj.keyframe_insert(data_path="rotation_euler", index=0, frame=61)
                if wobj.animation_data and wobj.animation_data.action:
                    for fc in wobj.animation_data.action.fcurves:
                        for kp in fc.keyframe_points:
                            kp.interpolation = 'LINEAR'

            # 2. Front steering S-curve
            steer_keys = [(1, 0.0), (14, 0.0), (24, 22.0), (38, -22.0), (50, 0.0), (60, 0.0)]
            for sp in steer_pivots.values():
                sp.rotation_mode = 'XYZ'
                for fnum, deg in steer_keys:
                    sp.rotation_euler.z = math.radians(deg)
                    sp.keyframe_insert(data_path="rotation_euler", index=2, frame=fnum)

            # 3. Suspension pitch (X), body roll (Y), and vertical road bounce (Z)
            body_rig.rotation_mode = 'XYZ'
            susp_keys = [
                # (frame, dz,   pitch_deg, roll_deg)
                (1,   0.000,  0.0,   0.0),
                (8,  -0.015,  2.6,   0.0),   # launch squat
                (15,  0.008,  0.4,   0.0),   # rebound
                (24, -0.010,  0.2,  -3.6),   # left turn -> body leans right
                (31,  0.005,  0.0,   0.0),   # transition
                (38, -0.010,  0.2,   3.6),   # right turn -> body leans left
                (50, -0.022, -3.2,   0.0),   # hard brake nose dive
                (56,  0.010,  0.8,   0.0),   # brake rebound
                (60,  0.000,  0.0,   0.0),   # clean loop
            ]
            for fnum, dz, pitch, roll in susp_keys:
                body_rig.location.z = 0.42 + dz
                body_rig.rotation_euler.x = math.radians(pitch)
                body_rig.rotation_euler.y = math.radians(roll)
                body_rig.keyframe_insert(data_path="location", index=2, frame=fnum)
                body_rig.keyframe_insert(data_path="rotation_euler", index=0, frame=fnum)
                body_rig.keyframe_insert(data_path="rotation_euler", index=1, frame=fnum)


def render_progressive_verification():
    import os
    out_dir = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\car_curriculum\04_Zkg7Ol2jEjs\renders"
    os.makedirs(out_dir, exist_ok=True)

    for st in (1, 2, 3, 4):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        scene = bpy.context.scene
        scene.render.engine = 'BLENDER_EEVEE_NEXT'
        scene.render.resolution_x = 960
        scene.render.resolution_y = 540

        world = bpy.data.worlds.new("World")
        scene.world = world
        world.use_nodes = True
        bg = world.node_tree.nodes["Background"]
        bg.inputs["Color"].default_value = (0.14, 0.16, 0.20, 1.0) if st < 4 else (0.18, 0.24, 0.34, 1.0)
        bg.inputs["Strength"].default_value = 1.2

        # Ground plane
        bpy.ops.mesh.primitive_plane_add(size=18.0, location=(0, 0, 0))
        gnd = bpy.context.active_object
        gnd.data.materials.append(make_mat("Ground", (0.28, 0.30, 0.33), roughness=0.45))

        # Overhead softbox area light (exact CG Geek sheet_04 lighting!)
        l_d = bpy.data.lights.new("TopArea", 'AREA')
        l_d.energy = 650.0
        l_d.size = 6.0
        l_o = bpy.data.objects.new("TopArea", l_d)
        l_o.location = (1.5, -2.0, 5.5)
        l_o.rotation_euler = (math.radians(18), math.radians(12), 0)
        scene.collection.objects.link(l_o)

        sun_d = bpy.data.lights.new("Sun", 'SUN')
        sun_d.energy = 2.6
        sun_o = bpy.data.objects.new("Sun", sun_d)
        sun_o.rotation_euler = (math.radians(42), math.radians(18), math.radians(-35))
        scene.collection.objects.link(sun_o)

        col = bpy.data.collections.new(f"Stage_{st}")
        scene.collection.children.link(col)
        build_cggeek_sportscar(col, stage=st)

        cam_d = bpy.data.cameras.new("Cam")
        cam_d.lens = 45.0
        cam_o = bpy.data.objects.new("Cam", cam_d)
        scene.collection.objects.link(cam_o)
        scene.camera = cam_o

        def snap(fname, loc, tgt=(0.0, 0.0, 0.62)):
            cam_o.location = Vector(loc)
            cam_o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
            scene.render.filepath = os.path.join(out_dir, fname)
            bpy.ops.render.render(write_still=True)

        snap(f"stage_{st}.png", (4.1, -4.6, 1.85))
        if st == 4:
            snap("final_front34.png", (4.0, -4.5, 1.75))
            snap("final_rear34.png",  (-4.0,  4.6, 1.85))
            snap("final_side.png",    (7.2,  0.0, 0.95))
            snap("final_front.png",   (0.0, -5.2, 1.05))


if __name__ == "__main__":
    render_progressive_verification()
