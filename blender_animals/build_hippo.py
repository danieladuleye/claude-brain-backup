import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix, Euler

TEX_PATH = r"C:\Users\Eriol\claude-brain-backup\blender_animals\HP_Painted.png"
COLLECTION_NAME = "Custom_Hippo"
Y_POS = 516.0
SCALE = 2.10

PALETTE = {
    "hide":       (0.64, 0.58, 0.72),
    "hide_dark":  (0.48, 0.43, 0.56),
    "belly":      (0.82, 0.72, 0.78),
    "muzzle":     (0.74, 0.66, 0.76),
    "nostril":    (0.24, 0.19, 0.26),
    "mouth_dark": (0.18, 0.08, 0.11),
    "ear_inner":  (0.86, 0.60, 0.66),
    "white":      (0.95, 0.94, 0.92),
    "pupil":      (0.04, 0.04, 0.05),
    "toes":       (0.84, 0.80, 0.76),
}


def add_box(bm, center, size, bevel=0.06, vgroup=None, color_key="hide", rot_euler=(0, 0, 0), top_taper=1.0):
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
    mat = Matrix.Translation(center) @ Euler(rot_euler, 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(tmp, matrix=mat, verts=tmp.verts)
    v_map = {v.index: bm.verts.new(v.co) for v in tmp.verts}
    new_verts = list(v_map.values())
    new_faces = [bm.faces.new([v_map[v.index] for v in f.verts]) for f in tmp.faces]
    tmp.free()
    return new_verts, new_faces, color_key, vgroup


def add_trapezoid_eye(bm, center, w_bot, w_top, h, depth, slant_z, vgroup, color_key):
    tmp = bmesh.new()
    hb, ht, hh, hd = w_bot * 0.5, w_top * 0.5, h * 0.5, depth * 0.5
    pts_f = [(-hb, -hd, -hh), (hb, -hd, -hh), (ht, -hd, hh + slant_z), (-ht, -hd, hh - slant_z)]
    pts_b = [(-hb,  hd, -hh), (hb,  hd, -hh), (ht,  hd, hh + slant_z), (-ht,  hd, hh - slant_z)]
    vf = [tmp.verts.new(p) for p in pts_f]
    vb = [tmp.verts.new(p) for p in pts_b]
    tmp.faces.new(vf); tmp.faces.new(list(reversed(vb)))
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


def build_hippo_mesh(name):
    bm = bmesh.new()
    parts = []
    # Forward is -Y, Up is +Z
    # 1. TWO-SHELL BARREL BODY + NECK HUMP (one mass)
    parts.append(add_box(bm, (0, 0.15, 1.05), (1.95, 2.55, 1.38), bevel=0.26, vgroup="body", color_key="hide"))
    parts.append(add_box(bm, (0, 0.15, 1.32), (1.72, 2.15, 0.95), bevel=0.22, vgroup="body", color_key="hide_dark"))
    parts.append(add_box(bm, (0, 0.05, 0.56), (1.42, 1.85, 0.48), bevel=0.10, vgroup="body", color_key="belly"))
    # Thick neck mass sunk deep into body and head
    parts.append(add_box(bm, (0, -0.95, 1.25), (1.65, 0.95, 1.15), bevel=0.20, vgroup="neck", color_key="hide"))

    # 2. BIG HEAD + HUGE WIDE MUZZLE + OVERBITE JAW GAP
    parts.append(add_box(bm, (0, -1.45, 1.48), (1.62, 1.15, 1.18), bevel=0.18, vgroup="head", color_key="hide"))
    # Huge broad muzzle overhanging lower jaw
    parts.append(add_box(bm, (0, -2.18, 1.34), (1.74, 0.98, 0.72), bevel=0.14, vgroup="head", color_key="muzzle", top_taper=0.92))
    # Two raised nostril bosses on muzzle top-front
    for sx in (-0.42, 0.42):
        parts.append(add_box(bm, (sx, -2.48, 1.70), (0.34, 0.34, 0.20), bevel=0.05, vgroup="head", color_key="muzzle"))
        parts.append(add_box(bm, (sx, -2.60, 1.70), (0.16, 0.14, 0.11), bevel=0.02, vgroup="head", color_key="nostril"))
    # Recessed dark mouth gap (front & sides, recessed inside upper muzzle)
    parts.append(add_box(bm, (0, -2.10, 0.96), (1.38, 0.80, 0.14), bevel=0.01, vgroup="head", color_key="mouth_dark"))
    # Tapered lower jaw
    parts.append(add_box(bm, (0, -2.10, 0.82), (1.44, 0.82, 0.22), bevel=0.06, vgroup="jaw", color_key="belly", top_taper=0.92))

    # EYES: flat front-facing / slightly angled plane on skull above muzzle (clear of nostrils)
    for side, sx in [("L", -0.54), ("R", 0.54)]:
        slant = 0.03 if side == "L" else -0.03
        parts.append(add_trapezoid_eye(bm, (sx, -2.02, 1.90), 0.32, 0.26, 0.28, 0.06, slant, "head", "white"))
        parts.append(add_trapezoid_eye(bm, (sx, -2.045, 1.89), 0.19, 0.16, 0.19, 0.04, slant * 0.7, "head", "pupil"))

    # CUPPED SMALL ROUNDED EARS high on skull back-top
    for side, sx in [("L", -0.58), ("R", 0.58)]:
        rz = 0.18 if side == "L" else -0.18
        parts.append(add_box(bm, (sx, -1.22, 2.18), (0.34, 0.20, 0.40), bevel=0.06, vgroup=f"ear_{side}", color_key="hide_dark", rot_euler=(0.1, 0, rz), top_taper=0.72))
        parts.append(add_box(bm, (sx, -1.28, 2.16), (0.20, 0.10, 0.24), bevel=0.02, vgroup=f"ear_{side}", color_key="ear_inner", rot_euler=(0.1, 0, rz), top_taper=0.72))

    # TAIL
    parts.append(add_box(bm, (0, 1.48, 1.12), (0.28, 0.52, 0.36), bevel=0.06, vgroup="tail", color_key="hide_dark", rot_euler=(-0.45, 0, 0)))

    # SHORT STUBBY PILLAR LEGS + SPLIT-TOE BLOCK FEET
    for up_vg, lo_vg, lx, ly in [
        ("fleg_L", "fshin_L", -0.72, -0.68), ("fleg_R", "fshin_R", 0.72, -0.68),
        ("bleg_L", "bshin_L", -0.72,  0.88), ("bleg_R", "bshin_R", 0.72,  0.88),
    ]:
        parts.append(add_box(bm, (lx, ly, 0.68), (0.56, 0.62, 0.56), bevel=0.09, vgroup=up_vg, color_key="hide"))
        parts.append(add_box(bm, (lx, ly, 0.28), (0.48, 0.52, 0.42), bevel=0.06, vgroup=lo_vg, color_key="hide_dark"))
        parts.append(add_box(bm, (lx - 0.12, ly - 0.05, 0.08), (0.20, 0.54, 0.16), bevel=0.03, vgroup=lo_vg, color_key="toes"))
        parts.append(add_box(bm, (lx + 0.12, ly - 0.05, 0.08), (0.20, 0.54, 0.16), bevel=0.03, vgroup=lo_vg, color_key="toes"))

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

    bmesh.ops.transform(bm, matrix=Matrix.Diagonal((SCALE, -SCALE, SCALE, 1.0)), verts=bm.verts)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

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
        if vg and vg not in vg_map:
            vg_map[vg] = obj.vertex_groups.new(name=vg)
    for verts, _, _, vg in parts:
        if vg:
            vg_map[vg].add([v.index for v in verts if v.is_valid], 1.0, 'REPLACE')
    bm.free()
    return obj, key_to_cell, cols_n, rows_n


def generate_hippo_tex(key_to_cell, cols_n, rows_n):
    tex_w, tex_h = 512, 512
    img = bpy.data.images.get("HP_Painted")
    if img: bpy.data.images.remove(img)
    img = bpy.data.images.new("HP_Painted", width=tex_w, height=tex_h, alpha=False)
    img.colorspace_settings.name = 'sRGB'
    pixels = [0.0] * (tex_w * tex_h * 4)
    cw, ch = tex_w // cols_n, tex_h // rows_n
    rng = random.Random(77)
    for k, (cx, cy) in key_to_cell.items():
        br, bg, bb = PALETTE[k]
        flat = k in ("white", "pupil", "nostril", "mouth_dark")
        for py in range(cy * ch, min(tex_h, (cy + 1) * ch)):
            ty = (py - cy * ch) / max(1, ch - 1)
            for px in range(cx * cw, min(tex_w, (cx + 1) * cw)):
                if flat:
                    shade, warm = 1.0, 0.0
                else:
                    shade = (0.88 + 0.24 * ty) + (rng.random() - 0.5) * 0.03
                    warm = 0.015 * (ty - 0.5)
                idx = (py * tex_w + px) * 4
                pixels[idx] = max(0, min(1, br * shade + warm))
                pixels[idx + 1] = max(0, min(1, bg * shade))
                pixels[idx + 2] = max(0, min(1, bb * shade - warm))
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
        b = eb.new(n)
        b.head = Vector((h[0] * SCALE, -h[1] * SCALE, h[2] * SCALE))
        b.tail = Vector((t[0] * SCALE, -t[1] * SCALE, t[2] * SCALE))
        if p: b.parent = eb[p]
    ab("root", (0,0,0), (0,0,0.6))
    ab("body", (0,0.15,1.05), (0,-0.6,1.05), "root")
    ab("neck", (0,-0.9,1.25), (0,-1.3,1.45), "body")
    ab("head", (0,-1.45,1.45), (0,-1.45,2.2), "neck")
    ab("jaw",  (0,-1.65,0.82), (0,-2.45,0.82), "head")
    ab("ear_L", (-0.58,-1.22,2.0), (-0.58,-1.22,2.45), "head")
    ab("ear_R", ( 0.58,-1.22,2.0), ( 0.58,-1.22,2.45), "head")
    ab("tail", (0,1.35,1.12), (0,1.75,0.92), "body")
    for s, sx in [("L", -0.72), ("R", 0.72)]:
        ab(f"fleg_{s}", (sx,-0.68,0.85), (sx,-0.68,0.45), "body")
        ab(f"fshin_{s}", (sx,-0.68,0.45), (sx,-0.68,0.0), f"fleg_{s}")
        ab(f"bleg_{s}", (sx, 0.88,0.85), (sx, 0.88,0.45), "body")
        ab(f"bshin_{s}", (sx, 0.88,0.45), (sx, 0.88,0.0), f"bleg_{s}")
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


def animate_hippo(rig_i, rig_w):
    rig_i.animation_data_create()
    ai = bpy.data.actions.get("HP_Idle") or bpy.data.actions.new("HP_Idle")
    ai.fcurves.clear(); rig_i.animation_data.action = ai
    # Hippo idle: heavy breath + lazy jaw yawn + ear wiggle!
    for f, bz, jrx, er, tr in [(0,0,0,0,0), (30,0.04,0.22,0.18,0.12), (55,0.02,0.0,0,0), (90,0.04,0.04,-0.18,-0.12), (120,0,0,0,0)]:
        key_pose(rig_i, f, {"body":{"loc":(0,0,bz)}, "jaw":{"rot":(jrx,0,0)}, "ear_L":{"rot":(er,0,0)}, "ear_R":{"rot":(-er,0,0)}, "tail":{"rot":(0,0,tr)}}, 'BEZIER')
    rig_i.animation_data.action = None
    s = rig_i.animation_data.nla_tracks.new().strips.new("HP_Idle", 0, ai); s.repeat = 4.0; s.frame_end = 480.0

    rig_w.animation_data_create()
    aw = bpy.data.actions.get("HP_Walk") or bpy.data.actions.new("HP_Walk")
    aw.fcurves.clear(); rig_w.animation_data.action = aw
    frames = [0, 3, 6, 9, 12, 15, 18, 21, 24]
    for idx, f in enumerate(frames):
        fl_u = [-0.30, -0.14,  0.00,  0.16,  0.30,  0.12, -0.12, -0.26, -0.30][idx]
        fl_l = [ 0.04,  0.00,  0.00,  0.08,  0.12,  0.55,  0.72,  0.28,  0.04][idx]
        fr_u = [ 0.30,  0.12, -0.12, -0.26, -0.30, -0.14,  0.00,  0.16,  0.30][idx]
        fr_l = [ 0.12,  0.55,  0.72,  0.28,  0.04,  0.00,  0.00,  0.08,  0.12][idx]
        bob =  [ 0.00, -0.05,  0.02,  0.04,  0.00, -0.05,  0.02,  0.04,  0.00][idx]
        roll = [ 0.00,  0.05,  0.07,  0.03,  0.00, -0.05, -0.07, -0.03,  0.00][idx]
        key_pose(rig_w, f, {
            "root": {"loc": (0, 0, bob - 0.03)},
            "body": {"rot": (bob * 0.4, roll, 0)},
            "head": {"rot": (-bob * 0.6, -roll * 0.6, 0)},
            "jaw":  {"rot": (0.06 if idx in (2, 6) else 0.0, 0, 0)},
            "tail": {"rot": (0, 0, -roll * 2.5)},
            "fleg_L": {"rot": (fl_u,0,0)}, "fshin_L": {"rot": (fl_l,0,0)},
            "fleg_R": {"rot": (fr_u,0,0)}, "fshin_R": {"rot": (fr_l,0,0)},
            "bleg_L": {"rot": (fr_u,0,0)}, "bshin_L": {"rot": (fr_l,0,0)},
            "bleg_R": {"rot": (fl_u,0,0)}, "bshin_R": {"rot": (fl_l,0,0)},
        }, 'LINEAR')
    rig_w.animation_data.action = None
    s = rig_w.animation_data.nla_tracks.new().strips.new("HP_Walk", 0, aw); s.repeat = 20.0; s.frame_end = 480.0


def run():
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)
    obj_i, k2c, cn, rn = build_hippo_mesh("HP_Model")
    img = generate_hippo_tex(k2c, cn, rn)
    mtl = bpy.data.materials.get("HP_Painted_Mat") or bpy.data.materials.new("HP_Painted_Mat")
    mtl.use_nodes = True; nt = mtl.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.72
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    obj_i.data.materials.append(mtl)

    obj_w = obj_i.copy(); obj_w.data = obj_i.data.copy(); obj_w.name = "HP_Model_Walk"
    bpy.data.collections[COLLECTION_NAME].objects.link(obj_w)
    ri = build_rig("HP_Rig", obj_i, (7.0, Y_POS, 0.0))
    rw = build_rig("HP_Rig_Walk", obj_w, (12.5, Y_POS, 0.0))
    animate_hippo(ri, rw)
    bpy.ops.wm.save_mainfile()
    print("Built Custom_Hippo cleanly at Y =", Y_POS)


run()
