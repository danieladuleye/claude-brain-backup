import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix, Euler

BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_jp_building"
TEX_DIR = os.path.join(BASE_DIR, "textures")
OUT_BLEND = os.path.join(BASE_DIR, "stylized_jp_corner_building.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_jp_corner_building.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v2_hero.png")


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def get_or_create_collection(name, parent=None):
    if name in bpy.data.collections:
        return bpy.data.collections[name]
    col = bpy.data.collections.new(name)
    if parent is None:
        bpy.context.scene.collection.children.link(col)
    else:
        parent.children.link(col)
    return col


def link_obj(obj, col):
    for c in list(obj.users_collection):
        c.objects.unlink(obj)
    col.objects.link(obj)


def load_image(filename):
    path = os.path.join(TEX_DIR, filename)
    return bpy.data.images.load(path, check_existing=True)


# -------------------------------------------------------------------------
# STYLIZED ANIME MATERIALS (with AO -> ColorRamp -> Multiply crevice shading)
# -------------------------------------------------------------------------
MAT_CACHE = {}


def make_anime_mat(name, base_color=(0.8, 0.8, 0.8), roughness=0.78, metallic=0.0,
                   tex_file=None, tex_scale=(0.2, 0.2, 0.2), ao_strength=0.45, ao_dist=0.65,
                   emission_color=None, emission_strength=0.0, bump_strength=0.0,
                   specular=0.25, use_uv=False, tint_color=None):
    if name in MAT_CACHE:
        return MAT_CACHE[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    links = nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (650, 0)

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (320, 0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = specular

    if emission_color is not None and emission_strength > 0.0:
        bsdf.inputs["Emission Color"].default_value = (*emission_color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength

    if tex_file:
        tex = nodes.new("ShaderNodeTexImage")
        tex.location = (-400, 180)
        tex.image = load_image(tex_file)
        tex.extension = 'REPEAT' if not use_uv else 'CLIP'

        if not use_uv:
            tc = nodes.new("ShaderNodeTexCoord")
            tc.location = (-820, 180)
            mp = nodes.new("ShaderNodeMapping")
            mp.location = (-620, 180)
            s = tex_scale if len(tex_scale) == 3 else (tex_scale[0], tex_scale[1], tex_scale[0])
            mp.inputs["Scale"].default_value = s
            tex.projection = 'BOX'
            tex.projection_blend = 0.25
            # Use Object coords for consistent world-meter scale
            links.new(tc.outputs["Object"], mp.inputs["Vector"])
            links.new(mp.outputs["Vector"], tex.inputs["Vector"])
        base_socket = tex.outputs["Color"]

        if tint_color is not None:
            mix_t = nodes.new("ShaderNodeMix")
            mix_t.data_type = 'RGBA'
            mix_t.blend_type = 'MULTIPLY'
            mix_t.location = (-160, 220)
            mix_t.inputs["Factor"].default_value = 0.55
            mix_t.inputs[7].default_value = (*tint_color, 1.0)
            links.new(base_socket, mix_t.inputs[6])
            base_socket = mix_t.outputs[2]

        if emission_strength > 0.0 and emission_color is None:
            links.new(base_socket, bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = emission_strength
    else:
        rgb = nodes.new("ShaderNodeRGB")
        rgb.location = (-260, 180)
        rgb.outputs["Color"].default_value = (*base_color, 1.0)
        base_socket = rgb.outputs["Color"]

    if ao_strength > 0.0:
        ao = nodes.new("ShaderNodeAmbientOcclusion")
        ao.location = (-360, -120)
        ao.samples = 8
        ao.inputs["Distance"].default_value = ao_dist

        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.location = (-160, -120)
        ramp.color_ramp.elements[0].position = 0.12
        ramp.color_ramp.elements[0].color = (0.30, 0.34, 0.42, 1.0)  # Cool anime shadow crease
        ramp.color_ramp.elements[1].position = 0.88
        ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
        links.new(ao.outputs["AO"], ramp.inputs["Fac"])

        mix_ao = nodes.new("ShaderNodeMix")
        mix_ao.data_type = 'RGBA'
        mix_ao.blend_type = 'MULTIPLY'
        mix_ao.location = (80, 100)
        mix_ao.inputs["Factor"].default_value = ao_strength
        links.new(base_socket, mix_ao.inputs[6])
        links.new(ramp.outputs["Color"], mix_ao.inputs[7])
        links.new(mix_ao.outputs[2], bsdf.inputs["Base Color"])
    else:
        links.new(base_socket, bsdf.inputs["Base Color"])

    if bump_strength > 0.0:
        tc_b = nodes.new("ShaderNodeTexCoord")
        tc_b.location = (-520, -340)
        noise = nodes.new("ShaderNodeTexNoise")
        noise.location = (-300, -340)
        noise.inputs["Scale"].default_value = 14.0
        noise.inputs["Detail"].default_value = 4.0
        bump = nodes.new("ShaderNodeBump")
        bump.location = (-60, -340)
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.012
        links.new(tc_b.outputs["Object"], noise.inputs["Vector"])
        links.new(noise.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    MAT_CACHE[name] = mat
    return mat


def init_materials():
    m = {}
    m["stucco_cream"] = make_anime_mat(
        "Stucco_Cream", tex_file="stucco_cream.png", tex_scale=(0.22, 0.22, 0.22),
        roughness=0.84, ao_strength=0.55, ao_dist=0.80, bump_strength=0.05
    )
    m["stucco_sage"] = make_anime_mat(
        "Stucco_Sage", tex_file="stucco_sage.png", tex_scale=(0.22, 0.22, 0.22),
        roughness=0.82, ao_strength=0.58, ao_dist=0.80, bump_strength=0.05
    )
    m["pilaster_teal"] = make_anime_mat(
        "Pilaster_Teal", base_color=(0.23, 0.39, 0.34), roughness=0.76,
        ao_strength=0.52, ao_dist=0.65, bump_strength=0.03
    )
    m["cornice_teal"] = make_anime_mat(
        "Cornice_Teal", base_color=(0.09, 0.25, 0.27), roughness=0.66,
        ao_strength=0.52, ao_dist=0.65
    )
    m["terracotta"] = make_anime_mat(
        "Terracotta_Accent", base_color=(0.64, 0.20, 0.13), roughness=0.72,
        ao_strength=0.45, ao_dist=0.45
    )
    m["concrete"] = make_anime_mat(
        "Concrete_Balcony", base_color=(0.66, 0.65, 0.58), roughness=0.86,
        ao_strength=0.58, ao_dist=0.70, bump_strength=0.06
    )
    m["dark_metal"] = make_anime_mat(
        "Dark_Metal", base_color=(0.10, 0.12, 0.14), roughness=0.42, metallic=0.65,
        ao_strength=0.35, ao_dist=0.35
    )
    m["copper_pipe"] = make_anime_mat(
        "Copper_Pipe", base_color=(0.56, 0.34, 0.22), roughness=0.42, metallic=0.75,
        ao_strength=0.3
    )
    m["ac_body"] = make_anime_mat(
        "AC_Body", base_color=(0.76, 0.75, 0.70), roughness=0.62,
        ao_strength=0.48, ao_dist=0.45
    )
    m["ac_front"] = make_anime_mat(
        "AC_Front", tex_file="ac_front.png", roughness=0.55, ao_strength=0.25, use_uv=True
    )
    m["wood_warm"] = make_anime_mat(
        "Wood_Warm", base_color=(0.45, 0.25, 0.12), roughness=0.72,
        ao_strength=0.50, ao_dist=0.45, bump_strength=0.05
    )
    m["wood_honey"] = make_anime_mat(
        "Wood_Honey", base_color=(0.56, 0.35, 0.16), roughness=0.68,
        ao_strength=0.50, ao_dist=0.50, bump_strength=0.05
    )
    m["slate_blue"] = make_anime_mat(
        "Slate_Blue", tex_file="stucco_slate.png", tex_scale=(0.20, 0.20, 0.20),
        roughness=0.72, ao_strength=0.55, ao_dist=0.65
    )
    m["window_warm"] = make_anime_mat(
        "Window_Warm", tex_file="window_warm_sky.png", roughness=0.10, metallic=0.12,
        specular=0.90, ao_strength=0.12, emission_strength=0.85, use_uv=True
    )
    m["window_cool"] = make_anime_mat(
        "Window_Cool", tex_file="window_cool_sky.png", roughness=0.10, metallic=0.15,
        specular=0.90, ao_strength=0.12, emission_strength=0.42, use_uv=True
    )
    m["interior_glow"] = make_anime_mat(
        "Interior_Glow", base_color=(0.98, 0.70, 0.34), roughness=0.8,
        ao_strength=0.0, emission_color=(1.0, 0.66, 0.26), emission_strength=2.8
    )
    m["vitrine_glow"] = make_anime_mat(
        "Vitrine_Glow", base_color=(0.96, 0.90, 0.72), roughness=0.75,
        ao_strength=0.0, emission_color=(1.0, 0.90, 0.68), emission_strength=2.0
    )
    m["lantern_red"] = make_anime_mat(
        "Lantern_Red", base_color=(0.92, 0.24, 0.16), roughness=0.6,
        ao_strength=0.0, emission_color=(1.0, 0.32, 0.14), emission_strength=2.6
    )
    m["crimson_trim"] = make_anime_mat(
        "Crimson_Trim", base_color=(0.48, 0.10, 0.09), roughness=0.65, ao_strength=0.42
    )
    m["shutter"] = make_anime_mat(
        "Shutter_Corrugated", tex_file="shutter_corrugated.png", roughness=0.50,
        metallic=0.45, ao_strength=0.42, use_uv=True
    )
    m["asphalt"] = make_anime_mat(
        "Asphalt_Street", base_color=(0.24, 0.26, 0.29), roughness=0.88,
        ao_strength=0.45, ao_dist=1.4, bump_strength=0.03
    )
    m["curb"] = make_anime_mat(
        "Sidewalk_Curb", base_color=(0.48, 0.48, 0.45), roughness=0.86,
        ao_strength=0.50, ao_dist=0.6, bump_strength=0.05
    )
    m["foliage"] = make_anime_mat(
        "Planter_Foliage", base_color=(0.18, 0.40, 0.20), roughness=0.75, ao_strength=0.42
    )
    m["pot"] = make_anime_mat(
        "Planter_Pot", base_color=(0.58, 0.28, 0.18), roughness=0.78, ao_strength=0.42
    )
    m["bowl_ceramic"] = make_anime_mat(
        "Bowl_Ceramic", base_color=(0.92, 0.90, 0.84), roughness=0.32, ao_strength=0.2
    )
    m["cable"] = make_anime_mat(
        "Cable_Black", base_color=(0.05, 0.05, 0.06), roughness=0.6, ao_strength=0.0
    )
    # Textured signage materials (UV mapped)
    m["sign_tsubame_h"] = make_anime_mat(
        "Sign_Tsubame_H", tex_file="sign_tsubame_horiz.png", roughness=0.55,
        ao_strength=0.18, emission_strength=0.16, use_uv=True
    )
    m["sign_ramen_side"] = make_anime_mat(
        "Sign_Ramen_Side", tex_file="sign_ramen_side.png", roughness=0.55,
        ao_strength=0.18, emission_strength=0.14, use_uv=True
    )
    m["noren"] = make_anime_mat(
        "Noren_Tsubame", tex_file="noren_tsubame.png", roughness=0.88,
        ao_strength=0.22, use_uv=True
    )
    m["sign_tsubame_v"] = make_anime_mat(
        "Sign_Tsubame_V", tex_file="sign_tsubame_vert.png", roughness=0.48,
        ao_strength=0.15, emission_strength=0.25, use_uv=True
    )
    m["sign_open_v"] = make_anime_mat(
        "Sign_Open_V", tex_file="sign_open_vert.png", roughness=0.45,
        ao_strength=0.05, emission_strength=1.55, use_uv=True
    )
    m["menu_aframe"] = make_anime_mat(
        "Menu_AFrame", tex_file="menu_aframe.png", roughness=0.65,
        ao_strength=0.15, use_uv=True
    )
    m["sign_nikko"] = make_anime_mat(
        "Sign_Nikko_Camera", tex_file="sign_nikko_camera.png", roughness=0.58,
        ao_strength=0.18, emission_strength=0.12, use_uv=True
    )
    m["sign_35film"] = make_anime_mat(
        "Sign_35Film", tex_file="sign_35film.png", roughness=0.55,
        ao_strength=0.15, use_uv=True
    )
    m["sign_24h"] = make_anime_mat(
        "Sign_24h", tex_file="sign_24h.png", roughness=0.48,
        ao_strength=0.15, emission_strength=0.25, use_uv=True
    )
    m["bg_tower"] = make_anime_mat(
        "BG_Tower", tex_file="bg_building_windows.png", tex_scale=(0.11, 0.11, 0.11),
        roughness=0.65, ao_strength=0.30, ao_dist=1.0, tint_color=(0.76, 0.86, 0.96)
    )
    m["bg_teal"] = make_anime_mat(
        "BG_Teal_Band", base_color=(0.18, 0.36, 0.39), roughness=0.72, ao_strength=0.4
    )
    m["bg_cream"] = make_anime_mat(
        "BG_Cream_Band", base_color=(0.82, 0.76, 0.58), roughness=0.72, ao_strength=0.4
    )
    return m


# -------------------------------------------------------------------------
# GEOMETRY PRIMITIVES & LOCAL WALL FRAME HELPER
# -------------------------------------------------------------------------
class WallFrame:
    """Local coordinate system for angled facade walls.
    +X = right along wall, +Y = into wall (depth), -Y = outward toward street, +Z = up.
    """
    def __init__(self, origin, yaw_deg=0.0):
        self.origin = Vector(origin)
        self.yaw = math.radians(yaw_deg)
        self.rot = Matrix.Rotation(self.yaw, 4, 'Z')
        self.mat = Matrix.Translation(self.origin) @ self.rot

    def world_pt(self, x, y, z):
        return self.mat @ Vector((x, y, z))

    def box(self, name, x, y, z, sx, sy, sz, mat, col, bevel=0.0):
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
        obj.matrix_world = self.mat @ Matrix.Translation((x, y, z))
        obj.data.materials.append(mat)
        link_obj(obj, col)
        return obj

    def textured_quad(self, name, x, y, z, w, h, mat, col, flip_x=False):
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        v0 = bm.verts.new((-w / 2, 0, -h / 2))
        v1 = bm.verts.new((w / 2, 0, -h / 2))
        v2 = bm.verts.new((w / 2, 0, h / 2))
        v3 = bm.verts.new((-w / 2, 0, h / 2))
        face = bm.faces.new((v0, v1, v2, v3))
        uv_layer = bm.loops.layers.uv.new("UVMap")
        uvs = [(0, 0), (1, 0), (1, 1), (0, 1)] if not flip_x else [(1, 0), (0, 0), (0, 1), (1, 1)]
        for loop, uv in zip(face.loops, uvs):
            loop[uv_layer].uv = uv
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        obj.matrix_world = self.mat @ Matrix.Translation((x, y, z))
        obj.data.materials.append(mat)
        link_obj(obj, col)
        return obj

    def cylinder(self, name, x, y, z, r, h, mat, col, segs=16, rot_x=0.0, rot_y=0.0):
        mesh = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs, radius1=r, radius2=r, depth=h)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(name, mesh)
        local_m = Matrix.Translation((x, y, z)) @ Euler((rot_x, rot_y, 0.0), 'XYZ').to_matrix().to_4x4()
        obj.matrix_world = self.mat @ local_m
        obj.data.materials.append(mat)
        link_obj(obj, col)
        return obj


# -------------------------------------------------------------------------
# PIERCED WALL BAY + REAL RECESSED WINDOW (ZERO BLOCKING WALLS!)
# -------------------------------------------------------------------------
def add_pierced_wall_bay(wf, x0, x1, z0, z1, wx, wz, ww, wh, wall_mat, M, col,
                         warm=True, panes=2, red_sill=False, depth=0.26, add_window=True):
    """Builds a real pierced wall bay [x0..x1] x [z0..z1] with a true physical opening
    centered at (wx, wz) of size (ww, wh) and depth `depth`, then inserts the recessed window!"""
    w_left = (wx - ww / 2) - x0
    w_right = x1 - (wx + ww / 2)
    h_bot = (wz - wh / 2) - z0
    h_top = z1 - (wz + wh / 2)

    # Bottom spandrel wall
    if h_bot > 0.01:
        wf.box("WallBot", (x0 + x1) / 2, depth / 2, z0 + h_bot / 2, x1 - x0, depth, h_bot, wall_mat, col, bevel=0.008)
    # Top lintel wall
    if h_top > 0.01:
        wf.box("WallTop", (x0 + x1) / 2, depth / 2, z1 - h_top / 2, x1 - x0, depth, h_top, wall_mat, col, bevel=0.008)
    # Left pier wall
    if w_left > 0.01:
        wf.box("WallPierL", x0 + w_left / 2, depth / 2, wz, w_left, depth, wh, wall_mat, col, bevel=0.008)
    # Right pier wall
    if w_right > 0.01:
        wf.box("WallPierR", x1 - w_right / 2, depth / 2, wz, w_right, depth, wh, wall_mat, col, bevel=0.008)

    if not add_window:
        return

    # Dark aluminum outer frame sitting neatly inside the pierced opening
    ft = 0.07
    wf.box("WinTop", wx, depth * 0.55, wz + wh / 2 - ft / 2, ww, depth * 0.85, ft, M["dark_metal"], col, bevel=0.006)
    wf.box("WinBot", wx, depth * 0.55, wz - wh / 2 + ft / 2, ww, depth * 0.85, ft, M["dark_metal"], col, bevel=0.006)
    wf.box("WinL", wx - ww / 2 + ft / 2, depth * 0.55, wz, ft, depth * 0.85, wh, M["dark_metal"], col, bevel=0.006)
    wf.box("WinR", wx + ww / 2 - ft / 2, depth * 0.55, wz, ft, depth * 0.85, wh, M["dark_metal"], col, bevel=0.006)

    # Solid dark interior backing right behind the glass
    wf.box("WinBack", wx, depth + 0.04, wz, ww + 0.04, 0.06, wh + 0.04, M["dark_metal"], col)

    # Unobstructed UV-mapped glowing/reflective sunset-sky glass pane!
    glass_mat = M["window_warm"] if warm else M["window_cool"]
    wf.textured_quad("WinGlass", wx, depth - 0.03, wz, ww - ft * 1.4, wh - ft * 1.4, glass_mat, col)

    # Crisp vertical sliding sash mullions in front of glass
    for i in range(1, panes):
        mx = wx - ww / 2 + (ww * i / panes)
        wf.box("WinMullV", mx, depth - 0.07, wz, 0.045, 0.055, wh - ft * 1.4, M["dark_metal"], col)
    # Horizontal transom bar
    wf.box("WinMullH", wx, depth - 0.07, wz + wh * 0.16, ww - ft * 1.4, 0.05, 0.04, M["dark_metal"], col)

    # Projecting sill ledge
    sill_mat = M["terracotta"] if red_sill else M["concrete"]
    wf.box("WinSill", wx, -0.07, wz - wh / 2 - 0.035, ww + 0.18, 0.24, 0.075, sill_mat, col, bevel=0.012)


def add_ac_unit(wf, x, y, z, M, col, scale=1.0, pipes_right=True):
    w, d, h = 0.78 * scale, 0.34 * scale, 0.56 * scale
    wf.box("AC_Case", x, y - d / 2, z, w, d, h, M["ac_body"], col, bevel=0.018)
    wf.textured_quad("AC_Face", x, y - d - 0.004, z, w * 0.94, h * 0.92, M["ac_front"], col)
    wf.box("AC_Top", x, y - d / 2, z + h / 2 + 0.01, w + 0.02, d + 0.02, 0.025, M["ac_body"], col, bevel=0.005)
    for bx in (-w * 0.34, w * 0.34):
        wf.box("AC_BrkH", x + bx, y - d * 0.45, z - h / 2 - 0.025, 0.045, d * 0.92, 0.04, M["dark_metal"], col)
        wf.box("AC_BrkV", x + bx, y - 0.02, z - h / 2 - 0.14, 0.045, 0.04, 0.25, M["dark_metal"], col)
    side = 1 if pipes_right else -1
    px = x + side * (w / 2 + 0.05)
    wf.cylinder("AC_PipeV", px, y - d * 0.35, z - 0.06, 0.024 * scale, h * 0.72, M["copper_pipe"], col, segs=10)
    wf.cylinder("AC_PipeIn", px, y - d * 0.18, z + h * 0.22, 0.024 * scale, d * 0.45, M["copper_pipe"], col, segs=10, rot_x=math.pi / 2)


def add_balcony(wf, x, z_floor, w, depth, M, col, add_planter=True):
    slab_h = 0.22
    wf.box("BalcSlab", x, -depth / 2, z_floor - slab_h / 2, w, depth, slab_h, M["concrete"], col, bevel=0.02)
    curb_h = 0.18
    wf.box("BalcCurbF", x, -depth + 0.06, z_floor + curb_h / 2, w, 0.12, curb_h, M["concrete"], col, bevel=0.01)
    wf.box("BalcCurbL", x - w / 2 + 0.06, -depth / 2, z_floor + curb_h / 2, 0.12, depth, curb_h, M["concrete"], col, bevel=0.01)
    wf.box("BalcCurbR", x + w / 2 - 0.06, -depth / 2, z_floor + curb_h / 2, 0.12, depth, curb_h, M["concrete"], col, bevel=0.01)

    rail_h = 0.94
    wf.box("RailTopF", x, -depth + 0.05, z_floor + rail_h, w, 0.05, 0.045, M["dark_metal"], col)
    wf.box("RailMidF", x, -depth + 0.05, z_floor + rail_h * 0.56, w, 0.03, 0.03, M["dark_metal"], col)
    wf.box("RailTopL", x - w / 2 + 0.05, -depth / 2, z_floor + rail_h, 0.05, depth, 0.045, M["dark_metal"], col)
    wf.box("RailTopR", x + w / 2 - 0.05, -depth / 2, z_floor + rail_h, 0.05, depth, 0.045, M["dark_metal"], col)

    n_bars = max(5, int(w / 0.24))
    for i in range(n_bars + 1):
        bx = x - w / 2 + 0.06 + (w - 0.12) * (i / n_bars)
        wf.box("BalusterF", bx, -depth + 0.05, z_floor + rail_h / 2 + 0.08, 0.025, 0.025, rail_h - 0.16, M["dark_metal"], col)
    for sx in (x - w / 2 + 0.05, x + w / 2 - 0.05):
        for j in range(1, 4):
            by = -depth * (j / 4.0)
            wf.box("BalusterS", sx, by, z_floor + rail_h / 2 + 0.08, 0.025, 0.025, rail_h - 0.16, M["dark_metal"], col)

    if add_planter:
        px = x + w * 0.24
        py = -depth + 0.24
        wf.box("Planter", px, py, z_floor + 0.16, 0.52, 0.22, 0.20, M["pot"], col, bevel=0.015)
        for ox, oz, r in [(-0.14, 0.31, 0.13), (0.0, 0.35, 0.15), (0.14, 0.30, 0.12)]:
            mesh = bpy.data.meshes.new("Bush")
            bm = bmesh.new()
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
            bm.to_mesh(mesh)
            bm.free()
            obj = bpy.data.objects.new("Bush", mesh)
            obj.matrix_world = wf.mat @ Matrix.Translation((px + ox, py, z_floor + oz))
            obj.data.materials.append(M["foliage"])
            link_obj(obj, col)


def add_sagging_cable(p0, p1, sag, radius, mat, col, name="Cable"):
    curve_data = bpy.data.curves.new(name, type='CURVE')
    curve_data.dimensions = '3D'
    curve_data.bevel_depth = radius
    curve_data.bevel_resolution = 3
    spline = curve_data.splines.new('POLY')
    n_pts = 14
    spline.points.add(n_pts - 1)
    v0, v1 = Vector(p0), Vector(p1)
    for i in range(n_pts):
        t = i / (n_pts - 1)
        pt = v0.lerp(v1, t)
        pt.z -= sag * 4.0 * t * (1.0 - t)
        spline.points[i].co = (pt.x, pt.y, pt.z, 1.0)
    obj = bpy.data.objects.new(name, curve_data)
    obj.data.materials.append(mat)
    link_obj(obj, col)
    return obj


def add_aframe_board(origin, yaw_deg, w, h, tex_mat, frame_mat, col, name="AFrame"):
    wf = WallFrame(origin, yaw_deg)
    tilt = math.radians(14)
    for side, sgn in [("Front", -1), ("Back", 1)]:
        m_board = bpy.data.meshes.new(f"{name}_{side}")
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=(w, 0.04, h), verts=bm.verts)
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=0.008, segments=1, affect='EDGES', clamp_overlap=True)
        bm.to_mesh(m_board)
        bm.free()
        obj = bpy.data.objects.new(f"{name}_{side}", m_board)
        local_m = Matrix.Translation((0, sgn * 0.14, h * 0.5)) @ Matrix.Rotation(sgn * tilt, 4, 'X')
        obj.matrix_world = wf.mat @ local_m
        obj.data.materials.append(frame_mat)
        link_obj(obj, col)

    q_mesh = bpy.data.meshes.new(f"{name}_Face")
    bm = bmesh.new()
    vw, vh = w * 0.88, h * 0.84
    v0 = bm.verts.new((-vw / 2, 0, -vh / 2))
    v1 = bm.verts.new((vw / 2, 0, -vh / 2))
    v2 = bm.verts.new((vw / 2, 0, vh / 2))
    v3 = bm.verts.new((-vw / 2, 0, vh / 2))
    face = bm.faces.new((v0, v1, v2, v3))
    uv_layer = bm.loops.layers.uv.new("UVMap")
    for loop, uv in zip(face.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        loop[uv_layer].uv = uv
    bm.to_mesh(q_mesh)
    bm.free()
    q_obj = bpy.data.objects.new(f"{name}_Face", q_mesh)
    local_q = Matrix.Translation((0, -0.14, h * 0.5)) @ Matrix.Rotation(-tilt, 4, 'X') @ Matrix.Translation((0, -0.025, 0.02))
    q_obj.matrix_world = wf.mat @ local_q
    q_obj.data.materials.append(tex_mat)
    link_obj(q_obj, col)


# -------------------------------------------------------------------------
# MAIN BUILDING BUILDER (Hero 4-Story Chamfered Corner Ramen Shop + Annex)
# -------------------------------------------------------------------------
def build_hero_corner_building(M, col):
    H_GROUND = 3.20
    H_FLOOR = 2.80
    H_TOTAL = H_GROUND + 3 * H_FLOOR  # 11.60m
    H_PARAPET = H_TOTAL + 0.60

    wf_center = WallFrame((0.0, -2.6, 0.0), yaw_deg=0.0)
    wf_left = WallFrame((-1.6, -2.6, 0.0), yaw_deg=-38.0)
    wf_right = WallFrame((1.6, -2.6, 0.0), yaw_deg=38.0)

    # 1. SOLID INTERIOR BUILDING CORE (shrunk 0.45m behind facades so zero window blocking!)
    p_cl = Vector((-1.6, -2.6))
    p_cr = Vector((1.6, -2.6))
    wing_len = 4.2
    ang = math.radians(38.0)
    p_ll = Vector((-1.6 - wing_len * math.cos(ang), -2.6 + wing_len * math.sin(ang)))
    p_rr = Vector((1.6 + wing_len * math.cos(ang), -2.6 + wing_len * math.sin(ang)))
    p_bl = Vector((p_ll.x + 2.2, p_ll.y + 5.2))
    p_br = Vector((p_rr.x - 2.2, p_rr.y + 5.2))

    mesh = bpy.data.meshes.new("Hero_Core_Mass")
    bm = bmesh.new()
    ring_pts = [p_cl, p_cr, p_rr, p_br, p_bl, p_ll]
    centroid = Vector((0.0, 1.6))
    inner_pts = [p + (centroid - p).normalized() * 0.55 for p in ring_pts]
    bot_v = [bm.verts.new((p.x, p.y, 0.0)) for p in inner_pts]
    top_v = [bm.verts.new((p.x, p.y, H_TOTAL)) for p in inner_pts]
    bm.faces.new(list(reversed(bot_v)))
    bm.faces.new(top_v)
    for i in range(len(inner_pts)):
        ni = (i + 1) % len(inner_pts)
        bm.faces.new((bot_v[i], bot_v[ni], top_v[ni], top_v[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(mesh)
    bm.free()
    core_obj = bpy.data.objects.new("Hero_Core_Mass", mesh)
    core_obj.data.materials.append(M["stucco_sage"])
    link_obj(core_obj, col)

    # -----------------------------------------------------------------
    # 2. CENTER CHAMFERED FACE (Pierced Cream Stucco + Teal Pilasters!)
    # -----------------------------------------------------------------
    for sx in (-1.56, 1.56):
        wf_center.box("Center_Pilaster", sx, -0.05, H_PARAPET / 2, 0.34, 0.42, H_PARAPET + 0.06, M["pilaster_teal"], col, bevel=0.025)
    wf_center.box("Center_Cornice", 0.0, -0.14, H_GROUND - 0.14, 3.48, 0.46, 0.34, M["cornice_teal"], col, bevel=0.02)

    # Ground Floor Ramen Shop Entrance
    wf_center.box("SignBox_Center", 0.0, -0.10, H_GROUND - 0.62, 2.94, 0.18, 0.64, M["crimson_trim"], col, bevel=0.012)
    wf_center.textured_quad("SignFace_Center", 0.0, -0.20, H_GROUND - 0.62, 2.86, 0.58, M["sign_tsubame_h"], col)

    # Warm glowing recessed interior alcove
    wf_center.box("Ramen_Interior_Glow", 0.0, 0.48, 1.18, 2.65, 0.10, 2.35, M["interior_glow"], col)
    wf_center.box("DoorPostL", -1.26, 0.08, 1.15, 0.24, 0.36, 2.30, M["wood_warm"], col, bevel=0.01)
    wf_center.box("DoorPostR", 1.26, 0.08, 1.15, 0.24, 0.36, 2.30, M["wood_warm"], col, bevel=0.01)
    wf_center.box("DoorDadoL", -0.82, 0.16, 0.45, 0.68, 0.10, 0.85, M["wood_warm"], col, bevel=0.008)
    wf_center.box("DoorDadoR", 0.82, 0.16, 0.45, 0.68, 0.10, 0.85, M["wood_warm"], col, bevel=0.008)
    for lx in (-0.98, -0.72, -0.46, 0.46, 0.72, 0.98):
        wf_center.box("DoorSlat", lx, 0.18, 1.15, 0.04, 0.04, 2.15, M["wood_warm"], col)
    for lx in (-0.34, 0.34):
        wf_center.cylinder("Lantern", lx, 0.28, 1.48, 0.11, 0.26, M["lantern_red"], col, segs=12)

    # 3-panel Cream Noren doorway curtain
    wf_center.cylinder("NorenRod", 0.0, -0.14, 2.26, 0.025, 2.68, M["wood_warm"], col, segs=10, rot_y=math.pi / 2)
    wf_center.box("NorenBack", 0.0, -0.12, 1.84, 2.48, 0.03, 0.84, M["noren"], col)
    wf_center.textured_quad("NorenFront", 0.0, -0.142, 1.84, 2.48, 0.84, M["noren"], col)

    # Upper Floors Center (Floors 2, 3, 4) — PIERCED WALL BAYS WITH REAL RECESSED WINDOWS!
    for fl in range(3):
        z0 = H_GROUND + fl * H_FLOOR
        z1 = z0 + H_FLOOR
        add_pierced_wall_bay(
            wf_center, -1.42, 1.42, z0, z1,
            0.0, z0 + 1.56, 1.94, 1.44,
            M["stucco_cream"], M, col,
            warm=(fl in (0, 1)), panes=2, red_sill=(fl == 1), depth=0.28
        )
        if fl in (1, 2):
            wf_center.box("RedStripe", 0.0, -0.05, z0 + 0.07, 2.94, 0.14, 0.13, M["terracotta"], col, bevel=0.012)
    # Parapet wall above Floor 4
    wf_center.box("Center_ParapetWall", 0.0, 0.14, H_TOTAL + 0.30, 2.96, 0.28, 0.60, M["stucco_cream"], col, bevel=0.01)

    # Hero AC units on Center Face + 3 square vents
    add_ac_unit(wf_center, -0.52, -0.02, H_GROUND + 0.42, M, col, scale=1.06, pipes_right=False)
    for vx in (0.18, 0.50, 0.82):
        wf_center.box("WallVent", vx, -0.03, H_GROUND + 0.40, 0.22, 0.08, 0.22, M["concrete"], col, bevel=0.01)
        wf_center.box("WallVentHole", vx, -0.072, H_GROUND + 0.40, 0.14, 0.02, 0.14, M["dark_metal"], col)
    add_ac_unit(wf_center, -0.46, -0.02, H_GROUND + 2 * H_FLOOR + 0.46, M, col, scale=0.94, pipes_right=False)

    # Gently sagging black utility cable across Center Face
    c0 = wf_center.world_pt(-1.42, -0.14, H_GROUND + H_FLOOR + 0.62)
    c1 = wf_center.world_pt(1.42, -0.14, H_GROUND + H_FLOOR + 0.62)
    add_sagging_cable(c0, c1, sag=0.28, radius=0.018, mat=M["cable"], col=col, name="Center_Cable")

    # -----------------------------------------------------------------
    # 3. LEFT ANGLED WING (Pierced Sage Stucco, Balconies, Shutter, AC!)
    # -----------------------------------------------------------------
    wf_left.box("Left_End_Pilaster", -4.15, -0.04, H_PARAPET / 2, 0.30, 0.38, H_PARAPET + 0.06, M["pilaster_teal"], col, bevel=0.02)
    wf_left.box("Left_Cornice", -2.1, -0.14, H_GROUND - 0.14, 4.35, 0.44, 0.34, M["cornice_teal"], col, bevel=0.02)
    wf_left.box("SignBox_Left", -2.05, -0.10, H_GROUND - 0.62, 3.85, 0.16, 0.56, M["crimson_trim"], col, bevel=0.01)
    wf_left.textured_quad("SignFace_Left", -2.05, -0.19, H_GROUND - 0.62, 3.76, 0.50, M["sign_ramen_side"], col)

    # Ground floor shutter bay
    wf_left.box("ShutterFrameL", -3.80, 0.06, 1.16, 0.45, 0.30, 2.32, M["cornice_teal"], col, bevel=0.01)
    wf_left.box("ShutterFrameR", -0.25, 0.06, 1.16, 0.42, 0.30, 2.32, M["cornice_teal"], col, bevel=0.01)
    wf_left.box("ShutterBoxTop", -2.00, -0.04, 2.28, 3.30, 0.26, 0.24, M["dark_metal"], col, bevel=0.01)
    wf_left.textured_quad("ShutterFace", -2.00, 0.08, 1.08, 3.12, 2.16, M["shutter"], col)
    for rz in [0.20 + i * 0.18 for i in range(11)]:
        wf_left.box("ShutterRib", -2.00, 0.055, rz, 3.10, 0.035, 0.04, M["concrete"], col)

    # Upper Floors Left Wing — PIERCED WALL BAYS + BALCONIES!
    for fl in range(3):
        z0 = H_GROUND + fl * H_FLOOR
        z1 = z0 + H_FLOOR
        add_pierced_wall_bay(
            wf_left, -4.05, -0.05, z0, z1,
            -2.05, z0 + 1.52, 2.48, 1.38,
            M["stucco_sage"], M, col,
            warm=(fl == 1), panes=3, depth=0.28
        )
        if fl in (1, 2):
            add_balcony(wf_left, -2.10, z0 + 0.05, 3.22, 0.88, M, col, add_planter=(fl == 1))
        else:
            wf_left.box("Left_Ledge2", -2.10, -0.10, z0 + 0.08, 3.80, 0.26, 0.16, M["concrete"], col, bevel=0.012)
    wf_left.box("Left_ParapetWall", -2.05, 0.14, H_TOTAL + 0.30, 4.05, 0.28, 0.60, M["stucco_sage"], col, bevel=0.01)
    add_ac_unit(wf_left, -3.20, -0.02, H_GROUND + 0.56, M, col, scale=0.96, pipes_right=True)
    add_ac_unit(wf_left, -3.35, -0.02, H_GROUND + H_FLOOR + 1.48, M, col, scale=0.88, pipes_right=True)

    # -----------------------------------------------------------------
    # 4. RIGHT ANGLED WING (Open Glowing Ramen Counter, Pillar, Vert Sign!)
    # -----------------------------------------------------------------
    wf_right.box("Right_Cornice", 2.1, -0.14, H_GROUND - 0.14, 4.35, 0.44, 0.34, M["cornice_teal"], col, bevel=0.02)
    wf_right.box("Right_Canopy", 2.45, -0.82, H_GROUND - 0.18, 3.10, 1.55, 0.32, M["cornice_teal"], col, bevel=0.025)
    wf_right.cylinder("Canopy_Pillar", 3.45, -1.25, (H_GROUND - 0.32) / 2, 0.22, H_GROUND - 0.30, M["concrete"], col, segs=20)
    wf_right.box("Canopy_Light", 2.35, -0.85, H_GROUND - 0.35, 0.72, 0.32, 0.04, M["interior_glow"], col)

    wf_right.box("SignBox_Right", 1.95, -0.10, H_GROUND - 0.62, 3.55, 0.16, 0.56, M["crimson_trim"], col, bevel=0.01)
    wf_right.textured_quad("SignFace_Right", 1.95, -0.19, H_GROUND - 0.62, 3.46, 0.50, M["sign_ramen_side"], col)

    # OPEN RAMEN COUNTER BAY (unobstructed glowing kitchen interior!)
    wf_right.box("Counter_Base", 1.95, 0.08, 0.52, 3.10, 0.48, 1.04, M["wood_warm"], col, bevel=0.012)
    wf_right.box("Counter_Ledge", 1.95, -0.16, 1.06, 3.18, 0.52, 0.08, M["wood_honey"], col, bevel=0.012)
    wf_right.box("Counter_PierL", 0.25, 0.18, 1.25, 0.36, 0.42, 2.50, M["wood_warm"], col, bevel=0.01)
    wf_right.box("Counter_PierR", 3.72, 0.18, 1.25, 0.58, 0.42, 2.50, M["stucco_sage"], col, bevel=0.01)
    # Recessed glowing kitchen back wall at y=+0.45
    wf_right.box("Counter_GlowBack", 1.95, 0.45, 1.72, 3.05, 0.08, 1.45, M["interior_glow"], col)
    # Hanging interior red lanterns + wooden shelf inside open ramen window!
    for lx in (1.15, 1.95, 2.75):
        wf_right.cylinder("Counter_Lantern", lx, 0.26, 2.08, 0.10, 0.22, M["lantern_red"], col, segs=12)
    # Ceramic ramen bowls sitting on the outdoor counter ledge
    for bx in (1.35, 2.15, 2.65):
        wf_right.cylinder("RamenBowl", bx, -0.22, 1.17, 0.12, 0.11, M["bowl_ceramic"], col, segs=14)
    # Glowing vertical "営業中" (Open) sign box
    wf_right.box("OpenBox", 0.34, -0.22, 1.48, 0.38, 0.20, 1.05, M["wood_warm"], col, bevel=0.012)
    wf_right.textured_quad("OpenFace", 0.34, -0.328, 1.48, 0.32, 0.96, M["sign_open_v"], col)

    # Upper Floors Right Wing — PIERCED WALL BAYS + BALCONIES!
    for fl in range(3):
        z0 = H_GROUND + fl * H_FLOOR
        z1 = z0 + H_FLOOR
        add_pierced_wall_bay(
            wf_right, 0.05, 4.15, z0, z1,
            2.05, z0 + 1.52, 2.38, 1.38,
            M["stucco_sage"], M, col,
            warm=(fl == 0), panes=3, depth=0.28
        )
        add_balcony(wf_right, 2.10, z0 + 0.05, 3.12, 0.86, M, col, add_planter=(fl == 2))
    wf_right.box("Right_ParapetWall", 2.10, 0.14, H_TOTAL + 0.30, 4.15, 0.28, 0.60, M["stucco_sage"], col, bevel=0.01)
    add_ac_unit(wf_right, 3.25, -0.02, H_GROUND + H_FLOOR + 0.65, M, col, scale=0.92, pipes_right=False)
    add_ac_unit(wf_right, 3.25, -0.02, H_GROUND + 2 * H_FLOOR + 0.65, M, col, scale=0.92, pipes_right=False)

    # Hero Vertical Hanging Signboard ("中華そば つばめ")
    sign_x, sign_y, sign_z = 3.72, -1.05, H_GROUND + 2.85
    wf_right.box("VertSign_Frame", sign_x, sign_y, sign_z, 1.24, 0.26, 3.85, M["crimson_trim"], col, bevel=0.02)
    wf_right.textured_quad("VertSign_Front", sign_x, sign_y - 0.136, sign_z, 1.16, 3.74, M["sign_tsubame_v"], col)
    wf_right.textured_quad("VertSign_Back", sign_x, sign_y + 0.136, sign_z, 1.16, 3.74, M["sign_tsubame_v"], col, flip_x=True)
    for bz in (sign_z - 1.35, sign_z + 1.35):
        wf_right.box("VertSign_Brk", sign_x, -0.52, bz, 0.10, 1.05, 0.10, M["dark_metal"], col)

    # -----------------------------------------------------------------
    # 5. RIGHT ADJOINING CREAM ANNEX BUILDING (Pierced windows + "24" sign!)
    # -----------------------------------------------------------------
    annex_origin = wf_right.world_pt(4.15, 0.15, 0.0)
    wf_annex = WallFrame(annex_origin, yaw_deg=38.0)
    H_ANNEX = H_TOTAL - 0.55
    # Back mass starting behind y=0.35 so front pierced bays are 100% open!
    wf_annex.box("Annex_BackMass", 2.15, 2.20, H_ANNEX / 2, 4.30, 3.55, H_ANNEX, M["stucco_cream"], col, bevel=0.02)
    wf_annex.box("Annex_Parapet", 2.15, 1.95, H_ANNEX + 0.26, 4.42, 4.02, 0.52, M["concrete"], col, bevel=0.02)
    wf_annex.box("Annex_Canopy", 2.15, -0.45, H_GROUND - 0.18, 4.35, 0.95, 0.30, M["cornice_teal"], col, bevel=0.02)

    # Ground floor pierced shopfront window
    add_pierced_wall_bay(
        wf_annex, 0.0, 4.30, 0.0, H_GROUND,
        2.05, 1.48, 3.25, 2.25,
        M["stucco_cream"], M, col,
        warm=False, panes=4, depth=0.32
    )
    # Upper floor pierced windows & balconies
    for fl in range(3):
        z0 = H_GROUND + fl * H_FLOOR
        z1 = min(H_ANNEX, z0 + H_FLOOR)
        if z1 - z0 > 1.8:
            add_pierced_wall_bay(
                wf_annex, 0.0, 4.30, z0, z1,
                2.05, z0 + 1.42, 2.55, 1.32,
                M["stucco_cream"], M, col,
                warm=(fl == 2), panes=3, depth=0.32
            )
            if fl in (0, 1):
                add_balcony(wf_annex, 2.05, z0 + 0.05, 2.85, 0.72, M, col, add_planter=False)
    add_ac_unit(wf_annex, 0.85, -0.02, H_GROUND + H_FLOOR + 0.52, M, col, scale=0.90, pipes_right=True)
    wf_annex.box("Sign24_Box", 4.18, -0.58, H_GROUND + 2.25, 0.98, 0.22, 1.12, M["cornice_teal"], col, bevel=0.015)
    wf_annex.textured_quad("Sign24_Face", 4.18, -0.695, H_GROUND + 2.25, 0.90, 1.04, M["sign_24h"], col)

    # -----------------------------------------------------------------
    # 6. ROOFTOP SILHOUETTE (Parapet, Stairwell Penthouse, Water Tank, Antenna!)
    # -----------------------------------------------------------------
    wf_roof = WallFrame((0.0, 0.5, H_TOTAL), yaw_deg=0.0)
    wf_center.box("RoofCap_C", 0.0, 0.04, H_PARAPET + 0.06, 3.56, 0.42, 0.16, M["concrete"], col, bevel=0.02)
    wf_left.box("RoofCap_L", -2.10, 0.04, H_PARAPET + 0.06, 4.40, 0.42, 0.16, M["concrete"], col, bevel=0.02)
    wf_right.box("RoofCap_R", 2.10, 0.04, H_PARAPET + 0.06, 4.40, 0.42, 0.16, M["concrete"], col, bevel=0.02)
    wf_roof.box("Penthouse", -0.8, 0.4, 1.30, 2.8, 2.6, 2.6, M["concrete"], col, bevel=0.025)
    wf_roof.box("PenthouseCap", -0.8, 0.4, 2.65, 3.0, 2.8, 0.18, M["cornice_teal"], col, bevel=0.02)
    wf_roof.cylinder("WaterTank", 1.7, 0.2, 2.10, 0.85, 1.75, M["ac_body"], col, segs=20)
    wf_roof.cylinder("WaterTankCap", 1.7, 0.2, 3.02, 0.90, 0.12, M["dark_metal"], col, segs=20)
    for lx, ly in [(-0.52, -0.52), (0.52, -0.52), (-0.52, 0.52), (0.52, 0.52)]:
        wf_roof.box("TankLeg", 1.7 + lx, 0.2 + ly, 0.65, 0.10, 0.10, 1.35, M["dark_metal"], col)
    wf_roof.cylinder("AntennaMast", -1.8, -0.4, 3.55, 0.03, 2.2, M["dark_metal"], col, segs=8)
    wf_roof.box("AntennaCross1", -1.8, -0.4, 4.25, 1.15, 0.03, 0.03, M["dark_metal"], col)
    wf_roof.box("AntennaCross2", -1.8, -0.4, 3.85, 0.85, 0.03, 0.03, M["dark_metal"], col)

    # Street-level Ramen Menu A-frame board
    menu_pos = wf_left.world_pt(-3.55, -0.78, 0.0)
    add_aframe_board(menu_pos, yaw_deg=-26.0, w=0.72, h=1.18, tex_mat=M["menu_aframe"], frame_mat=M["wood_warm"], col=col, name="MenuBoard")


# -------------------------------------------------------------------------
# LEFT ADJOINING 3-STORY CAMERA SHOP ("ニッコーカメラ") — WITH OPEN VITRINES!
# -------------------------------------------------------------------------
def build_camera_shop(M, col):
    wf = WallFrame((-7.45, 0.75, 0.0), yaw_deg=-12.0)
    w, d = 4.6, 4.2
    h_g = 3.05
    h_tot = 9.25

    # Back mass recessed behind y=0.35 so front vitrines & windows are completely unobstructed!
    wf.box("Cam_UpperBack", 0.0, d / 2 + 0.22, h_g + (h_tot - h_g) / 2, w, d - 0.36, h_tot - h_g, M["slate_blue"], col, bevel=0.02)
    wf.box("Cam_GroundBack", 0.0, d / 2 + 0.24, h_g / 2, w + 0.12, d - 0.38, h_g, M["wood_honey"], col, bevel=0.02)

    # Upper 2 floors pierced slate-blue facade with real recessed windows!
    add_pierced_wall_bay(wf, -w / 2, w / 2, h_g, h_g + 3.10, 0.0, h_g + 1.50, 3.45, 1.55, M["slate_blue"], M, col, warm=True, panes=3, depth=0.30)
    add_pierced_wall_bay(wf, -w / 2, w / 2, h_g + 3.10, h_tot, 0.0, h_g + 4.55, 3.45, 1.55, M["slate_blue"], M, col, warm=False, panes=3, depth=0.30)

    for rx in [-2.18, -1.78, 1.78, 2.18]:
        wf.box("Cam_Rib", rx, -0.05, h_g + (h_tot - h_g) / 2, 0.18, 0.16, h_tot - h_g, M["slate_blue"], col, bevel=0.015)
    wf.box("Cam_RoofCap", 0.0, d / 2, h_tot + 0.18, w + 0.22, d + 0.22, 0.36, M["dark_metal"], col, bevel=0.02)

    # Ground floor timber storefront framing around recessed illuminated vitrines!
    # Top timber fascia band (z=2.05..3.05)
    wf.box("Cam_TopTimber", 0.0, 0.14, 2.55, w + 0.16, 0.36, 1.00, M["wood_honey"], col, bevel=0.015)
    # Bottom timber plinth (z=0.0..0.38)
    wf.box("Cam_BotTimber", 0.0, 0.14, 0.19, w + 0.16, 0.36, 0.38, M["wood_honey"], col, bevel=0.01)
    # Vertical timber columns separating left vitrine, center door, right vitrine
    for px, pw in [(-2.16, 0.42), (-0.42, 0.22), (0.42, 0.22), (2.16, 0.42)]:
        wf.box("Cam_Post", px, 0.14, 1.22, pw, 0.36, 1.72, M["wood_honey"], col, bevel=0.01)
    for pz in [2.15, 2.98]:
        wf.box("Cam_PlankTrim", 0.0, -0.08, pz, w + 0.24, 0.08, 0.06, M["wood_warm"], col)

    # Cream "ニッコーカメラ" signboard
    wf.box("Cam_SignBox", 0.0, -0.10, 2.58, 3.40, 0.16, 0.64, M["wood_warm"], col, bevel=0.012)
    wf.textured_quad("Cam_SignFace", 0.0, -0.186, 2.58, 3.30, 0.56, M["sign_nikko"], col)

    # Two OPEN illuminated glass display vitrines with miniature SLR cameras!
    for vx in (-1.29, 1.29):
        wf.box("VitrineGlow", vx, 0.32, 1.22, 1.52, 0.06, 1.66, M["vitrine_glow"], col)
        wf.box("VitrineShelf1", vx, 0.16, 0.92, 1.50, 0.26, 0.05, M["concrete"], col)
        wf.box("VitrineShelf2", vx, 0.16, 1.48, 1.50, 0.26, 0.05, M["concrete"], col)
        for sz in (1.03, 1.59):
            for cx in (-0.42, 0.0, 0.42):
                wf.box("MiniCamBody", vx + cx, 0.14, sz, 0.18, 0.11, 0.12, M["dark_metal"], col)
                wf.cylinder("MiniCamLens", vx + cx, 0.07, sz, 0.046, 0.08, M["dark_metal"], col, segs=10, rot_x=math.pi / 2)
    # Center timber door with recessed glass upper pane
    wf.box("CamDoorBot", 0.0, 0.16, 0.60, 0.66, 0.12, 0.90, M["wood_warm"], col, bevel=0.01)
    wf.textured_quad("CamDoorGlass", 0.0, 0.18, 1.52, 0.56, 0.88, M["window_warm"], col)

    # Small red projecting blade sign on left side
    wf.box("CamBladeSign", -2.38, -0.28, h_g + 1.55, 0.14, 0.56, 1.55, M["terracotta"], col, bevel=0.012)

    # Iconic Yellow "35 FILM" A-frame stand on sidewalk in front!
    film_pos = wf.world_pt(-1.85, -1.05, 0.0)
    add_aframe_board(film_pos, yaw_deg=-18.0, w=0.78, h=1.08, tex_mat=M["sign_35film"], frame_mat=M["dark_metal"], col=col, name="Sign_35Film")


# -------------------------------------------------------------------------
# STREET, SIDEWALK CURB & BACKGROUND ANIME CITY CONTEXT
# -------------------------------------------------------------------------
def build_street_and_context(M, col):
    wf_st = WallFrame((0.0, 0.0, 0.0), 0.0)
    wf_st.box("Street_Asphalt", 0.0, 2.0, -0.05, 80.0, 80.0, 0.10, M["asphalt"], col)

    # Raised sidewalk curb apron hugging the corner building
    wf_curb = WallFrame((0.0, -2.6, 0.0), 0.0)
    wf_curb.box("Curb_Center", 0.0, -0.25, 0.04, 4.1, 1.25, 0.08, M["curb"], col, bevel=0.015)

    # Background Left Stepped Retro Teal & Cream Tower
    wf_bgl = WallFrame((-10.2, 7.2, 0.0), yaw_deg=-20.0)
    for i in range(6):
        z_b = 3.2 + i * 2.15
        wf_bgl.box(f"BGL_Teal_{i}", 0.0, 0.0, z_b, 6.4, 5.2, 1.35, M["bg_teal"], col, bevel=0.35)
        wf_bgl.box(f"BGL_Cream_{i}", 0.0, 0.0, z_b + 1.05, 6.65, 5.45, 0.68, M["bg_cream"], col, bevel=0.22)
    wf_bgl.box("BGL_Base", 0.0, 1.0, 1.6, 4.6, 4.2, 3.2, M["bg_teal"], col)

    # Background Right Tall Blue-Grey Anime Office Towers (pushed further back for clean hero sky!)
    wf_bgr1 = WallFrame((13.5, 16.5, 0.0), yaw_deg=26.0)
    wf_bgr1.box("BGR_Tower1", 0.0, 0.0, 12.0, 7.5, 6.5, 24.0, M["bg_tower"], col, bevel=0.05)

    wf_bgr2 = WallFrame((19.5, 12.0, 0.0), yaw_deg=32.0)
    wf_bgr2.box("BGR_Tower2", 0.0, 0.0, 7.5, 6.0, 5.5, 15.0, M["bg_tower"], col, bevel=0.05)

    # Distant muted backdrop tower behind center-left
    wf_bgc = WallFrame((-3.2, 19.5, 0.0), yaw_deg=8.0)
    wf_bgc.box("BGC_Tower", 0.0, 0.0, 11.5, 7.8, 6.0, 23.0, M["bg_tower"], col, bevel=0.05)

    # Offscreen foreground shadow-caster block (casts that crisp diagonal anime street shadow across bottom-left!)
    wf_sh = WallFrame((-16.0, -14.5, 0.0), yaw_deg=15.0)
    wf_sh.box("Offscreen_ShadowCaster", 0.0, 0.0, 5.5, 12.0, 4.0, 11.0, M["asphalt"], col)


# -------------------------------------------------------------------------
# LIGHTING, ANIME DAYLIGHT SKY & HERO CAMERA
# -------------------------------------------------------------------------
def setup_lighting_and_camera(col):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    try:
        prefs = bpy.context.preferences.addons['cycles'].preferences
        prefs.refresh_devices()
        for dev_type in ('OPTIX', 'CUDA', 'HIP', 'ONEAPI'):
            prefs.compute_device_type = dev_type
            prefs.refresh_devices()
            gpus = [d for d in prefs.devices if d.type == dev_type]
            if gpus:
                for d in gpus:
                    d.use = True
                scene.cycles.device = 'GPU'
                print(f"Using Cycles GPU: {dev_type}")
                break
    except Exception as e:
        print("Cycles GPU check fallback to CPU:", e)

    scene.cycles.samples = 64
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.cycles.glossy_bounces = 4

    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'

    scene.view_settings.view_transform = 'AgX'
    try:
        scene.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        scene.view_settings.look = 'None'
    scene.view_settings.exposure = -0.45

    # Crisp Anime Daylight Sky World (Nishita)
    world = bpy.data.worlds.new("Anime_Daylight_World")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 0.42
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = 'NISHITA'
    sky.sun_disc = True
    sky.sun_size = math.radians(0.9)
    sky.sun_intensity = 1.65
    sky.sun_elevation = math.radians(28.0)
    sky.sun_rotation = math.radians(-58.0)
    sky.altitude = 120.0
    sky.air_density = 1.1
    sky.dust_density = 0.75
    sky.ozone_density = 2.0  # Crisp clear anime sky blue!
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Warm interior point lights
    def add_point(name, loc, energy, color, radius=0.35):
        ld = bpy.data.lights.new(name, type='POINT')
        ld.energy = energy
        ld.color = color
        ld.shadow_soft_size = radius
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        link_obj(lo, col)

    add_point("Ramen_Interior_Light", (0.0, -2.35, 1.55), 180.0, (1.0, 0.70, 0.32), 0.32)
    add_point("Ramen_Counter_Light", (2.95, -1.35, 1.70), 150.0, (1.0, 0.74, 0.38), 0.35)
    add_point("Cam_Shop_Light", (-7.15, 0.65, 1.45), 110.0, (1.0, 0.88, 0.65), 0.40)

    # Wide Street-Level Hero Camera (shows street asphalt + full 4 stories + rooftop + side shops!)
    cam_data = bpy.data.cameras.new("Hero_Camera")
    cam_data.lens = 25.0
    cam_data.clip_end = 300.0
    cam_obj = bpy.data.objects.new("Hero_Camera", cam_data)
    cam_obj.location = Vector((-1.10, -18.5, 2.55))
    target = Vector((0.15, -0.4, 5.65))
    direction = target - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    link_obj(cam_obj, col)
    scene.camera = cam_obj


def main():
    clear_scene()
    col_hero = get_or_create_collection("Hero_Corner_Building")
    col_cam = get_or_create_collection("Camera_Shop")
    col_ctx = get_or_create_collection("Street_And_Context")
    col_lgt = get_or_create_collection("Lights_And_Camera")

    M = init_materials()
    build_hero_corner_building(M, col_hero)
    build_camera_shop(M, col_cam)
    build_street_and_context(M, col_ctx)
    setup_lighting_and_camera(col_lgt)

    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved .blend:", OUT_BLEND)

    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered V2:", OUT_RENDER)


if __name__ == "__main__":
    main()
