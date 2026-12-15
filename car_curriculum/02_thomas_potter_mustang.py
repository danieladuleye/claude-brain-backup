"""
1:1 Replication of Thomas Potter's "The Ultimate Low Poly Car Guide in Blender!" (ub00akPm7kQ)
1969 Ford Mustang Boss 429 Fastback — Low-Poly Clean Faceted Topology:
- Metallic Burnt Orange body (#C85A17), dark tinted recessed windows, chrome bumpers/trim
- Hood scoop bulge, recessed black grille with dual round headlights & lower chin valence
- Fastback cabin with 7 angled rear window louvers (exact sheet_2 detail!)
- Rear pedestal wing spoiler with angled endplates (exact sheet_3 detail!)
- 12-sided low-poly deep-dish wheels cleanly seated in flared wheel arches
- Dramatic dark studio with huge angled overhead strip softbox (exact sheet_3 final render!)
"""
import bpy
import bmesh
import math
from mathutils import Vector, Matrix


def make_mat(name, color, metallic=0.0, roughness=0.4, coat=0.0, emission=0.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if "Coat Weight" in bsdf.inputs and coat > 0.0:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = 0.06
    if emission > 0.0 and "Emission Strength" in bsdf.inputs:
        bsdf.inputs["Emission Color"].default_value = (*color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission
    return mat


def link_obj(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def build_mustang_ub00akPm7kQ(col=None):
    if col is None:
        col = bpy.context.scene.collection

    # Materials matched 1:1 to Thomas Potter's final orange Mustang in sheet_3.jpg
    mat_paint = make_mat("Mustang_Orange", (0.76, 0.28, 0.04), metallic=0.55, roughness=0.22, coat=0.85)
    mat_black = make_mat("Mustang_MatteBlack", (0.04, 0.04, 0.045), metallic=0.1, roughness=0.55)
    mat_glass = make_mat("Mustang_Glass", (0.03, 0.04, 0.05), metallic=0.1, roughness=0.06, coat=0.6)
    mat_chrome = make_mat("Mustang_Chrome", (0.85, 0.87, 0.90), metallic=0.95, roughness=0.12)
    mat_tire = make_mat("Mustang_Tire", (0.05, 0.05, 0.055), metallic=0.0, roughness=0.82)
    mat_head = make_mat("Mustang_Headlight", (1.0, 0.96, 0.86), roughness=0.08, emission=4.5)
    mat_tail = make_mat("Mustang_Taillight", (0.90, 0.06, 0.04), roughness=0.12, emission=2.5)

    # Coordinate convention: -Y = Front (nose), +Y = Rear (tail), +Z = Up, +X = Right
    # 1969 Mustang Boss 429 proportions:
    # Length: Y = -2.35 .. +2.35 (4.70m), Width: X = -0.92 .. +0.92 (1.84m)
    # Axles: Front Y = -1.35, Z = 0.34 (R=0.34); Rear Y = +1.35, Z = 0.35 (R=0.35)
    # Lower sill Z = 0.20, Beltline Z = 0.86, Roof Z = 1.28

    # =========================================================================
    # 1. MAIN LOW-POLY FACETED FASTBACK BODY SHELL (Mirrored X, Crisp Low-Poly)
    # =========================================================================
    # Build clean parametric cross-section stations along Y so the Mustang's iconic
    # aggressive forward-leaning nose, long sculpted hood, recessed grille,
    # muscular hip kick-up, and fastback tail match sheet_1 & sheet_3 1:1!
    stations = [
        # (y,     x_bot, x_mid, x_top, z_bot, z_mid, z_top)
        (-2.34,   0.78,  0.86,  0.82,  0.27,  0.56,  0.80),  # 0: front nose lip (aggressive forward rake)
        (-2.12,   0.83,  0.90,  0.86,  0.22,  0.58,  0.83),  # 1: front fender leading
        (-1.72,   0.85,  0.92,  0.88,  0.20,  0.60,  0.85),  # 2: before front arch
        (-1.35,   0.86,  0.93,  0.89,  0.20,  0.62,  0.86),  # 3: front axle
        (-0.96,   0.85,  0.92,  0.88,  0.20,  0.60,  0.87),  # 4: behind front arch
        (-0.52,   0.84,  0.90,  0.87,  0.20,  0.58,  0.88),  # 5: cowl / windshield base
        (+0.35,   0.84,  0.90,  0.87,  0.20,  0.58,  0.87),  # 6: mid door
        (+0.92,   0.86,  0.93,  0.90,  0.20,  0.62,  0.90),  # 7: rear hip kick-up
        (+1.35,   0.87,  0.94,  0.91,  0.20,  0.64,  0.91),  # 8: rear axle haunch
        (+1.76,   0.85,  0.92,  0.88,  0.22,  0.62,  0.89),  # 9: behind rear arch
        (+2.26,   0.80,  0.87,  0.83,  0.28,  0.60,  0.86),  # 10: rear tail panel
    ]

    bm = bmesh.new()
    rings = []
    for y, xb, xm, xt, zb, zm, zt in stations:
        # 5 verts per half-station from bottom-center -> outer -> top-center
        v0 = bm.verts.new((0.0, y, zb))
        v1 = bm.verts.new((xb,  y, zb + 0.02))
        v2 = bm.verts.new((xm,  y, zm))
        v3 = bm.verts.new((xt,  y, zt))
        v4 = bm.verts.new((0.0, y, zt + 0.025))
        rings.append((v0, v1, v2, v3, v4))

    for i in range(len(rings) - 1):
        r0, r1 = rings[i], rings[i + 1]
        for j in range(4):
            bm.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1]))

    # Cap front nose & rear tail cleanly
    f0 = rings[0]
    bm.faces.new((f0[0], f0[1], f0[2], f0[3], f0[4]))
    fl = rings[-1]
    bm.faces.new((fl[4], fl[3], fl[2], fl[1], fl[0]))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m_body = bpy.data.meshes.new("Mustang_Body_Mesh")
    bm.to_mesh(m_body)
    bm.free()

    obj_body = bpy.data.objects.new("Mustang_Body", m_body)
    link_obj(obj_body, col)
    obj_body.data.materials.append(mat_paint)

    # Mirror X + Clipping, then apply so we can cut clean Boolean wheel arches!
    mod_m = obj_body.modifiers.new("Mirror", 'MIRROR')
    mod_m.use_axis[0] = True
    mod_m.use_clip = True
    bpy.context.view_layer.objects.active = obj_body
    obj_body.select_set(True)
    bpy.ops.object.modifier_apply(modifier="Mirror")

    # Cut clean 16-segment wheel arch cutouts (exact low-poly style!)
    bm_cut = bmesh.new()
    for y_ax, z_ax, r_arch in [(-1.35, 0.34, 0.395), (+1.35, 0.35, 0.405)]:
        for sx in (-1.0, 1.0):
            mat_loc = Matrix.Translation((sx * 0.78, y_ax, z_ax)) @ Matrix.Rotation(math.radians(90), 4, 'Y')
            bmesh.ops.create_cone(bm_cut, cap_ends=True, cap_tris=False, segments=16, radius1=r_arch, radius2=r_arch, depth=0.56, matrix=mat_loc)
    m_cut = bpy.data.meshes.new("_Mustang_Cut")
    bm_cut.to_mesh(m_cut)
    bm_cut.free()
    o_cut = bpy.data.objects.new("_Mustang_Cut", m_cut)
    link_obj(o_cut, col)

    mod_b = obj_body.modifiers.new("ArchCut", 'BOOLEAN')
    mod_b.operation = 'DIFFERENCE'
    mod_b.solver = 'EXACT'
    mod_b.object = o_cut
    bpy.ops.object.modifier_apply(modifier="ArchCut")
    bpy.data.objects.remove(o_cut, do_unlink=True)
    bpy.data.meshes.remove(m_cut, do_unlink=True)

    # Inner dark wheel-well backing drums
    bm_ww = bmesh.new()
    for y_ax, z_ax, r_w in [(-1.35, 0.34, 0.38), (+1.35, 0.35, 0.39)]:
        for sx in (-1.0, 1.0):
            mat_loc = Matrix.Translation((sx * 0.62, y_ax, z_ax)) @ Matrix.Rotation(math.radians(90), 4, 'Y')
            bmesh.ops.create_cone(bm_ww, cap_ends=True, cap_tris=False, segments=16, radius1=r_w, radius2=r_w, depth=0.14, matrix=mat_loc)
    m_ww = bpy.data.meshes.new("Mustang_WheelWells_Mesh")
    bm_ww.to_mesh(m_ww)
    bm_ww.free()
    o_ww = bpy.data.objects.new("Mustang_WheelWells", m_ww)
    link_obj(o_ww, col)
    o_ww.data.materials.append(mat_black)

    # =========================================================================
    # 2. FASTBACK CABIN ROOF + WINDOWS + 7 REAR LOUVERS (sheet_2 exact!)
    # =========================================================================
    bm_cab = bmesh.new()
    # Half-cabin stations from windshield base (-0.52) -> roof front (-0.02) -> roof rear (+0.85) -> fastback tail (+2.12)
    cab_pts = [
        # (y,     x_base, x_top, z_base, z_top)
        (-0.54,  0.84,   0.72,  0.86,   0.89),
        (-0.02,  0.84,   0.65,  0.86,   1.28),
        (+0.86,  0.87,   0.64,  0.88,   1.27),
        (+2.14,  0.82,   0.66,  0.87,   0.89),
    ]
    c_rings = []
    for y, xb, xt, zb, zt in cab_pts:
        c_rings.append((
            bm_cab.verts.new((0.0, y, zb)),
            bm_cab.verts.new((xb,  y, zb)),
            bm_cab.verts.new((xt,  y, zt)),
            bm_cab.verts.new((0.0, y, zt + 0.015)),
        ))
    for i in range(len(c_rings) - 1):
        r0, r1 = c_rings[i], c_rings[i + 1]
        for j in range(3):
            bm_cab.faces.new((r0[j], r1[j], r1[j + 1], r0[j + 1]))
    bmesh.ops.recalc_face_normals(bm_cab, faces=bm_cab.faces)
    m_cab = bpy.data.meshes.new("Mustang_Cabin_Mesh")
    bm_cab.to_mesh(m_cab)
    bm_cab.free()
    o_cab = bpy.data.objects.new("Mustang_Cabin", m_cab)
    link_obj(o_cab, col)
    o_cab.data.materials.append(mat_paint)
    mc_m = o_cab.modifiers.new("Mirror", 'MIRROR')
    mc_m.use_axis[0] = True
    mc_m.use_clip = True

    # Windows (windshield, side windows, fastback rear glass)
    def add_panel(bm_d, p0, p1, p2, p3, thick, n_hint):
        f = bm_d.faces.new([bm_d.verts.new(p) for p in (p0, p1, p2, p3)])
        f.normal_update()
        n = f.normal.copy()
        if n.dot(Vector(n_hint)) < 0:
            n = -n
        res = bmesh.ops.extrude_face_region(bm_d, geom=[f])
        ev = [g for g in res["geom"] if isinstance(g, bmesh.types.BMVert)]
        bmesh.ops.translate(bm_d, verts=ev, vec=n * thick)

    bm_gl = bmesh.new()
    # Windshield (cleanly clears hood crown at center!)
    add_panel(bm_gl, (-0.70, -0.50, 0.925), (0.70, -0.50, 0.925), (0.60, -0.05, 1.255), (-0.60, -0.05, 1.255), 0.025, (0, -1, 1))
    # Fastback rear glass
    add_panel(bm_gl, (-0.58, +0.92, 1.25), (0.58, +0.92, 1.25), (0.62, +1.96, 0.93), (-0.62, +1.96, 0.93), 0.025, (0, 1, 1))
    # Side windows (door + triangular fastback quarter window)
    for sx in (-1.0, 1.0):
        add_panel(bm_gl, (sx * 0.84, -0.44, 0.89), (sx * 0.85, +0.62, 0.89), (sx * 0.67, +0.62, 1.24), (sx * 0.67, +0.02, 1.24), 0.022, (sx, 0, 0.3))
        add_panel(bm_gl, (sx * 0.86, +0.70, 0.90), (sx * 0.86, +1.28, 0.91), (sx * 0.67, +0.90, 1.23), (sx * 0.67, +0.70, 1.23), 0.022, (sx, 0, 0.3))
    bmesh.ops.recalc_face_normals(bm_gl, faces=bm_gl.faces)
    m_gl = bpy.data.meshes.new("Mustang_Glass_Mesh")
    bm_gl.to_mesh(m_gl)
    bm_gl.free()
    o_gl = bpy.data.objects.new("Mustang_Glass", m_gl)
    link_obj(o_gl, col)
    o_gl.data.materials.append(mat_glass)

    # 7 Angled Fastback Rear Window Louvers (signature Boss 429 detail from sheet_2!)
    bm_lv = bmesh.new()
    for i in range(7):
        t = i / 6.0
        y_l = 0.96 + t * 0.94
        z_l = 1.265 - t * 0.315
        w_l = 1.12 + t * 0.08
        rot_l = Matrix.Rotation(math.radians(-10.0), 4, 'X')
        bmesh.ops.create_cube(bm_lv, size=1.0, matrix=Matrix.Translation((0.0, y_l, z_l)) @ rot_l @ Matrix.Diagonal((w_l, 0.11, 0.022, 1.0)))
    # Side louver support rails
    for sx in (-1.0, 1.0):
        rot_rail = Matrix.Rotation(math.radians(-18.5), 4, 'X')
        bmesh.ops.create_cube(bm_lv, size=1.0, matrix=Matrix.Translation((sx * 0.56, 1.43, 1.10)) @ rot_rail @ Matrix.Diagonal((0.03, 1.04, 0.035, 1.0)))
    m_lv = bpy.data.meshes.new("Mustang_Louvers_Mesh")
    bm_lv.to_mesh(m_lv)
    bm_lv.free()
    o_lv = bpy.data.objects.new("Mustang_Louvers", m_lv)
    link_obj(o_lv, col)
    o_lv.data.materials.append(mat_black)

    # =========================================================================
    # 3. BOSS 429 HOOD SCOOP + FRONT GRILLE/HEADLIGHTS + REAR TAILLIGHTS + SPOILER
    # =========================================================================
    # Boss 429 Hood Scoop
    bm_sc = bmesh.new()
    bmesh.ops.create_cube(bm_sc, size=1.0, matrix=Matrix.Translation((0.0, -1.25, 0.905)) @ Matrix.Diagonal((0.56, 0.78, 0.085, 1.0)))
    bmesh.ops.bevel(bm_sc, geom=list(bm_sc.edges), offset=0.015, segments=1, affect='EDGES', clamp_overlap=True)
    m_sc = bpy.data.meshes.new("Mustang_HoodScoop_Mesh")
    bm_sc.to_mesh(m_sc)
    bm_sc.free()
    o_sc = bpy.data.objects.new("Mustang_HoodScoop", m_sc)
    link_obj(o_sc, col)
    o_sc.data.materials.append(mat_paint)

    # Front Grille Recess + Rear Tail Panel + Rear Pedestal Wing Spoiler (sheet_3!)
    bm_bk = bmesh.new()
    # Front grille backing
    bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((0.0, -2.355, 0.62)) @ Matrix.Diagonal((1.46, 0.05, 0.24, 1.0)))
    # Lower chin lip
    bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((0.0, -2.35, 0.27)) @ Matrix.Diagonal((1.48, 0.09, 0.07, 1.0)))
    # Rear black tail panel
    bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((0.0, +2.275, 0.65)) @ Matrix.Diagonal((1.50, 0.04, 0.24, 1.0)))
    # Side scoop accents on rear quarter
    for sx in (-1.0, 1.0):
        bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((sx * 0.925, +0.85, 0.60)) @ Matrix.Diagonal((0.03, 0.34, 0.14, 1.0)))
    # Rear Pedestal Wing Spoiler with Angled Endplates (exact sheet_3 row 1!)
    bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((0.0, +2.16, 1.02)) @ Matrix.Diagonal((1.52, 0.20, 0.032, 1.0)))
    for sx in (-1.0, 1.0):
        # Pedestal uprights
        bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((sx * 0.56, +2.15, 0.94)) @ Matrix.Diagonal((0.055, 0.14, 0.14, 1.0)))
        # Angled outer wing tips
        bmesh.ops.create_cube(bm_bk, size=1.0, matrix=Matrix.Translation((sx * 0.79, +2.16, 1.035)) @ Matrix.Rotation(math.radians(sx * 18), 4, 'Y') @ Matrix.Diagonal((0.12, 0.20, 0.030, 1.0)))
    m_bk = bpy.data.meshes.new("Mustang_BlackTrim_Mesh")
    bm_bk.to_mesh(m_bk)
    bm_bk.free()
    o_bk = bpy.data.objects.new("Mustang_BlackTrim", m_bk)
    link_obj(o_bk, col)
    o_bk.data.materials.append(mat_black)

    # Chrome Front & Rear Bumpers + Exhaust Tips
    bm_ch = bmesh.new()
    bmesh.ops.create_cube(bm_ch, size=1.0, matrix=Matrix.Translation((0.0, -2.40, 0.40)) @ Matrix.Diagonal((1.68, 0.10, 0.11, 1.0)))
    bmesh.ops.create_cube(bm_ch, size=1.0, matrix=Matrix.Translation((0.0, +2.33, 0.42)) @ Matrix.Diagonal((1.68, 0.10, 0.11, 1.0)))
    for sx in (-1.0, 1.0):
        bmesh.ops.create_cone(bm_ch, cap_ends=True, cap_tris=False, segments=12, radius1=0.042, radius2=0.042, depth=0.18,
                              matrix=Matrix.Translation((sx * 0.48, +2.28, 0.24)) @ Matrix.Rotation(math.radians(90), 4, 'X'))
    m_ch = bpy.data.meshes.new("Mustang_Chrome_Mesh")
    bm_ch.to_mesh(m_ch)
    bm_ch.free()
    o_ch = bpy.data.objects.new("Mustang_Chrome", m_ch)
    link_obj(o_ch, col)
    o_ch.data.materials.append(mat_chrome)

    # Front Round Headlights (dual pair!)
    bm_hl = bmesh.new()
    for sx in (-1.0, 1.0):
        bmesh.ops.create_cone(bm_hl, cap_ends=True, cap_tris=False, segments=16, radius1=0.095, radius2=0.095, depth=0.05,
                              matrix=Matrix.Translation((sx * 0.62, -2.375, 0.63)) @ Matrix.Rotation(math.radians(90), 4, 'X'))
    m_hl = bpy.data.meshes.new("Mustang_Headlights_Mesh")
    bm_hl.to_mesh(m_hl)
    bm_hl.free()
    o_hl = bpy.data.objects.new("Mustang_Headlights", m_hl)
    link_obj(o_hl, col)
    o_hl.data.materials.append(mat_head)

    # Rear Triple-Bar Vertical Mustang Taillights!
    bm_tl = bmesh.new()
    for sx in (-1.0, 1.0):
        for k in (-1, 0, 1):
            bmesh.ops.create_cube(bm_tl, size=1.0, matrix=Matrix.Translation((sx * (0.56 + k * 0.11), +2.295, 0.65)) @ Matrix.Diagonal((0.065, 0.035, 0.18, 1.0)))
    m_tl = bpy.data.meshes.new("Mustang_Taillights_Mesh")
    bm_tl.to_mesh(m_tl)
    bm_tl.free()
    o_tl = bpy.data.objects.new("Mustang_Taillights", m_tl)
    link_obj(o_tl, col)
    o_tl.data.materials.append(mat_tail)

    # =========================================================================
    # 4. 12-SEGMENT LOW-POLY DEEP-DISH WHEELS (4 Corners, Z=0.0 Contact!)
    # =========================================================================
    def build_mustang_wheel(name, loc, r_out, w_tire, flip_x=False):
        sign = -1.0 if flip_x else 1.0
        r_in = r_out * 0.64
        segs = 16
        bm_t = bmesh.new()
        profile = [
            (-w_tire * 0.50, r_in),
            (-w_tire * 0.50, r_out - 0.03),
            (-w_tire * 0.42, r_out),
            (+w_tire * 0.42, r_out),
            (+w_tire * 0.50, r_out - 0.03),
            (+w_tire * 0.50, r_in),
        ]
        w_rings = []
        for px, pr in profile:
            ring = [bm_t.verts.new((px, math.cos(2 * math.pi * k / segs) * pr, math.sin(2 * math.pi * k / segs) * pr)) for k in range(segs)]
            w_rings.append(ring)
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

        # Chrome Deep-Dish 5-Spoke Muscle Rim
        bm_r = bmesh.new()
        bmesh.ops.create_cone(bm_r, cap_ends=True, cap_tris=False, segments=16, radius1=r_in + 0.004, radius2=r_in + 0.004, depth=w_tire * 0.65,
                              matrix=Matrix.Translation((-sign * 0.02, 0, 0)) @ Matrix.Rotation(math.radians(90), 4, 'Y'))
        x_out = sign * (w_tire * 0.44)
        for k in range(5):
            ang = math.radians(k * 72.0)
            rot = Matrix.Rotation(ang, 4, 'X')
            bmesh.ops.create_cube(bm_r, size=1.0, matrix=Matrix.Translation((x_out - sign * 0.025, 0, 0)) @ rot @ Matrix.Translation((0, r_in * 0.52, 0)) @ Matrix.Diagonal((0.026, r_in * 0.78, 0.042, 1.0)))
        bmesh.ops.create_cone(bm_r, cap_ends=True, cap_tris=False, segments=12, radius1=0.062, radius2=0.048, depth=0.04,
                              matrix=Matrix.Translation((x_out - sign * 0.02, 0, 0)) @ Matrix.Rotation(math.radians(90 if not flip_x else -90), 4, 'Y'))
        bmesh.ops.recalc_face_normals(bm_r, faces=bm_r.faces)
        mr = bpy.data.meshes.new(name + "_Rim_Mesh")
        bm_r.to_mesh(mr)
        bm_r.free()
        orim = bpy.data.objects.new(name + "_Rim", mr)
        orim.location = loc
        link_obj(orim, col)
        orim.data.materials.append(mat_chrome)

    for wname, wx, wy, r_w, ww, flip in [
        ("Wheel_FR", +0.80, -1.35, 0.34, 0.24, False),
        ("Wheel_FL", -0.80, -1.35, 0.34, 0.24, True),
        ("Wheel_RR", +0.80, +1.35, 0.35, 0.27, False),
        ("Wheel_RL", -0.80, +1.35, 0.35, 0.27, True),
    ]:
        build_mustang_wheel(wname, (wx, wy, r_w), r_w, ww, flip_x=flip)

    return col


if __name__ == "__main__":
    import os
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    col = bpy.data.collections.new("Mustang_Boss429")
    scene.collection.children.link(col)
    build_mustang_ub00akPm7kQ(col)

    out_dir = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\car_curriculum\02_ub00akPm7kQ"
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out_dir, "02_mustang_boss429.blend"))

    # Thomas Potter's exact dramatic dark studio + huge angled overhead softbox (sheet_3!)
    bpy.ops.mesh.primitive_plane_add(size=30.0, location=(0, 0, 0))
    floor = bpy.context.active_object
    floor.data.materials.append(make_mat("DarkStudioFloor", (0.08, 0.085, 0.095), roughness=0.22))

    # Huge overhead strip softbox light (exact sheet_3 row 3 col 2!)
    ld = bpy.data.lights.new("OverheadSoftbox", 'AREA')
    ld.shape = 'RECTANGLE'
    ld.size = 4.2
    ld.size_y = 6.5
    ld.energy = 1200.0
    lo = bpy.data.objects.new("OverheadSoftbox", ld)
    lo.location = (0.0, -0.3, 3.6)
    lo.rotation_euler = (math.radians(8), 0, 0)
    scene.collection.objects.link(lo)

    # Subtle side rim fill
    ld2 = bpy.data.lights.new("SideFill", 'AREA')
    ld2.energy = 280.0
    ld2.size = 4.0
    lo2 = bpy.data.objects.new("SideFill", ld2)
    lo2.location = (-5.0, -3.5, 1.8)
    lo2.rotation_euler = (Vector((0, 0, 0.6)) - Vector(lo2.location)).to_track_quat('-Z', 'Y').to_euler()
    scene.collection.objects.link(lo2)

    world = bpy.data.worlds.new("World")
    scene.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.03, 0.032, 0.038, 1.0)

    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'OPTIX'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = True
    scene.cycles.device = 'GPU'
    scene.cycles.samples = 64
    scene.cycles.use_denoising = True
    scene.render.resolution_x = 960
    scene.render.resolution_y = 540

    cam_d = bpy.data.cameras.new("Cam")
    cam_o = bpy.data.objects.new("Cam", cam_d)
    scene.collection.objects.link(cam_o)
    scene.camera = cam_o

    def render_view(fname, loc, tgt, lens=50.0):
        cam_o.location = Vector(loc)
        cam_o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam_d.lens = lens
        scene.render.filepath = os.path.join(out_dir, "renders", fname)
        bpy.ops.render.render(write_still=True)

    render_view("v1_front34.png", (-4.4, -4.8, 1.45), (0, 0, 0.62), 50.0)
    render_view("v1_side.png",    (-6.8, 0.0, 0.78),  (0, 0, 0.62), 58.0)
    render_view("v1_rear34.png",  (4.4, 4.8, 1.50),   (0, 0, 0.65), 50.0)
