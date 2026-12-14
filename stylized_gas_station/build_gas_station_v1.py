import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix, Euler

BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_gas_station"
TEX_DIR = os.path.join(BASE_DIR, "textures")
OUT_BLEND = os.path.join(BASE_DIR, "stylized_gas_station.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_gas_station.glb")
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


# -------------------------------------------------------------------------
# STYLIZED MATERIALS (with AO -> ColorRamp -> Multiply crevice shading)
# -------------------------------------------------------------------------
MAT_CACHE = {}


def make_mat(name, color=(0.8, 0.8, 0.8), roughness=0.72, metallic=0.0,
             tex_file=None, tex_scale=(0.25, 0.25, 0.25), ao_strength=0.50, ao_dist=1.1,
             emission_color=None, emission_strength=0.0, use_uv=False, specular=0.35, alpha=1.0):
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
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = specular
    if alpha < 1.0:
        bsdf.inputs["Alpha"].default_value = alpha
        bsdf.inputs["IOR"].default_value = 1.45

    if emission_color is not None and emission_strength > 0.0:
        bsdf.inputs["Emission Color"].default_value = (*emission_color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength

    if tex_file:
        tex = nodes.new("ShaderNodeTexImage")
        tex.location = (-380, 180)
        tex.image = load_img(tex_file)
        tex.extension = 'CLIP' if use_uv else 'REPEAT'
        if not use_uv:
            tc = nodes.new("ShaderNodeTexCoord")
            tc.location = (-800, 180)
            mp = nodes.new("ShaderNodeMapping")
            mp.location = (-600, 180)
            mp.inputs["Scale"].default_value = tex_scale
            tex.projection = 'BOX'
            tex.projection_blend = 0.25
            links.new(tc.outputs["Object"], mp.inputs["Vector"])
            links.new(mp.outputs["Vector"], tex.inputs["Vector"])
        base_sock = tex.outputs["Color"]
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
        ramp.color_ramp.elements[0].position = 0.10
        ramp.color_ramp.elements[0].color = (0.20, 0.24, 0.30, 1.0)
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
    m["stucco_cream"] = make_mat("Stucco_Cream", tex_file="stucco_cream.png", tex_scale=(0.22, 0.22, 0.22), roughness=0.82, ao_strength=0.56, ao_dist=1.2)
    m["teal_brand"] = make_mat("Teal_Brand", color=(0.06, 0.22, 0.28), roughness=0.52, ao_strength=0.48, ao_dist=0.9)
    m["coral_red"] = make_mat("Coral_Red", color=(0.74, 0.13, 0.09), roughness=0.46, ao_strength=0.45, ao_dist=0.8)
    m["amber_stripe"] = make_mat("Amber_Stripe", color=(0.90, 0.56, 0.09), roughness=0.46, ao_strength=0.35, ao_dist=0.7)
    m["white_metal"] = make_mat("White_Metal", color=(0.86, 0.84, 0.78), roughness=0.48, metallic=0.15, ao_strength=0.48, ao_dist=1.0)
    m["concrete"] = make_mat("Concrete_Curb", color=(0.56, 0.56, 0.52), roughness=0.86, ao_strength=0.58, ao_dist=1.1)
    m["brick_dado"] = make_mat("Brick_Dado", color=(0.48, 0.24, 0.16), roughness=0.80, ao_strength=0.55, ao_dist=0.9)
    m["dark_metal"] = make_mat("Dark_Metal", color=(0.09, 0.11, 0.13), roughness=0.42, metallic=0.65, ao_strength=0.35)
    m["yellow_bollard"] = make_mat("Yellow_Bollard", color=(0.92, 0.68, 0.06), roughness=0.38, ao_strength=0.35)
    m["rubber_hose"] = make_mat("Rubber_Hose", color=(0.04, 0.04, 0.05), roughness=0.68, ao_strength=0.0)
    m["asphalt"] = make_mat("Asphalt_Lot", color=(0.045, 0.050, 0.060), roughness=0.82, ao_strength=0.45, ao_dist=1.6, specular=0.18)
    m["paint_white"] = make_mat("Road_Paint", color=(0.82, 0.82, 0.78), roughness=0.80, ao_strength=0.20)
    m["grass"] = make_mat("Grass_Stylized", color=(0.16, 0.42, 0.14), roughness=0.85, ao_strength=0.45)
    m["bark"] = make_mat("Tree_Bark", color=(0.28, 0.18, 0.11), roughness=0.88, ao_strength=0.45)
    m["foliage_dark"] = make_mat("Foliage_Dark", color=(0.10, 0.34, 0.14), roughness=0.74, ao_strength=0.42)
    m["foliage_bright"] = make_mat("Foliage_Bright", color=(0.18, 0.46, 0.16), roughness=0.72, ao_strength=0.38)
    m["glass_clear"] = make_mat("Storefront_Glass", color=(0.68, 0.86, 0.94), roughness=0.06, metallic=0.05, specular=0.9, ao_strength=0.0, alpha=0.22)
    m["led_strip"] = make_mat("Canopy_LED", color=(1.0, 0.96, 0.86), roughness=0.2, ao_strength=0.0, emission_color=(1.0, 0.94, 0.80), emission_strength=4.5)
    m["interior_wall"] = make_mat("Interior_Wall", color=(0.86, 0.82, 0.72), roughness=0.82, ao_strength=0.35)
    m["interior_floor"] = make_mat("Interior_Floor", color=(0.64, 0.62, 0.58), roughness=0.55, ao_strength=0.35)
    m["wood_counter"] = make_mat("Wood_Counter", color=(0.46, 0.28, 0.14), roughness=0.65, ao_strength=0.40)
    m["shelf_blue"] = make_mat("Snack_Blue", color=(0.14, 0.44, 0.78), roughness=0.45, ao_strength=0.25)
    m["shelf_green"] = make_mat("Snack_Green", color=(0.18, 0.62, 0.26), roughness=0.45, ao_strength=0.25)
    m["shelf_yellow"] = make_mat("Snack_Yellow", color=(0.92, 0.72, 0.12), roughness=0.45, ao_strength=0.25)
    m["trash_blue"] = make_mat("Trash_Blue", color=(0.12, 0.34, 0.56), roughness=0.52, ao_strength=0.42)

    # Custom UV signage & display textures
    m["sign_mart"] = make_mat("Sign_Mart", tex_file="sign_mart_fascia.png", roughness=0.42, ao_strength=0.12, emission_strength=0.45, use_uv=True)
    m["sign_fuel"] = make_mat("Sign_Fuel", tex_file="sign_fuel_canopy.png", roughness=0.42, ao_strength=0.12, emission_strength=0.35, use_uv=True)
    m["sign_pylon"] = make_mat("Sign_Pylon", tex_file="sign_pylon_prices.png", roughness=0.36, ao_strength=0.08, emission_strength=1.15, use_uv=True)
    m["pump_screen"] = make_mat("Pump_Screen", tex_file="pump_screen.png", roughness=0.32, ao_strength=0.08, emission_strength=1.05, use_uv=True)
    m["sign_ice"] = make_mat("Sign_Ice", tex_file="sign_ice.png", roughness=0.48, ao_strength=0.18, use_uv=True)
    m["sign_open"] = make_mat("Sign_Open", tex_file="sign_open_neon.png", roughness=0.30, ao_strength=0.0, emission_strength=2.4, use_uv=True)
    m["drinks_cooler"] = make_mat("Drinks_Cooler", tex_file="drinks_cooler.png", roughness=0.38, ao_strength=0.10, emission_strength=0.95, use_uv=True)
    m["ac_front"] = make_mat("AC_Front", tex_file="ac_front.png", roughness=0.52, ao_strength=0.22, use_uv=True)
    return m


# -------------------------------------------------------------------------
# CLEAN LOCAL FRAME GEOMETRY HELPERS
# -------------------------------------------------------------------------
class Frame:
    def __init__(self, origin=(0, 0, 0), yaw_deg=0.0):
        self.mat = Matrix.Translation(Vector(origin)) @ Matrix.Rotation(math.radians(yaw_deg), 4, 'Z')

    def pt(self, x, y, z):
        return self.mat @ Vector((x, y, z))

    def box(self, name, x, y, z, sx, sy, sz, mat, col, bevel=0.0, rot=(0, 0, 0)):
        if sx <= 0.002 or sy <= 0.002 or sz <= 0.002:
            return None
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
        if bevel > 0.0:
            bmesh.ops.bevel(bm, geom=bm.edges[:], offset=bevel, segments=2, affect='EDGES', clamp_overlap=True)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        lm = Matrix.Translation((x, y, z)) @ Euler(rot, 'XYZ').to_matrix().to_4x4()
        obj.matrix_world = self.mat @ lm
        obj.data.materials.append(mat)
        link(obj, col)
        return obj

    def quad(self, name, x, y, z, w, h, mat, col, yaw_local=0.0):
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
        obj.matrix_world = self.mat @ Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw_local), 4, 'Z')
        obj.data.materials.append(mat)
        link(obj, col)
        return obj

    def cyl(self, name, x, y, z, r1, r2, h, mat, col, segs=18, rot=(0, 0, 0)):
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r1, radius2=r2, depth=h)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        lm = Matrix.Translation((x, y, z)) @ Euler(rot, 'XYZ').to_matrix().to_4x4()
        obj.matrix_world = self.mat @ lm
        obj.data.materials.append(mat)
        link(obj, col)
        return obj


def add_curve_hose(pts, radius, mat, col, name="Fuel_Hose"):
    cd = bpy.data.curves.new(name, type='CURVE')
    cd.dimensions = '3D'
    cd.bevel_depth = radius
    cd.bevel_resolution = 4
    sp = cd.splines.new('BEZIER')
    sp.bezier_points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        bp = sp.bezier_points[i]
        bp.co = Vector(p)
        bp.handle_left_type = 'AUTO'
        bp.handle_right_type = 'AUTO'
    obj = bpy.data.objects.new(name, cd)
    obj.data.materials.append(mat)
    link(obj, col)
    return obj


# -------------------------------------------------------------------------
# 1. CONVENIENCE STORE ("STAR MART") — TRUE PIERCED GLASS & LIT INTERIOR!
# -------------------------------------------------------------------------
def build_convenience_store(M, col):
    wf = Frame((0.0, 7.2, 0.0), 0.0)
    W, D, H = 12.4, 6.8, 4.4

    # Raised beveled sidewalk apron around store (Polygon Runway style!)
    wf.box("Store_Sidewalk", 0.0, -0.35, 0.11, W + 2.4, D + 2.5, 0.22, M["concrete"], col, bevel=0.04)

    # Interior floor & warm back/side walls
    z0 = 0.22
    wf.box("Int_Floor", 0.0, 0.0, z0 + 0.02, W - 0.3, D - 0.3, 0.06, M["interior_floor"], col)
    wf.box("Back_Wall", 0.0, D / 2 - 0.18, z0 + H / 2, W, 0.36, H, M["stucco_cream"], col, bevel=0.02)
    wf.box("Left_Wall", -W / 2 + 0.18, 0.0, z0 + H / 2, 0.36, D, H, M["stucco_cream"], col, bevel=0.02)
    wf.box("Right_Wall", W / 2 - 0.18, 0.0, z0 + H / 2, 0.36, D, H, M["stucco_cream"], col, bevel=0.02)
    wf.box("Roof_Slab", 0.0, 0.0, z0 + H + 0.12, W + 0.3, D + 0.3, 0.32, M["concrete"], col, bevel=0.02)

    # Lower brick wainscot wrapping sides & front piers
    wf.box("Dado_L", -W / 2 - 0.02, 0.0, z0 + 0.45, 0.12, D + 0.08, 0.90, M["brick_dado"], col, bevel=0.015)
    wf.box("Dado_R", W / 2 + 0.02, 0.0, z0 + 0.45, 0.12, D + 0.08, 0.90, M["brick_dado"], col, bevel=0.015)

    # PIERCED FRONT STOREFRONT (y = -D/2 = -3.4)
    yf = -D / 2
    # Solid corner piers + upper lintel fascia (leaving huge unobstructed glass opening!)
    wf.box("Front_PierL", -W / 2 + 0.72, yf + 0.18, z0 + H / 2, 1.44, 0.38, H, M["stucco_cream"], col, bevel=0.02)
    wf.box("Front_PierR", W / 2 - 0.72, yf + 0.18, z0 + H / 2, 1.44, 0.38, H, M["stucco_cream"], col, bevel=0.02)
    wf.box("Front_DadoL", -W / 2 + 0.72, yf - 0.02, z0 + 0.45, 1.48, 0.12, 0.90, M["brick_dado"], col, bevel=0.015)
    wf.box("Front_DadoR", W / 2 - 0.72, yf - 0.02, z0 + 0.45, 1.48, 0.12, 0.90, M["brick_dado"], col, bevel=0.015)
    wf.box("Front_Lintel", 0.0, yf + 0.18, z0 + H - 0.58, W - 2.8, 0.38, 1.16, M["stucco_cream"], col, bevel=0.02)
    # Low brick kickwall under left & right display windows (center door goes down to floor!)
    wf.box("WinKick_L", -3.05, yf + 0.16, z0 + 0.34, 3.45, 0.34, 0.68, M["brick_dado"], col, bevel=0.015)
    wf.box("WinKick_R", 3.05, yf + 0.16, z0 + 0.34, 3.45, 0.34, 0.68, M["brick_dado"], col, bevel=0.015)

    # Dark aluminum storefront mullions & double glass entrance door
    for mx in (-4.75, -3.05, -1.32, 0.0, 1.32, 3.05, 4.75):
        wf.box("Store_MullV", mx, yf + 0.10, z0 + 1.66, 0.10, 0.14, 3.32, M["dark_metal"], col, bevel=0.008)
    wf.box("Store_MullTop", 0.0, yf + 0.10, z0 + 3.24, 9.6, 0.14, 0.10, M["dark_metal"], col)
    wf.box("Store_MullMid", 0.0, yf + 0.10, z0 + 2.52, 9.6, 0.12, 0.08, M["dark_metal"], col)
    # Chrome door pull handles
    for hx in (-0.16, 0.16):
        wf.box("Door_Handle", hx, yf - 0.02, z0 + 1.15, 0.04, 0.08, 0.52, M["white_metal"], col, bevel=0.006)
    # Subtle reflective storefront glass panes (low alpha so interior shines cleanly!)
    wf.box("Store_Glass", 0.0, yf + 0.12, z0 + 1.66, 9.45, 0.02, 3.20, M["glass_clear"], col)
    # Glowing OPEN neon sign hanging in right storefront window
    wf.quad("Sign_OpenNeon", 2.95, yf + 0.24, z0 + 2.02, 1.05, 0.52, M["sign_open"], col)

    # MODELED & LIT CONVENIENCE STORE INTERIOR (clearly visible through glass!)
    # Warm backlit drinks cooler wall along the back!
    wf.quad("Interior_DrinksCooler", 1.85, D / 2 - 0.45, z0 + 1.55, 6.2, 2.75, M["drinks_cooler"], col)
    # Checkout counter & cash register on the left side
    wf.box("Checkout_Counter", -3.45, -0.85, z0 + 0.52, 2.65, 0.95, 1.04, M["wood_counter"], col, bevel=0.02)
    wf.box("Counter_Top", -3.45, -0.85, z0 + 1.06, 2.75, 1.05, 0.06, M["white_metal"], col, bevel=0.01)
    wf.box("Cash_Register", -3.10, -0.95, z0 + 1.24, 0.46, 0.38, 0.32, M["dark_metal"], col, bevel=0.015)
    # 2 colorful snack gondola shelves inside!
    snack_mats = [M["coral_red"], M["shelf_blue"], M["shelf_yellow"], M["shelf_green"]]
    for gx in (0.65, 3.15):
        wf.box("Gondola_Base", gx, -0.55, z0 + 0.72, 1.85, 0.72, 1.44, M["white_metal"], col, bevel=0.015)
        for sz_i, sz in enumerate([0.45, 0.85, 1.25]):
            for sx_i, sx in enumerate([-0.62, -0.20, 0.22, 0.62]):
                sm = snack_mats[(sz_i + sx_i) % len(snack_mats)]
                wf.box("Snack_Item", gx + sx, -0.94, z0 + sz, 0.32, 0.16, 0.28, sm, col, bevel=0.01)
    # Glowing interior ceiling light strips
    for lx in (-3.2, 0.0, 3.2):
        wf.box("Int_CeilingLight", lx, -0.4, z0 + H - 0.12, 2.2, 0.35, 0.06, M["led_strip"], col)

    # ROOF PARAPET + BOLD BRAND FASCIA ("STAR MART") + CORRUGATED STOREFRONT AWNING!
    z_par = z0 + H + 0.68
    wf.box("Parapet_Main", 0.0, 0.0, z_par, W + 0.45, D + 0.45, 1.12, M["teal_brand"], col, bevel=0.03)
    wf.box("Parapet_StripeRed", 0.0, 0.0, z_par - 0.36, W + 0.54, D + 0.54, 0.20, M["coral_red"], col, bevel=0.015)
    wf.box("Parapet_StripeAmb", 0.0, 0.0, z_par - 0.16, W + 0.54, D + 0.54, 0.12, M["amber_stripe"], col, bevel=0.01)
    wf.box("Parapet_Cap", 0.0, 0.0, z_par + 0.60, W + 0.62, D + 0.62, 0.14, M["white_metal"], col, bevel=0.02)
    # Hero "STAR MART" front roof signboard
    wf.box("MartSign_Box", 0.0, yf - 0.32, z_par + 0.08, 6.4, 0.24, 1.56, M["teal_brand"], col, bevel=0.02)
    wf.quad("MartSign_Face", 0.0, yf - 0.45, z_par + 0.08, 6.2, 1.44, M["sign_mart"], col)

    # Sloped corrugated metal storefront awning over glass bays!
    wf.box("Awning_Base", 0.0, yf - 0.72, z0 + 3.45, 9.8, 1.35, 0.12, M["coral_red"], col, bevel=0.015, rot=(math.radians(16), 0, 0))
    for rx in [i * 0.42 for i in range(-11, 12)]:
        wf.box("Awning_Rib", rx, yf - 0.72, z0 + 3.52, 0.12, 1.38, 0.08, M["white_metal"], col, rot=(math.radians(16), 0, 0))

    # SIDE SERVICE DOOR (right wall) + 2 ROOFTOP HVAC/AC UNITS!
    wf.box("Service_Door", W / 2 + 0.02, 0.6, z0 + 1.15, 0.10, 1.12, 2.24, M["dark_metal"], col, bevel=0.01)
    wf.box("Service_Awning", W / 2 + 0.42, 0.6, z0 + 2.45, 0.85, 1.55, 0.12, M["teal_brand"], col, bevel=0.015)
    for ax in (-3.6, -1.9):
        wf.box("Roof_AC", ax, 0.8, z0 + H + 0.72, 1.25, 0.78, 0.92, M["white_metal"], col, bevel=0.025)
        wf.quad("Roof_AC_Face", ax, 0.8 - 0.395, z0 + H + 0.72, 1.14, 0.82, M["ac_front"], col)

    # ICONIC ANGLED "ICE" CHEST + SODA VENDING MACHINE ON SIDEWALK!
    wf.box("Ice_Base", -W / 2 + 0.75, yf - 0.68, z0 + 0.56, 1.48, 0.82, 1.12, M["white_metal"], col, bevel=0.025)
    wf.box("Ice_Lid", -W / 2 + 0.75, yf - 0.68, z0 + 1.22, 1.52, 0.86, 0.24, M["white_metal"], col, bevel=0.02, rot=(math.radians(18), 0, 0))
    wf.box("Ice_UnitTop", -W / 2 + 0.75, yf - 0.52, z0 + 1.50, 0.48, 0.36, 0.30, M["dark_metal"], col, bevel=0.015)
    wf.quad("Ice_Sign", -W / 2 + 0.75, yf - 1.10, z0 + 0.56, 1.28, 0.64, M["sign_ice"], col)

    wf.box("Vending_Body", W / 2 - 0.75, yf - 0.65, z0 + 0.98, 1.12, 0.78, 1.96, M["coral_red"], col, bevel=0.025)
    wf.quad("Vending_Front", W / 2 - 0.75, yf - 1.05, z0 + 1.12, 0.88, 1.38, M["drinks_cooler"], col)


# -------------------------------------------------------------------------
# 2. CANTILEVERED FUEL CANOPY + 4 DETAILED STYLIZED FUEL PUMPS
# -------------------------------------------------------------------------
def add_fuel_pump(wf, x, y, M, col, idx=0):
    """Detailed stylized Roblox-ready fuel dispenser with screen, buttons, nozzle & curved hose."""
    z0 = 0.20  # Top of concrete pump island
    # Dark base plinth
    wf.box(f"PumpBase_{idx}", x, y, z0 + 0.08, 0.92, 0.56, 0.16, M["dark_metal"], col, bevel=0.015)
    # Coral-red lower cabinet
    wf.box(f"PumpLow_{idx}", x, y, z0 + 0.62, 0.86, 0.50, 0.92, M["coral_red"], col, bevel=0.025)
    wf.box(f"PumpPanel_{idx}", x, y - 0.255, z0 + 0.62, 0.66, 0.02, 0.72, M["white_metal"], col, bevel=0.008)
    # Projecting mid-ledge
    wf.box(f"PumpLedge_{idx}", x, y, z0 + 1.10, 0.94, 0.58, 0.08, M["dark_metal"], col, bevel=0.015)
    # Upper display housing
    wf.box(f"PumpUp_{idx}", x, y, z0 + 1.56, 0.86, 0.48, 0.84, M["white_metal"], col, bevel=0.025)
    # Top brand cap
    wf.box(f"PumpCap_{idx}", x, y, z0 + 2.08, 0.96, 0.56, 0.24, M["teal_brand"], col, bevel=0.03)
    wf.box(f"PumpCapStripe_{idx}", x, y, z0 + 2.02, 0.98, 0.58, 0.06, M["amber_stripe"], col)

    # Glowing LCD display + octane buttons on front & back
    wf.quad(f"PumpScreenF_{idx}", x, y - 0.246, z0 + 1.56, 0.74, 0.74, M["pump_screen"], col)
    wf.quad(f"PumpScreenB_{idx}", x, y + 0.246, z0 + 1.56, 0.74, 0.74, M["pump_screen"], col, yaw_local=180.0)

    # Side nozzle cradle & sculpted nozzle handle + curved rubber fuel hose!
    sx = x + 0.46
    wf.box(f"NozzleBoot_{idx}", sx, y, z0 + 1.38, 0.10, 0.18, 0.34, M["dark_metal"], col, bevel=0.01)
    wf.box(f"NozzleHandle_{idx}", sx + 0.06, y, z0 + 1.32, 0.08, 0.08, 0.24, M["coral_red"], col, bevel=0.01, rot=(0, math.radians(-18), 0))
    wf.cyl(f"NozzleSpout_{idx}", sx + 0.04, y, z0 + 1.50, 0.022, 0.020, 0.22, M["white_metal"], col, segs=10, rot=(0, math.radians(15), 0))

    # Curved hose hanging from top side port down in a smooth loop into the nozzle!
    p0 = wf.pt(sx + 0.02, y, z0 + 1.88)
    p1 = wf.pt(sx + 0.26, y - 0.06, z0 + 1.15)
    p2 = wf.pt(sx + 0.22, y - 0.04, z0 + 0.58)
    p3 = wf.pt(sx + 0.06, y, z0 + 1.22)
    add_curve_hose([p0, p1, p2, p3], radius=0.024, mat=M["rubber_hose"], col=col, name=f"FuelHose_{idx}")


def build_fuel_canopy_and_pumps(M, col):
    wf = Frame((0.0, -3.2, 0.0), 0.0)
    CW, CD, CH = 13.6, 6.8, 4.75

    # Cantilevered Canopy Roof Deck & Bold Branded Fascia
    wf.box("Canopy_Core", 0.0, 0.0, CH + 0.42, CW, CD, 0.88, M["white_metal"], col, bevel=0.03)
    wf.box("Canopy_RedTop", 0.0, 0.0, CH + 0.78, CW + 0.12, CD + 0.12, 0.22, M["coral_red"], col, bevel=0.015)
    wf.box("Canopy_AmbMid", 0.0, 0.0, CH + 0.62, CW + 0.12, CD + 0.12, 0.10, M["amber_stripe"], col)
    wf.box("Canopy_TealBot", 0.0, 0.0, CH + 0.06, CW + 0.12, CD + 0.12, 0.18, M["teal_brand"], col, bevel=0.015)

    # Crisp "STAR FUEL" fascia signs on front, left, and right canopy edges
    wf.quad("Canopy_SignF", 0.0, -CD / 2 - 0.02, CH + 0.42, 8.2, 0.84, M["sign_fuel"], col)
    wf.quad("Canopy_SignL", -CW / 2 - 0.02, 0.0, CH + 0.42, 5.2, 0.84, M["sign_fuel"], col, yaw_local=90.0)
    wf.quad("Canopy_SignR", CW / 2 + 0.02, 0.0, CH + 0.42, 5.2, 0.84, M["sign_fuel"], col, yaw_local=-90.0)

    # Glowing warm-white under-canopy LED light strips!
    for lx in (-4.4, -1.6, 1.6, 4.4):
        wf.box("Canopy_LED", lx, 0.0, CH - 0.04, 1.85, 4.8, 0.06, M["led_strip"], col)

    # 2 Concrete Pump Islands (left & right), each with 2 chunky columns, 2 fuel pumps, bollards & trash bin!
    pump_idx = 0
    for ix in (-3.25, 3.25):
        # Stadium/rounded-end concrete pump island
        wf.box("Island_Mid", ix, 0.0, 0.10, 1.55, 5.20, 0.20, M["concrete"], col, bevel=0.03)
        wf.cyl("Island_CapF", ix, -2.60, 0.10, 0.775, 0.775, 0.20, M["concrete"], col, segs=20)
        wf.cyl("Island_CapB", ix, 2.60, 0.10, 0.775, 0.775, 0.20, M["concrete"], col, segs=20)

        # 2 Chunky stepped canopy columns per island
        for cy in (-1.95, 1.95):
            wf.box("Col_Base", ix, cy, 0.34, 0.62, 0.62, 0.30, M["concrete"], col, bevel=0.025)
            wf.box("Col_Shaft", ix, cy, CH / 2 + 0.15, 0.44, 0.44, CH - 0.20, M["white_metal"], col, bevel=0.02)
            wf.box("Col_RedBand", ix, cy, 1.45, 0.48, 0.48, 0.24, M["coral_red"], col, bevel=0.01)
            wf.box("Col_Cap", ix, cy, CH - 0.12, 0.62, 0.62, 0.22, M["teal_brand"], col, bevel=0.02)

        # 2 Detailed Fuel Pumps per island (4 total!)
        for py in (-0.82, 0.82):
            add_fuel_pump(wf, ix, py, M, col, idx=pump_idx)
            pump_idx += 1

        # Bright yellow safety bollards protecting both ends of the island
        for by in (-2.92, 2.92):
            for bx in (-0.36, 0.36):
                wf.cyl("Bollard", ix + bx, by, 0.56, 0.08, 0.08, 0.92, M["yellow_bollard"], col, segs=12)
                wf.cyl("BollardCap", ix + bx, by, 1.03, 0.082, 0.06, 0.05, M["coral_red"], col, segs=12)

        # Stylized outdoor trash bin in middle of island
        wf.box("Trash_Bin", ix, 0.0, 0.62, 0.44, 0.44, 0.84, M["trash_blue"], col, bevel=0.025)
        wf.box("Trash_Lid", ix, 0.0, 1.08, 0.48, 0.48, 0.12, M["dark_metal"], col, bevel=0.02)


# -------------------------------------------------------------------------
# 3. TALL ROADSIDE FUEL PRICE PYLON SIGN
# -------------------------------------------------------------------------
def build_price_pylon(M, col):
    wf = Frame((-9.2, -7.8, 0.0), yaw_deg=-18.0)
    # Concrete monument planter base
    wf.box("Pylon_Base", 0.0, 0.0, 0.32, 2.45, 1.05, 0.64, M["concrete"], col, bevel=0.04)
    wf.box("Pylon_BaseCap", 0.0, 0.0, 0.68, 2.60, 1.18, 0.12, M["teal_brand"], col, bevel=0.02)
    # Twin sturdy steel support posts
    for px in (-0.78, 0.78):
        wf.cyl("Pylon_Post", px, 0.0, 3.65, 0.12, 0.12, 6.2, M["dark_metal"], col, segs=14)
    # Tall illuminated price cabinet
    wf.box("Pylon_Cabinet", 0.0, 0.0, 5.15, 2.55, 0.46, 4.95, M["teal_brand"], col, bevel=0.04)
    wf.quad("Pylon_FaceF", 0.0, -0.236, 5.15, 2.40, 4.80, M["sign_pylon"], col)
    wf.quad("Pylon_FaceB", 0.0, 0.236, 5.15, 2.40, 4.80, M["sign_pylon"], col, yaw_local=180.0)


# -------------------------------------------------------------------------
# 4. LOT, PARKING STRIPES, CURBS & STYLIZED TREES
# -------------------------------------------------------------------------
def add_stylized_pine(pos, scale, M, col, name="Pine"):
    wf = Frame(pos, 0.0)
    wf.cyl(f"{name}_Trunk", 0.0, 0.0, 0.9 * scale, 0.22 * scale, 0.14 * scale, 1.8 * scale, M["bark"], col, segs=8)
    tiers = [(1.9, 1.45, 1.55), (3.0, 1.15, 1.45), (4.0, 0.82, 1.30), (4.8, 0.48, 1.05)]
    for i, (tz, r, h) in enumerate(tiers):
        mat = M["foliage_dark"] if i % 2 == 0 else M["foliage_bright"]
        wf.cyl(f"{name}_Tier{i}", 0.0, 0.0, tz * scale, r * scale, 0.08 * scale, h * scale, mat, col, segs=7)


def add_stylized_palm(pos, scale, M, col, name="Palm"):
    wf = Frame(pos, 0.0)
    # Slightly curved segmented palm trunk
    for i in range(6):
        t = i / 5.0
        wf.cyl(f"{name}_Seg{i}", 0.22 * t * scale, 0.0, (0.45 + i * 0.85) * scale,
               (0.24 - 0.02 * i) * scale, (0.21 - 0.02 * i) * scale, 0.92 * scale,
               M["bark"], col, segs=8, rot=(0, math.radians(4 * i), 0))
    top_x, top_z = 0.26 * scale, 5.25 * scale
    for a in range(7):
        ang = math.radians(a * (360 / 7))
        fx = top_x + math.cos(ang) * 0.95 * scale
        fy = math.sin(ang) * 0.95 * scale
        mat = M["foliage_bright"] if a % 2 == 0 else M["foliage_dark"]
        wf.box(f"{name}_Frond{a}", fx, fy, top_z - 0.12 * scale, 1.85 * scale, 0.46 * scale, 0.10 * scale,
               mat, col, bevel=0.02, rot=(0, math.radians(24), ang))


def build_lot_and_landscaping(M, col):
    wf = Frame((0.0, 0.0, 0.0), 0.0)
    # Wide dark matte asphalt lot
    wf.box("Asphalt_Lot", 0.0, 0.0, -0.06, 85.0, 85.0, 0.12, M["asphalt"], col)

    # Raised perimeter curb + lush green planter strips along back & sides
    wf.box("Planter_Back", 0.0, 12.6, 0.12, 26.0, 3.6, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Back", 0.0, 10.75, 0.13, 26.2, 0.22, 0.26, M["concrete"], col, bevel=0.02)
    wf.box("Planter_Left", -11.6, 2.5, 0.12, 3.2, 20.0, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Left", -9.95, 2.5, 0.13, 0.22, 20.2, 0.26, M["concrete"], col, bevel=0.02)
    wf.box("Planter_Right", 11.6, 2.5, 0.12, 3.2, 20.0, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Right", 9.95, 2.5, 0.13, 0.22, 20.2, 0.26, M["concrete"], col, bevel=0.02)

    # Crisp painted white parking space stripes in front of convenience store!
    for px in (-5.2, -2.6, 0.0, 2.6, 5.2):
        wf.box("Park_Line", px, 1.55, 0.004, 0.14, 2.25, 0.008, M["paint_white"], col)
    # Road entry lane stripes & stop bar in foreground
    wf.box("Road_EdgeF", 0.0, -9.8, 0.004, 26.0, 0.18, 0.008, M["paint_white"], col)
    for dx in (-6.5, -2.5, 1.5, 5.5):
        wf.box("Road_Dash", dx, -12.0, 0.004, 2.2, 0.16, 0.008, M["amber_stripe"], col)

    # Stylized trees & bushes framing the diorama corners!
    add_stylized_palm((-10.8, 8.8, 0.22), 1.15, M, col, "Palm_L1")
    add_stylized_palm((10.6, 8.5, 0.22), 1.08, M, col, "Palm_R1")
    add_stylized_pine((-11.2, 3.2, 0.22), 1.05, M, col, "Pine_L2")
    add_stylized_pine((11.0, 2.4, 0.22), 0.95, M, col, "Pine_R2")
    # Stylized shrub clusters along planters
    for bx, by, r in [(-10.8, -2.2, 0.55), (-10.6, -1.4, 0.42), (10.8, -1.8, 0.58), (10.6, -0.8, 0.44), (-7.8, 11.8, 0.62), (7.8, 11.8, 0.62)]:
        mesh = bpy.data.meshes.new("Shrub")
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new("Shrub", mesh)
        obj.location = Vector((bx, by, 0.22 + r * 0.72))
        obj.data.materials.append(M["foliage_bright"])
        link(obj, col)


# -------------------------------------------------------------------------
# 5. LIGHTING & HERO CAMERA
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
    scene.view_settings.exposure = -0.55

    # Warm Golden Late-Afternoon Sky
    world = bpy.data.worlds.new("GasStation_Sky")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 0.45
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = 'NISHITA'
    sky.sun_disc = True
    sky.sun_size = math.radians(1.1)
    sky.sun_intensity = 1.45
    sky.sun_elevation = math.radians(22.0)
    sky.sun_rotation = math.radians(-52.0)
    sky.air_density = 1.25
    sky.dust_density = 0.95
    sky.ozone_density = 2.4
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Warm practical lights inside Convenience Store & under Fuel Canopy!
    def add_area(name, loc, energy, color, sx, sy):
        ld = bpy.data.lights.new(name, type='AREA')
        ld.shape = 'RECTANGLE'
        ld.size = sx
        ld.size_y = sy
        ld.energy = energy
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        link(lo, col)

    add_area("Store_Int_Area", (0.0, 6.8, 4.1), 420.0, (1.0, 0.88, 0.68), 8.5, 4.0)
    add_area("Canopy_Area_L", (-3.25, -3.2, 4.55), 360.0, (1.0, 0.95, 0.84), 4.2, 4.5)
    add_area("Canopy_Area_R", (3.25, -3.2, 4.55), 360.0, (1.0, 0.95, 0.84), 4.2, 4.5)

    # Hero 3/4 Low Street-Level Wide Camera
    cd = bpy.data.cameras.new("Hero_Camera")
    cd.lens = 26.0
    cd.clip_end = 300.0
    co = bpy.data.objects.new("Hero_Camera", cd)
    co.location = Vector((-13.5, -18.5, 3.15))
    target = Vector((0.2, 0.8, 3.10))
    co.rotation_euler = (target - co.location).to_track_quat('-Z', 'Y').to_euler()
    link(co, col)
    scene.camera = co


def main():
    clear_scene()
    col_store = get_col("Convenience_Store")
    col_fuel = get_col("Fuel_Canopy_And_Pumps")
    col_pylon = get_col("Roadside_Pylon")
    col_lot = get_col("Lot_And_Landscaping")
    col_lgt = get_col("Lights_And_Camera")

    M = init_materials()
    build_convenience_store(M, col_store)
    build_fuel_canopy_and_pumps(M, col_fuel)
    build_price_pylon(M, col_pylon)
    build_lot_and_landscaping(M, col_lot)
    setup_lighting_and_camera(col_lgt)

    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved V1 .blend:", OUT_BLEND)

    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered V1:", OUT_RENDER)


if __name__ == "__main__":
    main()
