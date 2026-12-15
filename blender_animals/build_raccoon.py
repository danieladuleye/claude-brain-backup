import bpy
import bmesh
import math
import os
import random
from mathutils import Vector, Matrix, Euler

TEX_PATH = r"C:\Users\Eriol\claude-brain-backup\blender_animals\RC_Painted.png"
COLLECTION_NAME = "Custom_Raccoon"
Y_POS = 504.0
SCALE = 1.85

# Bright, clean, readable pack palette (written as sRGB)
PALETTE = {
    "fur_grey":    (0.64, 0.62, 0.60),
    "fur_dark":    (0.38, 0.36, 0.38),
    "fur_light":   (0.86, 0.84, 0.80),
    "mask_black":  (0.16, 0.16, 0.18),
    "white":       (0.95, 0.94, 0.91),
    "pupil":       (0.04, 0.04, 0.05),
    "nose":        (0.10, 0.10, 0.12),
    "mouth_dark":  (0.12, 0.06, 0.07),
    "ear_inner":   (0.84, 0.62, 0.60),
    "paw_dark":    (0.22, 0.21, 0.23),
}


def add_chamfer_box(bm, center, size, bevel=0.06, vgroup=None, color_key="fur_grey", rot_euler=(0, 0, 0), top_taper=1.0):
    """Create a chamfered/tapered block (pack-style) with a designated color_key & vertex group."""
    sx, sy, sz = size[0] * 0.5, size[1] * 0.5, size[2] * 0.5
    b = min(bevel, sx * 0.45, sy * 0.45, sz * 0.45)

    tmp = bmesh.new()
    bmesh.ops.create_cube(tmp, size=1.0)
    bmesh.ops.transform(tmp, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)), verts=tmp.verts)
    if top_taper != 1.0:
        for v in tmp.verts:
            if v.co.z > 0:
                v.co.x *= top_taper
                v.co.y *= top_taper
    if b > 0.001:
        bmesh.ops.bevel(tmp, geom=list(tmp.edges), offset=b, segments=1, affect='EDGES', clamp_overlap=True)
    mat_rot = Euler(rot_euler, 'XYZ').to_matrix().to_4x4()
    mat_loc = Matrix.Translation(center)
    bmesh.ops.transform(tmp, matrix=mat_loc @ mat_rot, verts=tmp.verts)

    v_map = {}
    new_verts = []
    for v in tmp.verts:
        nv = bm.verts.new(v.co)
        v_map[v.index] = nv
        new_verts.append(nv)
    new_faces = []
    for f in tmp.faces:
        nf = bm.faces.new([v_map[v.index] for v in f.verts])
        new_faces.append(nf)
    tmp.free()

    return new_verts, new_faces, color_key, vgroup


def add_trapezoid_eye(bm, center, w_bot, w_top, h, depth, slant_z, vgroup, color_key):
    """Create an irregular slanted trapezoid plate (like Pig/Bear) flush on the face."""
    tmp = bmesh.new()
    hb = w_bot * 0.5
    ht = w_top * 0.5
    hh = h * 0.5
    hd = depth * 0.5
    # Front (-Y) and back (+Y) quads
    pts_f = [(-hb, -hd, -hh), (hb, -hd, -hh), (ht, -hd, hh + slant_z), (-ht, -hd, hh - slant_z)]
    pts_b = [(-hb,  hd, -hh), (hb,  hd, -hh), (ht,  hd, hh + slant_z), (-ht,  hd, hh - slant_z)]
    vf = [tmp.verts.new(p) for p in pts_f]
    vb = [tmp.verts.new(p) for p in pts_b]
    tmp.faces.new(vf)
    tmp.faces.new(list(reversed(vb)))
    for i in range(4):
        ni = (i + 1) % 4
        tmp.faces.new([vf[i], vf[ni], vb[ni], vb[i]])
    bmesh.ops.recalc_face_normals(tmp, faces=tmp.faces)
    bmesh.ops.transform(tmp, matrix=Matrix.Translation(center), verts=tmp.verts)

    v_map = {v.index: bm.verts.new(v.co) for v in tmp.verts}
    new_verts = list(v_map.values())
    new_faces = [bm.faces.new([v_map[v.index] for v in f.verts]) for f in tmp.faces]
    tmp.free()
    return new_verts, new_faces, color_key, vgroup


def build_raccoon_mesh(name):
    bm = bmesh.new()
    parts = []

    # Forward is -Y, Up is +Z (matching StudioModels!)
    # 1. TWO-SHELL BODY (compact, slightly hunched, chamfered)
    parts.append(add_chamfer_box(bm, (0.0, 0.10, 0.92), (1.35, 1.85, 1.05), bevel=0.18, vgroup="body", color_key="fur_grey"))
    # Upper back hump shell (one mass, sunk deep into torso)
    parts.append(add_chamfer_box(bm, (0.0, 0.18, 1.12), (1.18, 1.45, 0.80), bevel=0.20, vgroup="body", color_key="fur_dark"))
    # Recessed lighter chest/belly panel
    parts.append(add_chamfer_box(bm, (0.0, -0.15, 0.62), (0.98, 1.35, 0.42), bevel=0.08, vgroup="body", color_key="fur_light"))
    # Neck ruff / collar mass (sunk deep into body & head)
    parts.append(add_chamfer_box(bm, (0.0, -0.68, 1.15), (1.15, 0.68, 0.85), bevel=0.14, vgroup="neck", color_key="fur_light"))

    # 2. BIG HEAD (~1/3 total height, wide cheeks, flat front face for eyes)
    # Main skull
    parts.append(add_chamfer_box(bm, (0.0, -1.05, 1.48), (1.42, 1.15, 1.12), bevel=0.14, vgroup="head", color_key="fur_grey"))
    # Wide cheek tufts tapered into head mass (left & right)
    parts.append(add_chamfer_box(bm, (-0.64, -0.98, 1.30), (0.34, 0.72, 0.54), bevel=0.09, vgroup="head", color_key="fur_light", rot_euler=(0, 0, -0.18), top_taper=0.72))
    parts.append(add_chamfer_box(bm, ( 0.64, -0.98, 1.30), (0.34, 0.72, 0.54), bevel=0.09, vgroup="head", color_key="fur_light", rot_euler=(0, 0,  0.18), top_taper=0.72))

    # Bandit mask FLUSH on flat front face (sunk into skull so it never looks like stuck-on glasses)
    parts.append(add_chamfer_box(bm, (-0.34, -1.55, 1.50), (0.62, 0.18, 0.44), bevel=0.04, vgroup="head", color_key="mask_black", rot_euler=(0, 0.14, 0)))
    parts.append(add_chamfer_box(bm, ( 0.34, -1.55, 1.50), (0.62, 0.18, 0.44), bevel=0.04, vgroup="head", color_key="mask_black", rot_euler=(0, -0.14, 0)))
    parts.append(add_chamfer_box(bm, (0.0, -1.56, 1.46), (0.26, 0.16, 0.24), bevel=0.02, vgroup="head", color_key="mask_black"))
    # Flush white brow accents (sunk into skull, not proud bars)
    parts.append(add_chamfer_box(bm, (-0.34, -1.55, 1.75), (0.48, 0.16, 0.12), bevel=0.02, vgroup="head", color_key="white", rot_euler=(0, 0.16, 0)))
    parts.append(add_chamfer_box(bm, ( 0.34, -1.55, 1.75), (0.48, 0.16, 0.12), bevel=0.02, vgroup="head", color_key="white", rot_euler=(0, -0.16, 0)))

    # EYES: Irregular slanted trapezoid white plate flush on flat face, inset pupil, NO glint!
    for side, sx in [("L", -0.34), ("R", 0.34)]:
        slant = 0.03 if side == "L" else -0.03
        parts.append(add_trapezoid_eye(bm, (sx, -1.635, 1.51), 0.30, 0.24, 0.28, 0.04, slant, "head", "white"))
        parts.append(add_trapezoid_eye(bm, (sx, -1.652, 1.505), 0.19, 0.15, 0.19, 0.03, slant * 0.7, "head", "pupil"))

    # MUZZLE & OVERBITE JAW GAP
    # Upper white muzzle overhanging lower jaw
    parts.append(add_chamfer_box(bm, (0.0, -1.78, 1.24), (0.66, 0.58, 0.34), bevel=0.07, vgroup="head", color_key="white", top_taper=0.82))
    # Dark nose tip
    parts.append(add_chamfer_box(bm, (0.0, -2.06, 1.32), (0.26, 0.18, 0.18), bevel=0.04, vgroup="head", color_key="nose"))
    # Recessed dark mouth gap (visible front & sides)
    parts.append(add_chamfer_box(bm, (0.0, -1.72, 1.07), (0.52, 0.44, 0.10), bevel=0.01, vgroup="head", color_key="mouth_dark"))
    # Tapered lower jaw (chin)
    parts.append(add_chamfer_box(bm, (0.0, -1.72, 0.99), (0.48, 0.42, 0.14), bevel=0.04, vgroup="jaw", color_key="white", top_taper=0.90))

    # CUPPED EARS (tapered rounded-triangle rim rooted deep in skull + recessed warm inner bowl)
    for side, sx in [("L", -0.48), ("R", 0.48)]:
        rz = 0.16 if side == "L" else -0.16
        parts.append(add_chamfer_box(bm, (sx, -0.96, 2.12), (0.40, 0.22, 0.48), bevel=0.05, vgroup=f"ear_{side}", color_key="fur_dark", rot_euler=(0.08, 0, rz), top_taper=0.58))
        parts.append(add_chamfer_box(bm, (sx, -1.03, 2.10), (0.24, 0.12, 0.30), bevel=0.02, vgroup=f"ear_{side}", color_key="ear_inner", rot_euler=(0.08, 0, rz), top_taper=0.58))

    # 3. BUSHY RINGED TAIL (5 overlapping alternating dark/grey rings, sunk deep into rump)
    parts.append(add_chamfer_box(bm, (0.0, 0.98, 1.05), (0.48, 0.54, 0.48), bevel=0.10, vgroup="tail_1", color_key="fur_dark", rot_euler=(0.25, 0, 0)))
    parts.append(add_chamfer_box(bm, (0.0, 1.34, 1.19), (0.54, 0.50, 0.54), bevel=0.10, vgroup="tail_1", color_key="fur_light", rot_euler=(0.35, 0, 0)))
    parts.append(add_chamfer_box(bm, (0.0, 1.68, 1.37), (0.52, 0.50, 0.52), bevel=0.10, vgroup="tail_2", color_key="mask_black", rot_euler=(0.45, 0, 0)))
    parts.append(add_chamfer_box(bm, (0.0, 2.00, 1.56), (0.46, 0.48, 0.46), bevel=0.09, vgroup="tail_2", color_key="fur_light", rot_euler=(0.40, 0, 0)))
    parts.append(add_chamfer_box(bm, (0.0, 2.30, 1.70), (0.36, 0.48, 0.36), bevel=0.09, vgroup="tail_3", color_key="mask_black", rot_euler=(0.20, 0, 0), top_taper=0.72))

    # 4. LEGS & SPLIT-TOE BLOCK PAWS (upper shoulder/hip shell + lower dark leg + split toes)
    leg_specs = [
        ("fleg_L", "fshin_L", -0.52, -0.52),
        ("fleg_R", "fshin_R",  0.52, -0.52),
        ("bleg_L", "bshin_L", -0.54,  0.62),
        ("bleg_R", "bshin_R",  0.54,  0.62),
    ]
    for up_vg, lo_vg, lx, ly in leg_specs:
        # Upper shoulder/hip shell
        parts.append(add_chamfer_box(bm, (lx, ly, 0.62), (0.42, 0.46, 0.44), bevel=0.06, vgroup=up_vg, color_key="fur_grey"))
        # Lower dark leg
        parts.append(add_chamfer_box(bm, (lx, ly, 0.28), (0.32, 0.34, 0.38), bevel=0.04, vgroup=lo_vg, color_key="paw_dark"))
        # Split-toe block paw (2 toes)
        parts.append(add_chamfer_box(bm, (lx - 0.08, ly - 0.06, 0.07), (0.14, 0.36, 0.14), bevel=0.02, vgroup=lo_vg, color_key="paw_dark"))
        parts.append(add_chamfer_box(bm, (lx + 0.08, ly - 0.06, 0.07), (0.14, 0.36, 0.14), bevel=0.02, vgroup=lo_vg, color_key="paw_dark"))

    # Create UV layer and pack each color_key into a clean grid cell of our 512x512 painted texture
    uv_layer = bm.loops.layers.uv.new("UVMap")
    keys = list(PALETTE.keys())
    cols_n = 4
    rows_n = 3
    # Paint 512x512 sRGB texture with soft vertical gradient + subtle warm/cool & edge AO
    tex_w, tex_h = 512, 512
    cell_w, cell_h = tex_w // cols_n, tex_h // rows_n

    key_to_cell = {k: (i % cols_n, i // cols_n) for i, k in enumerate(keys)}
    for verts, faces, ckey, vgroup in parts:
        cx, cy = key_to_cell[ckey]
        u0 = (cx + 0.12) / cols_n
        u1 = (cx + 0.88) / cols_n
        v0 = (cy + 0.12) / rows_n
        v1 = (cy + 0.88) / rows_n
        for f in faces:
            if not f.is_valid:
                continue
            # Map face local Z or normal to gradient inside cell
            z_vals = [l.vert.co.z for l in f.loops]
            z_min, z_max = min(z_vals), max(z_vals)
            for l in f.loops:
                t = (l.vert.co.z - z_min) / max(0.01, z_max - z_min)
                u = u0 + (u1 - u0) * (0.5 + 0.3 * (l.vert.co.x % 1.0 - 0.5))
                v = v0 + (v1 - v0) * (0.2 + 0.7 * t)
                l[uv_layer].uv = (u, v)

    # Flip to +Y forward and scale to full pack size (matching Pig/Wolf ~5.8m)
    bmesh.ops.transform(bm, matrix=Matrix.Diagonal((SCALE, -SCALE, SCALE, 1.0)), verts=bm.verts)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    me = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(me)

    # Assign vertex groups via object
    col = bpy.data.collections.get(COLLECTION_NAME)
    if not col:
        col = bpy.data.collections.new(COLLECTION_NAME)
        bpy.context.scene.collection.children.link(col)

    obj = bpy.data.objects.new(name, me)
    col.objects.link(obj)

    # Create vertex groups
    vg_map = {}
    for _, _, _, vg_name in parts:
        if vg_name and vg_name not in vg_map:
            vg_map[vg_name] = obj.vertex_groups.new(name=vg_name)

    for verts, _, _, vg_name in parts:
        if vg_name:
            v_indices = [v.index for v in verts if v.is_valid]
            vg_map[vg_name].add(v_indices, 1.0, 'REPLACE')

    bm.free()
    return obj, key_to_cell, cols_n, rows_n, tex_w, tex_h


def generate_painted_texture(key_to_cell, cols_n, rows_n, tex_w, tex_h):
    """Create per-part painterly gradient + subtle warm/cool + AO texture in sRGB."""
    img = bpy.data.images.get("RC_Painted")
    if img:
        bpy.data.images.remove(img)
    img = bpy.data.images.new("RC_Painted", width=tex_w, height=tex_h, alpha=False)
    img.colorspace_settings.name = 'sRGB'

    pixels = [0.0] * (tex_w * tex_h * 4)
    cell_w = tex_w // cols_n
    cell_h = tex_h // rows_n
    rng = random.Random(42)

    for k, (cx, cy) in key_to_cell.items():
        br, bg, bb = PALETTE[k]
        is_eye_or_mask = k in ("white", "pupil", "mask_black", "nose", "mouth_dark")
        for py in range(cy * cell_h, min(tex_h, (cy + 1) * cell_h)):
            ty = (py - cy * cell_h) / max(1, cell_h - 1)
            for px in range(cx * cell_w, min(tex_w, (cx + 1) * cell_w)):
                tx = (px - cx * cell_w) / max(1, cell_w - 1)
                if is_eye_or_mask:
                    shade = 1.0
                    warm = 0.0
                else:
                    # Normalized vertical gradient + soft edge AO (average = 1.0)
                    grad = 0.88 + 0.24 * ty
                    edge = 1.0 - 0.08 * (abs(tx - 0.5) * 2.0) ** 2
                    noise = (rng.random() - 0.5) * 0.03
                    shade = grad * edge + noise
                    warm = 0.015 * (ty - 0.5)
                r = max(0.0, min(1.0, br * shade + warm))
                g = max(0.0, min(1.0, bg * shade))
                b = max(0.0, min(1.0, bb * shade - warm))
                idx = (py * tex_w + px) * 4
                pixels[idx] = r
                pixels[idx + 1] = g
                pixels[idx + 2] = b
                pixels[idx + 3] = 1.0

    img.pixels.foreach_set(pixels)
    img.filepath_raw = TEX_PATH
    img.file_format = 'PNG'
    img.save()
    return img


def get_raccoon_material(img):
    mtl = bpy.data.materials.get("RC_Painted_Mat")
    if mtl:
        bpy.data.materials.remove(mtl)
    mtl = bpy.data.materials.new("RC_Painted_Mat")
    mtl.use_nodes = True
    nt = mtl.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.72
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return mtl


def build_fk_rig(rig_name, mesh_obj, loc):
    """Build clean Claude-style FK rig (no IK pole singularities)."""
    col = bpy.data.collections[COLLECTION_NAME]
    arm_data = bpy.data.armatures.new(rig_name + "_Data")
    rig = bpy.data.objects.new(rig_name, arm_data)
    rig.location = loc
    col.objects.link(rig)

    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm_data.edit_bones

    def add_bone(name, head, tail, parent=None):
        b = eb.new(name)
        b.head = Vector((head[0] * SCALE, -head[1] * SCALE, head[2] * SCALE))
        b.tail = Vector((tail[0] * SCALE, -tail[1] * SCALE, tail[2] * SCALE))
        if parent:
            b.parent = eb[parent]
        return b

    # Note: mesh is in world Z-up, Y-back; rig in world space (no 90deg X rotation needed!)
    add_bone("root", (0, 0, 0), (0, 0, 0.5))
    add_bone("body", (0, 0.1, 0.92), (0, -0.5, 0.92), "root")
    add_bone("neck", (0, -0.6, 1.15), (0, -0.9, 1.35), "body")
    add_bone("head", (0, -1.0, 1.35), (0, -1.0, 2.0), "neck")
    add_bone("jaw",  (0, -1.5, 1.00), (0, -1.9, 1.00), "head")
    add_bone("ear_L", (-0.48, -0.96, 1.95), (-0.48, -0.96, 2.35), "head")
    add_bone("ear_R", ( 0.48, -0.96, 1.95), ( 0.48, -0.96, 2.35), "head")
    add_bone("tail_1", (0, 0.95, 1.05), (0, 1.45, 1.25), "body")
    add_bone("tail_2", (0, 1.45, 1.25), (0, 2.00, 1.55), "tail_1")
    add_bone("tail_3", (0, 2.00, 1.55), (0, 2.45, 1.75), "tail_2")

    for side, sx in [("L", -0.52), ("R", 0.52)]:
        add_bone(f"fleg_{side}",  (sx, -0.52, 0.72), (sx, -0.52, 0.40), "body")
        add_bone(f"fshin_{side}", (sx, -0.52, 0.40), (sx, -0.52, 0.02), f"fleg_{side}")
    for side, sx in [("L", -0.54), ("R", 0.54)]:
        add_bone(f"bleg_{side}",  (sx, 0.62, 0.72), (sx, 0.62, 0.40), "body")
        add_bone(f"bshin_{side}", (sx, 0.62, 0.40), (sx, 0.62, 0.02), f"bleg_{side}")

    bpy.ops.object.mode_set(mode='OBJECT')
    mesh_obj.parent = rig
    mesh_obj.location = (0, 0, 0)
    mod = mesh_obj.modifiers.new("Armature", 'ARMATURE')
    mod.object = rig
    return rig


def key_pose(rig, frame, bone_poses, interp='BEZIER'):
    for bname, vals in bone_poses.items():
        pb = rig.pose.bones.get(bname)
        if not pb: continue
        pb.rotation_mode = 'XYZ'
        if 'loc' in vals:
            pb.location = vals['loc']
            pb.keyframe_insert(data_path="location", frame=frame)
        if 'rot' in vals:
            pb.rotation_euler = vals['rot']
            pb.keyframe_insert(data_path="rotation_euler", frame=frame)
    act = rig.animation_data.action
    if act:
        for fc in act.fcurves:
            for kp in fc.keyframe_points:
                if abs(kp.co[0] - frame) < 0.01:
                    kp.interpolation = interp
                    if interp == 'BEZIER':
                        kp.handle_left_type = 'AUTO_CLAMPED'
                        kp.handle_right_type = 'AUTO_CLAMPED'


def animate_raccoon(rig_idle, rig_walk):
    # Idle (120f): curious raccoon sniff + ear twitch + tail swish
    rig_idle.animation_data_create()
    act_i = bpy.data.actions.get("RC_Idle") or bpy.data.actions.new("RC_Idle")
    act_i.fcurves.clear()
    rig_idle.animation_data.action = act_i
    for f, bz, hrx, hrz, er, t1, t2, t3 in [
        (0,   0.0,   0.0,   0.0,   0.0,   0.0,   0.0,   0.0),
        (25,  0.03,  0.10,  0.15,  0.12,  0.12,  0.18,  0.22),
        (55,  0.0,  -0.06,  0.0,   0.0,   0.0,   0.05,  0.08),
        (85,  0.03,  0.12, -0.15, -0.10, -0.12, -0.18, -0.22),
        (120, 0.0,   0.0,   0.0,   0.0,   0.0,   0.0,   0.0),
    ]:
        key_pose(rig_idle, f, {
            "body": {"loc": (0, 0, bz)},
            "head": {"rot": (hrx, 0, hrz)},
            "ear_L": {"rot": (er, 0, 0)},
            "ear_R": {"rot": (-er * 0.5, 0, 0)},
            "tail_1": {"rot": (0, 0, t1)},
            "tail_2": {"rot": (0, 0, t2)},
            "tail_3": {"rot": (0, 0, t3)},
        }, 'BEZIER')
    rig_idle.animation_data.action = None
    tr = rig_idle.animation_data.nla_tracks.new()
    s = tr.strips.new("RC_Idle", 0, act_i)
    s.repeat = 4.0
    s.frame_end = 480.0

    # Walk (20f): nimble raccoon trot with real knee fold + ground lock!
    rig_walk.animation_data_create()
    act_w = bpy.data.actions.get("RC_Walk") or bpy.data.actions.new("RC_Walk")
    act_w.fcurves.clear()
    rig_walk.animation_data.action = act_w
    # 8 key poses across 20f: 0, 2.5, 5, 7.5, 10, 12.5, 15, 17.5, 20
    # In Z-up, -Y forward: +X rotation swings leg forward (-Y) or backward?
    # Let's check: leg bone points down (0,0,-0.32). Rotating around +X by +theta moves tail (0,0,-0.32) to (0, +0.32*sin, -0.32*cos) = BACKWARD (+Y)!
    # So -rx swings leg FORWARD (-Y), +rx swings leg BACKWARD (+Y), and +rx on shin folds lower leg BACKWARD (+Y)!
    frames = [0, 3, 5, 8, 10, 13, 15, 18, 20]
    for idx, f in enumerate(frames):
        # Diagonal gait: FL+BR vs FR+BL
        # idx 0: FL forward (-0.38), FR back (+0.38)
        # idx 2 (Passing A): FL mid (0.0, shin 0.0), FR passing (-0.15, shin +0.85!)
        # idx 4: FL back (+0.38), FR forward (-0.38)
        # idx 6 (Passing B): FL passing (-0.15, shin +0.85!), FR mid (0.0, shin 0.0)
        fl_u = [-0.38, -0.18, 0.00,  0.20,  0.38,  0.15, -0.15, -0.32, -0.38][idx]
        fl_l = [ 0.05,  0.00, 0.00,  0.10,  0.15,  0.65,  0.85,  0.35,  0.05][idx]
        fr_u = [ 0.38,  0.15,-0.15, -0.32, -0.38, -0.18,  0.00,  0.20,  0.38][idx]
        fr_l = [ 0.15,  0.65, 0.85,  0.35,  0.05,  0.00,  0.00,  0.10,  0.15][idx]
        bob =  [ 0.00, -0.04, 0.03,  0.05,  0.00, -0.04,  0.03,  0.05,  0.00][idx]
        roll = [ 0.00,  0.05, 0.08,  0.04,  0.00, -0.05, -0.08, -0.04,  0.00][idx]
        key_pose(rig_walk, f, {
            "root":   {"loc": (0, 0, bob - 0.03)},
            "body":   {"rot": (bob * 0.5, roll, 0)},
            "head":   {"rot": (-bob * 0.8, -roll * 0.7, 0)},
            "tail_1": {"rot": (0.10, 0, -roll * 2.5)},
            "tail_2": {"rot": (0.08, 0, -roll * 3.0)},
            "tail_3": {"rot": (0.05, 0, -roll * 3.5)},
            "fleg_L":  {"rot": (fl_u, 0, 0)}, "fshin_L": {"rot": (fl_l, 0, 0)},
            "fleg_R":  {"rot": (fr_u, 0, 0)}, "fshin_R": {"rot": (fr_l, 0, 0)},
            "bleg_L":  {"rot": (fr_u, 0, 0)}, "bshin_L": {"rot": (fr_l, 0, 0)},
            "bleg_R":  {"rot": (fl_u, 0, 0)}, "bshin_R": {"rot": (fl_l, 0, 0)},
        }, 'LINEAR')
    rig_walk.animation_data.action = None
    tr = rig_walk.animation_data.nla_tracks.new()
    s = tr.strips.new("RC_Walk", 0, act_w)
    s.repeat = 24.0
    s.frame_end = 480.0


def run():
    # Clean previous Custom_Raccoon if iterating
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col:
        for o in list(col.objects):
            bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)

    obj_idle, k2c, cn, rn, tw, th = build_raccoon_mesh("RC_Model")
    img = generate_painted_texture(k2c, cn, rn, tw, th)
    mtl = get_raccoon_material(img)
    obj_idle.data.materials.append(mtl)

    obj_walk = obj_idle.copy()
    obj_walk.data = obj_idle.data.copy()
    obj_walk.name = "RC_Model_Walk"
    bpy.data.collections[COLLECTION_NAME].objects.link(obj_walk)

    rig_idle = build_fk_rig("RC_Rig", obj_idle, (7.0, Y_POS, 0.0))
    rig_walk = build_fk_rig("RC_Rig_Walk", obj_walk, (12.5, Y_POS, 0.0))
    animate_raccoon(rig_idle, rig_walk)

    bpy.ops.wm.save_mainfile()
    print("Built Custom_Raccoon V1 cleanly at Y =", Y_POS)


run()
