import bpy
import bmesh
import math
from mathutils import Vector, Matrix

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\roblox_props_live"
Y_ROW = 276.0

# ----------------------------------------------------------------------------
# PART 1: FIX WOLF & COW PARENTING + MAKE IDLE/WALK LIVELY RIGHT FROM FRAME 1
# ----------------------------------------------------------------------------
def parent_keep_world(mesh_obj, arm_obj):
    if not mesh_obj or not arm_obj:
        return
    mw = mesh_obj.matrix_world.copy()
    mesh_obj.parent = arm_obj
    mesh_obj.matrix_parent_inverse = arm_obj.matrix_world.inverted()
    mesh_obj.matrix_world = mw
    # Ensure Armature modifier points directly to arm_obj and is enabled
    has_arm = False
    for m in mesh_obj.modifiers:
        if m.type == "ARMATURE":
            m.object = arm_obj
            m.show_viewport = True
            m.show_render = True
            has_arm = True
    if not has_arm:
        m = mesh_obj.modifiers.new("Armature", "ARMATURE")
        m.object = arm_obj

parent_keep_world(bpy.data.objects.get("WF_Traced"), bpy.data.objects.get("WF_Rig"))
parent_keep_world(bpy.data.objects.get("WF_Traced_Walk"), bpy.data.objects.get("WF_Rig_Walk"))
parent_keep_world(bpy.data.objects.get("CW_Traced"), bpy.data.objects.get("CW_Rig"))
parent_keep_world(bpy.data.objects.get("CW_Traced_Walk"), bpy.data.objects.get("CW_Rig_Walk"))

# Upgrade WF_Idle and CW_Idle so they visibly breathe, sway, wag tail, flick ears,
# and move their head smoothly RIGHT FROM FRAME 0..120 (zero dead pause!).
def rebuild_lively_idle(rig_name, act_name, cycle_len=120, is_wolf=True):
    arm = bpy.data.objects.get(rig_name)
    if not arm:
        return
    # Clear existing NLA & action
    if arm.animation_data:
        arm.animation_data_clear()
    arm.animation_data_create()

    old = bpy.data.actions.get(act_name)
    if old:
        bpy.data.actions.remove(old)
    act = bpy.data.actions.new(act_name)
    arm.animation_data.action = act

    # Reset all pose bones
    for pb in arm.pose.bones:
        pb.rotation_mode = "XYZ"
        pb.location = (0.0, 0.0, 0.0)
        pb.rotation_euler = (0.0, 0.0, 0.0)
        pb.scale = (1.0, 1.0, 1.0)

    def kf_rot(bname, frame, rx=0.0, ry=0.0, rz=0.0):
        pb = arm.pose.bones.get(bname)
        if not pb:
            return
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (math.radians(rx), math.radians(ry), math.radians(rz))
        pb.keyframe_insert("rotation_euler", frame=frame)

    def kf_loc(bname, frame, lx=0.0, ly=0.0, lz=0.0):
        pb = arm.pose.bones.get(bname)
        if not pb:
            return
        pb.location = (lx, ly, lz)
        pb.keyframe_insert("location", frame=frame)

    # Sample smooth multi-frequency idle motion every 6 frames across full 120-frame loop
    # so it loops seamlessly AND shows immediate life from frame 1!
    for f in range(0, cycle_len + 1, 6):
        t = (f / cycle_len) * 2.0 * math.pi
        breathe = math.sin(t * 2.0)           # 2 breaths per 4s
        tail_w  = math.sin(t * (5.0 if is_wolf else 3.0))
        ear_w   = math.sin(t * 3.0 + 0.7)
        head_sw = math.sin(t * 1.0)
        head_nd = math.sin(t * 2.0 - 0.5)

        if is_wolf:
            # Alert lively wolf: breathing chest, curious head look-around + subtle howl lift, happy brisk tail wag, ear perk
            kf_loc("root", f, 0.0, 0.0, 0.035 * breathe)
            kf_rot("body", f, 2.8 * breathe, 0.0, 2.5 * head_sw)
            kf_rot("neck", f, 7.0 * head_nd - 4.0 * math.sin(t), 0.0, 10.0 * head_sw)
            kf_rot("head", f, 10.0 * head_nd, 6.0 * math.sin(t * 1.0 + 0.4), 12.0 * head_sw)
            kf_rot("ear_L", f, 12.0 * max(0.0, ear_w), 0.0, 6.0 * ear_w)
            kf_rot("ear_R", f, 12.0 * max(0.0, -ear_w), 0.0, -6.0 * ear_w)
            kf_rot("tail", f, 8.0 + 6.0 * breathe, 0.0, 26.0 * tail_w)
        else:
            # Friendly cow: gentle heavy breathing, relaxed head chew/nod & side look, floppy ear twitch, sweeping tail swish
            kf_loc("root", f, 0.0, 0.0, 0.03 * breathe)
            kf_rot("body", f, 2.2 * breathe, 0.0, 1.8 * head_sw)
            kf_rot("neck", f, 11.0 * math.sin(t - 0.3) + 4.0 * breathe, 0.0, 8.0 * head_sw)
            kf_rot("head", f, 9.0 * math.sin(t * 2.0) + 5.0 * head_nd, 5.0 * head_sw, 7.0 * math.sin(t + 0.6))
            kf_rot("ear_L", f, 4.0 * ear_w, 0.0, 18.0 * ear_w)
            kf_rot("ear_R", f, 4.0 * -ear_w, 0.0, -18.0 * ear_w)
            kf_rot("tail", f, 6.0 * breathe, 0.0, 24.0 * tail_w)

    # Push to NLA track repeating 4x (0..480) cleanly just like Pig/Rhino AND ensure slot handle matches!
    slot = arm.animation_data.action_slot if hasattr(arm.animation_data, "action_slot") else None
    track = arm.animation_data.nla_tracks.new()
    track.name = "NlaTrack"
    strip = track.strips.new(act_name, 0, act)
    strip.action_frame_start = 0
    strip.action_frame_end = cycle_len
    strip.repeat = 4.0
    if slot and hasattr(strip, "action_slot"):
        strip.action_slot = slot
    arm.animation_data.action = None
    arm.animation_data.use_nla = True
    print(f"REBUILT LIVELY IDLE: {rig_name} -> {act_name} (0..{cycle_len} x4)")

rebuild_lively_idle("WF_Rig", "WF_Idle", 120, is_wolf=True)
rebuild_lively_idle("CW_Rig", "CW_Idle", 120, is_wolf=False)

# Make sure scene playback range covers a full smooth 120-frame loop (4s @ 30fps)
bpy.context.scene.frame_start = 0
bpy.context.scene.frame_end = 120

# ----------------------------------------------------------------------------
# PART 2: DELETE UGLY SMOOTH-BEVELED PROPS & REBUILD IN EXACT SHARP, ZERO-BEVEL,
# FLAT-SHADED MATTE BRAINROT PET STYLE AT Y = 276.0!
# ----------------------------------------------------------------------------
coll = bpy.data.collections.get("Roblox_Stylized_Props")
if coll:
    for obj in list(coll.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
else:
    coll = bpy.data.collections.new("Roblox_Stylized_Props")
    bpy.context.scene.collection.children.link(coll)

# Match EXACT Brainrot animal material look (Animalcow1Mtl / Animalwolf1Mtl):
# Matte Principled BSDF: Roughness=0.52, Metallic=0.0, Specular IOR Level=0.03!
def make_br_mat(name, hex_rgb):
    m = bpy.data.materials.get(name)
    if m:
        bpy.data.materials.remove(m)
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    r = ((hex_rgb >> 16) & 0xFF) / 255.0
    g = ((hex_rgb >> 8) & 0xFF) / 255.0
    b = (hex_rgb & 0xFF) / 255.0
    # sRGB to linear
    def lin(c): return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    bsdf.inputs["Base Color"].default_value = (lin(r), lin(g), lin(b), 1.0)
    bsdf.inputs["Roughness"].default_value = 0.55
    bsdf.inputs["Metallic"].default_value = 0.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.03
    m.diffuse_color = (r, g, b, 1.0)
    return m

# Palette harmonized directly with the Brainrot animals (Pig, Wolf, Cow, Rhino)
MATS = {
    # Warm blocky oak wood tones (chest planks, fence, trunk)
    "wood_base":   make_br_mat("BR_WoodBase",   0x7D4A27),
    "wood_light":  make_br_mat("BR_WoodLight",  0x995F35),
    "wood_dark":   make_br_mat("BR_WoodDark",   0x542F17),
    "wood_seam":   make_br_mat("BR_WoodSeam",   0x381E0E),
    # Crisp matte golden-ochre chest trim (ZERO shiny metallic chrome!)
    "gold_base":   make_br_mat("BR_GoldBase",   0xE5AD2E),
    "gold_light":  make_br_mat("BR_GoldLight",  0xF7CA52),
    "gold_dark":   make_br_mat("BR_GoldDark",   0xBA8219),
    # Dark iron keyhole / hinge
    "charcoal":    make_br_mat("BR_Charcoal",   0x211F24),
    "iron":        make_br_mat("BR_Iron",       0x484C57),
    # Blocky voxel foliage greens (3 crisp stepped tones!)
    "leaf_top":    make_br_mat("BR_LeafTop",    0x56B530),
    "leaf_mid":    make_br_mat("BR_LeafMid",    0x3D9122),
    "leaf_dark":   make_br_mat("BR_LeafDark",   0x2B6B18),
    # Accent voxel apples / berries
    "berry_red":   make_br_mat("BR_BerryRed",   0xD9323F),
    "berry_hi":    make_br_mat("BR_BerryHi",    0xF26874),
    # Blocky stepped stone greys
    "stone_top":   make_br_mat("BR_StoneTop",   0x8E95A0),
    "stone_mid":   make_br_mat("BR_StoneMid",   0x6E7580),
    "stone_dark":  make_br_mat("BR_StoneDark",  0x505660),
    # Bark accents
    "bark_base":   make_br_mat("BR_BarkBase",   0x6E4427),
    "bark_dark":   make_br_mat("BR_BarkDark",   0x4F2F1A),
    "bark_light":  make_br_mat("BR_BarkLight",  0x855534),
}

class BlockyBuilder:
    """Zero-bevel, sharp flat-shaded voxel/blocky cuboid mesh builder matching Brainrot pets."""
    def __init__(self, name):
        self.name = name
        self.bm = bmesh.new()
        self.mat_map = {}
        self.mat_list = []

    def _mat_idx(self, mat_key):
        if mat_key not in self.mat_map:
            self.mat_map[mat_key] = len(self.mat_list)
            self.mat_list.append(MATS[mat_key])
        return self.mat_map[mat_key]

    def box(self, cx, cy, cz, sx, sy, sz, mat_key, top_mat=None, bottom_mat=None):
        """Add an exact sharp 90-degree rectangular cuboid centered at (cx,cy,cz) with size (sx,sy,sz)."""
        mat = Matrix.Translation((cx, cy, cz)) @ Matrix.Diagonal((sx, sy, sz, 1.0))
        res = bmesh.ops.create_cube(self.bm, size=1.0, matrix=mat)
        verts = set(res["verts"])
        m_default = self._mat_idx(mat_key)
        m_top = self._mat_idx(top_mat) if top_mat else m_default
        m_bot = self._mat_idx(bottom_mat) if bottom_mat else m_default
        for f in self.bm.faces:
            if all(v in verts for v in f.verts):
                f.smooth = False
                if f.normal.z > 0.7:
                    f.material_index = m_top
                elif f.normal.z < -0.7:
                    f.material_index = m_bot
                else:
                    f.material_index = m_default

    def finish(self, location):
        me = bpy.data.meshes.new(self.name + "_Mesh")
        # Append materials BEFORE bm.to_mesh so material_index values are preserved!
        for m in self.mat_list:
            me.materials.append(m)
        self.bm.normal_update()
        self.bm.to_mesh(me)
        self.bm.free()
        # Ensure 100% sharp flat shading on every polygon
        for p in me.polygons:
            p.use_smooth = False
        obj = bpy.data.objects.new(self.name, me)
        obj.location = location
        coll.objects.link(obj)
        return obj

# ----------------------------------------------------------------------------
# 1. BR_Chest (X = 12.5, Y = 276.0) — Exact Zero-Bevel Blocky Brainrot Treasure Chest!
#    Facing +Y just like Pig, Wolf, and Cow! Dimensions ~ (3.2 x 2.2 x 2.4 m)
# ----------------------------------------------------------------------------
def build_br_chest(loc):
    b = BlockyBuilder("BR_Chest")
    # Recessed wooden main body box (base)
    b.box(0.0, 0.0, 0.72, 2.72, 1.72, 1.24, "wood_base", top_mat="wood_dark", bottom_mat="wood_dark")
    # Crisp horizontal wood plank bevel steps (pixel-stepped horizontal wood slats on front/back/sides)
    for z_slat in (0.42, 0.74, 1.06):
        b.box(0.0, 0.0, z_slat, 2.76, 1.76, 0.045, "wood_seam")
    # Subtle lighter center wood highlights between straps (pixel texture blocks)
    b.box(0.0, 0.87, 0.58, 0.86, 0.04, 0.24, "wood_light")
    b.box(0.0, 0.87, 0.90, 0.86, 0.04, 0.24, "wood_light")

    # Recessed dark shadow seam between base and lid (sharp inset split!)
    b.box(0.0, 0.0, 1.36, 2.76, 1.76, 0.09, "wood_seam")

    # Stepped voxel domed wooden lid (3 crisp orthogonal voxel steps — ZERO bevels!)
    b.box(0.0, 0.0, 1.58, 2.76, 1.80, 0.36, "wood_base", top_mat="wood_light")
    b.box(0.0, 0.0, 1.92, 2.76, 1.48, 0.32, "wood_base", top_mat="wood_light")
    b.box(0.0, 0.0, 2.18, 2.76, 1.04, 0.20, "wood_light", top_mat="wood_light")
    # Plank seams across stepped lid
    b.box(0.0, 0.0, 1.76, 2.80, 1.52, 0.04, "wood_seam")
    b.box(0.0, 0.0, 2.08, 2.80, 1.08, 0.04, "wood_seam")

    # Bottom blocky gold perimeter plinth (stepped outer rim!)
    b.box(0.0, 0.0, 0.11, 3.16, 2.12, 0.22, "gold_base", top_mat="gold_light", bottom_mat="gold_dark")

    # Left & Right HOLLOW blocky gold end frames (4 crisp bars forming an open window exposing wood!)
    for sx in (-1.42, 1.42):
        # Front & back vertical corner posts (base -> lid shoulder)
        for sy in (-0.90, 0.90):
            b.box(sx, sy, 0.98, 0.30, 0.30, 1.56, "gold_base", top_mat="gold_light")
        # Stepped lid-arch upper-side gold blocks
        for sy in (-0.74, 0.74):
            b.box(sx, sy, 1.92, 0.30, 0.28, 0.34, "gold_base", top_mat="gold_light")
        # Top cap crown bar across end frame
        b.box(sx, 0.0, 2.22, 0.34, 1.24, 0.26, "gold_base", top_mat="gold_light")
        # Stepped corner crown accents on top of left/right frame
        b.box(sx, 0.0, 2.38, 0.28, 0.96, 0.10, "gold_light", top_mat="gold_light")
        # Horizontal side waist gold trim (split under side handle so side wood panel stays deep!)
        b.box(sx, 0.0, 1.36, 0.20, 1.62, 0.10, "gold_dark")

    # 2 Inner Vertical Stepped Gold Straps wrapping front, stepped lid, and back!
    for ix in (-0.64, 0.64):
        # Front & back lower strap bars
        for sy in (-0.92, 0.92):
            b.box(ix, sy, 0.98, 0.26, 0.18, 1.54, "gold_base", top_mat="gold_light")
        # Lid step 1 strap
        for sy in (-0.78, 0.78):
            b.box(ix, sy, 1.92, 0.26, 0.24, 0.34, "gold_base", top_mat="gold_light")
        # Lid top crown strap
        b.box(ix, 0.0, 2.20, 0.26, 1.22, 0.24, "gold_base", top_mat="gold_light")

    # Front (+Y) Chunky Blocky Lock Plate & Recessed Keyhole!
    b.box(0.0, 0.96, 1.32, 0.78, 0.18, 0.78, "gold_dark", top_mat="gold_light")
    b.box(0.0, 1.04, 1.32, 0.62, 0.14, 0.62, "gold_base", top_mat="gold_light")
    # Blocky keyhole (square top + narrow lower slot!)
    b.box(0.0, 1.11, 1.40, 0.18, 0.06, 0.18, "charcoal")
    b.box(0.0, 1.11, 1.22, 0.11, 0.06, 0.24, "charcoal")

    # Left & Right Blocky Side Drop-Ring Handles (strictly orthogonal stepped ring!)
    for sx, sgn in ((-1.50, -1.0), (1.50, 1.0)):
        # Square bracket block
        b.box(sx + sgn * 0.06, 0.0, 1.28, 0.22, 0.30, 0.22, "gold_dark", top_mat="gold_light")
        # Blocky square-ring pull hanging straight down from bracket
        rx = sx + sgn * 0.14
        b.box(rx, -0.22, 1.00, 0.12, 0.12, 0.42, "gold_base", top_mat="gold_light")
        b.box(rx,  0.22, 1.00, 0.12, 0.12, 0.42, "gold_base", top_mat="gold_light")
        b.box(rx,  0.00, 0.80, 0.12, 0.56, 0.12, "gold_base", top_mat="gold_light")

    # Subtle square corner rivets on front gold posts (pixel dots!)
    for rx in (-1.42, 1.42):
        for rz in (0.45, 1.12):
            b.box(rx, 1.06, rz, 0.10, 0.04, 0.10, "gold_light")

    return b.finish(loc)

# ----------------------------------------------------------------------------
# 2. BR_Tree (X = 1.5, Y = 276.0) — Crisp Zero-Bevel Blocky Brainrot Oak Tree!
# ----------------------------------------------------------------------------
def build_br_tree(loc):
    b = BlockyBuilder("BR_Tree")
    # Stepped flaring boxy roots at base
    b.box(0.0, 0.0, 0.22, 0.96, 0.96, 0.44, "bark_dark", top_mat="bark_base")
    b.box(0.46, 0.0, 0.14, 0.34, 0.42, 0.28, "bark_dark", top_mat="bark_base")
    b.box(-0.46, 0.0, 0.14, 0.34, 0.42, 0.28, "bark_dark", top_mat="bark_base")
    b.box(0.0, 0.46, 0.14, 0.42, 0.34, 0.28, "bark_dark", top_mat="bark_base")
    # Crisp stepped tapering square trunk
    b.box(0.0, 0.0, 1.10, 0.72, 0.72, 1.34, "bark_base", top_mat="bark_light")
    b.box(0.0, 0.0, 2.26, 0.56, 0.56, 1.10, "bark_base", top_mat="bark_light")
    # Subtle blocky bark texture strips on trunk (matches animal face-panel style!)
    b.box(0.22, 0.37, 1.20, 0.18, 0.04, 0.54, "bark_light")
    b.box(-0.20, 0.37, 1.85, 0.16, 0.04, 0.48, "bark_dark")
    # Orthogonal stepped blocky branches extending left & right
    b.box(-0.62, 0.0, 2.52, 0.74, 0.34, 0.34, "bark_dark", top_mat="bark_base")
    b.box(-0.92, 0.0, 2.86, 0.34, 0.34, 0.44, "bark_base", top_mat="bark_light")
    b.box( 0.62, 0.0, 2.66, 0.72, 0.34, 0.34, "bark_dark", top_mat="bark_base")
    b.box( 0.90, 0.0, 2.98, 0.34, 0.34, 0.42, "bark_base", top_mat="bark_light")

    # Lush layered ZERO-BEVEL boxy voxel canopy (stepped crisp blocks, 3-tone matte green!)
    # Underside dark leaf layer
    b.box(0.0,   0.0,  3.12, 2.60, 2.20, 0.52, "leaf_dark", top_mat="leaf_mid", bottom_mat="leaf_dark")
    b.box(-1.05, 0.12, 3.24, 1.38, 1.38, 0.64, "leaf_mid",  top_mat="leaf_top", bottom_mat="leaf_dark")
    b.box( 1.08,-0.08, 3.36, 1.42, 1.36, 0.68, "leaf_mid",  top_mat="leaf_top", bottom_mat="leaf_dark")
    # Main mid-canopy hero block
    b.box(0.0,   0.0,  3.78, 2.38, 2.08, 0.88, "leaf_mid",  top_mat="leaf_top", bottom_mat="leaf_dark")
    # Front/back overhanging blocky leaf clusters
    b.box(-0.20, 0.92, 3.56, 1.36, 0.72, 0.68, "leaf_mid",  top_mat="leaf_top", bottom_mat="leaf_dark")
    b.box( 0.30,-0.88, 3.62, 1.32, 0.70, 0.66, "leaf_mid",  top_mat="leaf_top", bottom_mat="leaf_dark")
    # Stepped bright crown cap blocks
    b.box(0.0,   0.0,  4.42, 1.66, 1.48, 0.46, "leaf_top",  top_mat="leaf_top", bottom_mat="leaf_mid")
    b.box(-0.18, 0.10, 4.74, 0.96, 0.88, 0.24, "leaf_top",  top_mat="leaf_top", bottom_mat="leaf_mid")

    # Cute crisp blocky voxel apples tucked into the canopy!
    for ax, ay, az in ((-0.78, 1.12, 3.26), (0.86, 1.06, 3.44), (-1.45, 0.58, 3.08)):
        b.box(ax, ay, az, 0.24, 0.24, 0.24, "berry_red", top_mat="berry_hi")
        b.box(ax, ay, az + 0.15, 0.06, 0.06, 0.08, "bark_dark")

    return b.finish(loc)

# ----------------------------------------------------------------------------
# 3. BR_Bush (X = 8.8, Y = 276.0) — Crisp Zero-Bevel Blocky Brainrot Berry Bush!
# ----------------------------------------------------------------------------
def build_br_bush(loc):
    b = BlockyBuilder("BR_Bush")
    # Layered stepped voxel shrub cubes
    b.box( 0.00,  0.00, 0.48, 1.48, 1.24, 0.96, "leaf_mid",  top_mat="leaf_top", bottom_mat="leaf_dark")
    b.box(-0.78,  0.08, 0.36, 0.82, 0.88, 0.72, "leaf_dark", top_mat="leaf_mid", bottom_mat="leaf_dark")
    b.box( 0.78, -0.06, 0.40, 0.86, 0.92, 0.80, "leaf_mid",  top_mat="leaf_top", bottom_mat="leaf_dark")
    b.box( 0.04,  0.14, 1.08, 0.98, 0.84, 0.34, "leaf_top",  top_mat="leaf_top", bottom_mat="leaf_mid")
    b.box(-0.34,  0.52, 0.32, 0.64, 0.44, 0.64, "leaf_dark", top_mat="leaf_mid", bottom_mat="leaf_dark")
    # Crisp square red voxel berries peeking out on the +Y front!
    for bx, by, bz in ((-0.46, 0.68, 0.66), (0.28, 0.64, 0.82), (0.76, 0.42, 0.54), (-0.82, 0.54, 0.46)):
        b.box(bx, by, bz, 0.16, 0.16, 0.16, "berry_red", top_mat="berry_hi")
    return b.finish(loc)

# ----------------------------------------------------------------------------
# 4. BR_Boulder (X = 5.4, Y = 276.0) — Crisp Zero-Bevel Blocky Stepped Stone Cluster!
# ----------------------------------------------------------------------------
def build_br_boulder(loc):
    b = BlockyBuilder("BR_Boulder")
    # Stepped layered blocky granite slabs (exact voxel/Brainrot rock language!)
    b.box( 0.00,  0.00, 0.42, 1.42, 1.26, 0.84, "stone_mid",  top_mat="stone_top", bottom_mat="stone_dark")
    b.box( 0.14, -0.08, 0.98, 0.94, 0.86, 0.36, "stone_top",  top_mat="stone_top", bottom_mat="stone_mid")
    b.box(-0.62,  0.18, 0.28, 0.68, 0.74, 0.56, "stone_dark", top_mat="stone_mid", bottom_mat="stone_dark")
    b.box( 0.64,  0.26, 0.22, 0.56, 0.62, 0.44, "stone_dark", top_mat="stone_mid", bottom_mat="stone_dark")
    # Crisp mossy green voxel cap accent on top
    b.box( 0.22, -0.06, 1.21, 0.66, 0.56, 0.10, "leaf_mid",   top_mat="leaf_top",  bottom_mat="leaf_dark")
    b.box(-0.56,  0.18, 0.60, 0.42, 0.42, 0.08, "leaf_mid",   top_mat="leaf_top",  bottom_mat="leaf_dark")
    return b.finish(loc)

# ----------------------------------------------------------------------------
# 5. BR_Fence (X = -2.2, Y = 276.0) — Crisp Zero-Bevel Blocky Timber Fence!
# ----------------------------------------------------------------------------
def build_br_fence(loc):
    b = BlockyBuilder("BR_Fence")
    # Left & Right square wooden posts with stepped voxel post caps
    for px in (-1.05, 1.05):
        b.box(px, 0.0, 0.64, 0.28, 0.28, 1.28, "wood_base", top_mat="wood_light", bottom_mat="wood_dark")
        b.box(px, 0.0, 1.34, 0.34, 0.34, 0.12, "wood_light", top_mat="wood_light", bottom_mat="wood_dark")
        # Dark base collar
        b.box(px, 0.0, 0.12, 0.32, 0.32, 0.24, "wood_dark", top_mat="wood_base")
    # Center support post (slightly shorter)
    b.box(0.0, 0.0, 0.56, 0.22, 0.22, 1.12, "wood_dark", top_mat="wood_base")
    # 2 crisp horizontal wooden rails on front (+Y)
    b.box(0.0, 0.09, 0.96, 2.48, 0.12, 0.22, "wood_light", top_mat="wood_light", bottom_mat="wood_dark")
    b.box(0.0, 0.09, 0.46, 2.48, 0.12, 0.22, "wood_base",  top_mat="wood_light", bottom_mat="wood_dark")
    # Crisp dark nail blocks where rails meet posts
    for px in (-1.05, 0.0, 1.05):
        for rz in (0.96, 0.46):
            b.box(px, 0.16, rz, 0.07, 0.03, 0.07, "charcoal")
    return b.finish(loc)

props = [
    build_br_fence((-2.2, Y_ROW, 0.0)),
    build_br_tree((1.5, Y_ROW, 0.0)),
    build_br_boulder((5.4, Y_ROW, 0.0)),
    build_br_bush((8.8, Y_ROW, 0.0)),
    build_br_chest((12.5, Y_ROW, 0.0)),
]

for p in props:
    tris = sum(len(poly.vertices) - 2 for poly in p.data.polygons)
    print(f"BLOCKY_PROP {p.name:12s}: tris={tris:4d} dims={tuple(round(v,2) for v in p.dimensions)} smooth={sum(poly.use_smooth for poly in p.data.polygons)}")

# Export GLB of the new cohesive Brainrot-style prop pack for Roblox QA!
bpy.ops.object.select_all(action="DESELECT")
for p in props:
    p.select_set(True)
bpy.context.view_layer.objects.active = props[-1]
glb_path = OUT_DIR + r"\BR_BlockyPropPack.glb"
bpy.ops.export_scene.gltf(filepath=glb_path, export_format="GLB", use_selection=True)
print("EXPORTED_GLB:", glb_path)

# ----------------------------------------------------------------------------
# PART 3: RENDER VERIFICATION SHOTS (PROPS + ANIMALS COHESION & ANIM STRIP)
# ----------------------------------------------------------------------------
scene = bpy.context.scene
old_cam = scene.camera
old_res = (scene.render.resolution_x, scene.render.resolution_y)

cam_data = bpy.data.cameras.new("_BR_TmpCam")
cam_obj = bpy.data.objects.new("_BR_TmpCam", cam_data)
scene.collection.objects.link(cam_obj)
scene.camera = cam_obj

def aim_cam(pos, target, lens=42):
    cam_obj.location = Vector(pos)
    cam_data.lens = lens
    direction = Vector(target) - Vector(pos)
    cam_obj.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()

def render_to(path, rx=1280, ry=720, frame=12):
    scene.frame_set(frame)
    scene.render.resolution_x = rx
    scene.render.resolution_y = ry
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)

# 1. Full lineup of new zero-bevel Brainrot props right in front of Cow -> Wolf -> Pig!
aim_cam((5.2, Y_ROW + 14.5, 4.8), (5.2, Y_ROW - 4.0, 1.8), lens=34)
render_to(OUT_DIR + r"\br_props_with_animals.png", 1280, 720, frame=14)

# 2. Hero closeup of the zero-bevel blocky BR_Chest
aim_cam((15.3, Y_ROW + 4.4, 2.9), (12.5, Y_ROW, 1.15), lens=48)
render_to(OUT_DIR + r"\br_chest_hero.png", 960, 640, frame=0)

# 3. 4-frame proof strip showing Wolf & Cow BOTH visibly animating (f=0, 8, 16, 24)!
aim_cam((9.8, 274.5, 4.4), (9.6, 259.0, 1.8), lens=40)
for idx, f in enumerate((0, 8, 16, 24)):
    render_to(OUT_DIR + f"\\anim_proof_f{f:02d}.png", 640, 400, frame=f)

# Clean up temp camera and restore scene settings
scene.camera = old_cam
scene.render.resolution_x, scene.render.resolution_y = old_res
bpy.data.objects.remove(cam_obj, do_unlink=True)
bpy.data.cameras.remove(cam_data, do_unlink=True)

# Save live brainrot_study.blend so all fixes persist on disk!
bpy.ops.wm.save_mainfile()
print("SAVED_MAINFILE_OK")

# Start live viewport animation playback so Daniel sees Wolf, Cow, Pig, Rhino all moving smoothly!
for win in bpy.context.window_manager.windows:
    for area in win.screen.areas:
        if area.type == "VIEW_3D":
            if not win.screen.is_animation_playing:
                with bpy.context.temp_override(window=win, screen=win.screen, area=area):
                    bpy.ops.screen.animation_play()
            print("VIEWPORT_PLAYBACK_RUNNING:", win.screen.is_animation_playing)
            break
print("ALL_BLENDER_FIXES_DONE")
