# Ferrari 308 GTS (1975), full car on top of the measured body from build_308.py.
# Same target as the finished car in the Seven gray Cubes video: yellow paint, glass,
# black bumpers + rub strips, 4 round tail lights, louvred vents, panel gaps,
# mirrors, 5-spoke star wheels. Details are placed by ray-casting onto the
# subdivided body so they sit on the real surface instead of floating.

import bpy, bmesh, math, os, sys, importlib.util
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("body308", os.path.join(HERE, "build_308.py"))
body308 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(body308)

REN = os.path.join(HERE, "renders_full")
AX_Y, AX_Z = body308.AXLE_Y, body308.AXLE_Z
TRACK_X = 0.735

PAINT, GLASS, BLACK = 0, 1, 2


# ---------- materials ----------

def mat(name, color, rough=0.5, metal=0.0, coat=0.0, emit=None, emit_str=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat and "Coat Weight" in b.inputs:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.03
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = emit_str
    m.diffuse_color = (*color, 1)
    return m


def make_materials():
    return dict(
        paint=mat("Paint_Yellow", (0.98, 0.50, 0.0), rough=0.32, coat=0.6),
        glass=mat("Glass_Tint", (0.005, 0.007, 0.01), rough=0.06),
        black=mat("Trim_Black", (0.018, 0.018, 0.02), rough=0.55),
        satin=mat("Vent_Black", (0.035, 0.035, 0.04), rough=0.35),
        rubber=mat("Tyre_Rubber", (0.022, 0.022, 0.024), rough=0.88),
        chrome=mat("Chrome", (0.9, 0.9, 0.92), rough=0.12, metal=1.0),
        alloy=mat("Rim_Alloy", (0.72, 0.72, 0.74), rough=0.28, metal=1.0),
        dark=mat("Rim_Dark", (0.012, 0.012, 0.014), rough=0.6),
        red=mat("Light_Red", (0.55, 0.02, 0.015), rough=0.15, emit=(1.0, 0.05, 0.02), emit_str=0.6),
        amber=mat("Light_Amber", (0.9, 0.38, 0.02), rough=0.15, emit=(1.0, 0.45, 0.05), emit_str=0.4),
        clear=mat("Light_Clear", (0.8, 0.8, 0.82), rough=0.05, metal=0.3),
        plate=mat("Plate_White", (0.85, 0.85, 0.83), rough=0.6),
        floor=mat("Studio_Floor", (0.82, 0.82, 0.83), rough=0.45),
    )


# ---------- body with glass / trim zones ----------

def zone(y, j):
    # j = face between loop points j and j+1 (0 sill ... 7 centre line)
    if -0.79 < y < -0.20 and j in (5, 6):
        return GLASS                      # windscreen
    if -0.70 < y < 0.46 and j == 4:
        return GLASS                      # door glass
    if 0.50 < y < 0.60 and j == 6:
        return GLASS                      # vertical rear window between the sails
    if 0.46 < y < 0.92 and j == 4:
        return BLACK                      # louvred quarter panel behind the door glass
    return PAINT


def make_body(M):
    ob = body308.build(4, mat_fn=zone)
    ob.name = "F308_Body"
    for m in (M["paint"], M["glass"], M["black"]):
        ob.data.materials.append(m)
    ob.color = (1, 1, 1, 1)
    return ob


# ---------- ray-cast helpers ----------

class Surface:
    def __init__(self, ob):
        self.ob = ob
        self.dg = bpy.context.evaluated_depsgraph_get()

    def hit(self, origin, direction):
        ok, loc, nor, _ = self.ob.evaluated_get(self.dg).ray_cast(Vector(origin), Vector(direction), depsgraph=self.dg)
        return (loc, nor) if ok else (None, None)


def plane_point(view, u, v, far=6.0):
    # origin + direction for each projection plane
    if view == "top":
        return (u, v, far), (0, 0, -1)
    if view == "side":          # u = y, v = z, from +x
        return (far, u, v), (-1, 0, 0)
    if view == "back":          # u = x, v = z, from +y
        return (u, far, v), (0, -1, 0)
    if view == "front":         # u = x, v = z, from -y
        return (u, -far, v), (0, 1, 0)


def decal(S, name, view, u0, u1, v0, v1, material, nu=6, nv=6, off=0.004, mirror=True, thick=0.0):
    """Grid patch shrink-wrapped onto the body along the view direction."""
    bm = bmesh.new()
    grid = []
    for a in range(nu + 1):
        row = []
        for b in range(nv + 1):
            u = u0 + (u1 - u0) * a / nu
            v = v0 + (v1 - v0) * b / nv
            o, d = plane_point(view, u, v)
            loc, nor = S.hit(o, d)
            if loc is None:
                row.append(None)
                continue
            row.append(bm.verts.new(loc + nor * off))
        grid.append(row)
    for a in range(nu):
        for b in range(nv):
            q = (grid[a][b], grid[a + 1][b], grid[a + 1][b + 1], grid[a][b + 1])
            if all(q):
                try:
                    bm.faces.new(q)
                except ValueError:
                    pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.append(material)
    for p in me.polygons:
        p.use_smooth = True
    if thick:
        s = ob.modifiers.new("Solidify", 'SOLIDIFY')
        s.thickness = thick
        s.offset = 1.0
    if mirror:
        m = ob.modifiers.new("Mirror", 'MIRROR')
        m.use_axis[0] = True
    return ob


def louvres(S, name, view, u0, u1, v0, v1, count, M, along="u"):
    # dark vent base + raised slats, like the 308's hood and engine-lid grilles
    decal(S, name + "_base", view, u0, u1, v0, v1, M["satin"], nu=4, nv=4, off=0.003)
    for k in range(count):
        t0 = k / count + 0.15 / count
        t1 = (k + 1) / count - 0.15 / count
        if along == "u":
            a0, a1 = u0 + (u1 - u0) * t0, u0 + (u1 - u0) * t1
            decal(S, f"{name}_slat{k}", view, a0, a1, v0 + 0.01, v1 - 0.01, M["black"], nu=1, nv=4, off=0.007)
        else:
            a0, a1 = v0 + (v1 - v0) * t0, v0 + (v1 - v0) * t1
            decal(S, f"{name}_slat{k}", view, u0 + 0.01, u1 - 0.01, a0, a1, M["black"], nu=4, nv=1, off=0.007)


def seam(S, name, view, pts, M, width=0.006):
    # panel gap: thin dark strip following a polyline on the surface
    for i in range(len(pts) - 1):
        (ua, va), (ub, vb) = pts[i], pts[i + 1]
        if abs(ua - ub) > abs(va - vb):
            decal(S, f"{name}{i}", view, min(ua, ub), max(ua, ub), (va + vb) / 2 - width / 2,
                  (va + vb) / 2 + width / 2, M["black"], nu=8, nv=1, off=0.0025)
        else:
            decal(S, f"{name}{i}", view, (ua + ub) / 2 - width / 2, (ua + ub) / 2 + width / 2,
                  min(va, vb), max(va, vb), M["black"], nu=1, nv=8, off=0.0025)


# ---------- solid parts ----------

def curve_bar(name, pts, radius, material, mirror=False):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = radius
    cu.bevel_resolution = 3
    cu.use_fill_caps = True
    sp = cu.splines.new('POLY')
    sp.points.add(len(pts) - 1)
    for p, c in zip(sp.points, pts):
        p.co = (*c, 1)
    sp2 = cu.splines.new('NURBS') if False else None
    ob = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(ob)
    cu.materials.append(material)
    if mirror:
        m = ob.modifiers.new("Mirror", 'MIRROR') if hasattr(ob, "modifiers") else None
    return ob


def smooth_curve_bar(name, pts, radius, material, scale_z=1.0):
    cu = bpy.data.curves.new(name, 'CURVE')
    cu.dimensions = '3D'
    cu.bevel_depth = radius
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new('BEZIER')
    sp.bezier_points.add(len(pts) - 1)
    for bp, c in zip(sp.bezier_points, pts):
        bp.co = c
        bp.handle_left_type = bp.handle_right_type = 'AUTO'
    ob = bpy.data.objects.new(name, cu)
    bpy.context.scene.collection.objects.link(ob)
    ob.scale = (1, 1, 1)
    cu.materials.append(material)
    if scale_z != 1.0:
        # flatten the round section into a bumper blade
        cu.bevel_mode = 'ROUND'
    return ob


def add(prim, name, material, **kw):
    getattr(bpy.ops.mesh, prim)(**kw)
    o = bpy.context.active_object
    o.name = name
    o.data.materials.append(material)
    return o


def shade_smooth(o, angle=35):
    for p in o.data.polygons:
        p.use_smooth = True
    if hasattr(o.data, "set_sharp_from_angle"):
        o.data.set_sharp_from_angle(angle=math.radians(angle))


# ---------- the details ----------

def bumpers(S, M):
    # front: blade wrapping the nose at the bumper line
    fz = 0.465
    pts = []
    for x in (-0.80, -0.74, -0.62, -0.40, 0.0, 0.40, 0.62, 0.74, 0.80):
        y = -1.95 if abs(x) >= 0.74 else None
        loc, _ = S.hit((x, -6, fz), (0, 1, 0))
        if abs(x) >= 0.74:
            loc2, _ = S.hit((math.copysign(6, x), -1.98 if abs(x) < 0.79 else -1.90, fz), (-math.copysign(1, x), 0, 0))
            loc = loc2 or loc
        if loc is not None:
            pts.append((loc.x, loc.y - 0.012, fz))
    b = smooth_curve_bar("Bumper_Front", pts, 0.032, M["black"])
    b.scale = (1.0, 1.0, 0.9)
    # rear: same blade round the tail
    rz = 0.45
    pts = []
    for x in (-0.76, -0.70, -0.55, -0.30, 0.0, 0.30, 0.55, 0.70, 0.76):
        if abs(x) >= 0.70:
            loc, _ = S.hit((math.copysign(6, x), 1.90 if abs(x) > 0.72 else 1.97, rz), (-math.copysign(1, x), 0, 0))
        else:
            loc, _ = S.hit((x, 6, rz), (0, -1, 0))
        if loc is not None:
            pts.append((loc.x, loc.y + 0.012, rz))
    smooth_curve_bar("Bumper_Rear", pts, 0.03, M["black"])


def rub_strips(S, M):
    z = 0.455
    for y0, y1 in ((-2.02, -1.60), (-0.74, 0.76), (1.58, 1.94)):
        pts = []
        n = max(2, int((y1 - y0) / 0.12))
        for i in range(n + 1):
            y = y0 + (y1 - y0) * i / n
            loc, _ = S.hit((6, y, z), (-1, 0, 0))
            if loc is not None:
                pts.append((loc.x + 0.004, y, z))
        for side in (1, -1):
            smooth_curve_bar(f"RubStrip_{y0:.1f}_{side}", [(p[0] * side, p[1], p[2]) for p in pts], 0.011, M["black"])


def front_end(S, M):
    # grille slot under the bumper and the indicator / parking lights in it
    decal(S, "Grille", "front", -0.56, 0.56, 0.30, 0.42, M["satin"], nu=10, nv=2, off=0.003, mirror=False)
    for k in range(5):
        z = 0.315 + k * 0.022
        decal(S, f"GrilleBar{k}", "front", -0.55, 0.55, z, z + 0.006, M["black"], nu=10, nv=1, off=0.006, mirror=False)
    decal(S, "Indicator", "front", 0.58, 0.72, 0.39, 0.43, M["amber"], nu=3, nv=1, off=0.006)
    decal(S, "Parklight", "front", 0.42, 0.54, 0.395, 0.425, M["clear"], nu=3, nv=1, off=0.006)
    # closed pop-up headlight lids: body coloured, just the gaps round them
    for side in (1,):
        x0, x1, y0, y1 = 0.30, 0.66, -1.98, -1.66
        seam(S, "PopUpGap", "top", [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], M)
    # front lid outline + the black radiator exit vent
    seam(S, "FrontLid", "top", [(-0.25, -2.06), (0.25, -2.06)], M)
    seam(S, "FrontLidSide", "top", [(0.27, -2.05), (0.27, -0.92)], M)
    seam(S, "FrontLidBack", "top", [(-0.27, -0.92), (0.27, -0.92)], M)
    louvres(S, "HoodVent", "top", -0.20, 0.20, -1.86, -1.62, 6, M, along="v")
    decal(S, "SideMarkerF", "side", -1.92, -1.82, 0.54, 0.575, M["amber"], nu=2, nv=1, off=0.005)


def rear_end(S, M):
    # black tail panel with the four round lights and the plate
    decal(S, "TailPanel", "back", -0.70, 0.70, 0.56, 0.76, M["black"], nu=12, nv=3, off=0.003, mirror=False)
    for x in (0.27, 0.53):
        loc, nor = S.hit((x, 6, 0.66), (0, -1, 0))
        y = loc.y + 0.012
        for sx in (1, -1):
            lamp = add("primitive_cylinder_add", "TailLight", M["red"], vertices=32, radius=0.078, depth=0.03,
                       location=(x * sx, y, 0.66), rotation=(math.radians(90), 0, 0))
            shade_smooth(lamp)
            ring = add("primitive_torus_add", "TailRing", M["chrome"], major_radius=0.08, minor_radius=0.008,
                       location=(x * sx, y + 0.012, 0.66), rotation=(math.radians(90), 0, 0))
            shade_smooth(ring)
    decal(S, "Plate", "back", -0.24, 0.24, 0.33, 0.44, M["plate"], nu=4, nv=1, off=0.006, mirror=False)
    decal(S, "SideMarkerR", "side", 1.82, 1.92, 0.54, 0.575, M["red"], nu=2, nv=1, off=0.005)
    # quad pipes poking out under the rear valance
    for x in (0.20, 0.33):
        for sx in (1, -1):
            p = add("primitive_cylinder_add", "Exhaust", M["chrome"], vertices=24, radius=0.034, depth=0.14,
                    location=(x * sx, 2.02, 0.255), rotation=(math.radians(90), 0, 0))
            shade_smooth(p)
            hole = add("primitive_cylinder_add", "ExhaustHole", M["black"], vertices=24, radius=0.026, depth=0.01,
                       location=(x * sx, 2.09, 0.255), rotation=(math.radians(90), 0, 0))
    # engine lid louvres either side, and the lid gap
    louvres(S, "EngineVent", "top", 0.24, 0.47, 0.70, 1.24, 9, M, along="v")
    seam(S, "EngineLid", "top", [(0.48, 0.66), (0.48, 1.90)], M)
    seam(S, "EngineLidBack", "top", [(-0.48, 1.90), (0.48, 1.90)], M)


def doors_and_side(S, M):
    # door shut lines, as on the blueprint
    seam(S, "DoorFront", "side", [(-0.62, 0.25), (-0.62, 0.74)], M)
    seam(S, "DoorBottom", "side", [(-0.62, 0.25), (0.30, 0.25)], M)
    seam(S, "DoorRear", "side", [(0.42, 0.40), (0.42, 0.84)], M)
    seam(S, "DoorRearLow", "side", [(0.30, 0.25), (0.42, 0.40)], M)
    decal(S, "DoorHandle", "side", 0.30, 0.40, 0.745, 0.765, M["black"], nu=2, nv=1, off=0.006)
    # the dark mouth at the back of the side scoop
    decal(S, "ScoopIntake", "side", 0.56, 0.71, 0.60, 0.69, M["black"], nu=3, nv=3, off=0.002)
    # mirrors on the door corner
    for sx in (1, -1):
        # bullet mirror sitting low on a short foot, the way the 308's do
        foot, _ = S.hit((6 * sx, -0.50, 0.80), (-sx, 0, 0))
        fx = foot.x if foot is not None else 0.87 * sx
        stalk = add("primitive_cylinder_add", "MirrorStalk", M["black"], vertices=12, radius=0.014, depth=0.07,
                    location=(fx + 0.025 * sx, -0.50, 0.825), rotation=(0, math.radians(70 * sx), 0))
        head = add("primitive_uv_sphere_add", "MirrorHead", M["black"], segments=24, ring_count=12, radius=0.06,
                   location=(fx + 0.065 * sx, -0.50, 0.85))
        head.scale = (0.5, 1.15, 0.55)
        shade_smooth(head)
    # wipers lying on the windscreen base
    for x in (-0.05, 0.42):
        loc, _ = S.hit((x, -6, 0.80), (0, 1, 0))
        if loc is None:
            continue
        w = add("primitive_cube_add", "Wiper", M["black"], size=1, location=(x - 0.2, loc.y + 0.01, 0.815))
        w.scale = (0.42, 0.012, 0.008)
        w.rotation_euler = (math.radians(32), 0, math.radians(4))


def wheel(M, sx, sy):
    x = TRACK_X * sx
    y = AX_Y * sy
    rot = (0, math.radians(90), 0)
    tyre = add("primitive_torus_add", "Tyre", M["rubber"], major_radius=0.236, minor_radius=0.084,
               major_segments=48, minor_segments=16, location=(x, y, AX_Z), rotation=rot)
    tyre.scale = (1, 1, 1.25)
    shade_smooth(tyre, 60)
    face = x + 0.075 * sx
    disc = add("primitive_cylinder_add", "RimBack", M["dark"], vertices=40, radius=0.19, depth=0.02,
               location=(face - 0.03 * sx, y, AX_Z), rotation=rot)
    lip = add("primitive_torus_add", "RimLip", M["alloy"], major_radius=0.182, minor_radius=0.016,
              major_segments=48, minor_segments=10, location=(face, y, AX_Z), rotation=rot)
    shade_smooth(lip, 60)
    for k in range(5):
        a = math.radians(90 + k * 72)
        r_mid = 0.105
        s = add("primitive_cube_add", "Spoke", M["alloy"], size=1,
                location=(face - 0.004 * sx, y + r_mid * math.cos(a), AX_Z + r_mid * math.sin(a)))
        s.scale = (0.03, 0.15, 0.05)
        s.rotation_euler = (a - math.radians(90), 0, 0)
        bev = s.modifiers.new("Bevel", 'BEVEL')
        bev.width = 0.008
        bev.segments = 2
    hub = add("primitive_cylinder_add", "HubCap", M["alloy"], vertices=24, radius=0.05, depth=0.05,
              location=(face, y, AX_Z), rotation=rot)
    shade_smooth(hub)
    for k in range(5):
        a = math.radians(126 + k * 72)
        add("primitive_cylinder_add", "Nut", M["chrome"], vertices=8, radius=0.009, depth=0.02,
            location=(face + 0.012 * sx, y + 0.07 * math.cos(a), AX_Z + 0.07 * math.sin(a)), rotation=rot)
    # arch liner so you see black inside the wheel well, not the other side of the car
    liner = add("primitive_cylinder_add", "ArchLiner", M["black"], vertices=40, radius=0.385, depth=0.26,
                location=(0.66 * sx, y, AX_Z), rotation=rot)
    # keep only the top half so it never pokes out under the sills
    bm = bmesh.new()
    bm.from_mesh(liner.data)
    low = [v for v in bm.verts if (liner.matrix_world @ v.co).z < AX_Z + 0.02]
    bmesh.ops.delete(bm, geom=low, context='VERTS')
    bm.to_mesh(liner.data)
    bm.free()


def underbody(M):
    u = add("primitive_plane_add", "Underbody", M["black"], size=1, location=(0, -0.08, 0.19))
    u.scale = (1.66, 4.05, 1)


# ---------- studio ----------

def studio(M):
    sc = bpy.context.scene
    try:
        sc.render.engine = 'BLENDER_EEVEE'
    except TypeError:
        sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.render.resolution_x, sc.render.resolution_y = 1600, 900
    ee = sc.eevee
    for attr, val in (("use_raytracing", True), ("taa_render_samples", 64), ("use_shadows", True)):
        if hasattr(ee, attr):
            setattr(ee, attr, val)
    sc.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
    w = sc.world or bpy.data.worlds.new("W")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.85, 0.86, 0.88, 1)
    bg.inputs[1].default_value = 0.55
    fl = add("primitive_plane_add", "Floor", M["floor"], size=60, location=(0, 0, 0))
    # cyc wall behind so it reads like the video's white room
    for name, loc, rot, size, power in (
        ("Key", (2.5, -3.0, 4.5), (math.radians(40), 0, math.radians(35)), 4.0, 900),
        ("Fill", (-4.5, -1.0, 2.5), (math.radians(65), 0, math.radians(-75)), 5.0, 350),
        ("Rim", (0.0, 5.0, 3.5), (math.radians(-45), 0, 0), 5.0, 500),
        ("Top", (0.0, 0.0, 6.0), (0, 0, 0), 6.0, 600),
    ):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.size = size
        ld.energy = power
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        lo.rotation_euler = rot
        sc.collection.objects.link(lo)
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    return cam


def shoot(cam, tag):
    sc = bpy.context.scene
    views = {
        "front34": ((4.3, -5.6, 1.55), (0, -0.25, 0.5), 50),
        "rear34": ((-4.1, 5.4, 1.7), (0, 0.2, 0.55), 50),
        "side": ((8.5, 0.0, 0.75), (0, 0.0, 0.55), 55),
        "front": ((0.0, -8.0, 0.9), (0, 0, 0.55), 70),
        "top34": ((3.2, -3.6, 4.4), (0, 0.0, 0.5), 40),
    }
    os.makedirs(REN, exist_ok=True)
    for name, (loc, tgt, lens) in views.items():
        cam.location = loc
        cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam.data.type = 'PERSP'
        cam.data.lens = lens
        sc.render.filepath = os.path.join(REN, f"{tag}_{name}.png")
        bpy.ops.render.render(write_still=True)


def main():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    M = make_materials()
    body = make_body(M)
    bpy.context.view_layer.update()
    S = Surface(body)
    bumpers(S, M)
    rub_strips(S, M)
    front_end(S, M)
    rear_end(S, M)
    doors_and_side(S, M)
    for sx in (1, -1):
        for sy in (1, -1):
            wheel(M, sx, sy)
    pass
    cam = studio(M)
    shoot(cam, "full")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "T06_ferrari308_full.blend"))
    print("DONE objects:", len(bpy.data.objects))


if __name__ == "__main__":
    main()
