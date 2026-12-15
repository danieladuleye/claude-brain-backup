import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix, Euler

TEX_PATH = r"C:\Users\Eriol\claude-brain-backup\blender_animals\HR_Painted.png"
COLLECTION_NAME = "Horse_Trace"
Y_POS = 516.0

PALETTE = {
    "coat":       (0.46, 0.22, 0.13),
    "coat_dark":  (0.32, 0.14, 0.08),
    "mane":       (0.14, 0.08, 0.06),
    "muzzle":     (0.38, 0.20, 0.14),
    "blaze":      (0.84, 0.80, 0.72),
    "hoof":       (0.10, 0.08, 0.08),
    "mouth_dark": (0.08, 0.04, 0.04),
    "eye_white":  (0.94, 0.94, 0.92),
    "pupil":      (0.03, 0.03, 0.04),
    "ear_inner":  (0.58, 0.36, 0.32),
}


def add_box(bm, center, size, bevel=0.06, vgroup=None, color_key="coat", rot_euler=(0, 0, 0)):
    sx, sy, sz = size[0] * 0.5, size[1] * 0.5, size[2] * 0.5
    b = min(bevel, sx * 0.45, sy * 0.45, sz * 0.45)
    tmp = bmesh.new()
    bmesh.ops.create_cube(tmp, size=1.0)
    bmesh.ops.transform(tmp, matrix=Matrix.Diagonal((size[0], size[1], size[2], 1.0)), verts=tmp.verts)
    if b > 0.001:
        bmesh.ops.bevel(tmp, geom=list(tmp.edges), offset=b, segments=1, affect='EDGES', clamp_overlap=True)
    mat = Matrix.Translation(center) @ Euler(rot_euler, 'XYZ').to_matrix().to_4x4()
    bmesh.ops.transform(tmp, matrix=mat, verts=tmp.verts)
    v_map = {v.index: bm.verts.new(v.co) for v in tmp.verts}
    new_verts = list(v_map.values())
    new_faces = [bm.faces.new([v_map[v.index] for v in f.verts]) for f in tmp.faces]
    tmp.free()
    return new_verts, new_faces, color_key, vgroup


def build_horse_mesh(name):
    bm = bmesh.new()
    parts = []
    # Match Animalhorse1 (+Y forward, +Z up)
    parts.append(add_box(bm, (0, 0.0, 2.25), (1.68, 3.05, 1.38), bevel=0.18, vgroup="body", color_key="coat"))
    parts.append(add_box(bm, (0, 0.0, 2.52), (1.42, 2.60, 0.72), bevel=0.14, vgroup="body", color_key="coat_dark"))
    # Neck + flowing dark mane
    parts.append(add_box(bm, (0, 1.25, 3.35), (0.98, 1.08, 1.62), bevel=0.14, vgroup="neck", color_key="coat", rot_euler=(0.24, 0, 0)))
    parts.append(add_box(bm, (0, 0.65, 3.55), (0.38, 0.48, 1.95), bevel=0.07, vgroup="neck", color_key="mane", rot_euler=(0.24, 0, 0)))
    # Head + white blaze + muzzle + overbite jaw
    parts.append(add_box(bm, (0, 1.98, 4.32), (1.22, 1.32, 1.18), bevel=0.12, vgroup="head", color_key="coat"))
    parts.append(add_box(bm, (0, 2.58, 4.42), (0.34, 0.16, 0.78), bevel=0.03, vgroup="head", color_key="blaze"))
    parts.append(add_box(bm, (0, 2.88, 4.18), (0.88, 0.98, 0.72), bevel=0.10, vgroup="head", color_key="muzzle"))
    parts.append(add_box(bm, (0, 2.94, 3.84), (0.76, 0.80, 0.08), bevel=0.01, vgroup="head", color_key="mouth_dark"))
    parts.append(add_box(bm, (0, 2.82, 3.72), (0.72, 0.84, 0.22), bevel=0.05, vgroup="head", color_key="muzzle"))
    # Side eyes (white plate + inset pupil, NO glint)
    for sx in (-0.62, 0.62):
        parts.append(add_box(bm, (sx, 2.10, 4.44), (0.06, 0.32, 0.32), bevel=0.01, vgroup="head", color_key="eye_white"))
        parts.append(add_box(bm, (sx * 1.03, 2.12, 4.44), (0.05, 0.19, 0.20), bevel=0.01, vgroup="head", color_key="pupil"))
    # Ears
    for side, sx in [("L", -0.42), ("R", 0.42)]:
        parts.append(add_box(bm, (sx, 1.65, 5.10), (0.26, 0.24, 0.56), bevel=0.05, vgroup=f"ear_{side}", color_key="coat"))
        parts.append(add_box(bm, (sx, 1.71, 5.08), (0.14, 0.12, 0.36), bevel=0.02, vgroup=f"ear_{side}", color_key="ear_inner"))
    # Flowing dark tail
    parts.append(add_box(bm, (0, -1.72, 2.30), (0.44, 0.62, 1.48), bevel=0.09, vgroup="tail", color_key="mane", rot_euler=(-0.38, 0, 0)))
    # 4 Legs + hooves
    for up_vg, lo_vg, lx, ly in [
        ("fleg_L", "fshin_L", -0.64,  1.00), ("fleg_R", "fshin_R", 0.64,  1.00),
        ("bleg_L", "bshin_L", -0.64, -1.00), ("bleg_R", "bshin_R", 0.64, -1.00),
    ]:
        parts.append(add_box(bm, (lx, ly, 1.40), (0.50, 0.58, 0.90), bevel=0.07, vgroup=up_vg, color_key="coat"))
        parts.append(add_box(bm, (lx, ly, 0.62), (0.42, 0.46, 0.80), bevel=0.05, vgroup=lo_vg, color_key="coat_dark"))
        parts.append(add_box(bm, (lx, ly, 0.15), (0.46, 0.52, 0.30), bevel=0.04, vgroup=lo_vg, color_key="hoof"))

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


def generate_horse_tex(key_to_cell, cols_n, rows_n):
    tex_w, tex_h = 512, 512
    img = bpy.data.images.get("HR_Painted")
    if img: bpy.data.images.remove(img)
    img = bpy.data.images.new("HR_Painted", width=tex_w, height=tex_h, alpha=False)
    img.colorspace_settings.name = 'sRGB'
    pixels = [0.0] * (tex_w * tex_h * 4)
    cw, ch = tex_w // cols_n, tex_h // rows_n
    rng = random.Random(99)
    for k, (cx, cy) in key_to_cell.items():
        br, bg, bb = PALETTE[k]
        flat = k in ("eye_white", "pupil", "mouth_dark", "hoof")
        for py in range(cy * ch, min(tex_h, (cy + 1) * ch)):
            ty = (py - cy * ch) / max(1, ch - 1)
            for px in range(cx * cw, min(tex_w, (cx + 1) * cw)):
                shade = 1.0 if flat else (0.88 + 0.24 * ty) + (rng.random() - 0.5) * 0.03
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
    ab("body", (0,0,2.25), (0,1.1,2.25), "root")
    ab("neck", (0,1.1,2.7), (0,1.5,3.95), "body")
    ab("head", (0,1.8,4.15), (0,1.8,5.0), "neck")
    ab("ear_L", (-0.42,1.65,4.85), (-0.42,1.65,5.4), "head")
    ab("ear_R", ( 0.42,1.65,4.85), ( 0.42,1.65,5.4), "head")
    ab("tail", (0,-1.6,2.45), (0,-2.0,1.45), "body")
    for s, sx in [("L",-0.64), ("R",0.64)]:
        ab(f"fleg_{s}", (sx,1.0,1.85), (sx,1.0,1.0), "body")
        ab(f"fshin_{s}", (sx,1.0,1.0), (sx,1.0,0.0), f"fleg_{s}")
        ab(f"bleg_{s}", (sx,-1.0,1.85), (sx,-1.0,1.0), "body")
        ab(f"bshin_{s}", (sx,-1.0,1.0), (sx,-1.0,0.0), f"bleg_{s}")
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


def animate_horse(rig_i, rig_w):
    rig_i.animation_data_create()
    ai = bpy.data.actions.get("HR_Idle") or bpy.data.actions.new("HR_Idle")
    ai.fcurves.clear(); rig_i.animation_data.action = ai
    for f, bz, nrx, hrz, tr in [(0,0,0,0,0), (30,0.04,-0.10,0.10,0.20), (60,0,0.04,0,0), (90,0.04,-0.08,-0.10,-0.20), (120,0,0,0,0)]:
        key_pose(rig_i, f, {"body":{"loc":(0,0,bz)}, "neck":{"rot":(nrx,0,0)}, "head":{"rot":(-nrx*0.5,0,hrz)}, "tail":{"rot":(0,tr,0)}}, 'BEZIER')
    rig_i.animation_data.action = None
    s = rig_i.animation_data.nla_tracks.new().strips.new("HR_Idle", 0, ai); s.repeat = 4.0; s.frame_end = 480.0

    rig_w.animation_data_create()
    aw = bpy.data.actions.get("HR_Walk") or bpy.data.actions.new("HR_Walk")
    aw.fcurves.clear(); rig_w.animation_data.action = aw
    frames = [0, 3, 6, 9, 11, 14, 17, 20, 22]
    for idx, f in enumerate(frames):
        fl_u = [ 0.35,  0.15,  0.00, -0.18, -0.35, -0.12,  0.15,  0.30,  0.35][idx]
        fl_l = [-0.05,  0.00,  0.00, -0.10, -0.15, -0.65, -0.82, -0.30, -0.05][idx]
        fr_u = [-0.35, -0.12,  0.15,  0.30,  0.35,  0.15,  0.00, -0.18, -0.35][idx]
        fr_l = [-0.15, -0.65, -0.82, -0.30, -0.05,  0.00,  0.00, -0.10, -0.15][idx]
        bob =  [ 0.00, -0.06,  0.04,  0.08,  0.00, -0.06,  0.04,  0.08,  0.00][idx]
        roll = [ 0.00,  0.04,  0.06,  0.03,  0.00, -0.04, -0.06, -0.03,  0.00][idx]
        key_pose(rig_w, f, {
            "root": {"loc": (0, 0, bob - 0.04)},
            "body": {"rot": (bob * 0.4, roll, 0)},
            "neck": {"rot": (-bob * 0.8, 0, 0)},
            "head": {"rot": (bob * 0.6, -roll * 0.6, 0)},
            "tail": {"rot": (0.12, -roll * 2.5, 0)},
            "fleg_L": {"rot": (fl_u,0,0)}, "fshin_L": {"rot": (fl_l,0,0)},
            "fleg_R": {"rot": (fr_u,0,0)}, "fshin_R": {"rot": (fr_l,0,0)},
            "bleg_L": {"rot": (fr_u,0,0)}, "bshin_L": {"rot": (fr_l,0,0)},
            "bleg_R": {"rot": (fl_u,0,0)}, "bshin_R": {"rot": (fl_l,0,0)},
        }, 'LINEAR')
    rig_w.animation_data.action = None
    s = rig_w.animation_data.nla_tracks.new().strips.new("HR_Walk", 0, aw); s.repeat = 480.0 / 22.0; s.frame_end = 480.0


def run():
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)
    obj_i, k2c, cn, rn = build_horse_mesh("HR_Traced")
    img = generate_horse_tex(k2c, cn, rn)
    mtl = bpy.data.materials.get("HR_Painted_Mat") or bpy.data.materials.new("HR_Painted_Mat")
    mtl.use_nodes = True; nt = mtl.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.72
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    obj_i.data.materials.append(mtl)

    src = bpy.data.objects.get("Animalhorse1")
    if src:
        ref = src.copy(); ref.data = src.data.copy(); ref.name = "HR_OriginalRef"
        ref.location = (0.0, Y_POS, 0.0)
        bpy.data.collections[COLLECTION_NAME].objects.link(ref)

    obj_w = obj_i.copy(); obj_w.data = obj_i.data.copy(); obj_w.name = "HR_Traced_Walk"
    bpy.data.collections[COLLECTION_NAME].objects.link(obj_w)
    ri = build_rig("HR_Rig", obj_i, (7.0, Y_POS, 0.0))
    rw = build_rig("HR_Rig_Walk", obj_w, (12.5, Y_POS, 0.0))
    animate_horse(ri, rw)
    bpy.ops.wm.save_mainfile()
    print("Built Horse_Trace cleanly at Y =", Y_POS)


run()
