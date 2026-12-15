import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix, Euler

TEX_PATH = r"C:\Users\Eriol\claude-brain-backup\blender_animals\PL_Painted.png"
COLLECTION_NAME = "Custom_Platypus"
Y_POS = 528.0

PALETTE = {
    "fur":        (0.54, 0.34, 0.21),
    "fur_dark":   (0.38, 0.22, 0.14),
    "belly":      (0.88, 0.76, 0.56),
    "bill":       (0.28, 0.30, 0.35),
    "bill_dark":  (0.18, 0.20, 0.24),
    "nostril":    (0.06, 0.06, 0.08),
    "mouth_dark": (0.10, 0.05, 0.06),
    "eye_white":  (0.95, 0.95, 0.93),
    "pupil":      (0.03, 0.03, 0.04),
    "web_foot":   (0.24, 0.25, 0.29),
}


def add_sharp_box(bm, center, size, vgroup=None, color_key="fur", rot_euler=(0, 0, 0), top_taper=(1.0, 1.0), bot_taper=(1.0, 1.0)):
    tmp = bmesh.new()
    bmesh.ops.create_cube(tmp, size=1.0)
    bmesh.ops.transform(tmp, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)), verts=tmp.verts)
    for v in tmp.verts:
        if v.co.z > 0:
            v.co.x *= top_taper[0]; v.co.y *= top_taper[1]
        else:
            v.co.x *= bot_taper[0]; v.co.y *= bot_taper[1]
    mat = Matrix.Translation(center) @ Euler(rot_euler, 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(tmp, matrix=mat, verts=tmp.verts)
    v_map = {v.index: bm.verts.new(v.co) for v in tmp.verts}
    new_verts = list(v_map.values())
    new_faces = [bm.faces.new([v_map[v.index] for v in f.verts]) for f in tmp.faces]
    tmp.free()
    return new_verts, new_faces, color_key, vgroup


def build_platypus_mesh(name):
    bm = bmesh.new()
    parts = []
    # +Y forward, +Z up, Z=0 ground, matching Pig scale (~2.4m wide, ~5.8m long, ~2.8m tall)

    # 1. LOW SLEEK BODY + GOLDEN-CREAM BELLY
    parts.append(add_sharp_box(bm, (0.0, 0.0, 1.18), (2.15, 2.85, 1.28), vgroup="body", color_key="fur", top_taper=(0.90, 0.96)))
    parts.append(add_sharp_box(bm, (0.0, 0.05, 0.68), (1.82, 2.55, 0.45), vgroup="body", color_key="belly"))

    # 2. BIG HEAD (flat front face, merged cleanly into body)
    parts.append(add_sharp_box(bm, (0.0, 1.65, 1.62), (1.92, 1.45, 1.38), vgroup="head", color_key="fur", top_taper=(0.90, 0.94)))
    parts.append(add_sharp_box(bm, (0.0, 1.72, 1.08), (1.68, 1.25, 0.42), vgroup="head", color_key="belly"))

    # FRONT-FACING SQUARE EYES (flush on flat +Y face, even white border, NO glint!)
    for sx in (-0.46, 0.46):
        parts.append(add_sharp_box(bm, (sx, 2.38, 1.88), (0.44, 0.04, 0.46), vgroup="head", color_key="eye_white"))
        parts.append(add_sharp_box(bm, (sx, 2.40, 1.88), (0.28, 0.04, 0.30), vgroup="head", color_key="pupil"))

    # WIDE FLAT DUCK-BILL + NOSTRILS + OVERBITE JAW GAP
    parts.append(add_sharp_box(bm, (0.0, 2.82, 1.36), (1.42, 1.18, 0.34), vgroup="head", color_key="bill", top_taper=(0.92, 0.95)))
    for sx in (-0.24, 0.24):
        parts.append(add_sharp_box(bm, (sx, 3.18, 1.54), (0.14, 0.16, 0.06), vgroup="head", color_key="nostril"))
    parts.append(add_sharp_box(bm, (0.0, 2.75, 1.16), (1.22, 1.02, 0.08), vgroup="head", color_key="mouth_dark"))
    parts.append(add_sharp_box(bm, (0.0, 2.72, 1.06), (1.16, 1.00, 0.16), vgroup="jaw", color_key="bill_dark"))

    # 3. BROAD FLAT PADDLE TAIL (2 segments sunk deep into rump)
    parts.append(add_sharp_box(bm, (0.0, -1.65, 1.05), (1.25, 1.15, 0.42), vgroup="tail_1", color_key="fur_dark", rot_euler=(-0.10, 0, 0)))
    parts.append(add_sharp_box(bm, (0.0, -2.55, 0.96), (1.38, 1.15, 0.30), vgroup="tail_2", color_key="fur_dark", rot_euler=(-0.05, 0, 0), bot_taper=(0.82, 0.95)))

    # 4. SHORT LEGS + WIDE WEBBED PADDLE FEET
    for up_vg, lo_vg, lx, ly in [
        ("fleg_L", "fshin_L", -0.92,  0.95), ("fleg_R", "fshin_R", 0.92,  0.95),
        ("bleg_L", "bshin_L", -0.92, -0.95), ("bleg_R", "bshin_R", 0.92, -0.95),
    ]:
        parts.append(add_sharp_box(bm, (lx, ly, 0.72), (0.48, 0.56, 0.62), vgroup=up_vg, color_key="fur_dark"))
        parts.append(add_sharp_box(bm, (lx, ly, 0.32), (0.40, 0.44, 0.42), vgroup=lo_vg, color_key="fur_dark"))
        parts.append(add_sharp_box(bm, (lx * 1.08, ly + 0.14, 0.08), (0.64, 0.72, 0.16), vgroup=lo_vg, color_key="web_foot"))

    uv_layer = bm.loops.layers.uv.new("UVMap")
    keys = list(PALETTE.keys())
    cols_n, rows_n = 4, 3
    key_to_cell = {k: (i % cols_n, i // cols_n) for i, k in enumerate(keys)}
    for verts, faces, ckey, _ in parts:
        cx, cy = key_to_cell[ckey]
        u0, u1 = (cx + 0.10) / cols_n, (cx + 0.90) / cols_n
        v0, v1 = (cy + 0.10) / rows_n, (cy + 0.90) / rows_n
        for f in faces:
            if not f.is_valid: continue
            zs = [l.vert.co.z for l in f.loops]
            zmn, zmx = min(zs), max(zs)
            for l in f.loops:
                t = (l.vert.co.z - zmn) / max(0.01, zmx - zmn)
                u = u0 + (u1 - u0) * (0.2 + 0.6 * ((l.vert.co.x * 0.35 + l.vert.co.y * 0.25) % 1.0))
                v = v0 + (v1 - v0) * (0.15 + 0.75 * t)
                l[uv_layer].uv = (u, v)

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


def generate_platypus_tex(key_to_cell, cols_n, rows_n):
    """Rich painterly mottling + vertical gradient + edge AO in sRGB (matching Camel & Pig)."""
    tex_w, tex_h = 512, 512
    img = bpy.data.images.get("PL_Painted")
    if img: bpy.data.images.remove(img)
    img = bpy.data.images.new("PL_Painted", width=tex_w, height=tex_h, alpha=False)
    img.colorspace_settings.name = 'sRGB'
    pixels = [0.0] * (tex_w * tex_h * 4)
    cw, ch = tex_w // cols_n, tex_h // rows_n
    rng = random.Random(202)
    for k, (cx, cy) in key_to_cell.items():
        br, bg, bb = PALETTE[k]
        flat = k in ("eye_white", "pupil", "nostril", "mouth_dark")
        for py in range(cy * ch, min(tex_h, (cy + 1) * ch)):
            ty = (py - cy * ch) / max(1, ch - 1)
            for px in range(cx * cw, min(tex_w, (cx + 1) * cw)):
                tx = (px - cx * cw) / max(1, cw - 1)
                if flat:
                    shade, warm = 1.0, 0.0
                else:
                    # Multi-frequency soft organic mottling + vertical gradient + edge AO
                    mottle = 0.08 * math.sin(tx * 12.0 + ty * 7.0) * math.cos(ty * 10.0 - tx * 5.0)
                    grad = 0.88 + 0.24 * ty
                    edge = 1.0 - 0.10 * (abs(tx - 0.5) * 2.0) ** 2
                    noise = (rng.random() - 0.5) * 0.03
                    shade = grad * edge + mottle + noise
                    warm = 0.02 * (ty - 0.5)
                idx = (py * tex_w + px) * 4
                pixels[idx]     = max(0.0, min(1.0, br * shade + warm))
                pixels[idx + 1] = max(0.0, min(1.0, bg * shade))
                pixels[idx + 2] = max(0.0, min(1.0, bb * shade - warm))
                pixels[idx + 3] = 1.0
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
    ab("root", (0,0,0), (0,0,0.8))
    ab("body", (0,0.0,1.18), (0,1.1,1.18), "root")
    ab("head", (0,1.3,1.55), (0,2.2,1.55), "body")
    ab("jaw",  (0,2.2,1.06), (0,3.1,1.06), "head")
    ab("tail_1", (0,-1.35,1.05), (0,-2.1,1.0), "body")
    ab("tail_2", (0,-2.1,1.0), (0,-3.0,0.95), "tail_1")
    for s, sx in [("L",-0.92), ("R",0.92)]:
        ab(f"fleg_{s}",  (sx, 0.95, 0.85), (sx, 0.95, 0.42), "body")
        ab(f"fshin_{s}", (sx, 0.95, 0.42), (sx, 0.95, 0.00), f"fleg_{s}")
        ab(f"bleg_{s}",  (sx,-0.95, 0.85), (sx,-0.95, 0.42), "body")
        ab(f"bshin_{s}", (sx,-0.95, 0.42), (sx,-0.95, 0.00), f"bleg_{s}")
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


def animate_platypus(rig_i, rig_w):
    rig_i.animation_data_create()
    ai = bpy.data.actions.get("PL_Idle") or bpy.data.actions.new("PL_Idle")
    ai.fcurves.clear(); rig_i.animation_data.action = ai
    # Idle (100f): curious bill-nibble + gentle tail paddle slap
    for f, bz, hrx, hrz, jrx, t1, t2 in [
        (0,   0.0,   0.0,   0.0,   0.0,   0.0,   0.0),
        (25,  0.03, -0.06,  0.12,  0.14,  0.08,  0.15),
        (50,  0.0,   0.04,  0.0,   0.0,  -0.05, -0.08),
        (75,  0.03, -0.05, -0.12,  0.10,  0.10,  0.16),
        (100, 0.0,   0.0,   0.0,   0.0,   0.0,   0.0),
    ]:
        key_pose(rig_i, f, {
            "root": {"loc": (0,0,bz)},
            "head": {"rot": (hrx, 0, hrz)},
            "jaw":  {"rot": (jrx, 0, 0)},
            "tail_1": {"rot": (t1, 0, 0)},
            "tail_2": {"rot": (t2, 0, 0)},
        }, 'BEZIER')
    rig_i.animation_data.action = None
    s = rig_i.animation_data.nla_tracks.new().strips.new("PL_Idle", 0, ai); s.repeat = 4.8; s.frame_end = 480.0

    # Walk (20f): low waddling platypus walk with webbed-paddle lift + tail counter-sway
    rig_w.animation_data_create()
    aw = bpy.data.actions.get("PL_Walk") or bpy.data.actions.new("PL_Walk")
    aw.fcurves.clear(); rig_w.animation_data.action = aw
    frames = [0, 3, 5, 8, 10, 13, 15, 18, 20]
    for idx, f in enumerate(frames):
        fl_u = [ 0.34,  0.16,  0.00, -0.18, -0.34, -0.14,  0.16,  0.28,  0.34][idx]
        fl_l = [-0.04,  0.00,  0.00, -0.08, -0.12, -0.55, -0.70, -0.28, -0.04][idx]
        fr_u = [-0.34, -0.14,  0.16,  0.28,  0.34,  0.16,  0.00, -0.18, -0.34][idx]
        fr_l = [-0.12, -0.55, -0.70, -0.28, -0.04,  0.00,  0.00, -0.08, -0.12][idx]
        bob  = [ 0.00, -0.05,  0.03,  0.05,  0.00, -0.05,  0.03,  0.05,  0.00][idx]
        roll = [ 0.00,  0.07,  0.10,  0.05,  0.00, -0.07, -0.10, -0.05,  0.00][idx]
        key_pose(rig_w, f, {
            "root": {"loc": (0, 0, bob - 0.03)},
            "body": {"rot": (bob * 0.4, roll, 0)},
            "head": {"rot": (-bob * 0.6, -roll * 0.7, 0)},
            "tail_1": {"rot": (0.05, 0, -roll * 2.0)},
            "tail_2": {"rot": (0.04, 0, -roll * 2.5)},
            "fleg_L": {"rot": (fl_u,0,0)}, "fshin_L": {"rot": (fl_l,0,0)},
            "fleg_R": {"rot": (fr_u,0,0)}, "fshin_R": {"rot": (fr_l,0,0)},
            "bleg_L": {"rot": (fr_u,0,0)}, "bshin_L": {"rot": (fr_l,0,0)},
            "bleg_R": {"rot": (fl_u,0,0)}, "bshin_R": {"rot": (fl_l,0,0)},
        }, 'LINEAR')
    rig_w.animation_data.action = None
    s = rig_w.animation_data.nla_tracks.new().strips.new("PL_Walk", 0, aw); s.repeat = 24.0; s.frame_end = 480.0


def run():
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)
    obj_i, k2c, cn, rn = build_platypus_mesh("PL_Model")
    img = generate_platypus_tex(k2c, cn, rn)
    mtl = bpy.data.materials.get("PL_Painted_Mat") or bpy.data.materials.new("PL_Painted_Mat")
    mtl.use_nodes = True; nt = mtl.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.72
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    obj_i.data.materials.append(mtl)

    obj_w = obj_i.copy(); obj_w.data = obj_i.data.copy(); obj_w.name = "PL_Model_Walk"
    bpy.data.collections[COLLECTION_NAME].objects.link(obj_w)
    ri = build_rig("PL_Rig", obj_i, (7.0, Y_POS, 0.0))
    rw = build_rig("PL_Rig_Walk", obj_w, (12.5, Y_POS, 0.0))
    animate_platypus(ri, rw)
    bpy.ops.wm.save_mainfile()
    print("Built Custom_Platypus cleanly at Y =", Y_POS)


run()
