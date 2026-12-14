import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix, Euler

BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_city_bus"
TEX_DIR = os.path.join(BASE_DIR, "textures")
OUT_BLEND = os.path.join(BASE_DIR, "stylized_city_bus.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_city_bus.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v1.png")


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def get_col(name):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    c = bpy.data.collections.new(name)
    bpy.context.scene.collection.children.link(c)
    return c


def link(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def load_img(fname):
    return bpy.data.images.load(os.path.join(TEX_DIR, fname), check_existing=True)


def shade_smooth_auto(obj, angle_deg=35.0):
    mesh = obj.data
    if not hasattr(mesh, "polygons"):
        return
    for p in mesh.polygons:
        p.use_smooth = True


# -------------------------------------------------------------------------
# STYLIZED MATERIALS (Glossy Vehicle Paint + AO Crevice Shading!)
# -------------------------------------------------------------------------
MAT_CACHE = {}


def make_mat(name, color=(0.8, 0.8, 0.8), roughness=0.5, metallic=0.0, coat=0.0,
             tex_file=None, ao_strength=0.42, ao_dist=0.8, emission_color=None,
             emission_strength=0.0, use_uv=False, alpha=1.0, use_tex_alpha=False):
    if name in MAT_CACHE:
        return MAT_CACHE[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes, links = nt.nodes, nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (640, 0)
    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (300, 0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if coat > 0.0 and "Coat Weight" in bsdf.inputs:
        bsdf.inputs["Coat Weight"].default_value = coat
        bsdf.inputs["Coat Roughness"].default_value = 0.08
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        bsdf.inputs["IOR"].default_value = 1.48

    if emission_color is not None and emission_strength > 0.0:
        bsdf.inputs["Emission Color"].default_value = (*emission_color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength

    if tex_file:
        tex = nodes.new("ShaderNodeTexImage")
        tex.location = (-360, 180)
        tex.image = load_img(tex_file)
        tex.extension = 'CLIP' if use_uv else 'REPEAT'
        base_sock = tex.outputs["Color"]
        if use_tex_alpha:
            links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
        if emission_strength > 0.0 and emission_color is None:
            links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = emission_strength
    else:
        rgb = nodes.new("ShaderNodeRGB")
        rgb.location = (-260, 180)
        rgb.outputs["Color"].default_value = (*color, 1.0)
        base_sock = rgb.outputs["Color"]

    if ao_strength > 0.0:
        ao = nodes.new("ShaderNodeAmbientOcclusion")
        ao.location = (-360, -140)
        ao.samples = 10
        ao.inputs["Distance"].default_value = ao_dist
        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.location = (-160, -140)
        ramp.color_ramp.elements[0].position = 0.12
        ramp.color_ramp.elements[0].color = (0.22, 0.25, 0.32, 1.0)
        ramp.color_ramp.elements[1].position = 0.88
        ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
        links.new(ao.outputs["AO"], ramp.inputs["Fac"])
        mix_ao = nodes.new("ShaderNodeMix")
        mix_ao.data_type = 'RGBA'
        mix_ao.blend_type = 'MULTIPLY'
        mix_ao.location = (80, 100)
        mix_ao.inputs["Factor"].default_value = ao_strength
        links.new(base_sock, mix_ao.inputs[6])
        links.new(ramp.outputs["Color"], mix_ao.inputs[7])
        links.new(mix_ao.outputs[2], bsdf.inputs["Base Color"])
    else:
        links.new(base_sock, bsdf.inputs["Base Color"])

    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    MAT_CACHE[name] = mat
    return mat


def init_materials():
    m = {}
    # Stylized glossy transit bus paints (clearcoat makes rounded forms gleam!)
    m["bus_cream"] = make_mat("Bus_Cream", color=(0.90, 0.88, 0.82), roughness=0.26, coat=0.55, ao_strength=0.40, ao_dist=0.7)
    m["bus_blue"] = make_mat("Bus_TransitBlue", color=(0.05, 0.24, 0.54), roughness=0.24, coat=0.60, ao_strength=0.42, ao_dist=0.7)
    m["bus_coral"] = make_mat("Bus_CoralStripe", color=(0.82, 0.20, 0.12), roughness=0.28, coat=0.45, ao_strength=0.30)
    m["bus_amber"] = make_mat("Bus_AmberStripe", color=(0.92, 0.62, 0.08), roughness=0.28, coat=0.45, ao_strength=0.25)
    m["dark_trim"] = make_mat("Bus_DarkTrim", color=(0.06, 0.07, 0.09), roughness=0.42, metallic=0.25, ao_strength=0.30)
    m["rubber"] = make_mat("Tire_Rubber", color=(0.035, 0.038, 0.042), roughness=0.76, ao_strength=0.35)
    m["chrome"] = make_mat("Chrome_Rim", color=(0.78, 0.80, 0.84), roughness=0.18, metallic=0.88, ao_strength=0.25)
    m["bus_glass"] = make_mat("Bus_Glass", color=(0.14, 0.26, 0.34), roughness=0.05, metallic=0.10, coat=0.8, ao_strength=0.0, alpha=0.28)
    m["shelter_glass"] = make_mat("Shelter_Glass", color=(0.68, 0.86, 0.94), roughness=0.06, ao_strength=0.0, alpha=0.24)
    m["headlight"] = make_mat("Headlight_Glow", color=(1.0, 0.96, 0.84), roughness=0.1, ao_strength=0.0, emission_color=(1.0, 0.94, 0.76), emission_strength=6.5)
    m["turn_amber"] = make_mat("Turn_Amber", color=(1.0, 0.58, 0.08), roughness=0.2, ao_strength=0.0, emission_color=(1.0, 0.56, 0.06), emission_strength=3.5)
    m["taillight"] = make_mat("Taillight_Red", color=(0.95, 0.08, 0.06), roughness=0.2, ao_strength=0.0, emission_color=(1.0, 0.10, 0.06), emission_strength=4.5)
    m["cabin_led"] = make_mat("Cabin_LED", color=(1.0, 0.90, 0.66), roughness=0.3, ao_strength=0.0, emission_color=(1.0, 0.86, 0.56), emission_strength=3.8)
    m["seat_blue"] = make_mat("Seat_Blue", color=(0.10, 0.30, 0.58), roughness=0.72, ao_strength=0.35)
    m["pole_yellow"] = make_mat("Handrail_Yellow", color=(0.94, 0.72, 0.08), roughness=0.35, metallic=0.2, ao_strength=0.2)
    m["cabin_floor"] = make_mat("Cabin_Floor", color=(0.18, 0.20, 0.22), roughness=0.78, ao_strength=0.40)

    # Bus Stop & Street materials
    m["asphalt"] = make_mat("Asphalt_Road", color=(0.036, 0.040, 0.048), roughness=0.80, ao_strength=0.48, ao_dist=1.4)
    m["sidewalk"] = make_mat("Sidewalk_Concrete", color=(0.48, 0.48, 0.46), roughness=0.84, ao_strength=0.55, ao_dist=1.1)
    m["curb_yellow"] = make_mat("Curb_Yellow", color=(0.86, 0.62, 0.08), roughness=0.78, ao_strength=0.45)
    m["paint_white"] = make_mat("Paint_White", color=(0.82, 0.82, 0.80), roughness=0.80, ao_strength=0.20)
    m["shelter_steel"] = make_mat("Shelter_Steel", color=(0.14, 0.18, 0.22), roughness=0.36, metallic=0.65, ao_strength=0.38)
    m["shelter_roof"] = make_mat("Shelter_Roof", color=(0.76, 0.18, 0.12), roughness=0.38, coat=0.35, ao_strength=0.42)
    m["wood_bench"] = make_mat("Wood_Bench", color=(0.52, 0.30, 0.14), roughness=0.66, ao_strength=0.45)
    m["pot_terracotta"] = make_mat("Pot_Terracotta", color=(0.58, 0.26, 0.16), roughness=0.78, ao_strength=0.48)
    m["foliage_dark"] = make_mat("Foliage_Dark", color=(0.10, 0.34, 0.14), roughness=0.74, ao_strength=0.42)
    m["foliage_bright"] = make_mat("Foliage_Bright", color=(0.18, 0.46, 0.16), roughness=0.72, ao_strength=0.38)
    m["bark"] = make_mat("Tree_Bark", color=(0.28, 0.18, 0.11), roughness=0.88, ao_strength=0.45)
    m["grass"] = make_mat("Grass_Strip", color=(0.08, 0.26, 0.09), roughness=0.84, ao_strength=0.45)

    # Custom UV signage & LED textures
    m["led_dest"] = make_mat("LED_Destination", tex_file="led_destination.png", roughness=0.25, ao_strength=0.0, emission_strength=2.2, use_uv=True)
    m["plate"] = make_mat("License_Plate", tex_file="license_plate.png", roughness=0.40, ao_strength=0.12, use_uv=True)
    m["bus_stop_sign"] = make_mat("Bus_Stop_Sign", tex_file="bus_stop_sign.png", roughness=0.38, ao_strength=0.12, emission_strength=0.25, use_uv=True)
    m["route_map"] = make_mat("Route_Map", tex_file="shelter_route_map.png", roughness=0.32, ao_strength=0.05, emission_strength=1.35, use_uv=True)
    m["bus_only"] = make_mat("Road_Bus_Only", tex_file="road_bus_only.png", roughness=0.82, ao_strength=0.0, use_uv=True, use_tex_alpha=True)
    m["side_badge"] = make_mat("Bus_Side_Badge", tex_file="bus_side_badge.png", roughness=0.34, ao_strength=0.12, use_uv=True)
    return m


# -------------------------------------------------------------------------
# GEOMETRY HELPERS
# -------------------------------------------------------------------------
class Frame:
    def __init__(self, origin=(0, 0, 0), yaw_deg=0.0):
        self.mat = Matrix.Translation(Vector(origin)) @ Matrix.Rotation(math.radians(yaw_deg), 4, 'Z')

    def pt(self, x, y, z):
        return self.mat @ Vector((x, y, z))

    def box(self, name, x, y, z, sx, sy, sz, mat, col, bevel=0.0, segs=2, rot=(0, 0, 0), smooth=False):
        if sx <= 0.002 or sy <= 0.002 or sz <= 0.002:
            return None
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
        if bevel > 0.0:
            bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=segs, affect='EDGES', clamp_overlap=True)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        lm = Matrix.Translation((x, y, z)) @ Euler(rot, 'XYZ').to_matrix().to_4x4()
        obj.matrix_world = self.mat @ lm
        obj.data.materials.append(mat)
        if smooth:
            shade_smooth_auto(obj)
        link(obj, col)
        return obj

    def quad(self, name, x, y, z, w, h, mat, col, rot=(0, 0, 0)):
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        v0 = bm.verts.new((-w / 2, 0, -h / 2))
        v1 = bm.verts.new((w / 2, 0, -h / 2))
        v2 = bm.verts.new((w / 2, 0, h / 2))
        v3 = bm.verts.new((-w / 2, 0, h / 2))
        f = bm.faces.new((v0, v1, v2, v3))
        uv = bm.loops.layers.uv.new("UVMap")
        for lp, coord in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
            lp[uv].uv = coord
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        lm = Matrix.Translation((x, y, z)) @ Euler(rot, 'XYZ').to_matrix().to_4x4()
        obj.matrix_world = self.mat @ lm
        obj.data.materials.append(mat)
        link(obj, col)
        return obj

    def cyl(self, name, x, y, z, r1, r2, h, mat, col, segs=20, rot=(0, 0, 0), bevel=0.0, smooth=True):
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=h)
        if bevel > 0.0:
            cap_edges = [e for e in bm.edges if len(e.link_faces) == 2 and abs(e.verts[0].co.z - e.verts[1].co.z) < 0.001]
            if cap_edges:
                bmesh.ops.bevel(bm, geom=cap_edges, offset=bevel, segments=2, affect='EDGES', clamp_overlap=True)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        lm = Matrix.Translation((x, y, z)) @ Euler(rot, 'XYZ').to_matrix().to_4x4()
        obj.matrix_world = self.mat @ lm
        obj.data.materials.append(mat)
        if smooth:
            shade_smooth_auto(obj)
        link(obj, col)
        return obj


def add_extruded_profile(wf, name, pts_xz, y_min, y_max, mat, col, bevel=0.0):
    """Extrudes a 2D (x, z) polygon profile along Y from y_min to y_max (great for wheel-arch skirts & curved roofs!)."""
    mesh = bpy.data.meshes.new(name)
    bm = bmesh.new()
    v_front = [bm.verts.new((px, y_min, pz)) for (px, pz) in pts_xz]
    v_back = [bm.verts.new((px, y_max, pz)) for (px, pz) in pts_xz]
    bm.faces.new(v_front)
    bm.faces.new(list(reversed(v_back)))
    n = len(pts_xz)
    for i in range(n):
        ni = (i + 1) % n
        bm.faces.new((v_front[i], v_back[i], v_back[ni], v_front[ni]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if bevel > 0.0:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect='EDGES', clamp_overlap=True)
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.matrix_world = wf.mat
    obj.data.materials.append(mat)
    link(obj, col)
    return obj


# -------------------------------------------------------------------------
# 1. SCULPTED NON-BLOCKY STYLIZED CITY BUS (ROUTE 42 - DOWNTOWN)
# -------------------------------------------------------------------------
def build_stylized_city_bus(M, col):
    """Bus aligned along +X (front nose at x=+4.85, rear at x=-4.85), curb door on -Y side (facing bus stop!)."""
    wf = Frame((0.6, 0.95, 0.0), yaw_deg=0.0)

    AXLE_F = 2.65
    AXLE_R = -2.35
    ARCH_R = 0.56
    WHEEL_R = 0.46
    WHEEL_Z = 0.46
    HALF_W = 1.24  # Total width 2.48m

    # 1. CHASSIS UNDERBODY & CABIN FLOOR (recessed cleanly above ground clearance z=0.40)
    wf.box("Bus_Chassis", 0.0, 0.0, 0.44, 9.10, 1.92, 0.14, M["dark_trim"], col, bevel=0.02)
    wf.box("Bus_CabinFloor", 0.0, 0.0, 0.54, 9.20, 2.30, 0.08, M["cabin_floor"], col)

    # 2. SCULPTED LOWER SIDE SKIRTS WITH TRUE SEMI-CIRCULAR WHEEL ARCH CUTOUTS!
    # Build exact 2D (x, z) side skirt profile from rear (-4.75) -> rear arch -> mid -> front arch -> sloped nose (+4.82)!
    def make_skirt_profile():
        pts = [
            (-4.78, 0.44),
            (-4.85, 0.72),
            (-4.82, 1.44),  # Rear beltline
            (4.74, 1.44),   # Front beltline (raked back slightly from bumper!)
            (4.86, 0.88),   # Aerodynamic curved nose bulge!
            (4.76, 0.44),   # Lower front skirt
        ]
        # Walk backwards along bottom from front (+4.76) to rear (-4.78), carving 2 crisp circular wheel arches!
        for ax in (AXLE_F, AXLE_R):
            # 9-segment semi-circular arch from front edge (+ARCH_R) over top to rear edge (-ARCH_R)
            for i in range(10):
                ang = math.radians(i * 18.0)  # 0 to 180 deg
                px = ax + math.cos(ang) * ARCH_R
                pz = WHEEL_Z + math.sin(ang) * ARCH_R
                if pz < 0.44:
                    pz = 0.44
                pts.append((px, pz))
        return pts

    skirt_pts = make_skirt_profile()
    # Left (-Y, curb side) and Right (+Y, road side) sculpted lower transit-blue body panels!
    add_extruded_profile(wf, "Bus_Skirt_Curb", skirt_pts, -HALF_W, -HALF_W + 0.16, M["bus_blue"], col, bevel=0.025)
    add_extruded_profile(wf, "Bus_Skirt_Road", skirt_pts, HALF_W - 0.16, HALF_W, M["bus_blue"], col, bevel=0.025)

    # Recessed dark wheel-well inner arch housings + raised rubber fender flares!
    for side_y, sgn in [(-HALF_W, -1), (HALF_W, 1)]:
        for ax in (AXLE_F, AXLE_R):
            # Dark wheel-well backing cylinder
            wf.cyl("WheelWell", ax, side_y - sgn * 0.22, WHEEL_Z + 0.04, ARCH_R + 0.04, ARCH_R + 0.04, 0.42,
                   M["dark_trim"], col, segs=20, rot=(math.pi / 2, 0, 0), smooth=False)
            # Sculpted raised black rubber fender flare around arch!
            for i in range(9):
                a0 = math.radians(i * 20.0 + 10.0)
                fx = ax + math.cos(a0) * (ARCH_R + 0.04)
                fz = WHEEL_Z + math.sin(a0) * (ARCH_R + 0.04)
                wf.box("FenderFlare", fx, side_y + sgn * 0.02, fz, 0.22, 0.09, 0.08, M["dark_trim"], col,
                       bevel=0.015, rot=(0, -(a0 - math.pi / 2), 0))

    # 3. FRONT & REAR SCULPTED LOWER NOSE + WRAPAROUND BUMPERS + HEADLIGHTS + GRILLE!
    # Sloped/rounded front lower nose panel (matches skirt profile smoothly!)
    nose_pts = [
        (4.56, 0.44),
        (4.76, 0.44),
        (4.88, 0.88),
        (4.74, 1.44),
        (4.56, 1.44),
    ]
    add_extruded_profile(wf, "Bus_FrontNose", nose_pts, -HALF_W + 0.04, HALF_W - 0.04, M["bus_blue"], col, bevel=0.03)
    # Coral + Amber racing stripes wrapping cleanly around the beltline!
    wf.box("Stripe_Coral_L", 0.0, -HALF_W - 0.008, 1.32, 9.48, 0.02, 0.14, M["bus_coral"], col, bevel=0.006)
    wf.box("Stripe_Amber_L", 0.0, -HALF_W - 0.008, 1.20, 9.48, 0.02, 0.08, M["bus_amber"], col, bevel=0.004)
    wf.box("Stripe_Coral_R", 0.0, HALF_W + 0.008, 1.32, 9.48, 0.02, 0.14, M["bus_coral"], col, bevel=0.006)
    wf.box("Stripe_Amber_R", 0.0, HALF_W + 0.008, 1.20, 9.48, 0.02, 0.08, M["bus_amber"], col, bevel=0.004)
    wf.box("Stripe_Coral_F", 4.82, 0.0, 1.30, 0.06, 2.40, 0.14, M["bus_coral"], col, bevel=0.01)
    wf.box("Stripe_Amber_F", 4.84, 0.0, 1.18, 0.06, 2.42, 0.08, M["bus_amber"], col, bevel=0.008)

    # Side transit badges ("METRO 42")
    wf.quad("SideBadge_Curb", 0.2, -HALF_W - 0.015, 0.88, 1.45, 0.42, M["side_badge"], col)
    wf.quad("SideBadge_Road", 0.2, HALF_W + 0.015, 0.88, 1.45, 0.42, M["side_badge"], col, rot=(0, 0, math.pi))

    # Wraparound front & rear bumpers
    wf.box("Bumper_Front", 4.84, 0.0, 0.48, 0.30, 2.54, 0.26, M["dark_trim"], col, bevel=0.05)
    wf.box("Bumper_Rear", -4.84, 0.0, 0.48, 0.28, 2.54, 0.26, M["dark_trim"], col, bevel=0.05)
    # Front dark radiator grille + horizontal slats
    wf.box("Front_Grille", 4.87, 0.0, 0.84, 0.08, 1.12, 0.34, M["dark_trim"], col, bevel=0.02)
    for gz in (0.74, 0.84, 0.94):
        wf.box("Grille_Slat", 4.91, 0.0, gz, 0.03, 1.02, 0.03, M["chrome"], col)
    # Front license plate ("BUS-420")
    wf.quad("Front_Plate", 4.996, 0.0, 0.50, 0.52, 0.22, M["plate"], col, rot=(0, 0, math.pi / 2))

    # Recessed dual glowing headlights + amber turn signals!
    for hy in (-0.88, 0.88):
        wf.box("Headlight_Bezel", 4.86, hy, 0.86, 0.10, 0.44, 0.24, M["dark_trim"], col, bevel=0.02)
        wf.box("Headlight_Lens", 4.91, hy - (0.05 if hy > 0 else -0.05), 0.86, 0.04, 0.24, 0.16, M["headlight"], col, bevel=0.01)
        wf.box("Turn_Lens", 4.91, hy + (0.13 if hy > 0 else -0.13), 0.86, 0.04, 0.10, 0.16, M["turn_amber"], col, bevel=0.01)

    # Rear lower body + glowing red LED taillights
    wf.box("Bus_RearPanel", -4.76, 0.0, 1.65, 0.22, 2.38, 2.40, M["bus_cream"], col, bevel=0.04)
    wf.box("Bus_RearBlue", -4.78, 0.0, 0.92, 0.20, 2.42, 0.96, M["bus_blue"], col, bevel=0.03)
    for ty in (-0.96, 0.96):
        wf.box("Tail_Red", -4.89, ty, 0.96, 0.05, 0.22, 0.42, M["taillight"], col, bevel=0.015)
        wf.box("Tail_Amber", -4.89, ty, 1.24, 0.05, 0.22, 0.12, M["turn_amber"], col, bevel=0.01)

    # 4. TRUE PIERCED GREENHOUSE WITH TUMBLEHOME (TAPERED PILLARS + SLOPED WINDSHIELD!)
    # Cream upper beltline rail & roof header rail (tapered inward from y=±1.24 to y=±1.14!)
    wf.box("Belt_Cream_L", 0.0, -HALF_W + 0.07, 1.48, 9.46, 0.14, 0.12, M["bus_cream"], col, bevel=0.015)
    wf.box("Belt_Cream_R", 0.0, HALF_W - 0.07, 1.48, 9.46, 0.14, 0.12, M["bus_cream"], col, bevel=0.015)

    tumble_rad = math.radians(6.5)  # Authentic inward cabin taper!
    # Sloped front A-pillars (leaning back ~14 deg + inward tumblehome!)
    for sy, sgn in [(-1.18, -1), (1.18, 1)]:
        wf.box("A_Pillar", 4.58, sy, 2.16, 0.16, 0.13, 1.48, M["bus_cream"], col, bevel=0.02,
               rot=(sgn * tumble_rad, math.radians(-14.0), 0))

    # Evenly spaced side window pillars (leaving huge crisp unobstructed glass bays!)
    pillar_xs = [3.15, 1.65, 0.15, -1.35, -2.85, -4.55]
    for px in pillar_xs:
        for sy, sgn in [(-1.18, -1), (1.18, 1)]:
            wf.box("Side_Pillar", px, sy, 2.16, 0.15, 0.12, 1.36, M["bus_cream"], col, bevel=0.015,
                   rot=(sgn * tumble_rad, 0, 0))

    # Double-leaf curb-side folding glass transit doors (front entry x=+3.85, mid exit x=+0.90)
    for dx in (3.85, 0.90):
        wf.box("Door_Frame", dx, -HALF_W + 0.04, 1.65, 1.18, 0.08, 2.26, M["dark_trim"], col, bevel=0.01)
        wf.box("Door_Glass", dx, -HALF_W + 0.05, 1.72, 1.06, 0.03, 2.08, M["bus_glass"], col)
        wf.box("Door_SealMid", dx, -HALF_W + 0.02, 1.65, 0.05, 0.08, 2.22, M["dark_trim"], col)

    # Tinted transparent panoramic windshield & side windows (so lit cabin interior shines through!)
    wf.box("Windshield_Glass", 4.56, 0.0, 2.12, 0.04, 2.24, 1.32, M["bus_glass"], col, rot=(0, math.radians(-14.0), 0))
    wf.box("Side_Glass_L", -0.1, -1.16, 2.16, 8.95, 0.03, 1.24, M["bus_glass"], col, rot=(-tumble_rad, 0, 0))
    wf.box("Side_Glass_R", -0.1, 1.16, 2.16, 8.95, 0.03, 1.24, M["bus_glass"], col, rot=(tumble_rad, 0, 0))

    # Twin windshield wipers on panoramic front glass
    for wy in (-0.48, 0.42):
        wf.box("Wiper_Arm", 4.72, wy, 1.66, 0.03, 0.56, 0.03, M["dark_trim"], col, rot=(math.radians(18), math.radians(-14.0), 0))

    # Dual stylized wing mirrors on curved dark steel arms!
    for sy, sgn in [(-1.32, -1), (1.32, 1)]:
        wf.box("Mirror_Arm", 4.62, sy - sgn * 0.08, 2.38, 0.28, 0.36, 0.05, M["dark_trim"], col, bevel=0.01)
        wf.box("Mirror_Head", 4.74, sy + sgn * 0.08, 2.20, 0.12, 0.14, 0.42, M["dark_trim"], col, bevel=0.025)

    # 5. ROUNDED / BEVELED ROOF CROWN + GLOWING "42 DOWNTOWN" LED DESTINATION SIGN + AC PODS!
    roof_pts = [
        (-4.72, 2.78),
        (-4.62, 3.06),
        (-4.20, 3.18),
        (4.10, 3.18),
        (4.48, 3.06),
        (4.62, 2.76),
    ]
    add_extruded_profile(wf, "Bus_RoofCrown", roof_pts, -1.14, 1.14, M["bus_cream"], col, bevel=0.09)
    # Front glowing amber LED destination box tucked cleanly into curved brow!
    wf.box("Dest_Box", 4.54, 0.0, 2.86, 0.14, 1.88, 0.38, M["dark_trim"], col, bevel=0.02, rot=(0, math.radians(-12.0), 0))
    wf.quad("Dest_LED", 4.615, 0.0, 2.86, 1.76, 0.32, M["led_dest"], col, rot=(0, math.radians(-12.0), math.pi / 2))

    # 2 Sculpted white aerodynamic rooftop HVAC AC pods!
    for ax in (-1.65, 1.45):
        wf.box("Roof_ACPod", ax, 0.0, 3.30, 1.85, 1.48, 0.28, M["bus_cream"], col, bevel=0.08)
        wf.box("Roof_ACGrille", ax, 0.0, 3.44, 1.25, 0.92, 0.04, M["dark_trim"], col, bevel=0.01)

    # 6. WARM-LIT INTERIOR CABIN (DASHBOARD, STEERING WHEEL, 7 ROWS OF SEATS, POLES!)
    wf.box("Dashboard", 4.18, 0.32, 1.18, 0.65, 1.35, 0.58, M["dark_trim"], col, bevel=0.04)
    wf.cyl("Steering_Col", 3.92, 0.56, 1.42, 0.04, 0.04, 0.45, M["dark_trim"], col, segs=10, rot=(0, math.radians(48), 0))
    wf.cyl("Steering_Wheel", 3.74, 0.56, 1.56, 0.22, 0.22, 0.04, M["dark_trim"], col, segs=16, rot=(0, math.radians(48), 0))
    # Driver seat
    wf.box("Driver_Seat", 3.35, 0.56, 1.05, 0.48, 0.48, 0.16, M["seat_blue"], col, bevel=0.03)
    wf.box("Driver_Back", 3.12, 0.56, 1.46, 0.14, 0.48, 0.72, M["seat_blue"], col, bevel=0.03)
    # 6 Rows of passenger seats (left & right of center aisle) + yellow grab handles + standing poles!
    for sx in (2.2, 1.1, -0.1, -1.2, -2.3, -3.4):
        for sy in (-0.78, 0.78):
            wf.box("Seat_Base", sx, sy, 0.92, 0.46, 0.56, 0.14, M["seat_blue"], col, bevel=0.025)
            wf.box("Seat_Back", sx - 0.18, sy, 1.32, 0.12, 0.56, 0.66, M["seat_blue"], col, bevel=0.025)
            wf.box("Seat_Grab", sx - 0.18, sy, 1.68, 0.04, 0.48, 0.04, M["pole_yellow"], col)
        # Yellow vertical standing handrail poles
        wf.cyl("Handrail_Pole", sx + 0.1, -0.38, 1.72, 0.022, 0.022, 2.24, M["pole_yellow"], col, segs=8)
    # Warm cabin ceiling light strip
    wf.box("Cabin_LightStrip", 0.0, 0.0, 2.74, 7.6, 0.36, 0.06, M["cabin_led"], col)

    # 7. 4 CHUNKY STYLIZED WHEELS (BEVELED RUBBER TIRES + RECESSED 5-SPOKE METALLIC HUBCAPS!)
    for ax in (AXLE_F, AXLE_R):
        for wy, sgn in [(-1.08, -1), (1.08, 1)]:
            # Chunky beveled rubber tire
            wf.cyl("Bus_Tire", ax, wy, WHEEL_Z, WHEEL_R, WHEEL_R, 0.32, M["rubber"], col,
                   segs=24, rot=(math.pi / 2, 0, 0), bevel=0.055)
            # Recessed metallic rim dish
            wf.cyl("Bus_Rim", ax, wy + sgn * 0.14, WHEEL_Z, WHEEL_R * 0.60, WHEEL_R * 0.60, 0.08, M["chrome"], col,
                   segs=20, rot=(math.pi / 2, 0, 0), bevel=0.015)
            # Center lug hub + 5 crisp spokes
            wf.cyl("Bus_Hub", ax, wy + sgn * 0.17, WHEEL_Z, 0.09, 0.09, 0.06, M["dark_trim"], col,
                   segs=12, rot=(math.pi / 2, 0, 0))
            for sp in range(5):
                sa = math.radians(sp * 72)
                wf.box("Rim_Spoke", ax + math.cos(sa) * 0.14, wy + sgn * 0.175, WHEEL_Z + math.sin(sa) * 0.14,
                       0.16, 0.03, 0.045, M["dark_trim"], col, rot=(0, -sa, 0))


# -------------------------------------------------------------------------
# 2. STYLIZED BUS STOP DIORAMA (POLYGON RUNWAY CURVED SHELTER + STREET!)
# -------------------------------------------------------------------------
def build_bus_stop_diorama(M, col):
    wf = Frame((0.0, 0.0, 0.0), 0.0)

    # 1. DARK MATTE ASPHALT ROAD + PAINTED "BUS ONLY" LANE MARKING + CURB!
    wf.box("Asphalt_Road", 0.0, 2.0, -0.06, 90.0, 90.0, 0.12, M["asphalt"], col)
    # Raised beveled concrete sidewalk platform on -Y side (y = -1.6 to -7.8)
    wf.box("Sidewalk_Main", 0.0, -4.6, 0.09, 44.0, 6.0, 0.18, M["sidewalk"], col, bevel=0.03)
    # Yellow no-parking curb edge along bus bay
    wf.box("Curb_Yellow", 0.0, -1.60, 0.09, 18.0, 0.16, 0.19, M["curb_yellow"], col, bevel=0.02)
    # Green grass boulevard strip behind sidewalk
    wf.box("Grass_Back", 0.0, -9.8, 0.10, 44.0, 4.6, 0.20, M["grass"], col, bevel=0.02)

    # Crisp painted yellow "BUS ONLY" road marking in front of bus!
    wf.quad("Road_BusOnly", 7.6, 0.95, 0.006, 4.2, 1.05, M["bus_only"], col, rot=(math.pi / 2, 0, 0))
    # White bus-bay border box & dashed center lane stripes
    wf.box("Bay_LineF", 1.2, 2.85, 0.004, 16.5, 0.16, 0.008, M["paint_white"], col)
    for dx in (-12.0, -7.0, -2.0, 3.0, 8.0, 13.0):
        wf.box("Road_Dash", dx, 5.8, 0.004, 2.6, 0.16, 0.008, M["paint_white"], col)

    # 2. CURVED-ROOF GLASS & STEEL BUS SHELTER (Polygon Runway style!)
    wf_sh = Frame((-1.6, -3.9, 0.18), yaw_deg=0.0)
    SW = 4.6  # Shelter width along X
    SD = 1.85  # Depth along Y
    SH = 2.55  # Height

    # 4 vertical steel posts + horizontal crossbars
    for px in (-SW / 2, SW / 2):
        for py in (-SD / 2, SD / 2):
            wf_sh.cyl("Shelter_Post", px, py, SH / 2, 0.065, 0.065, SH, M["shelter_steel"], col, segs=12)
    # Gently arched segmented coral-red roof canopy!
    for i in range(7):
        t = (i - 3) / 3.0  # -1 to +1
        ry = t * (SD * 0.62)
        rz = SH + 0.24 - 0.18 * (t ** 2)
        tilt = math.radians(16.0 * t)
        wf_sh.box("Shelter_RoofSeg", 0.0, ry, rz, SW + 0.55, 0.38, 0.07, M["shelter_roof"], col, bevel=0.015, rot=(tilt, 0, 0))
    # Clear glass back windscreen + right windscreen
    wf_sh.box("Shelter_BackGlass", 0.0, -SD / 2, SH * 0.48, SW - 0.14, 0.04, SH * 0.78, M["shelter_glass"], col)
    wf_sh.box("Shelter_SideGlass", -SW / 2, 0.0, SH * 0.48, 0.04, SD - 0.14, SH * 0.78, M["shelter_glass"], col)
    # Glowing backlit transit route map poster box on right side of shelter!
    wf_sh.box("MapBox_Frame", SW / 2, 0.0, 1.38, 0.18, 1.28, 1.86, M["shelter_steel"], col, bevel=0.025)
    wf_sh.quad("MapBox_FaceR", SW / 2 + 0.095, 0.0, 1.38, 1.14, 1.72, M["route_map"], col, rot=(0, 0, math.pi / 2))
    wf_sh.quad("MapBox_FaceL", SW / 2 - 0.095, 0.0, 1.38, 1.14, 1.72, M["route_map"], col, rot=(0, 0, -math.pi / 2))

    # Slatted wooden bench inside shelter!
    for bx in (-1.2, 0.0, 1.2):
        wf_sh.box("Bench_Leg", bx, -0.35, 0.24, 0.08, 0.52, 0.48, M["shelter_steel"], col, bevel=0.01)
    for sy in (-0.54, -0.38, -0.22):
        wf_sh.box("Bench_Seat", 0.0, sy, 0.50, 3.10, 0.13, 0.05, M["wood_bench"], col, bevel=0.01)
    for sz in (0.72, 0.88, 1.04):
        wf_sh.box("Bench_Back", 0.0, -0.64, sz, 3.10, 0.05, 0.13, M["wood_bench"], col, bevel=0.01, rot=(math.radians(-12), 0, 0))
    # Overhead warm LED strip under shelter roof
    wf_sh.box("Shelter_LED", 0.0, 0.0, SH + 0.12, 3.2, 0.18, 0.05, M["cabin_led"], col)

    # 3. ROUNDED BLUE "BUS STOP / ROUTE 42" SIGN POLE (front curb edge!)
    wf_sign = Frame((3.2, -2.25, 0.18), yaw_deg=0.0)
    wf_sign.cyl("Sign_Base", 0.0, 0.0, 0.06, 0.16, 0.12, 0.12, M["shelter_steel"], col, segs=14)
    wf_sign.cyl("Sign_Pole", 0.0, 0.0, 1.55, 0.05, 0.05, 3.10, M["shelter_steel"], col, segs=12)
    wf_sign.box("Sign_Board", 0.0, 0.0, 2.75, 0.72, 0.12, 0.90, M["bus_blue"], col, bevel=0.03)
    wf_sign.quad("Sign_FaceF", 0.0, 0.065, 2.75, 0.66, 0.84, M["bus_stop_sign"], col, rot=(0, 0, math.pi))
    wf_sign.quad("Sign_FaceB", 0.0, -0.065, 2.75, 0.66, 0.84, M["bus_stop_sign"], col)

    # 4. CURVED STREETLAMP, TRASH BIN, PLANTER & STYLIZED STREET TREES!
    # Streetlamp behind shelter casting warm pool!
    wf_lp = Frame((-5.8, -2.6, 0.18), yaw_deg=0.0)
    wf_lp.cyl("Lamp_Base", 0.0, 0.0, 0.25, 0.18, 0.12, 0.50, M["shelter_steel"], col, segs=12)
    wf_lp.cyl("Lamp_Post", 0.0, 0.0, 2.95, 0.08, 0.055, 5.40, M["shelter_steel"], col, segs=12)
    wf_lp.box("Lamp_Arm", 0.0, 0.68, 5.55, 0.09, 1.45, 0.09, M["shelter_steel"], col, bevel=0.015)
    wf_lp.box("Lamp_Head", 0.0, 1.32, 5.48, 0.34, 0.52, 0.12, M["shelter_steel"], col, bevel=0.02)
    wf_lp.box("Lamp_Glow", 0.0, 1.32, 5.40, 0.26, 0.40, 0.04, M["cabin_led"], col)

    # Cylindrical sidewalk trash bin + terracotta planter beside shelter
    wf.cyl("Trash_Body", -4.55, -3.55, 0.18 + 0.42, 0.26, 0.28, 0.84, M["shelter_steel"], col, segs=16, bevel=0.02)
    wf.cyl("Trash_Cap", -4.55, -3.55, 0.18 + 0.88, 0.30, 0.26, 0.10, M["bus_blue"], col, segs=16, bevel=0.02)
    wf.cyl("Planter_Pot", 1.65, -3.85, 0.18 + 0.28, 0.34, 0.42, 0.56, M["pot_terracotta"], col, segs=16, bevel=0.02)
    for ox, oy, oz, r in [(0, 0, 0.72, 0.32), (-0.22, 0.12, 0.66, 0.24), (0.22, -0.10, 0.68, 0.25)]:
        mesh = bpy.data.meshes.new("Plant_Leaf")
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new("Plant_Leaf", mesh)
        obj.location = Vector((1.65 + ox, -3.85 + oy, 0.18 + oz))
        obj.data.materials.append(M["foliage_bright"])
        link(obj, col)

    # Stylized rounded boulevard trees along the back grass strip!
    for tx, ty, sc in [(-9.5, -8.5, 1.15), (-3.2, -9.2, 1.05), (5.4, -8.8, 1.18), (11.2, -8.4, 1.08)]:
        wf.cyl("Tree_Trunk", tx, ty, 1.35 * sc, 0.24 * sc, 0.15 * sc, 2.6 * sc, M["bark"], col, segs=10)
        for ox, oy, oz, r, bright in [
            (0.0, 0.0, 3.1, 1.35, True),
            (-0.75, 0.3, 2.75, 0.95, False),
            (0.78, -0.25, 2.85, 1.00, True),
            (0.1, 0.55, 3.55, 0.90, False),
        ]:
            mesh = bpy.data.meshes.new("Tree_Crown")
            bm = bmesh.new()
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r * sc)
            bm.to_mesh(mesh)
            bm.free()
            obj = bpy.data.objects.new("Tree_Crown", mesh)
            obj.location = Vector((tx + ox * sc, ty + oy * sc, oz * sc))
            obj.data.materials.append(M["foliage_bright"] if bright else M["foliage_dark"])
            link(obj, col)


# -------------------------------------------------------------------------
# 3. LIGHTING & HERO 3/4 CAMERA
# -------------------------------------------------------------------------
def setup_lighting_and_camera(col):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.refresh_devices()
        for dt in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
            prefs.compute_device_type = dt
            prefs.refresh_devices()
            gpus = [d for d in prefs.devices if d.type == dt]
            if gpus:
                for d in gpus:
                    d.use = True
                scene.cycles.device = 'GPU'
                print(f"Using Cycles GPU: {dt}")
                break
    except Exception as e:
        print("GPU fallback:", e)

    scene.cycles.samples = 64
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    scene.cycles.max_bounces = 8

    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.image_settings.file_format = 'PNG'

    scene.view_settings.view_transform = 'AgX'
    try:
        scene.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        scene.view_settings.look = 'None'
    scene.view_settings.exposure = -0.65

    # Warm Golden Late-Afternoon City Sky
    world = bpy.data.worlds.new("Bus_Sky")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 0.46
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = 'NISHITA'
    sky.sun_disc = True
    sky.sun_size = math.radians(1.1)
    sky.sun_intensity = 1.45
    sky.sun_elevation = math.radians(20.0)
    sky.sun_rotation = math.radians(128.0)  # Golden light raking across front nose & curb-side of bus + shelter!
    sky.air_density = 1.25
    sky.dust_density = 0.95
    sky.ozone_density = 2.6
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Warm interior cabin area light + bus shelter light + streetlamp pool!
    def add_area(name, loc, energy, color, sx, sy):
        ld = bpy.data.lights.new(name, type='AREA')
        ld.shape = 'RECTANGLE'
        ld.size, ld.size_y = sx, sy
        ld.energy = energy
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        link(lo, col)

    add_area("Bus_Cabin_Light", (0.6, 0.95, 2.58), 280.0, (1.0, 0.86, 0.56), 6.8, 1.4)
    add_area("Shelter_Light", (-1.6, -3.9, 2.72), 180.0, (1.0, 0.88, 0.64), 3.4, 1.2)
    add_area("Streetlamp_Pool", (-5.8, -1.28, 5.45), 220.0, (1.0, 0.84, 0.52), 0.6, 0.6)

    # Hero Front-3/4 Low Street-Level Camera showing Bus Nose + Curb Side + Bus Shelter + "BUS ONLY" lane!
    cd = bpy.data.cameras.new("Hero_Camera")
    cd.lens = 30.0
    cd.clip_end = 300.0
    co = bpy.data.objects.new("Hero_Camera", cd)
    co.location = Vector((12.4, -7.8, 2.15))
    target = Vector((0.8, -0.8, 1.65))
    co.rotation_euler = (target - co.location).to_track_quat('-Z', 'Y').to_euler()
    link(co, col)
    scene.camera = co


def main():
    clear_scene()
    col_bus = get_col("Stylized_City_Bus")
    col_stop = get_col("Bus_Stop_Diorama")
    col_lgt = get_col("Lights_And_Camera")

    M = init_materials()
    build_stylized_city_bus(M, col_bus)
    build_bus_stop_diorama(M, col_stop)
    setup_lighting_and_camera(col_lgt)

    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved Bus V1 .blend:", OUT_BLEND)

    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered Bus V1:", OUT_RENDER)


if __name__ == "__main__":
    main()
