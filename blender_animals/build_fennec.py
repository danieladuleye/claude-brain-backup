import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix, Euler

TEX_PATH = r"C:\Users\Eriol\claude-brain-backup\blender_animals\FF_Painted.png"
COLLECTION_NAME = "Custom_FennecFox"
Y_POS = 504.0

# Bright, warm, clean desert-fox sRGB palette (matching Camel_Painted warmth)
PALETTE = {
    "sand":       (0.86, 0.71, 0.48),
    "sand_dark":  (0.74, 0.57, 0.36),
    "cream":      (0.95, 0.90, 0.78),
    "ear_inner":  (0.90, 0.68, 0.58),
    "tail_tip":   (0.28, 0.20, 0.15),
    "nose":       (0.08, 0.06, 0.06),
    "mouth_dark": (0.10, 0.05, 0.05),
    "eye_white":  (0.95, 0.95, 0.93),
    "pupil":      (0.03, 0.03, 0.04),
    "paw":        (0.92, 0.85, 0.72),
}


def add_sharp_box(bm, center, size, vgroup=None, color_key="sand", rot_euler=(0, 0, 0), top_taper=(1.0, 1.0), bot_taper=(1.0, 1.0)):
    """Create a SHARP, UN-BEVELED pack-style block (zero bevels!) with optional planar taper."""
    tmp = bmesh.new()
    bmesh.ops.create_cube(tmp, size=1.0)
    bmesh.ops.transform(tmp, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)), verts=tmp.verts)
    for v in tmp.verts:
        if v.co.z > 0:
            v.co.x *= top_taper[0]
            v.co.y *= top_taper[1]
        else:
            v.co.x *= bot_taper[0]
            v.co.y *= bot_taper[1]
    mat = Matrix.Translation(center) @ Euler(rot_euler, 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(tmp, matrix=mat, verts=tmp.verts)

    v_map = {v.index: bm.verts.new(v.co) for v in tmp.verts}
    new_verts = list(v_map.values())
    new_faces = [bm.faces.new([v_map[v.index] for v in f.verts]) for f in tmp.faces]
    tmp.free()
    return new_verts, new_faces, color_key, vgroup


def build_fennec_mesh(name):
    bm = bmesh.new()
    parts = []
    # +Y forward, +Z up, Z=0 ground, full pack scale (~5.6m long, ~4.5m tall to ear tips)

    # 1. SLENDER COMPACT BODY + CREAM CHEST
    parts.append(add_sharp_box(bm, (0.0, -0.15, 1.75), (1.72, 2.75, 1.25), vgroup="body", color_key="sand"))
    # Cream chest / belly panel
    parts.append(add_sharp_box(bm, (0.0,  0.15, 1.32), (1.42, 2.35, 0.55), vgroup="body", color_key="cream"))
    # Sloped neck wedge into chest
    parts.append(add_sharp_box(bm, (0.0,  1.15, 2.30), (1.30, 1.05, 1.05), vgroup="neck", color_key="cream", rot_euler=(0.35, 0, 0)))

    # 2. BIG HEAD (flat front face, slight bottom-cheek taper like Animaldog1)
    parts.append(add_sharp_box(bm, (0.0, 1.55, 2.85), (1.88, 1.52, 1.48), vgroup="head", color_key="sand", bot_taper=(0.88, 0.92)))
    # Cream lower cheek / face highlight
    parts.append(add_sharp_box(bm, (0.0, 1.75, 2.42), (1.66, 1.18, 0.56), vgroup="head", color_key="cream", bot_taper=(0.88, 0.92)))

    # FRONT-FACING SQUARE/TALL EYES (flush on flat +Y face, even white border, NO glint!)
    for sx in (-0.44, 0.44):
        parts.append(add_sharp_box(bm, (sx, 2.31, 3.04), (0.44, 0.04, 0.50), vgroup="head", color_key="eye_white"))
        parts.append(add_sharp_box(bm, (sx, 2.33, 3.03), (0.28, 0.04, 0.34), vgroup="head", color_key="pupil"))

    # POINTED CRISP MUZZLE + OVERBITE JAW GAP
    parts.append(add_sharp_box(bm, (0.0, 2.55, 2.52), (0.78, 0.85, 0.46), vgroup="head", color_key="cream", top_taper=(0.76, 0.85)))
    parts.append(add_sharp_box(bm, (0.0, 2.98, 2.66), (0.26, 0.16, 0.20), vgroup="head", color_key="nose"))
    parts.append(add_sharp_box(bm, (0.0, 2.52, 2.26), (0.66, 0.72, 0.06), vgroup="head", color_key="mouth_dark"))
    parts.append(add_sharp_box(bm, (0.0, 2.48, 2.17), (0.60, 0.70, 0.14), vgroup="jaw", color_key="cream", bot_taper=(0.85, 0.88)))

    # 3. OVERSIZED TRIANGULAR CRISP-BLOCK FENNEC EARS (the signature silhouette!)
    for side, sx, rz in [("L", -0.82, -0.32), ("R", 0.82, 0.32)]:
        # Outer ear blade (wide at base, sharp taper to tip)
        parts.append(add_sharp_box(bm, (sx, 1.48, 4.18), (0.86, 0.28, 1.55), vgroup=f"ear_{side}", color_key="sand_dark", rot_euler=(-0.08, 0, rz), top_taper=(0.24, 0.65)))
        # Recessed warm-peach/cream inner ear
        parts.append(add_sharp_box(bm, (sx, 1.56, 4.14), (0.58, 0.16, 1.24), vgroup=f"ear_{side}", color_key="ear_inner", rot_euler=(-0.08, 0, rz), top_taper=(0.24, 0.65)))

    # 4. HUGE BUSHY WEDGE TAIL (2 segments, sunk into rump, dark tip)
    parts.append(add_sharp_box(bm, (0.0, -1.78, 2.08), (0.62, 1.25, 0.68), vgroup="tail_1", color_key="sand", rot_euler=(-0.42, 0, 0), top_taper=(1.15, 1.0)))
    parts.append(add_sharp_box(bm, (0.0, -2.58, 2.58), (0.72, 1.20, 0.76), vgroup="tail_2", color_key="cream", rot_euler=(-0.52, 0, 0), top_taper=(0.55, 0.85)))
    parts.append(add_sharp_box(bm, (0.0, -3.02, 2.94), (0.44, 0.56, 0.46), vgroup="tail_2", color_key="tail_tip", rot_euler=(-0.52, 0, 0), top_taper=(0.25, 0.50)))

    # 5. SLENDER LEGS + SHOULDER/HIP PLATES + CRISP PAW PADS
    for up_vg, lo_vg, lx, ly in [
        ("fleg_L", "fshin_L", -0.68,  0.88), ("fleg_R", "fshin_R", 0.68,  0.88),
        ("bleg_L", "bshin_L", -0.68, -1.08), ("bleg_R", "bshin_R", 0.68, -1.08),
    ]:
        # Sharp shoulder/hip plate
        parts.append(add_sharp_box(bm, (lx, ly, 1.48), (0.46, 0.68, 0.72), vgroup=up_vg, color_key="sand_dark", top_taper=(0.85, 0.75)))
        # Upper leg
        parts.append(add_sharp_box(bm, (lx, ly, 1.02), (0.38, 0.42, 0.62), vgroup=up_vg, color_key="sand"))
        # Lower leg
        parts.append(add_sharp_box(bm, (lx, ly, 0.42), (0.34, 0.36, 0.62), vgroup=lo_vg, color_key="sand_dark"))
        # Crisp paw pad
        parts.append(add_sharp_box(bm, (lx, ly + 0.08, 0.11), (0.42, 0.54, 0.22), vgroup=lo_vg, color_key="paw"))

    # UVs into 4x3 grid
    uv_layer = bm.loops.layers.uv.new("UVMap")
    keys = list(PALETTE.keys())
    cols_n, rows_n = 4, 3
    key_to_cell = {k: (i % cols_n, i // cols_n) for i, k in enumerate(keys)}
    for verts, faces, ckey, _ in parts:
        cx, cy = key_to_cell[ckey]
        u0, u1 = (cx + 0.12) / cols_n, (cx + 0.88) / cols_n
        v0, v1 = (cy + 0.12) / rows_n, (cy + 0.88) / rows_n
        for f in faces:
            if not f.is_valid: continue
            zs = [l.vert.co.z for l in f.loops]
            zmn, zmx = min(zs), max(zs)
            for l in f.loops:
                t = (l.vert.co.z - zmn) / max(0.01, zmx - zmn)
                l[uv_layer].uv = (u0 + (u1 - u0) * 0.5, v0 + (v1 - v0) * (0.2 + 0.7 * t))

    me = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(me)
    col = bpy.data.collections.get(COLLECTION_NAME)
    if not col:
        col = bpy.data.collections.new(COLLECTION_NAME)
        bpy.context.scene.collection.children.link(col)
    obj = bpy.data.objects.new(name, me)
    col.objects.link(obj)
    vg_map = {}
    for _, _, _, vg in parts:
        if vg and vg not in vg_map: vg_map[vg] = obj.vertex_groups.new(name=vg)
    for verts, _, _, vg in parts:
        if vg: vg_map[vg].add([v.index for v in verts if v.is_valid], 1.0, 'REPLACE')
    bm.free()
    return obj, key_to_cell, cols_n, rows_n


def generate_fennec_tex(key_to_cell, cols_n, rows_n):
    tex_w, tex_h = 512, 512
    img = bpy.data.images.get("FF_Painted")
    if img: bpy.data.images.remove(img)
    img = bpy.data.images.new("FF_Painted", width=tex_w, height=tex_h, alpha=False)
    img.colorspace_settings.name = 'sRGB'
    pixels = [0.0] * (tex_w * tex_h * 4)
    cw, ch = tex_w // cols_n, tex_h // rows_n
    rng = random.Random(123)
    for k, (cx, cy) in key_to_cell.items():
        br, bg, bb = PALETTE[k]
        flat = k in ("eye_white", "pupil", "nose", "mouth_dark")
        for py in range(cy * ch, min(tex_h, (cy + 1) * ch)):
            ty = (py - cy * ch) / max(1, ch - 1)
            for px in range(cx * cw, min(tex_w, (cx + 1) * cw)):
                shade = 1.0 if flat else (0.90 + 0.20 * ty) + (rng.random() - 0.5) * 0.025
                idx = (py * tex_w + px) * 4
                pixels[idx:idx+4] = [max(0,min(1,br*shade)), max(0,min(1,bg*shade)), max(0,min(1,bb*shade)), 1.0]
    img.pixels.foreach_set(pixels)
    img.filepath_raw = TEX_PATH; img.file_format = 'PNG'; img.save()
    return img


def build_rig(rig_name, mesh_obj, loc):
    col = bpy.data.collections[COLLECTION_NAME]
    arm = bpy.data.armatures.new(rig_name + "_Data")
    rig = bpy.data.objects.new(rig_name, arm)
    rig.location = loc; col.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.edit_bones
    def ab(n, h, t, p=None):
        b = eb.new(n); b.head = Vector(h); b.tail = Vector(t)
        if p: b.parent = eb[p]
    ab("root", (0,0,0), (0,0,1))
    ab("body", (0,-0.15,1.75), (0,1.0,1.75), "root")
    ab("neck", (0,1.15,2.1), (0,1.45,2.65), "body")
    ab("head", (0,1.55,2.65), (0,1.55,3.55), "neck")
    ab("jaw",  (0,2.2,2.17), (0,2.8,2.17), "head")
    ab("ear_L", (-0.65,1.48,3.45), (-1.15,1.48,4.95), "head")
    ab("ear_R", ( 0.65,1.48,3.45), ( 1.15,1.48,4.95), "head")
    ab("tail_1", (0,-1.35,1.85), (0,-2.15,2.30), "body")
    ab("tail_2", (0,-2.15,2.30), (0,-3.05,2.95), "tail_1")
    for s, sx in [("L",-0.68), ("R",0.68)]:
        ab(f"fleg_{s}",  (sx, 0.88,1.50), (sx, 0.88,0.75), "body")
        ab(f"fshin_{s}", (sx, 0.88,0.75), (sx, 0.88,0.00), f"fleg_{s}")
        ab(f"bleg_{s}",  (sx,-1.08,1.50), (sx,-1.08,0.75), "body")
        ab(f"bshin_{s}", (sx,-1.08,0.75), (sx,-1.08,0.00), f"bleg_{s}")
    bpy.ops.object.mode_set(mode='OBJECT')
    mesh_obj.parent = rig; mesh_obj.location = (0,0,0)
    m = mesh_obj.modifiers.new("Armature", 'ARMATURE'); m.object = rig
    return rig


def key_pose(rig, frame, bone_poses, interp='BEZIER'):
    for bname, vals in bone_poses.items():
        pb = rig.pose.bones.get(bname)
        if not pb: continue
        pb.rotation_mode = 'XYZ'
        if 'loc' in vals: pb.location = vals['loc']; pb.keyframe_insert("location", frame=frame)
        if 'rot' in vals: pb.rotation_euler = vals['rot']; pb.keyframe_insert("rotation_euler", frame=frame)
    for fc in rig.animation_data.action.fcurves:
        for kp in fc.keyframe_points:
            if abs(kp.co[0] - frame) < 0.01: kp.interpolation = interp


def animate_fennec(rig_i, rig_w):
    # Idle (120f): alert radar-ear swivels + curious head tilt + tail wag
    rig_i.animation_data_create()
    ai = bpy.data.actions.get("FF_Idle") or bpy.data.actions.new("FF_Idle")
    ai.fcurves.clear(); rig_i.animation_data.action = ai
    for f, bz, hrx, hry, el, er, t1, t2 in [
        (0,   0.0,   0.0,   0.0,   0.0,   0.0,   0.0,   0.0),
        (25,  0.04, -0.06,  0.14,  0.22, -0.10,  0.15,  0.22),
        (55,  0.0,   0.04,  0.0,  -0.06,  0.18,  0.0,   0.05),
        (85,  0.04, -0.05, -0.14, -0.10,  0.22, -0.15, -0.22),
        (120, 0.0,   0.0,   0.0,   0.0,   0.0,   0.0,   0.0),
    ]:
        key_pose(rig_i, f, {
            "root": {"loc": (0, 0, bz)},
            "head": {"rot": (hrx, hry, 0)},
            "ear_L": {"rot": (el, 0, 0)},
            "ear_R": {"rot": (er, 0, 0)},
            "tail_1": {"rot": (0, 0, t1)},
            "tail_2": {"rot": (0, 0, t2)},
        }, 'BEZIER')
    rig_i.animation_data.action = None
    s = rig_i.animation_data.nla_tracks.new().strips.new("FF_Idle", 0, ai); s.repeat = 4.0; s.frame_end = 480.0

    # Walk (18f): light, springy desert-fox trot (+Y forward: +rx forward, -rx shin fold!)
    rig_w.animation_data_create()
    aw = bpy.data.actions.get("FF_Walk") or bpy.data.actions.new("FF_Walk")
    aw.fcurves.clear(); rig_w.animation_data.action = aw
    frames = [0, 2, 5, 7, 9, 11, 14, 16, 18]
    for idx, f in enumerate(frames):
        fl_u = [ 0.38,  0.18,  0.00, -0.20, -0.38, -0.14,  0.16,  0.32,  0.38][idx]
        fl_l = [-0.05,  0.00,  0.00, -0.10, -0.15, -0.65, -0.85, -0.35, -0.05][idx]
        fr_u = [-0.38, -0.14,  0.16,  0.32,  0.38,  0.18,  0.00, -0.20, -0.38][idx]
        fr_l = [-0.15, -0.65, -0.85, -0.35, -0.05,  0.00,  0.00, -0.10, -0.15][idx]
        bob =  [ 0.00, -0.06,  0.05,  0.09,  0.00, -0.06,  0.05,  0.09,  0.00][idx]
        roll = [ 0.00,  0.05,  0.07,  0.04,  0.00, -0.05, -0.07, -0.04,  0.00][idx]
        key_pose(rig_w, f, {
            "root": {"loc": (0, 0, bob - 0.04)},
            "body": {"rot": (bob * 0.4, roll, 0)},
            "head": {"rot": (-bob * 0.7, -roll * 0.6, 0)},
            "ear_L": {"rot": (-bob * 1.4, 0, 0)},
            "ear_R": {"rot": (-bob * 1.4, 0, 0)},
            "tail_1": {"rot": (0.12, 0, -roll * 2.5)},
            "tail_2": {"rot": (0.10, 0, -roll * 3.0)},
            "fleg_L": {"rot": (fl_u,0,0)}, "fshin_L": {"rot": (fl_l,0,0)},
            "fleg_R": {"rot": (fr_u,0,0)}, "fshin_R": {"rot": (fr_l,0,0)},
            "bleg_L": {"rot": (fr_u,0,0)}, "bshin_L": {"rot": (fr_l,0,0)},
            "bleg_R": {"rot": (fl_u,0,0)}, "bshin_R": {"rot": (fl_l,0,0)},
        }, 'LINEAR')
    rig_w.animation_data.action = None
    s = rig_w.animation_data.nla_tracks.new().strips.new("FF_Walk", 0, aw); s.repeat = 480.0 / 18.0; s.frame_end = 480.0


def run():
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)
    obj_i, k2c, cn, rn = build_fennec_mesh("FF_Model")
    img = generate_fennec_tex(k2c, cn, rn)
    mtl = bpy.data.materials.get("FF_Painted_Mat") or bpy.data.materials.new("FF_Painted_Mat")
    mtl.use_nodes = True; nt = mtl.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.72
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    obj_i.data.materials.append(mtl)

    obj_w = obj_i.copy(); obj_w.data = obj_i.data.copy(); obj_w.name = "FF_Model_Walk"
    bpy.data.collections[COLLECTION_NAME].objects.link(obj_w)
    ri = build_rig("FF_Rig", obj_i, (7.0, Y_POS, 0.0))
    rw = build_rig("FF_Rig_Walk", obj_w, (12.5, Y_POS, 0.0))
    animate_fennec(ri, rw)
    bpy.ops.wm.save_mainfile()
    print("Built Custom_FennecFox cleanly at Y =", Y_POS)


run()
