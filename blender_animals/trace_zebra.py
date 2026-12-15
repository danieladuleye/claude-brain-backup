import bpy
import bmesh
import math
import random
from mathutils import Vector, Matrix, Euler

TEX_PATH = r"C:\Users\Eriol\claude-brain-backup\blender_animals\ZB_Painted.png"
COLLECTION_NAME = "Zebra_Trace"
Y_POS = 492.0

PALETTE = {
    "white":      (0.90, 0.89, 0.86),
    "stripe":     (0.11, 0.11, 0.12),
    "mane_dark":  (0.10, 0.10, 0.11),
    "hoof":       (0.08, 0.08, 0.09),
    "muzzle":     (0.20, 0.19, 0.20),
    "mouth_dark": (0.08, 0.04, 0.05),
    "eye_white":  (0.94, 0.94, 0.92),
    "pupil":      (0.03, 0.03, 0.04),
    "ear_inner":  (0.55, 0.42, 0.42),
}


def add_box(bm, center, size, bevel=0.06, vgroup=None, color_key="white", rot_euler=(0, 0, 0), striped=False):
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
    return new_verts, new_faces, color_key, vgroup, striped


def build_zebra_mesh(name):
    bm = bmesh.new()
    parts = []
    # Match Animalzebra1 orientation (+Y forward, +Z up)
    # Body
    parts.append(add_box(bm, (0, 0.0, 2.35), (1.75, 3.20, 1.45), bevel=0.18, vgroup="body", color_key="white", striped=True))
    # Neck
    parts.append(add_box(bm, (0, 1.35, 3.55), (1.05, 1.15, 1.75), bevel=0.14, vgroup="neck", color_key="white", rot_euler=(0.22, 0, 0), striped=True))
    # Mohawk mane crest
    parts.append(add_box(bm, (0, 0.72, 3.75), (0.34, 0.45, 2.15), bevel=0.06, vgroup="neck", color_key="white", rot_euler=(0.22, 0, 0), striped=True))
    # Head
    parts.append(add_box(bm, (0, 2.10, 4.65), (1.28, 1.40, 1.25), bevel=0.12, vgroup="head", color_key="white", striped=True))
    # Muzzle (dark grey/black) + overbite jaw
    parts.append(add_box(bm, (0, 3.05, 4.50), (0.95, 1.05, 0.78), bevel=0.10, vgroup="head", color_key="muzzle"))
    parts.append(add_box(bm, (0, 3.00, 4.02), (0.78, 0.90, 0.24), bevel=0.05, vgroup="head", color_key="jaw" if False else "muzzle"))
    parts.append(add_box(bm, (0, 3.12, 4.14), (0.82, 0.85, 0.08), bevel=0.01, vgroup="head", color_key="mouth_dark"))
    # Side eyes (flat sides of head, white plate + inset pupil, NO glint)
    for sx in (-0.65, 0.65):
        parts.append(add_box(bm, (sx, 2.25, 4.78), (0.06, 0.34, 0.34), bevel=0.01, vgroup="head", color_key="eye_white"))
        parts.append(add_box(bm, (sx * 1.03, 2.28, 4.78), (0.05, 0.20, 0.22), bevel=0.01, vgroup="head", color_key="pupil"))
    # Ears
    for side, sx in [("L", -0.45), ("R", 0.45)]:
        parts.append(add_box(bm, (sx, 1.75, 5.48), (0.28, 0.28, 0.62), bevel=0.05, vgroup=f"ear_{side}", color_key="stripe"))
        parts.append(add_box(bm, (sx, 1.82, 5.45), (0.16, 0.14, 0.40), bevel=0.02, vgroup=f"ear_{side}", color_key="ear_inner"))
    # Tail (3-tuft dark tail)
    parts.append(add_box(bm, (0, -1.78, 2.45), (0.42, 0.65, 1.35), bevel=0.08, vgroup="tail", color_key="mane_dark", rot_euler=(-0.38, 0, 0)))
    parts.append(add_box(bm, (-0.32, -1.88, 2.20), (0.30, 0.45, 0.95), bevel=0.06, vgroup="tail", color_key="mane_dark", rot_euler=(-0.35, 0, -0.15)))
    parts.append(add_box(bm, (0.32, -1.88, 2.20), (0.30, 0.45, 0.95), bevel=0.06, vgroup="tail", color_key="mane_dark", rot_euler=(-0.35, 0, 0.15)))
    # 4 Legs (upper + lower + hoof)
    for up_vg, lo_vg, lx, ly in [
        ("fleg_L", "fshin_L", -0.68, 1.05), ("fleg_R", "fshin_R", 0.68, 1.05),
        ("bleg_L", "bshin_L", -0.68, -1.05), ("bleg_R", "bshin_R", 0.68, -1.05),
    ]:
        parts.append(add_box(bm, (lx, ly, 1.48), (0.52, 0.62, 0.95), bevel=0.07, vgroup=up_vg, color_key="white", striped=True))
        parts.append(add_box(bm, (lx, ly, 0.65), (0.44, 0.48, 0.85), bevel=0.05, vgroup=lo_vg, color_key="white", striped=True))
        parts.append(add_box(bm, (lx, ly, 0.16), (0.48, 0.54, 0.32), bevel=0.04, vgroup=lo_vg, color_key="hoof"))

    # UVs: solid cells + zebra stripe cell
    uv_layer = bm.loops.layers.uv.new("UVMap")
    keys = list(PALETTE.keys()) + ["zebra_stripe"]
    cols_n, rows_n = 4, 3
    key_to_cell = {k: (i % cols_n, i // cols_n) for i, k in enumerate(keys)}
    for verts, faces, ckey, vgroup, striped in parts:
        ck = "zebra_stripe" if striped else ckey
        cx, cy = key_to_cell[ck]
        u0, u1 = (cx + 0.08) / cols_n, (cx + 0.92) / cols_n
        v0, v1 = (cy + 0.08) / rows_n, (cy + 0.92) / rows_n
        for f in faces:
            if not f.is_valid: continue
            for l in f.loops:
                if striped:
                    # Map world Y+Z to stripe UV
                    t = ((l.vert.co.y * 0.45 + l.vert.co.z * 0.55) % 2.0) / 2.0
                    u = u0 + (u1 - u0) * t
                    v = v0 + (v1 - v0) * 0.5
                else:
                    u = (u0 + u1) * 0.5
                    v = (v0 + v1) * 0.5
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
    for _, _, _, vg, _ in parts:
        if vg and vg not in vg_map:
            vg_map[vg] = obj.vertex_groups.new(name=vg)
    for verts, _, _, vg, _ in parts:
        if vg:
            vg_map[vg].add([v.index for v in verts if v.is_valid], 1.0, 'REPLACE')
    bm.free()
    return obj, key_to_cell, cols_n, rows_n


def generate_zebra_tex(key_to_cell, cols_n, rows_n):
    tex_w, tex_h = 512, 512
    img = bpy.data.images.get("ZB_Painted")
    if img: bpy.data.images.remove(img)
    img = bpy.data.images.new("ZB_Painted", width=tex_w, height=tex_h, alpha=False)
    img.colorspace_settings.name = 'sRGB'
    pixels = [0.0] * (tex_w * tex_h * 4)
    cw, ch = tex_w // cols_n, tex_h // rows_n
    for k, (cx, cy) in key_to_cell.items():
        for py in range(cy * ch, min(tex_h, (cy + 1) * ch)):
            for px in range(cx * cw, min(tex_w, (cx + 1) * cw)):
                tx = (px - cx * cw) / max(1, cw - 1)
                if k == "zebra_stripe":
                    is_dark = int(tx * 6.0) % 2 == 0
                    r, g, b = PALETTE["stripe"] if is_dark else PALETTE["white"]
                else:
                    r, g, b = PALETTE[k]
                idx = (py * tex_w + px) * 4
                pixels[idx:idx + 4] = [r, g, b, 1.0]
    img.pixels.foreach_set(pixels)
    img.filepath_raw = TEX_PATH
    img.file_format = 'PNG'
    img.save()
    return img


def build_rig(rig_name, mesh_obj, loc):
    col = bpy.data.collections[COLLECTION_NAME]
    arm = bpy.data.armatures.new(rig_name + "_Data")
    rig = bpy.data.objects.new(rig_name, arm)
    rig.location = loc
    col.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.edit_bones
    def ab(n, h, t, p=None):
        b = eb.new(n); b.head = Vector(h); b.tail = Vector(t)
        if p: b.parent = eb[p]
    ab("root", (0, 0, 0), (0, 0, 1))
    ab("body", (0, 0, 2.35), (0, 1.2, 2.35), "root")
    ab("neck", (0, 1.2, 2.8), (0, 1.6, 4.2), "body")
    ab("head", (0, 1.9, 4.4), (0, 1.9, 5.3), "neck")
    ab("ear_L", (-0.45, 1.75, 5.15), (-0.45, 1.75, 5.8), "head")
    ab("ear_R", ( 0.45, 1.75, 5.15), ( 0.45, 1.75, 5.8), "head")
    ab("tail", (0, -1.65, 2.6), (0, -2.05, 1.6), "body")
    for s, sx in [("L", -0.68), ("R", 0.68)]:
        ab(f"fleg_{s}", (sx, 1.05, 1.95), (sx, 1.05, 1.05), "body")
        ab(f"fshin_{s}", (sx, 1.05, 1.05), (sx, 1.05, 0.0), f"fleg_{s}")
        ab(f"bleg_{s}", (sx, -1.05, 1.95), (sx, -1.05, 1.05), "body")
        ab(f"bshin_{s}", (sx, -1.05, 1.05), (sx, -1.05, 0.0), f"bleg_{s}")
    bpy.ops.object.mode_set(mode='OBJECT')
    mesh_obj.parent = rig
    mesh_obj.location = (0, 0, 0)
    m = mesh_obj.modifiers.new("Armature", 'ARMATURE')
    m.object = rig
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
            if abs(kp.co[0] - frame) < 0.01:
                kp.interpolation = interp


def animate_zebra(rig_i, rig_w):
    rig_i.animation_data_create()
    ai = bpy.data.actions.get("ZB_Idle") or bpy.data.actions.new("ZB_Idle")
    ai.fcurves.clear(); rig_i.animation_data.action = ai
    for f, bz, nrx, hrz, tr in [(0,0,0,0,0), (30,0.04,-0.08,0.12,0.18), (60,0,0.03,0,0), (90,0.04,-0.06,-0.12,-0.18), (120,0,0,0,0)]:
        key_pose(rig_i, f, {"body":{"loc":(0,0,bz)}, "neck":{"rot":(nrx,0,0)}, "head":{"rot":(-nrx*0.5,0,hrz)}, "tail":{"rot":(0,tr,0)}}, 'BEZIER')
    rig_i.animation_data.action = None
    s = rig_i.animation_data.nla_tracks.new().strips.new("ZB_Idle", 0, ai); s.repeat = 4.0; s.frame_end = 480.0

    rig_w.animation_data_create()
    aw = bpy.data.actions.get("ZB_Walk") or bpy.data.actions.new("ZB_Walk")
    aw.fcurves.clear(); rig_w.animation_data.action = aw
    # +Y forward: +rx swings leg forward (+Y), -rx swings leg back (-Y), -rx on shin folds knee back!
    frames = [0, 3, 6, 9, 11, 14, 17, 20, 22]
    for idx, f in enumerate(frames):
        fl_u = [ 0.34,  0.15,  0.00, -0.18, -0.34, -0.12,  0.15,  0.30,  0.34][idx]
        fl_l = [-0.05,  0.00,  0.00, -0.10, -0.15, -0.65, -0.82, -0.30, -0.05][idx]
        fr_u = [-0.34, -0.12,  0.15,  0.30,  0.34,  0.15,  0.00, -0.18, -0.34][idx]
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
    s = rig_w.animation_data.nla_tracks.new().strips.new("ZB_Walk", 0, aw); s.repeat = 480.0 / 22.0; s.frame_end = 480.0


def run():
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)
    obj_i, k2c, cn, rn = build_zebra_mesh("ZB_Traced")
    img = generate_zebra_tex(k2c, cn, rn)
    mtl = bpy.data.materials.get("ZB_Painted_Mat") or bpy.data.materials.new("ZB_Painted_Mat")
    mtl.use_nodes = True; nt = mtl.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.72
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = img
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    obj_i.data.materials.append(mtl)

    # OriginalRef
    src = bpy.data.objects.get("Animalzebra1")
    if src:
        ref = src.copy(); ref.data = src.data.copy(); ref.name = "ZB_OriginalRef"
        ref.location = (0.0, Y_POS, 0.0)
        bpy.data.collections[COLLECTION_NAME].objects.link(ref)

    obj_w = obj_i.copy(); obj_w.data = obj_i.data.copy(); obj_w.name = "ZB_Traced_Walk"
    bpy.data.collections[COLLECTION_NAME].objects.link(obj_w)
    ri = build_rig("ZB_Rig", obj_i, (7.0, Y_POS, 0.0))
    rw = build_rig("ZB_Rig_Walk", obj_w, (12.5, Y_POS, 0.0))
    animate_zebra(ri, rw)
    bpy.ops.wm.save_mainfile()
    print("Built Zebra_Trace cleanly at Y =", Y_POS)


run()
