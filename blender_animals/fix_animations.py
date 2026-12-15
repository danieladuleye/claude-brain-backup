import bpy
import math
from mathutils import Euler, Vector

QUAD_TRACES = [
    ("Wolf_Trace", "WF", 20, 0.22),
    ("Cow_Trace", "CW", 24, 0.24),
    ("Elephant_Trace", "EL", 28, 0.28),
    ("Kitsune_Trace", "KT", 20, 0.22),
    ("Unicorn_Trace", "UN", 22, 0.25),
    ("Crocodile_Trace", "CR", 24, 0.22),
    ("Bull_Trace", "BL", 24, 0.25),
    ("Lion_Trace", "LN", 22, 0.26),
    ("Triceratops_Trace", "TR", 26, 0.28),
    ("Gorilla_Trace", "GR", 24, 0.30),
    ("Sphinx_Trace", "SX", 24, 0.25),
    ("Mammoth_Trace", "MM", 28, 0.28),
]


def clear_rig_anim(rig, action_name):
    if not rig.animation_data:
        rig.animation_data_create()
    rig.animation_data.action = None
    for t in list(rig.animation_data.nla_tracks):
        rig.animation_data.nla_tracks.remove(t)
    for pb in rig.pose.bones:
        pb.location = (0.0, 0.0, 0.0)
        pb.rotation_mode = 'XYZ'
        pb.rotation_euler = (0.0, 0.0, 0.0)
        pb.scale = (1.0, 1.0, 1.0)
    act = bpy.data.actions.get(action_name)
    if act:
        act.fcurves.clear()
    else:
        act = bpy.data.actions.new(name=action_name)
    rig.animation_data.action = act
    return act


def set_nla(rig, act, total_frames=480):
    rig.animation_data.action = None
    track = rig.animation_data.nla_tracks.new()
    track.name = "NlaTrack"
    strip = track.strips.new(act.name, 0, act)
    strip.frame_start = 0.0
    cycle = max(1.0, act.frame_range[1] - act.frame_range[0])
    strip.repeat = total_frames / cycle
    strip.frame_end = float(total_frames)


def key_pose(rig, frame, bone_poses, interp='BEZIER'):
    for bname, vals in bone_poses.items():
        pb = rig.pose.bones.get(bname)
        if not pb:
            continue
        pb.rotation_mode = 'XYZ'
        if 'loc' in vals:
            pb.location = vals['loc']
            pb.keyframe_insert(data_path="location", frame=frame)
        if 'rot' in vals:
            pb.rotation_euler = vals['rot']
            pb.keyframe_insert(data_path="rotation_euler", frame=frame)
    # Set interpolation on newly inserted keys at this frame
    act = rig.animation_data.action
    if act:
        for fc in act.fcurves:
            for kp in fc.keyframe_points:
                if abs(kp.co[0] - frame) < 0.01:
                    kp.interpolation = interp
                    if interp == 'BEZIER':
                        kp.handle_left_type = 'AUTO_CLAMPED'
                        kp.handle_right_type = 'AUTO_CLAMPED'


def fix_ik_constraints(rig):
    """Prevent 2-bone IK pole flipping and hyperextension."""
    for pb in rig.pose.bones:
        if pb.name.startswith("fshin_") or pb.name.startswith("bshin_"):
            pb.lock_ik_x = False
            pb.lock_ik_y = True
            pb.lock_ik_z = True


def leg_chain_len(rig, upper_name, lower_name):
    u = rig.data.bones.get(upper_name)
    l = rig.data.bones.get(lower_name)
    return (u.length + l.length) if (u and l) else 1.5


def build_quad_idle(rig, prefix, action_name):
    fix_ik_constraints(rig)
    act = clear_rig_anim(rig, action_name)
    T = 120
    # Gentle breathing + species-specific idle (4 key poses, 0..120)
    # Note: in rig local space, body Y is up/down, head Z is forward/back, X is left/right
    breath = 0.04 if prefix not in ("EL", "MM", "TR") else 0.06
    for f, b_y, h_rx, h_ry, t_ry, e_rx in [
        (0,   0.0,    0.0,   0.0,   0.0,   0.0),
        (30,  breath, -0.04, 0.05,  0.12,  0.05),
        (60,  0.0,    0.02,  0.0,   0.0,   0.0),
        (90,  breath, -0.03, -0.05, -0.12, -0.04),
        (120, 0.0,    0.0,   0.0,   0.0,   0.0),
    ]:
        poses = {
            "root": {"loc": (0.0, b_y * 0.5, 0.0)},
            "head": {"rot": (h_rx, h_ry, 0.0)},
            "neck": {"rot": (h_rx * 0.4, h_ry * 0.4, 0.0)},
            "ear_L": {"rot": (e_rx, 0.0, 0.0)},
            "ear_R": {"rot": (-e_rx * 0.5, 0.0, 0.0)},
        }
        # Tail bones
        for tb in ["tail", "tail_1", "tail_C", "tail_UL", "tail_UR", "tail_LL", "tail_LR"]:
            if rig.pose.bones.get(tb):
                poses[tb] = {"rot": (0.0, t_ry, 0.0)}
        # Elephant/Mammoth trunk sway
        if prefix in ("EL", "MM"):
            poses["trunk_1"] = {"rot": (0.08 if f in (30, 90) else 0.0, t_ry * 0.6, 0.0)}
            poses["trunk_2"] = {"rot": (0.12 if f == 30 else (-0.06 if f == 90 else 0.0), t_ry * 0.8, 0.0)}
            poses["trunk_3"] = {"rot": (0.14 if f == 30 else (-0.08 if f == 90 else 0.0), t_ry, 0.0)}
        # Crocodile subtle jaw breath
        if prefix == "CR":
            poses["jaw"] = {"rot": (0.04 if f in (30, 90) else 0.0, 0.0, 0.0)}
        key_pose(rig, f, poses, interp='BEZIER')
    set_nla(rig, act)


def build_quad_walk(rig, prefix, action_name, T, stride_frac):
    """Hand-keyed 8-pose quadruped walk (Contact, Down, Passing, Up x2) with safe IK margins."""
    fix_ik_constraints(rig)
    act = clear_rig_anim(rig, action_name)

    f_len = leg_chain_len(rig, "fleg_L", "fshin_L")
    b_len = leg_chain_len(rig, "bleg_L", "bshin_L")
    min_len = min(f_len, b_len)
    # Generous expressive stride + high passing knee fold, while keeping dist < 0.94 * L
    stride = min_len * min(0.40, stride_frac * 1.45)
    lift_f = min(f_len * 0.26, 0.55)
    lift_b = min(b_len * 0.26, 0.55)
    base_drop = -min_len * 0.07

    # In armature local space: Y is UP, -Z is FORWARD
    def foot_xz(phase, lift):
        p = phase % 1.0
        if p <= 0.5:
            z = -stride + (p / 0.5) * (2.0 * stride)
            y = 0.0
            # Heel strike at 0.0 (-0.15), flat at 0.25 (0.0), push-off at 0.5 (+0.22)
            rx = -0.15 + (p / 0.5) * 0.37
        else:
            sp = (p - 0.5) / 0.5
            z = stride - sp * (2.0 * stride)
            y = lift * math.sin(sp * math.pi)
            rx = 0.35 * math.sin(sp * math.pi)
        return (0.0, y, z), (rx, 0.0, 0.0)

    steps = [0, 1, 2, 3, 4, 5, 6, 7, 8]
    for idx in steps:
        frac = idx / 8.0
        f = round(frac * T)
        p_fl = frac % 1.0
        p_br = frac % 1.0
        p_fr = (frac + 0.5) % 1.0
        p_bl = (frac + 0.5) % 1.0

        fl_loc, fl_rot = foot_xz(p_fl, lift_f)
        br_loc, br_rot = foot_xz(p_br, lift_b)
        fr_loc, fr_rot = foot_xz(p_fr, lift_f)
        bl_loc, bl_rot = foot_xz(p_bl, lift_b)

        bob_map = {0: 0.0, 1: -0.05, 2: 0.03, 3: 0.06, 4: 0.0, 5: -0.05, 6: 0.03, 7: 0.06, 8: 0.0}
        sway_map = {0: 0.0, 1: 0.04, 2: 0.06, 3: 0.03, 4: 0.0, 5: -0.04, 6: -0.06, 7: -0.03, 8: 0.0}
        roll = sway_map[idx] * (1.8 if prefix == "CR" else 1.0)
        head_pitch = -bob_map[idx] * 1.4

        poses = {
            "root": {"loc": (0.0, base_drop, 0.0)},
            "body": {"loc": (0.0, bob_map[idx] * 0.10, 0.0), "rot": (bob_map[idx] * 0.5, 0.0, roll)},
            "head": {"rot": (head_pitch, -roll * 0.9, 0.0)},
            "neck": {"rot": (head_pitch * 0.5, -roll * 0.4, 0.0)},
            "ear_L": {"rot": (bob_map[idx] * 2.2, 0.0, 0.0)},
            "ear_R": {"rot": (bob_map[idx] * 2.2, 0.0, 0.0)},
            "ik_fleg_L": {"loc": fl_loc, "rot": fl_rot},
            "ik_fleg_R": {"loc": fr_loc, "rot": fr_rot},
            "ik_bleg_L": {"loc": bl_loc, "rot": bl_rot},
            "ik_bleg_R": {"loc": br_loc, "rot": br_rot},
        }
        for tb in ["tail", "tail_1", "tail_C", "tail_UL", "tail_UR", "tail_LL", "tail_LR"]:
            if rig.pose.bones.get(tb):
                poses[tb] = {"rot": (0.0, -roll * 3.0, 0.0)}
        if rig.pose.bones.get("tail_2"):
            poses["tail_2"] = {"rot": (0.0, -roll * 2.4, 0.0)}
        if rig.pose.bones.get("tail_3"):
            poses["tail_3"] = {"rot": (0.0, -roll * 3.0, 0.0)}
        if prefix in ("EL", "MM"):
            poses["trunk_1"] = {"rot": (bob_map[idx] * 1.0, roll * 1.4, 0.0)}
            poses["trunk_2"] = {"rot": (bob_map[idx] * 1.2, roll * 1.8, 0.0)}
            poses["trunk_3"] = {"rot": (bob_map[idx] * 1.5, roll * 2.2, 0.0)}
        key_pose(rig, f, poses, interp='LINEAR')

    set_nla(rig, act)


def build_special_anims():
    # 1. Crab (sideways scuttle!)
    for rig_name, is_walk in [("CB_Rig.001", False), ("CB_Rig_Walk.001", True)]:
        rig = bpy.data.objects.get(rig_name)
        if not rig: continue
        act = clear_rig_anim(rig, "CB_Walk" if is_walk else "CB_Idle")
        if not is_walk:
            for f, y, c_rx, e_rx in [(0, 0.0, 0.0, 0.0), (30, 0.02, 0.12, 0.08), (60, 0.0, 0.0, 0.0), (90, 0.02, -0.06, -0.08), (120, 0.0, 0.0, 0.0)]:
                key_pose(rig, f, {
                    "body": {"loc": (0.0, y, 0.0)},
                    "claw_L": {"rot": (c_rx, 0.0, 0.05)},
                    "claw_R": {"rot": (-c_rx * 0.6, 0.0, -0.05)},
                    "eye_L": {"rot": (e_rx, 0.0, 0.0)},
                    "eye_R": {"rot": (-e_rx, 0.0, 0.0)},
                }, 'BEZIER')
        else:
            # 16f sideways scuttle with alternating tripod legs
            T = 16
            for idx, f in enumerate([0, 4, 8, 12, 16]):
                a = [0.0, 0.35, 0.0, -0.35, 0.0][idx]
                b = [0.0, -0.35, 0.0, 0.35, 0.0][idx]
                x_shift = [0.0, 0.08, 0.0, -0.08, 0.0][idx]
                y_bob = [0.0, 0.04, 0.0, 0.04, 0.0][idx]
                key_pose(rig, f, {
                    "body": {"loc": (x_shift, y_bob, 0.0), "rot": (0.0, 0.0, x_shift * 0.8)},
                    "claw_L": {"rot": (0.15 if idx in (1, 3) else 0.0, 0.0, 0.1)},
                    "claw_R": {"rot": (0.15 if idx in (1, 3) else 0.0, 0.0, -0.1)},
                    "leg1_L": {"rot": (0.0, a, 0.0)},
                    "leg2_L": {"rot": (0.0, b, 0.0)},
                    "leg3_L": {"rot": (0.0, a, 0.0)},
                    "leg1_R": {"rot": (0.0, b, 0.0)},
                    "leg2_R": {"rot": (0.0, a, 0.0)},
                    "leg3_R": {"rot": (0.0, b, 0.0)},
                }, 'LINEAR')
        set_nla(rig, act)

    # 2. Kangaroo (Idle + Hop!)
    for rig_name, is_walk in [("KG_Rig", False), ("KG_Rig_Walk", True)]:
        rig = bpy.data.objects.get(rig_name)
        if not rig: continue
        act = clear_rig_anim(rig, "KG_Walk" if is_walk else "KG_Idle")
        if not is_walk:
            for f, y, hr, ar, er in [(0, 0.0, 0.0, 0.0, 0.0), (30, 0.03, -0.08, 0.08, 0.08), (60, 0.0, 0.0, 0.0, 0.0), (90, 0.03, 0.06, -0.06, -0.08), (120, 0.0, 0.0, 0.0, 0.0)]:
                key_pose(rig, f, {
                    "body": {"loc": (0.0, y, 0.0), "rot": (y * 1.2, 0.0, 0.0)},
                    "head": {"rot": (hr, er, 0.0)},
                    "arm_L": {"rot": (ar, 0.0, 0.0)},
                    "arm_R": {"rot": (ar, 0.0, 0.0)},
                    "ear_L": {"rot": (er, 0.0, 0.0)},
                    "ear_R": {"rot": (-er, 0.0, 0.0)},
                }, 'BEZIER')
        else:
            # 20f Kangaroo Hop: 0=land, 4=crouch, 8=launch, 12=apex, 16=reach, 20=land
            for f, ry, brx, lrx, arx, trx in [
                (0,  0.0,  0.04,  0.10,  0.18, -0.08),
                (4, -0.15, 0.14,  0.22,  0.35, -0.18),
                (8,  0.35,-0.10, -0.22, -0.18,  0.12),
                (12, 0.65, 0.04, -0.26,  0.10,  0.18),
                (16, 0.25, 0.08,  0.18,  0.25,  0.04),
                (20, 0.0,  0.04,  0.10,  0.18, -0.08),
            ]:
                key_pose(rig, f, {
                    "root": {"loc": (0.0, ry, 0.0)},
                    "body": {"rot": (brx, 0.0, 0.0)},
                    "head": {"rot": (-brx * 0.6, 0.0, 0.0)},
                    "leg_L": {"rot": (lrx, 0.0, 0.0)},
                    "leg_R": {"rot": (lrx, 0.0, 0.0)},
                    "arm_L": {"rot": (arx, 0.0, 0.0)},
                    "arm_R": {"rot": (arx, 0.0, 0.0)},
                    "tail": {"rot": (trx, 0.0, 0.0)},
                }, 'BEZIER')
        set_nla(rig, act)

    # 3. Ostrich (Idle + Biped Stride with knee fold!)
    for rig_name, is_walk in [("OS_Rig", False), ("OS_Rig_Walk", True)]:
        rig = bpy.data.objects.get(rig_name)
        if not rig: continue
        act = clear_rig_anim(rig, "OS_Walk" if is_walk else "OS_Idle")
        if not is_walk:
            for f, y, nrx, hrx, hry in [(0,0,0,0,0), (30,0.03,0.08,-0.08,0.12), (60,0,0,0,0), (90,0.03,-0.06,0.06,-0.12), (120,0,0,0,0)]:
                key_pose(rig, f, {
                    "body": {"loc": (0.0, y, 0.0)},
                    "neck": {"rot": (nrx, hry * 0.4, 0.0)},
                    "head": {"rot": (hrx, hry * 0.6, 0.0)},
                    "wing_L": {"rot": (0.0, 0.0, y * 1.5)},
                    "wing_R": {"rot": (0.0, 0.0, -y * 1.5)},
                }, 'BEZIER')
        else:
            # 20f Biped stride: shin_L/R folds backward on swing
            for idx, f in enumerate([0, 3, 5, 8, 10, 13, 15, 18, 20]):
                # leg_L: +rot is forward or backward? Check: leg_L x=[-1,0,0], so -rot swings forward (-Z)
                l_hip = [-0.45, -0.25, 0.0, 0.35, 0.45, 0.2, -0.15, -0.45, -0.45][idx]
                l_knee = [0.05, 0.15, 0.0, 0.15, 0.25, 0.75, 0.85, 0.25, 0.05][idx]
                r_hip = [0.45, 0.2, -0.15, -0.45, -0.45, -0.25, 0.0, 0.35, 0.45][idx]
                r_knee = [0.25, 0.75, 0.85, 0.25, 0.05, 0.15, 0.0, 0.15, 0.25][idx]
                bob = [0.0, -0.06, 0.03, 0.06, 0.0, -0.06, 0.03, 0.06, 0.0][idx]
                key_pose(rig, f, {
                    "root": {"loc": (0.0, bob, 0.0)},
                    "body": {"rot": (bob * 0.5, 0.0, bob * 0.3)},
                    "neck": {"rot": (bob * 1.8, 0.0, 0.0)},
                    "head": {"rot": (-bob * 1.8, 0.0, 0.0)},
                    "leg_L": {"rot": (l_hip, 0.0, 0.0)},
                    "shin_L": {"rot": (l_knee, 0.0, 0.0)},
                    "leg_R": {"rot": (r_hip, 0.0, 0.0)},
                    "shin_R": {"rot": (r_knee, 0.0, 0.0)},
                }, 'LINEAR')
        set_nla(rig, act)

    # 4. Owl (Idle + Hop/Flap)
    for rig_name, is_walk in [("OW_Rig", False), ("OW_Rig_Walk", True)]:
        rig = bpy.data.objects.get(rig_name)
        if not rig: continue
        act = clear_rig_anim(rig, "OW_Walk" if is_walk else "OW_Idle")
        if not is_walk:
            for f, y, hrz, tr in [(0,0,0,0), (30,0.02,0.22,0.08), (60,0,0,0), (90,0.02,-0.22,-0.08), (120,0,0,0)]:
                key_pose(rig, f, {
                    "body": {"loc": (0.0, y, 0.0)},
                    "head": {"rot": (0.0, hrz, tr * 0.5)},
                    "tuft_L": {"rot": (tr, 0.0, 0.0)},
                    "tuft_R": {"rot": (-tr, 0.0, 0.0)},
                }, 'BEZIER')
        else:
            # 18f Owl hop with small wing balance (no 25deg snap!)
            for idx, f in enumerate([0, 4, 9, 14, 18]):
                ry = [0.0, -0.05, 0.22, 0.05, 0.0][idx]
                lrx = [0.0, 0.25, -0.30, 0.15, 0.0][idx]
                wrz = [0.0, 0.12, -0.45, -0.15, 0.0][idx]
                key_pose(rig, f, {
                    "root": {"loc": (0.0, ry, 0.0)},
                    "body": {"rot": (0.12 if idx == 1 else (-0.08 if idx == 2 else 0.0), 0.0, 0.0)},
                    "leg_L": {"rot": (lrx, 0.0, 0.0)},
                    "leg_R": {"rot": (lrx, 0.0, 0.0)},
                    "wing_L": {"rot": (0.0, 0.0, wrz)},
                    "wing_R": {"rot": (0.0, 0.0, -wrz)},
                }, 'BEZIER')
        set_nla(rig, act)

    # 5. Whale (Idle + Smooth Swim — NO root Z snap!)
    for rig_name, is_walk in [("WH_Rig", False), ("WH_Rig_Walk", True)]:
        rig = bpy.data.objects.get(rig_name)
        if not rig: continue
        act = clear_rig_anim(rig, "WH_Walk" if is_walk else "WH_Idle")
        if not is_walk:
            for f, y, fl, fn in [(0,0,0,0), (30,0.08,0.12,0.10), (60,0,0,0), (90,-0.06,-0.12,-0.10), (120,0,0,0)]:
                key_pose(rig, f, {
                    "root": {"loc": (0.0, y, 0.0)},
                    "tail_1": {"rot": (fl * 0.5, 0.0, 0.0)},
                    "fluke": {"rot": (fl, 0.0, 0.0)},
                    "fin_L": {"rot": (0.0, 0.0, fn)},
                    "fin_R": {"rot": (0.0, 0.0, -fn)},
                }, 'BEZIER')
        else:
            # 24f smooth swim wave
            for idx, f in enumerate([0, 6, 12, 18, 24]):
                ry = [0.0, 0.14, 0.0, -0.14, 0.0][idx]
                brx = [0.0, -0.10, 0.0, 0.10, 0.0][idx]
                trx = [0.15, 0.0, -0.15, 0.0, 0.15][idx]
                flx = [0.25, 0.10, -0.25, -0.10, 0.25][idx]
                fnz = [0.0, 0.22, 0.0, -0.22, 0.0][idx]
                key_pose(rig, f, {
                    "root": {"loc": (0.0, ry, 0.0)},
                    "body": {"rot": (brx, 0.0, 0.0)},
                    "head": {"rot": (-brx * 0.4, 0.0, 0.0)},
                    "tail_1": {"rot": (trx, 0.0, 0.0)},
                    "fluke": {"rot": (flx, 0.0, 0.0)},
                    "fin_L": {"rot": (0.0, 0.0, fnz)},
                    "fin_R": {"rot": (0.0, 0.0, -fnz)},
                }, 'BEZIER')
        set_nla(rig, act)


def run():
    for cname, prefix, walk_T, stride_frac in QUAD_TRACES:
        col = bpy.data.collections.get(cname)
        if not col: continue
        rigs = sorted([o for o in col.objects if o.type == 'ARMATURE'], key=lambda o: len(o.name))
        if len(rigs) >= 1:
            build_quad_idle(rigs[0], prefix, f"{prefix}_Idle")
        if len(rigs) >= 2:
            build_quad_walk(rigs[1], prefix, f"{prefix}_Walk", walk_T, stride_frac)
    build_special_anims()

    # Verify zero jumps > 20 deg or > 0.25m across frames 0..40
    scene = bpy.context.scene
    orig = scene.frame_current
    traces = [t[0] for t in QUAD_TRACES] + ["Crab_Trace", "Kangaroo_Trace", "Ostrich_Trace", "Owl_Trace", "Whale_Trace"]
    issues = []
    for cname in traces:
        col = bpy.data.collections.get(cname)
        if not col: continue
        for rig in [o for o in col.objects if o.type == 'ARMATURE']:
            prev = {}
            for f in range(0, 41):
                scene.frame_set(f)
                bpy.context.view_layer.update()
                for pb in rig.pose.bones:
                    q = pb.matrix.to_quaternion()
                    loc = pb.matrix.translation.copy()
                    if pb.name in prev:
                        pq, ploc = prev[pb.name]
                        if q.dot(pq) < 0: q = -q
                        ang = math.degrees(pq.rotation_difference(q).angle)
                        dloc = (loc - ploc).length
                        if ang > 20.0 or dloc > 0.25:
                            issues.append((rig.name, f, pb.name, round(ang,1), round(dloc,3)))
                    prev[pb.name] = (q, loc)
    scene.frame_set(orig)
    print(f"Animation repair complete. Remaining jumps >20deg or >0.25m: {len(issues)}")
    for it in issues[:10]:
        print("  ISSUE:", it)
    bpy.ops.wm.save_mainfile()
    print("Saved brainrot_study.blend")


run()
