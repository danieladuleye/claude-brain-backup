import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix

RENDER_DIR = r"C:\Users\Eriol\.gemini\antigravity\brain\2071d486-de86-4025-a367-37df4cf350b3\scratch\ref_renders"
os.makedirs(RENDER_DIR, exist_ok=True)


def trace_exact_mesh(src_name, new_name, col):
    src = bpy.data.objects.get(src_name)
    if not src:
        raise ValueError(f"Source {src_name} not found")

    src_me = src.data
    src_uv = src_me.uv_layers.active.data if src_me.uv_layers.active else None

    # Build exact bmesh copy in world-baked local coordinates, grounded at Z=0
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

    # Verify geom_err and uv_err against src
    max_g = 0.0
    for v_new, p_src in zip(me.vertices, raw_pts):
        d = (v_new.co - Vector((p_src.x, p_src.y, p_src.z - min_z))).length
        if d > max_g:
            max_g = d
    max_u = 0.0
    if src_uv and me.uv_layers.active:
        for l_new, l_src in zip(me.uv_layers.active.data, src_uv):
            du = (l_new.uv - l_src.uv).length
            if du > max_u:
                max_u = du
    print(f"Traced {new_name} from {src_name}: geom_err={max_g:.6f}, uv_err={max_u:.6f}")
    return obj


def assign_equine_vgroups_and_rig(mesh_obj, rig_name, col, loc):
    """Assign vertex groups PER CONNECTED ISLAND (+Y forward, Z=0 ground) so 0% mesh tearing is possible."""
    bm = bmesh.new()
    bm.from_mesh(mesh_obj.data)
    bm.verts.ensure_lookup_table()
    pts = [v.co.copy() for v in bm.verts]
    mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    sz = mx - mn
    mid_y = (mn.y + mx.y) * 0.5
    head_y = mx.y - sz.y * 0.34
    neck_z = mn.z + sz.z * 0.52
    head_z = mn.z + sz.z * 0.72
    ear_z  = mn.z + sz.z * 0.88
    leg_top_z = mn.z + sz.z * 0.36
    knee_z    = mn.z + sz.z * 0.18
    tail_y    = mn.y + sz.y * 0.22

    vg_names = ["body", "neck", "head", "ear_L", "ear_R", "tail",
                "fleg_L", "fshin_L", "fleg_R", "fshin_R",
                "bleg_L", "bshin_L", "bleg_R", "bshin_R"]
    vgs = {n: mesh_obj.vertex_groups.new(name=n) for n in vg_names}

    # Find connected vertex islands
    visited = set()
    for v in bm.verts:
        if v.index in visited:
            continue
        island = []
        stack = [v]
        visited.add(v.index)
        while stack:
            cur = stack.pop()
            island.append(cur)
            for e in cur.link_edges:
                ov = e.other_vert(cur)
                if ov.index not in visited:
                    visited.add(ov.index)
                    stack.append(ov)
        # Classify entire island by its centroid
        c = sum((iv.co for iv in island), Vector()) / len(island)
        iz_min = min(iv.co.z for iv in island)
        x, y, z = c.x, c.y, c.z
        if z >= ear_z and y > mid_y:
            vg = "ear_L" if x < 0 else "ear_R"
        elif z >= head_z and y > mid_y:
            vg = "head"
        elif z >= neck_z and y > mid_y:
            vg = "neck"
        elif y <= tail_y and z >= leg_top_z * 0.75 and abs(x) < sz.x * 0.28:
            vg = "tail"
        elif iz_min < knee_z and abs(x) > sz.x * 0.15:
            is_front = y > mid_y
            is_left = x < 0
            # Keep entire leg + hoof together on fleg/bleg so hoof never detaches from 1-piece leg column
            if is_front:
                vg = "fleg_" + ("L" if is_left else "R")
            else:
                vg = "bleg_" + ("L" if is_left else "R")
        else:
            vg = "body"
        vgs[vg].add([iv.index for iv in island], 1.0, 'REPLACE')
    bm.free()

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

    ab("root", (0, 0, mn.z), (0, 0, mn.z + 1.0))
    ab("body", (0, mid_y, leg_top_z + 0.5), (0, head_y, leg_top_z + 0.5), "root")
    ab("neck", (0, head_y, neck_z), (0, head_y + 0.3, head_z), "body")
    ab("head", (0, head_y + 0.3, head_z), (0, head_y + 0.3, ear_z), "neck")
    ab("ear_L", (-sz.x * 0.22, head_y, ear_z), (-sz.x * 0.22, head_y, mx.z), "head")
    ab("ear_R", ( sz.x * 0.22, head_y, ear_z), ( sz.x * 0.22, head_y, mx.z), "head")
    ab("tail", (0, tail_y, leg_top_z + 0.3), (0, mn.y, leg_top_z - 0.5), "body")

    fy = mx.y - sz.y * 0.30
    by = mn.y + sz.y * 0.32
    lx = sz.x * 0.30
    for s, sx in [("L", -lx), ("R", lx)]:
        ab(f"fleg_{s}",  (sx, fy, leg_top_z), (sx, fy, knee_z), "body")
        ab(f"fshin_{s}", (sx, fy, knee_z),    (sx, fy, mn.z),   f"fleg_{s}")
        ab(f"bleg_{s}",  (sx, by, leg_top_z), (sx, by, knee_z), "body")
        ab(f"bshin_{s}", (sx, by, knee_z),    (sx, by, mn.z),   f"bleg_{s}")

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
            if abs(kp.co[0] - frame) < 0.01: kp.interpolation = interp


def animate_equine(rig_i, rig_w, prefix):
    rig_i.animation_data_create()
    ai = bpy.data.actions.get(f"{prefix}_Idle") or bpy.data.actions.new(f"{prefix}_Idle")
    ai.fcurves.clear(); rig_i.animation_data.action = ai
    for f, bz, nrx, hrz, tr in [(0,0,0,0,0), (30,0.05,-0.08,0.10,0.18), (60,0,0.03,0,0), (90,0.05,-0.06,-0.10,-0.18), (120,0,0,0,0)]:
        key_pose(rig_i, f, {"body":{"loc":(0,0,bz)}, "neck":{"rot":(nrx,0,0)}, "head":{"rot":(-nrx*0.5,0,hrz)}, "tail":{"rot":(0,tr,0)}}, 'BEZIER')
    rig_i.animation_data.action = None
    s = rig_i.animation_data.nla_tracks.new().strips.new(f"{prefix}_Idle", 0, ai); s.repeat = 4.0; s.frame_end = 480.0

    rig_w.animation_data_create()
    aw = bpy.data.actions.get(f"{prefix}_Walk") or bpy.data.actions.new(f"{prefix}_Walk")
    aw.fcurves.clear(); rig_w.animation_data.action = aw
    # -Y forward: -rx swings leg forward (-Y), +rx swings leg back (+Y), +rx on shin folds knee back!
    frames = [0, 3, 6, 9, 11, 14, 17, 20, 22]
    for idx, f in enumerate(frames):
        fl_u = [-0.34, -0.15,  0.00,  0.18,  0.34,  0.12, -0.15, -0.30, -0.34][idx]
        fl_l = [ 0.05,  0.00,  0.00,  0.10,  0.15,  0.65,  0.82,  0.30,  0.05][idx]
        fr_u = [ 0.34,  0.12, -0.15, -0.30, -0.34, -0.15,  0.00,  0.18,  0.34][idx]
        fr_l = [ 0.15,  0.65,  0.82,  0.30,  0.05,  0.00,  0.00,  0.10,  0.15][idx]
        bob =  [ 0.00, -0.08,  0.04,  0.09,  0.00, -0.08,  0.04,  0.09,  0.00][idx]
        roll = [ 0.00,  0.04,  0.06,  0.03,  0.00, -0.04, -0.06, -0.03,  0.00][idx]
        key_pose(rig_w, f, {
            "root": {"loc": (0, 0, bob - 0.05)},
            "body": {"rot": (bob * 0.35, roll, 0)},
            "neck": {"rot": (-bob * 0.7, 0, 0)},
            "head": {"rot": (bob * 0.5, -roll * 0.6, 0)},
            "tail": {"rot": (0.12, -roll * 2.5, 0)},
            "fleg_L": {"rot": (fl_u,0,0)}, "fshin_L": {"rot": (fl_l,0,0)},
            "fleg_R": {"rot": (fr_u,0,0)}, "fshin_R": {"rot": (fr_l,0,0)},
            "bleg_L": {"rot": (fr_u,0,0)}, "bshin_L": {"rot": (fr_l,0,0)},
            "bleg_R": {"rot": (fl_u,0,0)}, "bshin_R": {"rot": (fl_l,0,0)},
        }, 'LINEAR')
    rig_w.animation_data.action = None
    s = rig_w.animation_data.nla_tracks.new().strips.new(f"{prefix}_Walk", 0, aw); s.repeat = 480.0 / 22.0; s.frame_end = 480.0


def build_trace_pair(col_name, src_name, prefix, y_pos):
    col = bpy.data.collections.get(col_name)
    if col:
        for o in list(col.objects): bpy.data.objects.remove(o, do_unlink=True)
        bpy.data.collections.remove(col)
    col = bpy.data.collections.new(col_name)
    bpy.context.scene.collection.children.link(col)

    src = bpy.data.objects.get(src_name)
    ref = src.copy(); ref.data = src.data.copy(); ref.name = f"{prefix}_OriginalRef"
    ref_z = -min((src.matrix_world.to_3x3() @ v.co).z for v in src.data.vertices)
    ref.location = (0.0, y_pos, ref_z)
    col.objects.link(ref)

    tr_i = trace_exact_mesh(src_name, f"{prefix}_Traced", col)
    tr_w = tr_i.copy(); tr_w.data = tr_i.data.copy(); tr_w.name = f"{prefix}_Traced_Walk"
    col.objects.link(tr_w)

    ri = assign_equine_vgroups_and_rig(tr_i, f"{prefix}_Rig", col, (7.0, y_pos, 0.0))
    rw = assign_equine_vgroups_and_rig(tr_w, f"{prefix}_Rig_Walk", col, (12.5, y_pos, 0.0))
    animate_equine(ri, rw, prefix)


def render_4angle_compare(ref_name, traced_name, tag):
    ref = bpy.data.objects.get(ref_name)
    tr  = bpy.data.objects.get(traced_name)
    scene = bpy.context.scene
    orig_cam = scene.camera
    orig_rx, orig_ry = scene.render.resolution_x, scene.render.resolution_y
    orig_eng = scene.render.engine

    hidden = [o for o in bpy.data.objects if o not in (ref, tr) and o.type == 'MESH' and not o.hide_render]
    for o in hidden: o.hide_render = True

    try:
        dg = bpy.context.evaluated_depsgraph_get()
        pts = []
        for ob in (ref, tr):
            ev = ob.evaluated_get(dg); me = ev.to_mesh()
            pts.extend([ob.matrix_world @ v.co for v in me.vertices])
            ev.to_mesh_clear()
        mn = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
        mx = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
        center = (mn + mx) * 0.5
        size = max(mx.x - mn.x, mx.y - mn.y, mx.z - mn.z)

        cam_data = bpy.data.cameras.new("CmpCam")
        cam_obj = bpy.data.objects.new("CmpCam", cam_data)
        scene.collection.objects.link(cam_obj); scene.camera = cam_obj
        scene.render.engine = 'BLENDER_EEVEE_NEXT' if 'BLENDER_EEVEE_NEXT' in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items] else 'BLENDER_EEVEE'
        scene.render.resolution_x = 640; scene.render.resolution_y = 400

        for vname, off in [
            ("front", Vector((0.0, -size * 1.45, size * 0.15))),
            ("back",  Vector((0.0,  size * 1.45, size * 0.15))),
            ("left",  Vector((-size * 1.55, 0.0, size * 0.15))),
            ("right", Vector(( size * 1.55, 0.0, size * 0.15))),
        ]:
            cam_obj.location = center + off
            cam_obj.rotation_euler = (center - cam_obj.location).to_track_quat('-Z', 'Y').to_euler()
            p = os.path.join(RENDER_DIR, f"{tag}_compare_{vname}.png")
            scene.render.filepath = p
            bpy.ops.render.render(write_still=True)
            print("Rendered:", p)
        bpy.data.objects.remove(cam_obj, do_unlink=True); bpy.data.cameras.remove(cam_data)
    finally:
        for o in hidden: o.hide_render = False
        scene.camera = orig_cam
        scene.render.resolution_x, scene.render.resolution_y = orig_rx, orig_ry
        scene.render.engine = orig_eng


build_trace_pair("Zebra_Trace", "Animalzebra1", "ZB", 480.0)
build_trace_pair("Horse_Trace", "Animalhorse1", "HR", 492.0)
bpy.ops.wm.save_mainfile()
render_4angle_compare("ZB_OriginalRef", "ZB_Traced", "zebra")
render_4angle_compare("HR_OriginalRef", "HR_Traced", "horse")
