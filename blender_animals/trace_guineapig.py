import bpy
import bmesh
import os
from mathutils import Vector

RENDER_DIR = r"C:\Users\Eriol\.gemini\antigravity\brain\2071d486-de86-4025-a367-37df4cf350b3\scratch\ref_renders"
STRIP_DIR  = r"C:\Users\Eriol\.gemini\antigravity\brain\2071d486-de86-4025-a367-37df4cf350b3\scratch\audit_strips"
os.makedirs(RENDER_DIR, exist_ok=True)
os.makedirs(STRIP_DIR, exist_ok=True)

COLLECTION_NAME = "GuineaPig_Trace"
Y_POS = 516.0


def trace_exact_mesh(src_name, new_name, col):
    src = bpy.data.objects.get(src_name)
    src_me = src.data
    src_uv = src_me.uv_layers.active.data if src_me.uv_layers.active else None

    rot_scale = src.matrix_world.to_3x3().to_4x4()
    raw_pts = [rot_scale @ v.co for v in src_me.vertices]
    min_z = min(p.z for p in raw_pts)

    bm = bmesh.new()
    new_verts = [bm.verts.new(Vector((p.x, p.y, p.z - min_z))) for p in raw_pts]
    bm.verts.ensure_lookup_table()
    uv_layer = bm.loops.layers.uv.new("UVMap")

    for poly in src_me.polygons:
        f_verts = [new_verts[vi] for vi in poly.vertices]
        try:
            f = bm.faces.new(f_verts)
        except ValueError:
            continue
        if src_uv:
            for l, li in zip(f.loops, poly.loop_indices):
                l[uv_layer].uv = src_uv[li].uv

    me = bpy.data.meshes.new(new_name + "_Mesh")
    bm.to_mesh(me)
    bm.free()
    for m in src_me.materials:
        me.materials.append(m)

    obj = bpy.data.objects.new(new_name, me)
    col.objects.link(obj)

    max_g = max((v_new.co - Vector((p.x, p.y, p.z - min_z))).length for v_new, p in zip(me.vertices, raw_pts))
    max_u = max((l_new.uv - l_src.uv).length for l_new, l_src in zip(me.uv_layers.active.data, src_uv)) if src_uv else 0.0
    print(f"Traced {new_name} from {src_name}: geom_err={max_g:.6f}, uv_err={max_u:.6f}")
    return obj


def assign_gp_vgroups_and_rig(mesh_obj, rig_name, col, loc):
    bm = bmesh.new()
    bm.from_mesh(mesh_obj.data)
    bm.verts.ensure_lookup_table()
    pts = [v.co.copy() for v in bm.verts]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    sz = mx - mn
    mid_y = (mn.y + mx.y) * 0.5
    head_y = mx.y - sz.y * 0.42
    leg_z  = mn.z + sz.z * 0.24
    ear_z  = mn.z + sz.z * 0.72

    vgs = {n: mesh_obj.vertex_groups.new(name=n) for n in ["body", "head", "ear_L", "ear_R", "fleg_L", "fleg_R", "bleg_L", "bleg_R"]}

    visited = set()
    for v in bm.verts:
        if v.index in visited: continue
        isl = []; st = [v]; visited.add(v.index)
        while st:
            cur = st.pop(); isl.append(cur)
            for e in cur.link_edges:
                ov = e.other_vert(cur)
                if ov.index not in visited:
                    visited.add(ov.index); st.append(ov)
        c = sum((iv.co for iv in isl), Vector()) / len(isl)
        x, y, z = c.x, c.y, c.z
        if z < leg_z and abs(x) > sz.x * 0.16:
            vg = ("fleg_" if y > mid_y else "bleg_") + ("L" if x < 0 else "R")
        elif y > head_y and z > ear_z and abs(x) > sz.x * 0.26:
            vg = "ear_L" if x < 0 else "ear_R"
        elif y > head_y:
            vg = "head"
        else:
            vg = "body"
        vgs[vg].add([iv.index for iv in isl], 1.0, 'REPLACE')
    bm.free()

    arm = bpy.data.armatures.new(rig_name + "_Data")
    rig = bpy.data.objects.new(rig_name, arm)
    rig.location = loc; col.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm.edit_bones
    def ab(n, h, t, p=None):
        b = eb.new(n); b.head = Vector(h); b.tail = Vector(t)
        if p: b.parent = eb[p]
    ab("root", (0,0,mn.z), (0,0,mn.z+0.8))
    ab("body", (0,mid_y,sz.z*0.45), (0,head_y,sz.z*0.45), "root")
    ab("head", (0,head_y,sz.z*0.45), (0,mx.y,sz.z*0.55), "body")
    ab("ear_L", (-sz.x*0.32, head_y+0.2, ear_z), (-sz.x*0.45, head_y+0.2, ear_z+0.4), "head")
    ab("ear_R", ( sz.x*0.32, head_y+0.2, ear_z), ( sz.x*0.45, head_y+0.2, ear_z+0.4), "head")
    fy, by, lx = mx.y - sz.y*0.26, mn.y + sz.y*0.24, sz.x*0.32
    for s, sx in [("L",-lx), ("R",lx)]:
        ab(f"fleg_{s}", (sx, fy, leg_z), (sx, fy, mn.z), "body")
        ab(f"bleg_{s}", (sx, by, leg_z), (sx, by, mn.z), "body")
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


def animate_gp(rig_i, rig_w):
    rig_i.animation_data_create()
    ai = bpy.data.actions.get("GP_Idle") or bpy.data.actions.new("GP_Idle")
    ai.fcurves.clear(); rig_i.animation_data.action = ai
    # Guinea pig idle: rapid little nose sniff bob + ear wiggle
    for f, bz, hrx, er in [(0,0,0,0), (15,0.03,-0.08,0.12), (30,0,0.04,-0.06), (45,0.03,-0.06,0.10), (60,0,0,0)]:
        key_pose(rig_i, f, {"root":{"loc":(0,0,bz)}, "head":{"rot":(hrx,0,0)}, "ear_L":{"rot":(er,0,0)}, "ear_R":{"rot":(-er,0,0)}}, 'BEZIER')
    rig_i.animation_data.action = None
    s = rig_i.animation_data.nla_tracks.new().strips.new("GP_Idle", 0, ai); s.repeat = 8.0; s.frame_end = 480.0

    rig_w.animation_data_create()
    aw = bpy.data.actions.get("GP_Walk") or bpy.data.actions.new("GP_Walk")
    aw.fcurves.clear(); rig_w.animation_data.action = aw
    # Brisk 16f guinea pig scurry (+Y forward)
    frames = [0, 2, 4, 6, 8, 10, 12, 14, 16]
    for idx, f in enumerate(frames):
        fl = [ 0.34,  0.16,  0.00, -0.18, -0.34, -0.14,  0.16,  0.28,  0.34][idx]
        fr = [-0.34, -0.14,  0.16,  0.28,  0.34,  0.16,  0.00, -0.18, -0.34][idx]
        bob = [0.00, -0.04, 0.04, 0.06, 0.00, -0.04, 0.04, 0.06, 0.00][idx]
        roll = [0.00, 0.06, 0.08, 0.04, 0.00, -0.06, -0.08, -0.04, 0.00][idx]
        key_pose(rig_w, f, {
            "root": {"loc": (0, 0, bob)},
            "body": {"rot": (bob * 0.4, roll, 0)},
            "head": {"rot": (-bob * 0.7, -roll * 0.6, 0)},
            "fleg_L": {"rot": (fl,0,0)}, "fleg_R": {"rot": (fr,0,0)},
            "bleg_L": {"rot": (fr,0,0)}, "bleg_R": {"rot": (fl,0,0)},
        }, 'LINEAR')
    rig_w.animation_data.action = None
    s = rig_w.animation_data.nla_tracks.new().strips.new("GP_Walk", 0, aw); s.repeat = 30.0; s.frame_end = 480.0


def run():
    col = bpy.data.collections.get(COLLECTION_NAME)
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)
    col = bpy.data.collections.new(COLLECTION_NAME)
    bpy.context.scene.collection.children.link(col)

    src = bpy.data.objects.get("Animalguineapig1")
    ref = src.copy(); ref.data = src.data.copy(); ref.name = "GP_OriginalRef"
    ref_z = -min((src.matrix_world.to_3x3() @ v.co).z for v in src.data.vertices)
    ref.location = (0.0, Y_POS, ref_z)
    col.objects.link(ref)

    tr_i = trace_exact_mesh("Animalguineapig1", "GP_Traced", col)
    tr_w = tr_i.copy(); tr_w.data = tr_i.data.copy(); tr_w.name = "GP_Traced_Walk"
    col.objects.link(tr_w)

    ri = assign_gp_vgroups_and_rig(tr_i, "GP_Rig", col, (7.0, Y_POS, 0.0))
    rw = assign_gp_vgroups_and_rig(tr_w, "GP_Rig_Walk", col, (12.5, Y_POS, 0.0))
    animate_gp(ri, rw)
    bpy.ops.wm.save_mainfile()
    print("Built GuineaPig_Trace cleanly at Y =", Y_POS)


run()
