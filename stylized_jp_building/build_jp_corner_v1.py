import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix, Euler

BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_jp_building"
TEX_DIR = os.path.join(BASE_DIR, "textures")
OUT_BLEND = os.path.join(BASE_DIR, "stylized_jp_corner_building.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_jp_corner_building.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v1_hero.png")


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
    img = bpy.data.images.load(path, check_existing=True)
    return img


# -------------------------------------------------------------------------
# STYLIZED ANIME MATERIALS (with AO -> ColorRamp -> Multiply crevice shading)
# -------------------------------------------------------------------------
MAT_CACHE = {}


def make_anime_mat(name, base_color=(0.8, 0.8, 0.8), roughness=0.78, metallic=0.0,
                   tex_file=None, tex_scale=(1.0, 1.0), ao_strength=0.42, ao_dist=0.55,
                   emission_color=None, emission_strength=0.0, bump_strength=0.0,
                   specular=0.25, use_uv=False):
    if name in MAT_CACHE:
        return MAT_CACHE[name]
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    nt = mat.node_tree
    nodes = nt.nodes
    links = nt.links
    nodes.clear()

    out = nodes.new("ShaderNodeOutputMaterial")
    out.location = (600, 0)

    bsdf = nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (280, 0)
    bsdf.inputs["Roughness"].default_value = roughness
    bsdf.inputs["Metallic"].default_value = metallic
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = specular

    if emission_color is not None and emission_strength > 0.0:
        bsdf.inputs["Emission Color"].default_value = (*emission_color, 1.0)
        bsdf.inputs["Emission Strength"].default_value = emission_strength

    # Base color source: either image texture or solid color
    if tex_file:
        tex = nodes.new("ShaderNodeTexImage")
        tex.location = (-360, 180)
        tex.image = load_image(tex_file)
        tex.extension = 'REPEAT' if not use_uv else 'CLIP'

        if not use_uv:
            tc = nodes.new("ShaderNodeTexCoord")
            tc.location = (-780, 180)
            mp = nodes.new("ShaderNodeMapping")
            mp.location = (-580, 180)
            mp.inputs["Scale"].default_value = (tex_scale[0], tex_scale[1], 1.0)
            tex.projection = 'BOX'
            tex.projection_blend = 0.25
            links.new(tc.outputs["Object"], mp.inputs["Vector"])
            links.new(mp.outputs["Vector"], tex.inputs["Vector"])
        base_socket = tex.outputs["Color"]
        if emission_strength > 0.0 and emission_color is None:
            links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
            bsdf.inputs["Emission Strength"].default_value = emission_strength
    else:
        rgb = nodes.new("ShaderNodeRGB")
        rgb.location = (-260, 180)
        rgb.outputs["Color"].default_value = (*base_color, 1.0)
        base_socket = rgb.outputs["Color"]

    # Ambient Occlusion crevice multiplier (from LOi4IBagelQ tutorial!)
    if ao_strength > 0.0:
        ao = nodes.new("ShaderNodeAmbientOcclusion")
        ao.location = (-360, -120)
        ao.samples = 8
        ao.inputs["Distance"].default_value = ao_dist

        ramp = nodes.new("ShaderNodeValToRGB")
        ramp.location = (-160, -120)
        ramp.color_ramp.elements[0].position = 0.15
        ramp.color_ramp.elements[0].color = (0.35, 0.36, 0.42, 1.0)  # Cool anime shadow tint
        ramp.color_ramp.elements[1].position = 0.88
        ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
        links.new(ao.outputs["AO"], ramp.inputs["Fac"])

        mix_ao = nodes.new("ShaderNodeMix")
        mix_ao.data_type = 'RGBA'
        mix_ao.blend_type = 'MULTIPLY'
        mix_ao.location = (60, 100)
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
        noise.inputs["Scale"].default_value = 18.0
        noise.inputs["Detail"].default_value = 5.0
        bump = nodes.new("ShaderNodeBump")
        bump.location = (-60, -340)
        bump.inputs["Strength"].default_value = bump_strength
        bump.inputs["Distance"].default_value = 0.015
        links.new(tc_b.outputs["Object"], noise.inputs["Vector"])
        links.new(noise.outputs["Fac"], bump.inputs["Height"])
        links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    MAT_CACHE[name] = mat
    return mat


def init_materials():
    m = {}
    m["stucco_cream"] = make_anime_mat(
        "Stucco_Cream", tex_file="stucco_cream.png", tex_scale=(0.28, 0.28),
        roughness=0.84, ao_strength=0.52, ao_dist=0.75, bump_strength=0.06
    )
    m["stucco_sage"] = make_anime_mat(
        "Stucco_Sage", tex_file="stucco_sage.png", tex_scale=(0.28, 0.28),
        roughness=0.82, ao_strength=0.55, ao_dist=0.75, bump_strength=0.06
    )
    m["pilaster_teal"] = make_anime_mat(
        "Pilaster_Teal", base_color=(0.24, 0.39, 0.34), roughness=0.76,
        ao_strength=0.5, ao_dist=0.6, bump_strength=0.04
    )
    m["cornice_teal"] = make_anime_mat(
        "Cornice_Teal", base_color=(0.10, 0.26, 0.27), roughness=0.68,
        ao_strength=0.5, ao_dist=0.65
    )
    m["terracotta"] = make_anime_mat(
        "Terracotta_Accent", base_color=(0.64, 0.20, 0.14), roughness=0.72,
        ao_strength=0.45, ao_dist=0.4
    )
    m["concrete"] = make_anime_mat(
        "Concrete_Balcony", base_color=(0.66, 0.65, 0.59), roughness=0.86,
        ao_strength=0.55, ao_dist=0.65, bump_strength=0.07
    )
    m["dark_metal"] = make_anime_mat(
        "Dark_Metal", base_color=(0.11, 0.13, 0.15), roughness=0.45, metallic=0.65,
        ao_strength=0.35, ao_dist=0.35
    )
    m["copper_pipe"] = make_anime_mat(
        "Copper_Pipe", base_color=(0.56, 0.34, 0.22), roughness=0.42, metallic=0.75,
        ao_strength=0.3
    )
    m["ac_body"] = make_anime_mat(
        "AC_Body", base_color=(0.76, 0.75, 0.70), roughness=0.62,
        ao_strength=0.45, ao_dist=0.4
    )
    m["ac_front"] = make_anime_mat(
        "AC_Front", tex_file="ac_front.png", roughness=0.55, ao_strength=0.25, use_uv=True
    )
    m["wood_warm"] = make_anime_mat(
        "Wood_Warm", base_color=(0.48, 0.27, 0.13), roughness=0.72,
        ao_strength=0.48, ao_dist=0.45, bump_strength=0.05
    )
    m["wood_honey"] = make_anime_mat(
        "Wood_Honey", base_color=(0.56, 0.36, 0.18), roughness=0.68,
        ao_strength=0.48, ao_dist=0.5, bump_strength=0.05
    )
    m["slate_blue"] = make_anime_mat(
        "Slate_Blue", tex_file="stucco_slate.png", tex_scale=(0.35, 0.35),
        roughness=0.72, ao_strength=0.55, ao_dist=0.65
    )
    m["window_warm"] = make_anime_mat(
        "Window_Warm", tex_file="window_warm_sky.png", roughness=0.14, metallic=0.15,
        specular=0.85, ao_strength=0.15, emission_strength=0.48, use_uv=True
    )
    m["window_cool"] = make_anime_mat(
        "Window_Cool", tex_file="window_cool_sky.png", roughness=0.14, metallic=0.18,
        specular=0.85, ao_strength=0.15, emission_strength=0.22, use_uv=True
    )
    m["interior_glow"] = make_anime_mat(
        "Interior_Glow", base_color=(0.98, 0.72, 0.36), roughness=0.8,
        ao_strength=0.0, emission_color=(1.0, 0.68, 0.28), emission_strength=2.6
    )
    m["lantern_red"] = make_anime_mat(
        "Lantern_Red", base_color=(0.92, 0.24, 0.16), roughness=0.6,
        ao_strength=0.0, emission_color=(1.0, 0.32, 0.16), emission_strength=2.2
    )
    m["crimson_trim"] = make_anime_mat(
        "Crimson_Trim", base_color=(0.48, 0.10, 0.09), roughness=0.65, ao_strength=0.4
    )
    m["shutter"] = make_anime_mat(
        "Shutter_Corrugated", tex_file="shutter_corrugated.png", roughness=0.52,
        metallic=0.45, ao_strength=0.4, use_uv=True
    )
    m["asphalt"] = make_anime_mat(
        "Asphalt_Street", base_color=(0.24, 0.25, 0.27), roughness=0.88,
        ao_strength=0.45, ao_dist=1.2, bump_strength=0.04
    )
    m["curb"] = make_anime_mat(
        "Sidewalk_Curb", base_color=(0.46, 0.46, 0.44), roughness=0.86,
        ao_strength=0.5, ao_dist=0.6, bump_strength=0.05
    )
    m["foliage"] = make_anime_mat(
        "Planter_Foliage", base_color=(0.20, 0.42, 0.22), roughness=0.75, ao_strength=0.4
    )
    m["pot"] = make_anime_mat(
        "Planter_Pot", base_color=(0.58, 0.28, 0.18), roughness=0.78, ao_strength=0.4
    )
    m["bowl_ceramic"] = make_anime_mat(
        "Bowl_Ceramic", base_color=(0.90, 0.88, 0.82), roughness=0.35, ao_strength=0.2
    )
    m["cable"] = make_anime_mat(
        "Cable_Black", base_color=(0.06, 0.06, 0.07), roughness=0.6, ao_strength=0.0
    )
    # Textured signage materials (UV mapped)
    m["sign_tsubame_h"] = make_anime_mat(
        "Sign_Tsubame_H", tex_file="sign_tsubame_horiz.png", roughness=0.55,
        ao_strength=0.18, emission_strength=0.18, use_uv=True
    )
    m["sign_ramen_side"] = make_anime_mat(
        "Sign_Ramen_Side", tex_file="sign_ramen_side.png", roughness=0.55,
        ao_strength=0.18, emission_strength=0.15, use_uv=True
    )
    m["noren"] = make_anime_mat(
        "Noren_Tsubame", tex_file="noren_tsubame.png", roughness=0.88,
        ao_strength=0.22, use_uv=True
    )
    m["sign_tsubame_v"] = make_anime_mat(
        "Sign_Tsubame_V", tex_file="sign_tsubame_vert.png", roughness=0.48,
        ao_strength=0.15, emission_strength=0.28, use_uv=True
    )
    m["sign_open_v"] = make_anime_mat(
        "Sign_Open_V", tex_file="sign_open_vert.png", roughness=0.45,
        ao_strength=0.05, emission_strength=1.35, use_uv=True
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
        "BG_Tower", tex_file="bg_building_windows.png", tex_scale=(0.12, 0.12),
        roughness=0.62, ao_strength=0.35, ao_dist=1.0
    )
    m["bg_teal"] = make_anime_mat(
        "BG_Teal_Band", base_color=(0.18, 0.35, 0.38), roughness=0.72, ao_strength=0.4
    )
    m["bg_cream"] = make_anime_mat(
        "BG_Cream_Band", base_color=(0.82, 0.76, 0.58), roughness=0.72, ao_strength=0.4
    )
    return m


# -------------------------------------------------------------------------
# GEOMETRY PRIMITIVES & LOCAL WALL FRAME HELPER
# -------------------------------------------------------------------------
class WallFrame:
    """Local coordinate system for placing facade elements cleanly on angled walls.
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
        """Creates a crisp UV-mapped front-facing (-Y local) quad."""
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
# MODULAR ARCHITECTURAL COMPONENTS
# -------------------------------------------------------------------------
def add_recessed_window(wf, x, z, w, h, M, col, warm=True, panes=2, red_sill=False, depth=0.22):
    """Deeply recessed stylized anime apartment window with frame, mullions, sill & glowing/reflective pane."""
    # Dark outer surround casing protruding slightly from wall (y=0)
    ft = 0.075
    wf.box("WinTop", x, -0.02 + depth * 0.4, z + h / 2 - ft / 2, w, depth + 0.04, ft, M["dark_metal"], col, bevel=0.008)
    wf.box("WinBot", x, -0.02 + depth * 0.4, z - h / 2 + ft / 2, w, depth + 0.04, ft, M["dark_metal"], col, bevel=0.008)
    wf.box("WinL", x - w / 2 + ft / 2, -0.02 + depth * 0.4, z, ft, depth + 0.04, h, M["dark_metal"], col, bevel=0.008)
    wf.box("WinR", x + w / 2 - ft / 2, -0.02 + depth * 0.4, z, ft, depth + 0.04, h, M["dark_metal"], col, bevel=0.008)

    # Interior dark backing box so zero wall bleeds through
    wf.box("WinBack", x, depth + 0.02, z, w - ft, 0.04, h - ft, M["dark_metal"], col)

    # Glowing / sky-reflecting UV glass pane recessed inside
    glass_mat = M["window_warm"] if warm else M["window_cool"]
    wf.textured_quad("WinGlass", x, depth - 0.01, z, w - ft * 1.4, h - ft * 1.4, glass_mat, col)

    # Vertical sliding sash mullions
    for i in range(1, panes):
        mx = x - w / 2 + (w * i / panes)
        wf.box("WinMullV", mx, depth - 0.04, z, 0.045, 0.06, h - ft * 1.5, M["dark_metal"], col)
    # Horizontal transom bar near upper third
    wf.box("WinMullH", x, depth - 0.04, z + h * 0.16, w - ft * 1.5, 0.05, 0.04, M["dark_metal"], col)

    # Projecting concrete/terracotta window sill
    sill_mat = M["terracotta"] if red_sill else M["concrete"]
    wf.box("WinSill", x, -0.08, z - h / 2 - 0.035, w + 0.16, 0.24, 0.075, sill_mat, col, bevel=0.012)


def add_ac_unit(wf, x, y, z, M, col, scale=1.0, pipes_right=True):
    """Detailed stylized Japanese wall-mounted AC condenser unit with fan grille, brackets & copper pipes."""
    w, d, h = 0.78 * scale, 0.34 * scale, 0.56 * scale
    # Main beveled casing
    wf.box("AC_Case", x, y - d / 2, z, w, d, h, M["ac_body"], col, bevel=0.018)
    # Textured front fan grille face
    wf.textured_quad("AC_Face", x, y - d - 0.004, z, w * 0.94, h * 0.92, M["ac_front"], col)
    # Top cap trim
    wf.box("AC_Top", x, y - d / 2, z + h / 2 + 0.01, w + 0.02, d + 0.02, 0.025, M["ac_body"], col, bevel=0.005)
    # L-shaped steel wall mounting brackets underneath
    for bx in (-w * 0.34, w * 0.34):
        wf.box("AC_BrkH", x + bx, y - d * 0.45, z - h / 2 - 0.025, 0.045, d * 0.92, 0.04, M["dark_metal"], col)
        wf.box("AC_BrkV", x + bx, y - 0.02, z - h / 2 - 0.14, 0.045, 0.04, 0.25, M["dark_metal"], col)
    # Copper/insulated refrigerant pipes looping into the wall
    side = 1 if pipes_right else -1
    px = x + side * (w / 2 + 0.05)
    wf.cylinder("AC_PipeV", px, y - d * 0.35, z - 0.06, 0.024 * scale, h * 0.72, M["copper_pipe"], col, segs=10)
    wf.cylinder("AC_PipeIn", px, y - d * 0.18, z + h * 0.22, 0.024 * scale, d * 0.45, M["copper_pipe"], col, segs=10, rot_x=math.pi / 2)


def add_balcony(wf, x, z_floor, w, depth, M, col, add_planter=True):
    """Cantilevered concrete balcony with chamfered slab, dark metal railing & optional planter."""
    # Main cantilevered concrete slab
    slab_h = 0.22
    wf.box("BalcSlab", x, -depth / 2, z_floor - slab_h / 2, w, depth, slab_h, M["concrete"], col, bevel=0.02)
    # Low concrete curb lip
    curb_h = 0.18
    wf.box("BalcCurbF", x, -depth + 0.06, z_floor + curb_h / 2, w, 0.12, curb_h, M["concrete"], col, bevel=0.01)
    wf.box("BalcCurbL", x - w / 2 + 0.06, -depth / 2, z_floor + curb_h / 2, 0.12, depth, curb_h, M["concrete"], col, bevel=0.01)
    wf.box("BalcCurbR", x + w / 2 - 0.06, -depth / 2, z_floor + curb_h / 2, 0.12, depth, curb_h, M["concrete"], col, bevel=0.01)

    # Dark iron railing (top handrail + mid rail + vertical balusters)
    rail_h = 0.96
    wf.box("RailTopF", x, -depth + 0.05, z_floor + rail_h, w, 0.05, 0.045, M["dark_metal"], col)
    wf.box("RailMidF", x, -depth + 0.05, z_floor + rail_h * 0.56, w, 0.03, 0.03, M["dark_metal"], col)
    wf.box("RailTopL", x - w / 2 + 0.05, -depth / 2, z_floor + rail_h, 0.05, depth, 0.045, M["dark_metal"], col)
    wf.box("RailTopR", x + w / 2 - 0.05, -depth / 2, z_floor + rail_h, 0.05, depth, 0.045, M["dark_metal"], col)

    # Vertical balusters along front
    n_bars = max(5, int(w / 0.24))
    for i in range(n_bars + 1):
        bx = x - w / 2 + 0.06 + (w - 0.12) * (i / n_bars)
        wf.box("BalusterF", bx, -depth + 0.05, z_floor + rail_h / 2 + 0.08, 0.025, 0.025, rail_h - 0.16, M["dark_metal"], col)
    # Side balusters
    for sx in (x - w / 2 + 0.05, x + w / 2 - 0.05):
        for j in range(1, 4):
            by = -depth * (j / 4.0)
            wf.box("BalusterS", sx, by, z_floor + rail_h / 2 + 0.08, 0.025, 0.025, rail_h - 0.16, M["dark_metal"], col)

    # Optional terracotta planter box + stylized foliage cluster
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
    """Creates a smooth catenary sagging overhead power cable between 2 world points."""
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
    """Freestanding street A-frame signboard."""
    wf = WallFrame(origin, yaw_deg)
    tilt = math.radians(14)
    # Front and back angled wooden legs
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

    # Front UV sign face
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
    H_FLOOR = 2.85
    H_TOTAL = H_GROUND + 3 * H_FLOOR  # 11.75m (4 stories total)
    H_PARAPET = H_TOTAL + 0.65

    # Exact corner geometry coordinates
    # Center chamfered face: width 3.2m centered at (0, -2.6, 0), yaw = 0
    wf_center = WallFrame((0.0, -2.6, 0.0), yaw_deg=0.0)
    # Left angled wing: starts at (-1.6, -2.6), runs in -X_local direction, yaw = -38 deg
    wf_left = WallFrame((-1.6, -2.6, 0.0), yaw_deg=-38.0)
    # Right angled wing: starts at (+1.6, -2.6), runs in +X_local direction, yaw = +38 deg
    wf_right = WallFrame((1.6, -2.6, 0.0), yaw_deg=38.0)

    # 1. SOLID INTERIOR BUILDING CORE (so zero hollow gaps or light leaks)
    # Build an extruded polygonal footprint matching the chamfered corner + wings
    p_cl = Vector((-1.6, -2.6))
    p_cr = Vector((1.6, -2.6))
    wing_len = 4.2
    ang = math.radians(38.0)
    p_ll = Vector((-1.6 - wing_len * math.cos(ang), -2.6 + wing_len * math.sin(ang)))
    p_rr = Vector((1.6 + wing_len * math.cos(ang), -2.6 + wing_len * math.sin(ang)))
    p_bl = Vector((p_ll.x + 2.2, p_ll.y + 5.2))
    p_br = Vector((p_rr.x - 2.2, p_rr.y + 5.2))

    # Ground-to-roof structural mass (recessed 0.22m behind facade planes for real depth)
    mesh = bpy.data.meshes.new("Hero_Core_Mass")
    bm = bmesh.new()
    ring_pts = [p_cl, p_cr, p_rr, p_br, p_bl, p_ll]
    # Shrink slightly inward by 0.24m toward centroid (0, 1.5)
    centroid = Vector((0.0, 1.6))
    inner_pts = [p + (centroid - p).normalized() * 0.26 for p in ring_pts]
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
    # 2. CENTER CHAMFERED FACE (Cream stucco + Teal corner pilasters)
    # -----------------------------------------------------------------
    # Upper cream stucco panel (Floors 2-4)
    wf_center.box("Center_Stucco", 0.0, 0.14, H_GROUND + (H_PARAPET - H_GROUND) / 2, 3.04, 0.28, H_PARAPET - H_GROUND, M["stucco_cream"], col, bevel=0.015)

    # Iconic vertical teal/sage corner pilasters framing the center face (ground to parapet!)
    for sx in (-1.56, 1.56):
        wf_center.box("Center_Pilaster", sx, -0.05, H_PARAPET / 2, 0.34, 0.42, H_PARAPET + 0.06, M["pilaster_teal"], col, bevel=0.025)

    # Ground floor deep teal cornice band wrapping center
    wf_center.box("Center_Cornice", 0.0, -0.14, H_GROUND - 0.14, 3.48, 0.46, 0.34, M["cornice_teal"], col, bevel=0.02)

    # GROUND FLOOR RAMEN SHOP CENTER ENTRANCE:
    # Crimson fascia signboard "つばめ"
    wf_center.box("SignBox_Center", 0.0, -0.10, H_GROUND - 0.62, 2.94, 0.18, 0.64, M["crimson_trim"], col, bevel=0.012)
    wf_center.textured_quad("SignFace_Center", 0.0, -0.20, H_GROUND - 0.62, 2.86, 0.58, M["sign_tsubame_h"], col)

    # Warm glowing interior ramen shop alcove
    wf_center.box("Ramen_Interior_Glow", 0.0, 0.35, 1.15, 2.45, 0.12, 2.20, M["interior_glow"], col)
    # Vertical timber door frames & sliding shoji slats
    wf_center.box("DoorPostL", -1.24, 0.06, 1.15, 0.22, 0.32, 2.30, M["wood_warm"], col, bevel=0.01)
    wf_center.box("DoorPostR", 1.24, 0.06, 1.15, 0.22, 0.32, 2.30, M["wood_warm"], col, bevel=0.01)
    # Lower timber dado panels
    wf_center.box("DoorDadoL", -0.82, 0.14, 0.45, 0.68, 0.10, 0.85, M["wood_warm"], col, bevel=0.008)
    wf_center.box("DoorDadoR", 0.82, 0.14, 0.45, 0.68, 0.10, 0.85, M["wood_warm"], col, bevel=0.008)
    # Vertical wooden lattice bars in front of warm glow
    for lx in (-0.98, -0.72, -0.46, 0.46, 0.72, 0.98):
        wf_center.box("DoorSlat", lx, 0.16, 1.15, 0.04, 0.04, 2.15, M["wood_warm"], col)
    # Two glowing red paper lanterns hanging inside the doorway
    for lx in (-0.34, 0.34):
        wf_center.cylinder("Lantern", lx, 0.20, 1.48, 0.11, 0.26, M["lantern_red"], col, segs=12)

    # Iconic 3-panel Cream Noren doorway curtain ("つばめ") + bamboo rod!
    wf_center.cylinder("NorenRod", 0.0, -0.14, 2.26, 0.025, 2.68, M["wood_warm"], col, segs=10, rot_y=math.pi / 2)
    wf_center.box("NorenBack", 0.0, -0.12, 1.84, 2.48, 0.03, 0.84, M["noren"], col)
    wf_center.textured_quad("NorenFront", 0.0, -0.142, 1.84, 2.48, 0.84, M["noren"], col)

    # UPPER FLOORS CENTER (Floors 2, 3, 4):
    for fl in range(3):
        z_fl = H_GROUND + fl * H_FLOOR
        # Recessed wide double-pane window
        add_recessed_window(
            wf_center, 0.0, z_fl + 1.55, 1.92, 1.42, M, col,
            warm=(fl in (0, 1)), panes=2, red_sill=(fl == 1)
        )
        # Terracotta horizontal trim accent stripe on Floor 3 & Floor 4
        if fl in (1, 2):
            wf_center.box("RedStripe", 0.0, -0.06, z_fl + 0.08, 2.94, 0.16, 0.14, M["terracotta"], col, bevel=0.012)

    # Hero AC units on Center Face (Floor 2 lower-left + 3 small square wall vents beside it, and Floor 4!)
    add_ac_unit(wf_center, -0.52, -0.02, H_GROUND + 0.42, M, col, scale=1.08, pipes_right=False)
    for vx in (0.18, 0.50, 0.82):
        wf_center.box("WallVent", vx, -0.03, H_GROUND + 0.40, 0.22, 0.08, 0.22, M["concrete"], col, bevel=0.01)
        wf_center.box("WallVentHole", vx, -0.072, H_GROUND + 0.40, 0.14, 0.02, 0.14, M["dark_metal"], col)
    add_ac_unit(wf_center, -0.46, -0.02, H_GROUND + 2 * H_FLOOR + 0.50, M, col, scale=0.95, pipes_right=False)

    # Gently sagging black utility cable across Center Face (below Floor 3 window!)
    c0 = wf_center.world_pt(-1.42, -0.14, H_GROUND + H_FLOOR + 0.62)
    c1 = wf_center.world_pt(1.42, -0.14, H_GROUND + H_FLOOR + 0.62)
    add_sagging_cable(c0, c1, sag=0.28, radius=0.018, mat=M["cable"], col=col, name="Center_Cable")

    # -----------------------------------------------------------------
    # 3. LEFT ANGLED WING (Sage stucco, balconies, AC units, shutter!)
    # -----------------------------------------------------------------
    # Upper sage stucco wall (x_local from -4.2 to 0.0)
    wf_left.box("Left_Stucco", -2.1, 0.14, H_GROUND + (H_PARAPET - H_GROUND) / 2, 4.2, 0.28, H_PARAPET - H_GROUND, M["stucco_sage"], col, bevel=0.015)
    # Far-left vertical teal pilaster
    wf_left.box("Left_End_Pilaster", -4.15, -0.04, H_PARAPET / 2, 0.30, 0.38, H_PARAPET + 0.06, M["pilaster_teal"], col, bevel=0.02)
    # Ground floor deep teal cornice wrapping left wing
    wf_left.box("Left_Cornice", -2.1, -0.14, H_GROUND - 0.14, 4.35, 0.44, 0.34, M["cornice_teal"], col, bevel=0.02)

    # Ground floor crimson fascia ("中華そば・餃子・炒飯")
    wf_left.box("SignBox_Left", -2.05, -0.10, H_GROUND - 0.62, 3.85, 0.16, 0.56, M["crimson_trim"], col, bevel=0.01)
    wf_left.textured_quad("SignFace_Left", -2.05, -0.19, H_GROUND - 0.62, 3.76, 0.50, M["sign_ramen_side"], col)

    # Ground floor recessed corrugated metal roll-up shutter!
    wf_left.box("ShutterFrameL", -3.65, 0.0, 1.16, 0.24, 0.28, 2.32, M["cornice_teal"], col, bevel=0.01)
    wf_left.box("ShutterFrameR", -0.35, 0.0, 1.16, 0.24, 0.28, 2.32, M["cornice_teal"], col, bevel=0.01)
    wf_left.box("ShutterBoxTop", -2.00, -0.04, 2.28, 3.30, 0.26, 0.24, M["dark_metal"], col, bevel=0.01)
    wf_left.textured_quad("ShutterFace", -2.00, 0.08, 1.08, 3.06, 2.16, M["shutter"], col)
    # Real 3D horizontal ribs on shutter for raking sunlight shadows!
    for rz in [0.22 + i * 0.18 for i in range(11)]:
        wf_left.box("ShutterRib", -2.00, 0.06, rz, 3.04, 0.04, 0.045, M["concrete"], col)

    # Left Wing Upper Floors (Floors 2, 3, 4): recessed windows + cantilevered concrete balconies + AC units!
    for fl in range(3):
        z_fl = H_GROUND + fl * H_FLOOR
        add_recessed_window(wf_left, -2.05, z_fl + 1.52, 2.45, 1.38, M, col, warm=(fl == 1), panes=3, depth=0.22)
        if fl in (1, 2):
            add_balcony(wf_left, -2.15, z_fl + 0.05, 3.20, 0.88, M, col, add_planter=(fl == 1))
        else:
            # Floor 2: sleek concrete ledge + wall AC unit
            wf_left.box("Left_Ledge2", -2.10, -0.10, z_fl + 0.08, 3.80, 0.26, 0.16, M["concrete"], col, bevel=0.012)
    add_ac_unit(wf_left, -3.20, -0.02, H_GROUND + 0.56, M, col, scale=0.96, pipes_right=True)
    add_ac_unit(wf_left, -3.35, -0.02, H_GROUND + H_FLOOR + 1.48, M, col, scale=0.88, pipes_right=True)

    # -----------------------------------------------------------------
    # 4. RIGHT ANGLED WING (Open ramen counter, pillar canopy, vertical sign!)
    # -----------------------------------------------------------------
    wf_right.box("Right_Stucco", 2.1, 0.14, H_GROUND + (H_PARAPET - H_GROUND) / 2, 4.2, 0.28, H_PARAPET - H_GROUND, M["stucco_sage"], col, bevel=0.015)
    wf_right.box("Right_Cornice", 2.1, -0.14, H_GROUND - 0.14, 4.35, 0.44, 0.34, M["cornice_teal"], col, bevel=0.02)

    # Projecting teal corner overhang canopy + round concrete support column!
    wf_right.box("Right_Canopy", 2.45, -0.82, H_GROUND - 0.18, 3.10, 1.55, 0.32, M["cornice_teal"], col, bevel=0.025)
    wf_right.cylinder("Canopy_Pillar", 3.45, -1.25, (H_GROUND - 0.32) / 2, 0.22, H_GROUND - 0.30, M["concrete"], col, segs=20)
    # Recessed warm ceiling light under canopy
    wf_right.box("Canopy_Light", 2.35, -0.85, H_GROUND - 0.35, 0.72, 0.32, 0.04, M["interior_glow"], col)

    # Ground floor crimson fascia ("中華そば・餃子・炒飯")
    wf_right.box("SignBox_Right", 1.95, -0.10, H_GROUND - 0.62, 3.55, 0.16, 0.56, M["crimson_trim"], col, bevel=0.01)
    wf_right.textured_quad("SignFace_Right", 1.95, -0.19, H_GROUND - 0.62, 3.46, 0.50, M["sign_ramen_side"], col)

    # Open warm wooden ramen counter window on right wing!
    wf_right.box("Counter_Base", 1.85, 0.02, 0.52, 2.85, 0.42, 1.04, M["wood_warm"], col, bevel=0.012)
    wf_right.box("Counter_Ledge", 1.85, -0.18, 1.06, 2.95, 0.48, 0.08, M["wood_honey"], col, bevel=0.012)
    wf_right.box("Counter_GlowBack", 1.85, 0.32, 1.72, 2.68, 0.10, 1.24, M["interior_glow"], col)
    # 2 ceramic ramen bowls sitting on the outdoor counter ledge!
    for bx in (1.35, 2.15):
        wf_right.cylinder("RamenBowl", bx, -0.22, 1.17, 0.12, 0.11, M["bowl_ceramic"], col, segs=14)
    # Glowing vertical "営業中" (Open) sign box on the corner post!
    wf_right.box("OpenBox", 0.34, -0.22, 1.48, 0.38, 0.20, 1.05, M["wood_warm"], col, bevel=0.012)
    wf_right.textured_quad("OpenFace", 0.34, -0.328, 1.48, 0.32, 0.96, M["sign_open_v"], col)

    # Upper Floors Right Wing (Floors 2, 3, 4): windows, balconies & AC units!
    for fl in range(3):
        z_fl = H_GROUND + fl * H_FLOOR
        add_recessed_window(wf_right, 2.05, z_fl + 1.52, 2.35, 1.38, M, col, warm=(fl == 0), panes=3, depth=0.22)
        add_balcony(wf_right, 2.10, z_fl + 0.05, 3.10, 0.86, M, col, add_planter=(fl == 2))
    add_ac_unit(wf_right, 3.25, -0.02, H_GROUND + H_FLOOR + 0.65, M, col, scale=0.92, pipes_right=False)
    add_ac_unit(wf_right, 3.25, -0.02, H_GROUND + 2 * H_FLOOR + 0.65, M, col, scale=0.92, pipes_right=False)

    # HERO VERTICAL HANGING SIGNBOARD ("中華そば つばめ") projecting cleanly from Right Wing!
    sign_x, sign_y, sign_z = 3.72, -1.05, H_GROUND + 2.85
    wf_right.box("VertSign_Frame", sign_x, sign_y, sign_z, 1.24, 0.26, 3.85, M["crimson_trim"], col, bevel=0.02)
    wf_right.textured_quad("VertSign_Front", sign_x, sign_y - 0.136, sign_z, 1.16, 3.74, M["sign_tsubame_v"], col)
    wf_right.textured_quad("VertSign_Back", sign_x, sign_y + 0.136, sign_z, 1.16, 3.74, M["sign_tsubame_v"], col, flip_x=True)
    # Steel support brackets anchoring vertical signboard to wall
    for bz in (sign_z - 1.35, sign_z + 1.35):
        wf_right.box("VertSign_Brk", sign_x, -0.52, bz, 0.10, 1.05, 0.10, M["dark_metal"], col)

    # -----------------------------------------------------------------
    # 5. RIGHT ADJOINING CREAM ANNEX BUILDING (4 stories + "24" sign!)
    # -----------------------------------------------------------------
    annex_origin = wf_right.world_pt(4.15, 0.15, 0.0)
    wf_annex = WallFrame(annex_origin, yaw_deg=38.0)
    H_ANNEX = H_TOTAL - 0.55
    # Solid annex mass
    wf_annex.box("Annex_Body", 2.15, 1.95, H_ANNEX / 2, 4.30, 3.90, H_ANNEX, M["stucco_cream"], col, bevel=0.02)
    # Parapet coping
    wf_annex.box("Annex_Parapet", 2.15, 1.95, H_ANNEX + 0.26, 4.42, 4.02, 0.52, M["concrete"], col, bevel=0.02)
    # Ground floor shopfront grid window + teal canopy
    wf_annex.box("Annex_Canopy", 2.15, -0.45, H_GROUND - 0.18, 4.35, 0.95, 0.30, M["cornice_teal"], col, bevel=0.02)
    add_recessed_window(wf_annex, 2.05, 1.45, 3.25, 2.25, M, col, warm=False, panes=4, depth=0.18)
    # Upper floor windows, balconies & AC unit
    for fl in range(3):
        z_fl = H_GROUND + fl * H_FLOOR
        if z_fl + 2.2 < H_ANNEX:
            add_recessed_window(wf_annex, 2.05, z_fl + 1.45, 2.55, 1.35, M, col, warm=(fl == 2), panes=3, depth=0.20)
            if fl in (0, 1):
                add_balcony(wf_annex, 2.05, z_fl + 0.05, 2.85, 0.72, M, col, add_planter=False)
    add_ac_unit(wf_annex, 0.85, -0.02, H_GROUND + H_FLOOR + 0.52, M, col, scale=0.90, pipes_right=True)
    # Far-right "24時間営業" projecting sign!
    wf_annex.box("Sign24_Box", 4.18, -0.58, H_GROUND + 2.25, 0.98, 0.22, 1.12, M["cornice_teal"], col, bevel=0.015)
    wf_annex.textured_quad("Sign24_Face", 4.18, -0.695, H_GROUND + 2.25, 0.90, 1.04, M["sign_24h"], col)

    # -----------------------------------------------------------------
    # 6. ROOFTOP SILHOUETTE (Parapet, Stairwell Penthouse, Water Tank, Antenna!)
    # -----------------------------------------------------------------
    wf_roof = WallFrame((0.0, 0.5, H_TOTAL), yaw_deg=0.0)
    # Roof parapet coping band along front center & wings
    wf_center.box("RoofCap_C", 0.0, 0.04, H_PARAPET + 0.06, 3.56, 0.42, 0.16, M["concrete"], col, bevel=0.02)
    wf_left.box("RoofCap_L", -2.10, 0.04, H_PARAPET + 0.06, 4.40, 0.42, 0.16, M["concrete"], col, bevel=0.02)
    wf_right.box("RoofCap_R", 2.10, 0.04, H_PARAPET + 0.06, 4.40, 0.42, 0.16, M["concrete"], col, bevel=0.02)
    # Rooftop stairwell penthouse
    wf_roof.box("Penthouse", -0.8, 0.4, 1.35, 2.8, 2.6, 2.7, M["concrete"], col, bevel=0.025)
    wf_roof.box("PenthouseCap", -0.8, 0.4, 2.75, 3.0, 2.8, 0.18, M["cornice_teal"], col, bevel=0.02)
    # Elevated cylindrical steel rooftop water tank on legs!
    wf_roof.cylinder("WaterTank", 1.7, 0.2, 2.15, 0.85, 1.75, M["ac_body"], col, segs=20)
    wf_roof.cylinder("WaterTankCap", 1.7, 0.2, 3.08, 0.90, 0.12, M["dark_metal"], col, segs=20)
    for lx, ly in [(-0.52, -0.52), (0.52, -0.52), (-0.52, 0.52), (0.52, 0.52)]:
        wf_roof.box("TankLeg", 1.7 + lx, 0.2 + ly, 0.65, 0.10, 0.10, 1.35, M["dark_metal"], col)
    # Rooftop TV antenna mast
    wf_roof.cylinder("AntennaMast", -1.8, -0.4, 3.65, 0.03, 2.2, M["dark_metal"], col, segs=8)
    wf_roof.box("AntennaCross1", -1.8, -0.4, 4.35, 1.15, 0.03, 0.03, M["dark_metal"], col)
    wf_roof.box("AntennaCross2", -1.8, -0.4, 3.95, 0.85, 0.03, 0.03, M["dark_metal"], col)

    # -----------------------------------------------------------------
    # 7. STREET-LEVEL RAMEN MENU A-FRAME BOARD (beside left shutter)
    # -----------------------------------------------------------------
    menu_pos = wf_left.world_pt(-3.55, -0.78, 0.0)
    add_aframe_board(menu_pos, yaw_deg=-26.0, w=0.72, h=1.18, tex_mat=M["menu_aframe"], frame_mat=M["wood_warm"], col=col, name="MenuBoard")


# -------------------------------------------------------------------------
# LEFT ADJOINING 3-STORY CAMERA SHOP ("ニッコーカメラ")
# -------------------------------------------------------------------------
def build_camera_shop(M, col):
    wf = WallFrame((-7.35, 0.65, 0.0), yaw_deg=-12.0)
    w, d = 4.6, 4.2
    h_g = 3.05
    h_tot = 9.35

    # Upper 2-story slate-blue body
    wf.box("Cam_UpperBody", 0.0, d / 2, h_g + (h_tot - h_g) / 2, w, d, h_tot - h_g, M["slate_blue"], col, bevel=0.02)
    # Vertical architectural ribs on slate-blue upper facade
    for rx in [-2.18, -1.60, 1.60, 2.18]:
        wf.box("Cam_Rib", rx, -0.06, h_g + (h_tot - h_g) / 2, 0.22, 0.18, h_tot - h_g, M["slate_blue"], col, bevel=0.015)
    # Parapet cap
    wf.box("Cam_RoofCap", 0.0, d / 2, h_tot + 0.18, w + 0.22, d + 0.22, 0.36, M["dark_metal"], col, bevel=0.02)

    # Ground floor warm honey-brown timber storefront
    wf.box("Cam_GroundBody", 0.0, d / 2, h_g / 2, w + 0.16, d + 0.12, h_g, M["wood_honey"], col, bevel=0.02)
    # Horizontal timber plank trim lines
    for pz in [2.25, 2.65, 2.98]:
        wf.box("Cam_PlankTrim", 0.0, -0.10, pz, w + 0.24, 0.08, 0.06, M["wood_warm"], col)

    # Cream "ニッコーカメラ" signboard
    wf.box("Cam_SignBox", 0.0, -0.14, 2.58, 3.40, 0.16, 0.64, M["wood_warm"], col, bevel=0.012)
    wf.textured_quad("Cam_SignFace", 0.0, -0.225, 2.58, 3.30, 0.56, M["sign_nikko"], col)

    # Two glowing glass display vitrines + entrance door
    for vx in (-1.22, 1.22):
        wf.box("VitrineFrame", vx, -0.04, 1.10, 1.72, 0.22, 1.65, M["wood_warm"], col, bevel=0.01)
        wf.box("VitrineGlow", vx, 0.06, 1.15, 1.54, 0.08, 1.45, M["interior_glow"], col)
        # Miniature stylized camera silhouettes on display shelf!
        wf.box("VitrineShelf", vx, 0.0, 0.92, 1.52, 0.20, 0.05, M["concrete"], col)
        for cx in (-0.42, 0.0, 0.42):
            wf.box("MiniCamBody", vx + cx, -0.02, 1.04, 0.18, 0.10, 0.12, M["dark_metal"], col)
            wf.cylinder("MiniCamLens", vx + cx, -0.08, 1.04, 0.045, 0.08, M["dark_metal"], col, segs=10, rot_x=math.pi / 2)
    # Center timber door
    wf.box("CamDoor", 0.0, 0.02, 1.05, 0.68, 0.14, 2.02, M["wood_warm"], col, bevel=0.01)

    # Upper floor wide horizontal recessed windows (Floors 2 & 3)
    add_recessed_window(wf, 0.0, h_g + 1.45, 3.45, 1.55, M, col, warm=True, panes=3, depth=0.22)
    add_recessed_window(wf, 0.0, h_g + 4.35, 3.45, 1.55, M, col, warm=False, panes=3, depth=0.22)

    # Small red projecting blade sign on left side
    wf.box("CamBladeSign", -2.38, -0.28, h_g + 1.55, 0.14, 0.56, 1.55, M["terracotta"], col, bevel=0.012)

    # Iconic Yellow "35 FILM" A-frame stand on sidewalk in front!
    film_pos = wf.world_pt(-1.85, -1.05, 0.0)
    add_aframe_board(film_pos, yaw_deg=-18.0, w=0.78, h=1.08, tex_mat=M["sign_35film"], frame_mat=M["dark_metal"], col=col, name="Sign_35Film")


# -------------------------------------------------------------------------
# STREET, SIDEWALK CURB & BACKGROUND ANIME CITY CONTEXT
# -------------------------------------------------------------------------
def build_street_and_context(M, col):
    # Clean matte asphalt street
    wf_st = WallFrame((0.0, 0.0, 0.0), 0.0)
    wf_st.box("Street_Asphalt", 0.0, 2.0, -0.05, 68.0, 68.0, 0.10, M["asphalt"], col)

    # Subtle raised sidewalk curb apron hugging the corner building
    wf_curb = WallFrame((0.0, -2.6, 0.0), 0.0)
    wf_curb.box("Curb_Center", 0.0, -0.25, 0.04, 3.9, 1.2, 0.08, M["curb"], col, bevel=0.015)

    # Background Left Stepped Retro Teal & Cream Tower (just like reference!)
    wf_bgl = WallFrame((-9.6, 6.2, 0.0), yaw_deg=-20.0)
    for i in range(6):
        z_b = 3.2 + i * 2.15
        wf_bgl.box(f"BGL_Teal_{i}", 0.0, 0.0, z_b, 6.4, 5.2, 1.35, M["bg_teal"], col, bevel=0.35)
        wf_bgl.box(f"BGL_Cream_{i}", 0.0, 0.0, z_b + 1.05, 6.65, 5.45, 0.68, M["bg_cream"], col, bevel=0.22)
    # Support base for left tower
    wf_bgl.box("BGL_Base", 0.0, 1.0, 1.6, 4.6, 4.2, 3.2, M["bg_teal"], col)

    # Background Right Tall Blue-Grey Anime Office Towers
    wf_bgr1 = WallFrame((10.8, 12.5, 0.0), yaw_deg=26.0)
    wf_bgr1.box("BGR_Tower1", 0.0, 0.0, 12.5, 7.2, 6.5, 25.0, M["bg_tower"], col, bevel=0.05)

    wf_bgr2 = WallFrame((15.2, 6.8, 0.0), yaw_deg=32.0)
    wf_bgr2.box("BGR_Tower2", 0.0, 0.0, 8.2, 5.8, 5.5, 16.4, M["bg_tower"], col, bevel=0.05)

    # Distant muted backdrop tower behind center-left
    wf_bgc = WallFrame((-2.5, 16.5, 0.0), yaw_deg=8.0)
    wf_bgc.box("BGC_Tower", 0.0, 0.0, 13.0, 8.2, 6.0, 26.0, M["bg_tower"], col, bevel=0.05)


# -------------------------------------------------------------------------
# LIGHTING, ANIME DAYLIGHT SKY & HERO CAMERA
# -------------------------------------------------------------------------
def setup_lighting_and_camera(col):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    scene.cycles.device = 'CPU'
    # Try GPU if available (CUDA/OPTIX)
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

    # AgX color management with crisp anime contrast
    scene.view_settings.view_transform = 'AgX'
    try:
        scene.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        scene.view_settings.look = 'None'
    scene.view_settings.exposure = -0.35

    # Crisp Anime Daylight Sky World (Nishita Sky Texture)
    world = bpy.data.worlds.new("Anime_Daylight_World")
    scene.world = world
    world.use_nodes = True
    nt = world.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 0.55
    sky = nt.nodes.new("ShaderNodeTexSky")
    sky.sky_type = 'NISHITA'
    sky.sun_disc = True
    sky.sun_size = math.radians(1.2)
    sky.sun_intensity = 0.75
    sky.sun_elevation = math.radians(34.0)
    sky.sun_rotation = math.radians(-52.0)  # Warm sunlight from front-right-upper casting crisp diagonal shadows!
    sky.altitude = 80.0
    sky.air_density = 1.15
    sky.dust_density = 0.85
    sky.ozone_density = 1.6  # Slightly richer anime blue zenith!
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"])
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Warm interior point lights inside Ramen Shop & Camera Shop vitrines
    def add_point(name, loc, energy, color, radius=0.35):
        ld = bpy.data.lights.new(name, type='POINT')
        ld.energy = energy
        ld.color = color
        ld.shadow_soft_size = radius
        lo = bpy.data.objects.new(name, ld)
        lo.location = loc
        link_obj(lo, col)

    add_point("Ramen_Interior_Light", (0.0, -2.52, 1.65), 140.0, (1.0, 0.72, 0.36), 0.35)
    add_point("Ramen_Counter_Light", (2.8, -1.65, 1.75), 110.0, (1.0, 0.76, 0.42), 0.35)
    add_point("Cam_Shop_Light", (-7.1, 0.45, 1.55), 95.0, (1.0, 0.86, 0.62), 0.45)

    # Hero street-level low-angle wide camera (matching reference composition!)
    cam_data = bpy.data.cameras.new("Hero_Camera")
    cam_data.lens = 27.0
    cam_data.clip_end = 300.0
    cam_obj = bpy.data.objects.new("Hero_Camera", cam_data)
    cam_obj.location = Vector((-1.15, -14.2, 2.35))
    target = Vector((0.35, -0.8, 5.45))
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

    # Pack all PIL textures into .blend so it's 100% self-contained!
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved .blend:", OUT_BLEND)

    # Render V1 hero shot
    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered V1:", OUT_RENDER)


if __name__ == "__main__":
    main()
