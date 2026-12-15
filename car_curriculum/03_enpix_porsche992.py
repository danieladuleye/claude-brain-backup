"""
1:1 Progressive Stage-by-Stage Replication of Enpix's
"Low Poly Car in Blender - Complete Beginner Guide" (Q0pmHODEHik)
Porsche 911 Carrera 4S (992, 2019) — Blueprint dimensions:
  Length = 4.519m (Y = -2.26 .. +2.26), Width = 1.852m (X = -0.926 .. +0.926),
  Height = 1.300m, Wheelbase = 2.450m (Front axle Y = -1.24, Rear axle Y = +1.21)

Supports progressive stage=1..4:
  Stage 1: Mirrored Hood (sheet_1)
  Stage 2: Front Fenders, Nose Intake, Doors & Arches (sheet_2)
  Stage 3: Fastback Teardrop Roof, Rear Taillight Bar, Diffuser & Glass (sheet_3)
  Stage 4: 5-Spoke Low-Poly Wheels, Oval Headlights, Red LED Light Bar & Royal Blue Paint (sheet_4)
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


def build_porsche_992(col=None, stage=4):
    if col is None:
        col = bpy.context.scene.collection

    # Materials: Clay for stages 1-3, Royal Blue Porsche paint + Teal Glass for stage 4 (sheet_3 row 4 col 1!)
    if stage < 4:
        mat_paint = make_mat("P992_Clay", (0.62, 0.64, 0.66), metallic=0.0, roughness=0.45)
        mat_glass = make_mat("P992_Glass_Clay", (0.28, 0.32, 0.36), metallic=0.0, roughness=0.25)
    else:
        mat_paint = make_mat("P992_RoyalBlue", (0.10, 0.34, 0.88), metallic=0.35, roughness=0.22, coat=0.85)
        mat_glass = make_mat("P992_TealGlass", (0.22, 0.52, 0.62), metallic=0.10, roughness=0.08, coat=0.7)

    mat_black = make_mat("P992_MatteBlack", (0.04, 0.04, 0.048), metallic=0.1, roughness=0.55)
    mat_tire = make_mat("P992_Tire", (0.05, 0.05, 0.055), metallic=0.0, roughness=0.82)
    mat_rim = make_mat("P992_RimSilver", (0.76, 0.78, 0.82), metallic=0.85, roughness=0.22)
    mat_head = make_mat("P992_Headlight", (0.98, 0.99, 1.0), roughness=0.08, emission=3.8)
    mat_tail = make_mat("P992_TailBar", (0.95, 0.06, 0.05), roughness=0.10, emission=3.2)

    # =========================================================================
    # STAGE 1: MIRRORED PORSCHE 992 HOOD (Exact sheet_1 bottom-right!)
    # =========================================================================
    if stage == 1:
        bm = bmesh.new()
        hood_rows = [
            # (y,     x_mid, x_out, z_c,   z_mid, z_out)
            (-2.12,  0.26,  0.48,  0.55,  0.545, 0.52),
            (-1.72,  0.30,  0.56,  0.66,  0.655, 0.64),
            (-1.25,  0.33,  0.62,  0.76,  0.755, 0.74),
            (-0.78,  0.34,  0.64,  0.84,  0.835, 0.82),
        ]
        rows = []
        for y, xm, xo, zc, zm, zo in hood_rows:
            rows.append((
                bm.verts.new((0.0, y, zc)),
                bm.verts.new((xm,  y, zm)),
                bm.verts.new((xo,  y, zo)),
            ))
        for i in range(len(rows) - 1):
            r0, r1 = rows[i], rows[i + 1]
            for j in range(2):
                bm.faces.new((r0[j], r0[j + 1], r1[j + 1], r1[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        m = bpy.data.meshes.new("P992_Stage1_Hood")
        bm.to_mesh(m)
        bm.free()
        o = bpy.data.objects.new("P992_Stage1_Hood", m)
        link_obj(o, col)
        o.data.materials.append(mat_paint)
        mm = o.modifiers.new("Mirror", 'MIRROR')
        mm.use_axis[0] = True
        mm.use_clip = True
        return col

    # =========================================================================
    # STAGE 2+: FULL PORSCHE 992 LOWER BODY + FENDERS + WHEEL ARCH CUTOUTS
    # =========================================================================
    # Iconic 911 silhouette: low rounded nose, high front fender humps, sleek waist,
    # wide muscular rear hips (992 widebody!), tapered ducktail rear.
    stations = [
        # (y,     x_bot, x_mid, x_top, z_bot, z_mid, z_top, z_center_top)
        (-2.26,   0.62,  0.74,  0.64,  0.19,  0.38,  0.51,  0.50),  # 0: front bumper lip
        (-2.02,   0.76,  0.86,  0.76,  0.16,  0.46,  0.64,  0.58),  # 1: headlight brow
        (-1.66,   0.82,  0.90,  0.82,  0.16,  0.54,  0.76,  0.68),  # 2: front fender peak
        (-1.24,   0.84,  0.91,  0.84,  0.16,  0.58,  0.81,  0.76),  # 3: front axle
        (-0.78,   0.83,  0.89,  0.83,  0.16,  0.56,  0.84,  0.83),  # 4: cowl / A-pillar base
        (+0.18,   0.83,  0.89,  0.83,  0.16,  0.55,  0.84,  0.84),  # 5: mid door
        (+0.78,   0.86,  0.93,  0.87,  0.16,  0.60,  0.88,  0.88),  # 6: widebody rear hip swell
        (+1.21,   0.88,  0.94,  0.89,  0.17,  0.62,  0.90,  0.90),  # 7: rear axle haunch
        (+1.70,   0.84,  0.91,  0.84,  0.20,  0.60,  0.86,  0.86),  # 8: rear quarter taper
        (+2.18,   0.74,  0.82,  0.74,  0.24,  0.56,  0.80,  0.81),  # 9: rear bumper & light bar
    ]
    if stage == 2:
        # Stage 2 stops at mid-door (+0.78) just like sheet_2 row 4!
        stations = stations[:7]

    bm = bmesh.new()
    rings = []
    for y, xb, xm, xt, zb, zm, zt, zct in stations:
        rings.append((
            bm.verts.new((0.0, y, zb)),
            bm.verts.new((xb,  y, zb + 0.02)),
            bm.verts.new((xm,  y, zm)),
            bm.verts.new((xt,  y, zt)),
            bm.verts.new((0.0, y, zct)),
        ))
    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for j in range(4):
            bm.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1]))
    # Cap front & back
    bm.faces.new((rings[0][0], rings[0][1], rings[0][2], rings[0][3], rings[0][4]))
    bm.faces.new((rings[-1][4], rings[-1][3], rings[-1][2], rings[-1][1], rings[-1][0]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    m_body = bpy.data.meshes.new("P992_Body_Mesh")
    bm.to_mesh(m_body)
    bm.free()
    o_body = bpy.data.objects.new("P992_Body", m_body)
    link_obj(o_body, col)
    o_body.data.materials.append(mat_paint)

    mm = o_body.modifiers.new("Mirror", 'MIRROR')
    mm.use_axis[0] = True
    mm.use_clip = True
    bpy.context.view_layer.objects.active = o_body
    o_body.select_set(True)
    bpy.ops.object.modifier_apply(modifier="Mirror")

    # Cut clean 16-segment wheel arches
    bm_cut = bmesh.new()
    axles = [(-1.24, 0.34, 0.39)]
    if stage >= 3:
        axles.append((+1.21, 0.35, 0.40))
    for y_ax, z_ax, r_arch in axles:
        for sx in (-1.0, 1.0):
            mat_loc = Matrix.Translation((sx * 0.79, y_ax, z_ax)) @ Matrix.Rotation(math.radians(90), 4, 'Y')
            bmesh.ops.create_cone(bm_cut, cap_ends=True, cap_tris=False, segments=16, radius1=r_arch, radius2=r_arch, depth=0.56, matrix=mat_loc)
    m_cut = bpy.data.meshes.new("_P992_Cut")
    bm_cut.to_mesh(m_cut)
    bm_cut.free()
    o_cut = bpy.data.objects.new("_P992_Cut", m_cut)
    link_obj(o_cut, col)
    mb = o_body.modifiers.new("ArchCut", 'BOOLEAN')
    mb.operation = 'DIFFERENCE'
    mb.solver = 'EXACT'
    mb.object = o_cut
    bpy.ops.object.modifier_apply(modifier="ArchCut")
    bpy.data.objects.remove(o_cut, do_unlink=True)
    bpy.data.meshes.remove(m_cut, do_unlink=True)

    # Inner dark wheel wells
    bm_ww = bmesh.new()
    for y_ax, z_ax, r_w in axles:
        for sx in (-1.0, 1.0):
            mat_loc = Matrix.Translation((sx * 0.62, y_ax, z_ax)) @ Matrix.Rotation(math.radians(90), 4, 'Y')
            bmesh.ops.create_cone(bm_ww, cap_ends=True, cap_tris=False, segments=16, radius1=r_w - 0.015, radius2=r_w - 0.015, depth=0.14, matrix=mat_loc)
    m_ww = bpy.data.meshes.new("P992_WheelWells_Mesh")
    bm_ww.to_mesh(m_ww)
    bm_ww.free()
    o_ww = bpy.data.objects.new("P992_WheelWells", m_ww)
    link_obj(o_ww, col)
    o_ww.data.materials.append(mat_black)

    if stage == 2:
        return col

    # =========================================================================
    # STAGE 3+: ICONIC 911 TEARDROP FASTBACK ROOF + WINDOWS + INTAKES/DIFFUSER
    # =========================================================================
    bm_cab = bmesh.new()
    cab_pts = [
        # (y,     x_base, x_top, z_base, z_top)
        (-0.80,  0.81,   0.68,  0.82,   0.85),
        (-0.18,  0.81,   0.58,  0.83,   1.27),  # windshield crown
        (+0.38,  0.82,   0.57,  0.84,   1.30),  # peak of 911 teardrop roof!
        (+1.15,  0.85,   0.58,  0.88,   1.12),  # sweeping fastback slope
        (+1.96,  0.76,   0.60,  0.83,   0.84),  # rear engine deck
    ]
    c_rings = []
    for y, xb, xt, zb, zt in cab_pts:
        c_rings.append((
            bm_cab.verts.new((0.0, y, zb)),
            bm_cab.verts.new((xb,  y, zb)),
            bm_cab.verts.new((xt,  y, zt)),
            bm_cab.verts.new((0.0, y, zt + 0.02)),
        ))
    for i in range(len(c_rings) - 1):
        r0, r1 = c_rings[i], c_rings[i + 1]
        for j in range(3):
            bm_cab.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1]))
    bmesh.ops.recalc_face_normals(bm_cab, faces=bm_cab.faces)
    m_cab = bpy.data.meshes.new("P992_Roof_Mesh")
    bm_cab.to_mesh(m_cab)
    bm_cab.free()
    o_cab = bpy.data.objects.new("P992_Roof", m_cab)
    link_obj(o_cab, col)
    o_cab.data.materials.append(mat_paint)
    mc = o_cab.modifiers.new("Mirror", 'MIRROR')
    mc.use_axis[0] = True
    mc.use_clip = True

    def add_panel(bm_d, p0, p1, p2, p3, thick, n_hint):
        f = bm_d.faces.new([bm_d.verts.new(p) for p in (p0, p1, p2, p3)])
        f.normal_update()
        n = f.normal.copy()
        if n.dot(Vector(n_hint)) < 0:
            n = -n
        res = bmesh.ops.extrude_face_region(bm_d, geom=[f])
        ev = [g for g in res["geom"] if isinstance(g, bmesh.types.BMVert)]
        bmesh.ops.translate(bm_d, verts=ev, vec=n * thick)

    # Teardrop 911 Windows (windshield, side teardrop glass, rear slope glass)
    bm_gl = bmesh.new()
    add_panel(bm_gl, (-0.65, -0.74, 0.895), (0.65, -0.74, 0.895), (0.54, -0.20, 1.265), (-0.54, -0.20, 1.265), 0.025, (0, -1, 1))
    add_panel(bm_gl, (-0.54, +0.46, 1.27), (0.54, +0.46, 1.27), (0.56, +1.58, 0.96), (-0.56, +1.58, 0.96), 0.025, (0, 1, 1))
    for sx in (-1.0, 1.0):
        # Front door window
        add_panel(bm_gl, (sx * 0.80, -0.64, 0.86), (sx * 0.81, +0.42, 0.87), (sx * 0.60, +0.40, 1.27), (sx * 0.61, -0.14, 1.25), 0.022, (sx, 0, 0.4))
        # Iconic 911 curved rear quarter window
        add_panel(bm_gl, (sx * 0.82, +0.48, 0.88), (sx * 0.83, +1.18, 0.91), (sx * 0.61, +1.05, 1.12), (sx * 0.60, +0.48, 1.26), 0.022, (sx, 0, 0.4))
    bmesh.ops.recalc_face_normals(bm_gl, faces=bm_gl.faces)
    m_gl = bpy.data.meshes.new("P992_Glass_Mesh")
    bm_gl.to_mesh(m_gl)
    bm_gl.free()
    o_gl = bpy.data.objects.new("P992_Glass", m_gl)
    link_obj(o_gl, col)
    o_gl.data.materials.append(mat_glass)

    # Front Bumper Air Intakes + Side Skirts + Rear Diffuser + Quad Exhaust + Side Mirrors
    bm_bk = bmesh.new()
    # Front bumper wide air intake (signature 992 horizontal black grille!)
    bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((0.0, -2.265, 0.30)) @ Matrix.Diagonal((1.34, 0.06, 0.17, 1.0)))
    # Rear lower diffuser
    bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((0.0, +2.19, 0.31)) @ Matrix.Diagonal((1.44, 0.08, 0.16, 1.0)))
    # Rear engine deck grille slats
    for i in range(5):
        bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((0.0, +1.64 + i * 0.065, 0.92 - i * 0.015)) @ Matrix.Diagonal((0.92, 0.032, 0.025, 1.0)))
    # Side mirrors
    for sx in (-1.0, 1.0):
        bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((sx * 0.92, -0.52, 0.92)) @ Matrix.Diagonal((0.14, 0.08, 0.07, 1.0)))
    m_bk = bpy.data.meshes.new("P992_BlackTrim_Mesh")
    bm_bk.to_mesh(m_bk)
    bm_bk.free()
    o_bk = bpy.data.objects.new("P992_BlackTrim", m_bk)
    link_obj(o_bk, col)
    o_bk.data.materials.append(mat_black)

    if stage == 3:
        return col

    # =========================================================================
    # STAGE 4: OVAL PORSCHE HEADLIGHTS + FULL-WIDTH LED TAIL BAR + 5-SPOKE WHEELS
    # =========================================================================
    # Signature angled oval Porsche headlights
    bm_hl = bmesh.new()
    for sx in (-1.0, 1.0):
        rot_hl = Matrix.Rotation(math.radians(-42), 4, 'X') @ Matrix.Rotation(math.radians(sx * 14), 4, 'Z')
        bmesh.ops.create_cone(
            bm_hl, cap_ends=True, cap_tris=False, segments=16,
            radius1=0.115, radius2=0.10, depth=0.05,
            matrix=Matrix.Translation((sx * 0.65, -1.94, 0.67)) @ rot_hl @ Matrix.Diagonal((0.85, 1.25, 1.0, 1.0)),
        )
    m_hl = bpy.data.meshes.new("P992_Headlights_Mesh")
    bm_hl.to_mesh(m_hl)
    bm_hl.free()
    o_hl = bpy.data.objects.new("P992_Headlights", m_hl)
    link_obj(o_hl, col)
    o_hl.data.materials.append(mat_head)

    # Signature 992 Full-Width Red LED Light Bar!
    bm_tl = bmesh.new()
    bmesh.ops.create_cube(bm_tl, size=1.0, matrix=Matrix.Translation((0.0, +2.195, 0.72)) @ Matrix.Diagonal((1.48, 0.04, 0.055, 1.0)))
    m_tl = bpy.data.meshes.new("P992_TailBar_Mesh")
    bm_tl.to_mesh(m_tl)
    bm_tl.free()
    o_tl = bpy.data.objects.new("P992_TailBar", m_tl)
    link_obj(o_tl, col)
    o_tl.data.materials.append(mat_tail)

    # Dual Exhaust Tips
    bm_ex = bmesh.new()
    for sx in (-1.0, 1.0):
        bmesh.ops.create_cone(bm_ex, cap_ends=True, cap_tris=False, segments=12, radius1=0.045, radius2=0.045, depth=0.14,
                              matrix=Matrix.Translation((sx * 0.44, +2.22, 0.27)) @ Matrix.Rotation(math.radians(90), 4, 'X'))
    m_ex = bpy.data.meshes.new("P992_Exhaust_Mesh")
    bm_ex.to_mesh(m_ex)
    bm_ex.free()
    o_ex = bpy.data.objects.new("P992_Exhaust", m_ex)
    link_obj(o_ex, col)
    o_ex.data.materials.append(mat_rim)

    # 10/16-sided Low-Poly 5-Spoke Porsche Wheels (sheet_4!)
    def build_p992_wheel(name, loc, r_out, w_tire, flip_x=False):
        sign = -1.0 if flip_x else 1.0
        r_in = r_out * 0.68
        segs = 16
        bm_t = bmesh.new()
        profile = [
            (-w_tire * 0.50, r_in),
            (-w_tire * 0.50, r_out - 0.028),
            (-w_tire * 0.42, r_out),
            (+w_tire * 0.42, r_out),
            (+w_tire * 0.50, r_out - 0.028),
            (+w_tire * 0.50, r_in),
        ]
        w_rings = [[bm_t.verts.new((px, math.cos(2 * math.pi * k / segs) * pr, math.sin(2 * math.pi * k / segs) * pr)) for k in range(segs)] for px, pr in profile]
        for ri in range(len(w_rings)):
            r0, r1 = w_rings[ri], w_rings[(ri + 1) % len(w_rings)]
            for k in range(segs):
                kn = (k + 1) % segs
                bm_t.faces.new((r0[k], r0[kn], r1[kn], r1[k]))
        bmesh.ops.recalc_face_normals(bm_t, faces=bm_t.faces)
        mt = bpy.data.meshes.new(name + "_Tire_Mesh")
        bm_t.to_mesh(mt)
        bm_t.free()
        ot = bpy.data.objects.new(name + "_Tire", mt)
        ot.location = loc
        link_obj(ot, col)
        ot.data.materials.append(mat_tire)

        bm_r = bmesh.new()
        bmesh.ops.create_cone(bm_r, cap_ends=True, cap_tris=False, segments=16, radius1=r_in + 0.004, radius2=r_in + 0.004, depth=w_tire * 0.60,
                              matrix=Matrix.Translation((-sign * 0.02, 0, 0)) @ Matrix.Rotation(math.radians(90), 4, 'Y'))
        x_out = sign * (w_tire * 0.44)
        for k in range(5):
            ang = math.radians(k * 72.0)
            rot = Matrix.Rotation(ang, 4, 'X')
            # Split Y-spoke Porsche Carrera S style!
            for da in (-11.0, +11.0):
                r2 = Matrix.Rotation(math.radians(k * 72.0 + da), 4, 'X')
                bmesh.ops.create_cube(bm_r, size=1.0, matrix=Matrix.Translation((x_out - sign * 0.022, 0, 0)) @ r2 @ Matrix.Translation((0, r_in * 0.52, 0)) @ Matrix.Diagonal((0.022, r_in * 0.80, 0.022, 1.0)))
        bmesh.ops.create_cone(bm_r, cap_ends=True, cap_tris=False, segments=12, radius1=0.055, radius2=0.045, depth=0.038,
                              matrix=Matrix.Translation((x_out - sign * 0.018, 0, 0)) @ Matrix.Rotation(math.radians(90 if not flip_x else -90), 4, 'Y'))
        bmesh.ops.recalc_face_normals(bm_r, faces=bm_r.faces)
        mr = bpy.data.meshes.new(name + "_Rim_Mesh")
        bm_r.to_mesh(mr)
        bm_r.free()
        orim = bpy.data.objects.new(name + "_Rim", mr)
        orim.location = loc
        link_obj(orim, col)
        orim.data.materials.append(mat_rim)

    for wname, wx, wy, r_w, ww, flip in [
        ("Wheel_FR", +0.80, -1.24, 0.34, 0.24, False),
        ("Wheel_FL", -0.80, -1.24, 0.34, 0.24, True),
        ("Wheel_RR", +0.81, +1.21, 0.35, 0.28, False),
        ("Wheel_RL", -0.81, +1.21, 0.35, 0.28, True),
    ]:
        build_p992_wheel(wname, (wx, wy, r_w), r_w, ww, flip_x=flip)

    return col


if __name__ == "__main__":
    import os
    out_dir = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\car_curriculum\03_Q0pmHODEHik"

    # Render ALL 4 progressive stages (Stage 1 -> Stage 2 -> Stage 3 -> Stage 4) so we verify every step!
    for st in (1, 2, 3, 4):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        scene = bpy.context.scene
        col = bpy.data.collections.new(f"P992_Stage{st}")
        scene.collection.children.link(col)
        build_porsche_992(col, stage=st)

        if st == 4:
            bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, "03_enpix_porsche992.blend"))

        bpy.ops.mesh.primitive_plane_add(size=24.0, location=(0, 0, 0))
        bpy.context.active_object.data.materials.append(make_mat("Floor", (0.20, 0.21, 0.23), roughness=0.45))

        for lname, loc, energy, sz in [
            ("Key", (-4.5, -5.0, 5.0), 950, 4.5),
            ("Fill", (5.0, -2.0, 3.5), 420, 5.0),
            ("Rim", (0.0, 5.5, 4.0), 500, 4.0),
        ]:
            ld = bpy.data.lights.new(lname, 'AREA')
            ld.energy = energy
            ld.size = sz
            lo = bpy.data.objects.new(lname, ld)
            lo.location = loc
            lo.rotation_euler = (Vector((0, 0, 0.65)) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
            scene.collection.objects.link(lo)

        world = bpy.data.worlds.new("World")
        scene.world = world
        world.use_nodes = True
        world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.12, 0.13, 0.15, 1.0)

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
        cam_o.location = Vector((-4.2, -4.5, 1.65))
        cam_o.rotation_euler = (Vector((0, 0, 0.65)) - cam_o.location).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = 52.0

        scene.render.filepath = os.path.join(out_dir, "renders", f"stage_{st}.png")
        bpy.ops.render.render(write_still=True)
        print(f"Rendered stage_{st}.png")
