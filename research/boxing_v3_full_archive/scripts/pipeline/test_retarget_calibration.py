import os, glob, math
import numpy as np
from PIL import Image, ImageDraw

BASE = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\mocap"
OUT_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\preview"
os.makedirs(OUT_DIR, exist_ok=True)

def rot_axis(axis, deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    if axis == "X": return np.array([[1,0,0],[0,c,-s],[0,s,c]], dtype=np.float64)
    if axis == "Y": return np.array([[c,0,s],[0,1,0],[-s,0,c]], dtype=np.float64)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]], dtype=np.float64)

def norm(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-8 else np.array([0.0, 1.0, 0.0])

def parse_bvh(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        lines = [l.strip() for l in f if l.strip()]
    joints, stack, i = [], [], 0
    while i < len(lines):
        toks = lines[i].split(); cmd = toks[0]
        if cmd in ("ROOT", "JOINT"):
            parent = stack[-1] if stack else -1
            joints.append({"name": toks[1], "parent": parent, "offset": np.zeros(3), "channels": [], "end_offset": None})
            stack.append(len(joints) - 1)
        elif cmd == "End": stack.append(-2)
        elif cmd == "OFFSET":
            off = np.array([float(toks[1]), float(toks[2]), float(toks[3])], dtype=np.float64)
            if stack[-1] == -2:
                for p in reversed(stack[:-1]):
                    if p >= 0: joints[p]["end_offset"] = off; break
            else: joints[stack[-1]]["offset"] = off
        elif cmd == "CHANNELS":
            n = int(toks[1]); joints[stack[-1]]["channels"] = toks[2:2+n]
        elif cmd == "}": stack.pop()
        elif cmd == "MOTION": i += 1; break
        i += 1
    n_frames = int(lines[i].split(":")[1].strip()); i += 1
    ft = float(lines[i].split(":")[1].strip()); i += 1
    data = [[float(x) for x in lines[i+k].split()] for k in range(n_frames) if i+k < len(lines)]
    return joints, np.array(data, dtype=np.float64), ft

def compute_fk(joints, frames):
    nF, nJ = len(frames), len(joints)
    pos = np.zeros((nF, nJ, 3), dtype=np.float64)
    rot = np.zeros((nF, nJ, 3, 3), dtype=np.float64)
    ch_slices, col = [], 0
    for j in joints:
        ch_slices.append((col, j["channels"])); col += len(j["channels"])
    for f in range(nF):
        row = frames[f]
        for j_idx, j in enumerate(joints):
            c0, chs = ch_slices[j_idx]
            R_local = np.eye(3); pos_v = np.zeros(3); has_pos = False
            for k, ch in enumerate(chs):
                val = row[c0 + k]
                if ch == "Xposition": pos_v[0] = val; has_pos = True
                elif ch == "Yposition": pos_v[1] = val; has_pos = True
                elif ch == "Zposition": pos_v[2] = val; has_pos = True
                elif ch == "Xrotation": R_local = R_local @ rot_axis("X", val)
                elif ch == "Yrotation": R_local = R_local @ rot_axis("Y", val)
                elif ch == "Zrotation": R_local = R_local @ rot_axis("Z", val)
            par = j["parent"]
            if par < 0:
                pos[f, j_idx] = pos_v if has_pos else j["offset"]
                rot[f, j_idx] = R_local
            else:
                off = pos_v if has_pos else j["offset"]
                pos[f, j_idx] = pos[f, par] + rot[f, par] @ off
                rot[f, j_idx] = rot[f, par] @ R_local
    return pos, rot

def jmap(joints):
    return {j["name"]: i for i, j in enumerate(joints)}

# Exact Place1 R15 Rig geometry (verified directly from CreateHumanoidModelFromDescription)
R15_JOINTS = {
    "LowerTorso":    ("HumanoidRootPart", np.array([ 0.0000, -1.0000, 0]), np.array([ 0.0000, -0.2002, 0])),
    "UpperTorso":    ("LowerTorso",       np.array([ 0.0000,  0.2003, 0]), np.array([ 0.0000, -0.8490, 0])),
    "Head":          ("UpperTorso",       np.array([ 0.0000,  0.8490, 0]), np.array([ 0.0000, -0.5758, 0])),
    "RightUpperArm": ("UpperTorso",       np.array([ 0.9716,  0.5975, 0]), np.array([-0.5005,  0.4189, 0])),
    "RightLowerArm": ("RightUpperArm",    np.array([ 0.0000, -0.3550, 0]), np.array([ 0.0000,  0.2747, 0])),
    "RightHand":     ("RightLowerArm",    np.array([ 0.0000, -0.5322, 0]), np.array([ 0.0000,  0.1316, 0])),
    "LeftUpperArm":  ("UpperTorso",       np.array([-0.9716,  0.5975, 0]), np.array([ 0.5005,  0.4189, 0])),
    "LeftLowerArm":  ("LeftUpperArm",     np.array([ 0.0005, -0.3549, 0]), np.array([ 0.0005,  0.2748, 0])),
    "LeftHand":      ("LeftLowerArm",     np.array([ 0.0005, -0.5322, 0]), np.array([ 0.0005,  0.1316, 0])),
    "RightUpperLeg": ("LowerTorso",       np.array([ 0.4979, -0.2002, 0]), np.array([ 0.0000,  0.4714, 0])),
    "RightLowerLeg": ("RightUpperLeg",    np.array([ 0.0000, -0.4492, 0]), np.array([ 0.0000,  0.4134, 0])),
    "RightFoot":     ("RightLowerLeg",    np.array([ 0.0000, -0.5965, 0]), np.array([ 0.0000,  0.1060, 0])),
    "LeftUpperLeg":  ("LowerTorso",       np.array([-0.4979, -0.2002, 0]), np.array([ 0.0000,  0.4714, 0])),
    "LeftLowerLeg":  ("LeftUpperLeg",     np.array([ 0.0000, -0.4493, 0]), np.array([ 0.0000,  0.4132, 0])),
    "LeftFoot":      ("LeftLowerLeg",     np.array([ 0.0000, -0.5965, 0]), np.array([ 0.0000,  0.1060, 0])),
}
R15_SIZES = {
    "LowerTorso": np.array([1.94, 0.40, 1.00]),
    "UpperTorso": np.array([1.94, 1.70, 1.00]),
    "Head":       np.array([1.16, 1.18, 1.16]),
    "RightUpperArm": np.array([1.00, 1.19, 1.00]),
    "RightLowerArm": np.array([1.00, 1.06, 1.00]),
    "RightHand":     np.array([1.00, 0.30, 1.00]),
    "LeftUpperArm":  np.array([1.00, 1.19, 1.00]),
    "LeftLowerArm":  np.array([1.00, 1.06, 1.00]),
    "LeftHand":      np.array([1.00, 0.30, 1.00]),
    "RightUpperLeg": np.array([1.00, 1.38, 1.00]),
    "RightLowerLeg": np.array([1.00, 1.24, 1.00]),
    "RightFoot":     np.array([1.00, 0.31, 1.00]),
    "LeftUpperLeg":  np.array([1.00, 1.38, 1.00]),
    "LeftLowerLeg":  np.array([1.00, 1.24, 1.00]),
    "LeftFoot":      np.array([1.00, 0.31, 1.00]),
}
R15_ORDER = [
    "LowerTorso", "UpperTorso", "Head",
    "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
    "RightUpperLeg", "RightLowerLeg", "RightFoot",
]

# Calibrate ACCAD Male2 canonical I-pose from D1_StandToReady (frame 0 = neutral standing, frame 80 = bent arms/knees)
def calibrate_accad_male2():
    p_d1 = glob.glob(os.path.join(BASE, "accad", "**", "Male2_D1_StandToReady.bvh"), recursive=True)[0]
    js, fr, ft = parse_bvh(p_d1)
    pos, rot = compute_fk(js, fr)
    jm = jmap(js)

    def make_basis_lu(left_hint, up_vec):
        u = norm(up_vec)
        l = norm(left_hint - np.dot(left_hint, u) * u)
        f = norm(np.cross(l, u))
        return np.column_stack([l, u, f]) # cols: [+X=Left, +Y=Up, +Z=Fwd]

    G_ipose = {}
    # Frame 0: standing neutral -> Torso, Head, Feet
    f0 = 0
    left_hip0 = norm(pos[f0, jm["LeftUpLeg"]] - pos[f0, jm["RightUpLeg"]])
    left_sho0 = norm(pos[f0, jm["LeftArm"]] - pos[f0, jm["RightArm"]])

    F_hips = make_basis_lu(left_hip0, pos[f0, jm["Spine"]] - pos[f0, jm["Hips"]])
    G_ipose["Hips"] = F_hips.T @ rot[f0, jm["Hips"]]

    F_sp1 = make_basis_lu(left_sho0, pos[f0, jm["Neck"]] - pos[f0, jm["Spine1"]])
    G_ipose["Spine1"] = F_sp1.T @ rot[f0, jm["Spine1"]]

    head_end0 = pos[f0, jm["Head"]] + rot[f0, jm["Head"]] @ js[jm["Head"]]["end_offset"]
    F_head = make_basis_lu(left_sho0, head_end0 - pos[f0, jm["Head"]])
    G_ipose["Head"] = F_head.T @ rot[f0, jm["Head"]]

    # Feet at frame 0 (flat on ground): up=(0,1,0), fwd=toe-foot projected horizontal
    for foot_n, toe_n in [("LeftFoot", "LeftToeBase"), ("RightFoot", "RightToeBase")]:
        fwd = pos[f0, jm[toe_n]] - pos[f0, jm[foot_n]]
        fwd[1] = 0
        fwd = norm(fwd)
        up = np.array([0.0, 1.0, 0.0])
        left = norm(np.cross(up, fwd)) # Y x Z = +X_left!
        F_ft = np.column_stack([left, up, fwd])
        G_ipose[foot_n] = F_ft.T @ rot[f0, jm[foot_n]]

    # Arms & Legs calibrated from Frame 80 (elbows & knees clearly bent so exact hinge plane is unambiguous!)
    f1 = 80
    for arm_n, fore_n, hand_n in [("LeftArm", "LeftForeArm", "LeftHand"), ("RightArm", "RightForeArm", "RightHand")]:
        u = norm(pos[f1, jm[fore_n]] - pos[f1, jm[arm_n]])      # shoulder -> elbow (-Y)
        v = norm(pos[f1, jm[hand_n]] - pos[f1, jm[fore_n]])     # elbow -> wrist (-Y)
        # Elbow folds forward (+Z): u=(-Y), v=(+Z) => v x u = +X_left!
        left_hinge = norm(np.cross(v, u))
        F_ua = make_basis_lu(left_hinge, -u)
        F_la = make_basis_lu(left_hinge, -v)
        G_ipose[arm_n] = F_ua.T @ rot[f1, jm[arm_n]]
        G_ipose[fore_n] = F_la.T @ rot[f1, jm[fore_n]]
        hand_end1 = pos[f1, jm[hand_n]] + rot[f1, jm[hand_n]] @ js[jm[hand_n]]["end_offset"]
        w = norm(hand_end1 - pos[f1, jm[hand_n]])
        F_ha = make_basis_lu(left_hinge, -w)
        G_ipose[hand_n] = F_ha.T @ rot[f1, jm[hand_n]]

    for ul_n, ll_n, ft_n in [("LeftUpLeg", "LeftLeg", "LeftFoot"), ("RightUpLeg", "RightLeg", "RightFoot")]:
        u = norm(pos[f1, jm[ll_n]] - pos[f1, jm[ul_n]]) # hip -> knee (-Y)
        v = norm(pos[f1, jm[ft_n]] - pos[f1, jm[ll_n]]) # knee -> ankle (-Y)
        # Knee folds backward (-Z): u=(0,-1,+0.3), v=(0,-1,-0.3) => u x v = +X_left!
        left_knee = norm(np.cross(u, v))
        F_ul = make_basis_lu(left_knee, -u)
        F_ll = make_basis_lu(left_knee, -v)
        G_ipose[ul_n] = F_ul.T @ rot[f1, jm[ul_n]]
        G_ipose[ll_n] = F_ll.T @ rot[f1, jm[ll_n]]

    # Leg length in cm (hip -> foot) for exact Roblox scaling
    bvh_leg_len = np.linalg.norm(pos[f0, jm["LeftLeg"]] - pos[f0, jm["LeftUpLeg"]]) + \
                  np.linalg.norm(pos[f0, jm["LeftFoot"]] - pos[f0, jm["LeftLeg"]])
    bvh_hip_rest_y = pos[f0, jm["Hips"], 1]
    return G_ipose, bvh_leg_len, bvh_hip_rest_y

ACCAD_MAP = {
    "LowerTorso": "Hips", "UpperTorso": "Spine1", "Head": "Head",
    "LeftUpperArm": "LeftArm", "LeftLowerArm": "LeftForeArm", "LeftHand": "LeftHand",
    "RightUpperArm": "RightArm", "RightLowerArm": "RightForeArm", "RightHand": "RightHand",
    "LeftUpperLeg": "LeftUpLeg", "LeftLowerLeg": "LeftLeg", "LeftFoot": "LeftFoot",
    "RightUpperLeg": "RightUpLeg", "RightLowerLeg": "RightLeg", "RightFoot": "RightFoot",
}
MIRROR_SWAP = {
    "LowerTorso": "LowerTorso", "UpperTorso": "UpperTorso", "Head": "Head",
    "LeftUpperArm": "RightUpperArm", "LeftLowerArm": "RightLowerArm", "LeftHand": "RightHand",
    "RightUpperArm": "LeftUpperArm", "RightLowerArm": "LeftLowerArm", "RightHand": "LeftHand",
    "LeftUpperLeg": "RightUpperLeg", "LeftLowerLeg": "RightLowerLeg", "LeftFoot": "RightFoot",
    "RightUpperLeg": "LeftUpperLeg", "RightLowerLeg": "LeftLowerLeg", "RightFoot": "LeftFoot",
}

def retarget_accad(path, G_ipose, bvh_leg_len, bvh_hip_rest_y, mirror_to_orthodox=True):
    js, fr, ft = parse_bvh(path)
    pos, rot = compute_fk(js, fr)
    jm = jmap(js)
    nF = len(fr)

    # Compute facing yaw at frame 0 (using hips right->left and toe vector) so character faces Roblox -Z!
    # In BVH (+X=Left, +Y=Up, +Z=Fwd), facing Roblox -Z needs B = diag(-1, 1, -1) if actor faces +Z.
    # Auto-align actor's median stance forward (from feet & hips) to +Z before applying B!
    lh0 = pos[0, jm["LeftUpLeg"]] - pos[0, jm["RightUpLeg"]]
    lh0[1] = 0; lh0 = norm(lh0)
    # Also use average toe direction across first 5 frames for fight facing direction!
    toe_l = pos[0, jm["LeftToeBase"]] - pos[0, jm["LeftFoot"]]
    toe_r = pos[0, jm["RightToeBase"]] - pos[0, jm["RightFoot"]]
    # Fighter's opponent-facing direction: line from rear foot to lead foot + average hip/toe forward
    fwd_raw = norm(np.array([lh0[2], 0.0, -lh0[0]])) # lh0 x +Y? check: (+1,0,0) x (0,1,0) = (0,0,+1) -> (lh0_y*0 - lh0_z*1? wait)
    # Exact: cross(lh0, [0,1,0]) = (-lh0[2], 0, lh0[0])! Check: lh0=(1,0,0) -> (0,0,1)!
    fwd_hip = norm(np.array([-lh0[2], 0.0, lh0[0]]))
    # Actor stands bladed ~30 deg in boxing stance; compute forward from lead-foot direction in fighting clips!
    f_l = pos[0, jm["LeftFoot"]] - pos[0, jm["Hips"]]
    f_r = pos[0, jm["RightFoot"]] - pos[0, jm["Hips"]]
    lead_dir = f_r - f_l if np.dot(f_r - f_l, fwd_hip) > 0 else f_l - f_r
    lead_dir[1] = 0
    if np.linalg.norm(lead_dir) > 5.0:
        # In boxing stance, opponent is ~15 deg inside lead-foot line, blended with hip normal
        fight_fwd = norm(0.65 * norm(lead_dir) + 0.35 * fwd_hip)
    else:
        fight_fwd = fwd_hip

    # Rotate BVH world around Y so fight_fwd maps to Roblox -Z = (0, 0, -1)!
    # Vector (fx, 0, fz) -> (0, 0, -1): yaw = atan2(fx, -fz)? Let's build exact orthonormal B_align!
    up_w = np.array([0.0, 1.0, 0.0])
    z_rblx_in_bvh = -fight_fwd # maps to Roblox +Z (backward)
    x_rblx_in_bvh = norm(np.cross(up_w, z_rblx_in_bvh)) # maps to Roblox +X (character right!)
    B = np.vstack([x_rblx_in_bvh, up_w, z_rblx_in_bvh]) # 3x3 proper rotation: v_rblx = B @ v_bvh

    # Mirror matrix across YZ plane (flips X: Southpaw -> Orthodox)
    M = np.diag([-1.0, 1.0, 1.0])
    scale = 1.9305 / bvh_leg_len # R15 thigh+shin = 0.9206 + 1.0099 = 1.9305

    # Compute Roblox world deltas Delta[f][part] and local Pose rotations
    out_poses = []
    hip_xz0 = (B @ pos[0, jm["Hips"]])[[0, 2]]
    if mirror_to_orthodox:
        hip_xz0[0] = -hip_xz0[0]

    for f in range(nF):
        deltas = {}
        for r15_p, bvh_n in ACCAD_MAP.items():
            # World rotation delta in BVH space: G(f) @ G_ipose^-1
            d_bvh = rot[f, jm[bvh_n]] @ G_ipose[bvh_n].T
            d_rblx = B @ d_bvh @ B.T
            if mirror_to_orthodox:
                # Mirror rotation R -> M @ R @ M (preserves det=+1!) and swap Left<->Right part!
                deltas[MIRROR_SWAP[r15_p]] = M @ d_rblx @ M
            else:
                deltas[r15_p] = d_rblx

        # Local Motor6D.Transform rotations
        local_R = {}
        for p in R15_ORDER:
            par = R15_JOINTS[p][0]
            if par == "HumanoidRootPart":
                local_R[p] = deltas[p]
            else:
                local_R[p] = deltas[par].T @ deltas[p]

        # Root offset (vertical Y relative to rest + subtle horizontal shift)
        hp = B @ pos[f, jm["Hips"]]
        if mirror_to_orthodox:
            hp[0] = -hp[0]
        hip_y_off = (hp[1] - bvh_hip_rest_y) * scale
        hip_xz_off = (hp[[0, 2]] - hip_xz0) * scale

        # Forward kinematics on exact R15 rig to ground lowest foot strictly on -3.1924!
        wp = {"HumanoidRootPart": (np.zeros(3), np.eye(3))}
        lt_pos_raw = np.array([hip_xz_off[0], hip_y_off, hip_xz_off[1]])
        for p in R15_ORDER:
            par, c0, c1 = R15_JOINTS[p]
            p_pos, p_rot = wp[par]
            t_pos = lt_pos_raw if p == "LowerTorso" else np.zeros(3)
            t_rot = local_R[p]
            child_rot = p_rot @ t_rot
            child_pos = p_pos + p_rot @ (c0 + t_pos) - child_rot @ c1
            wp[p] = (child_pos, child_rot)

        # Ground clamp: lowest foot sole corner onto -3.1924
        min_sole = 1e9
        for fn in ("LeftFoot", "RightFoot"):
            fp, fr_m = wp[fn]
            sz = R15_SIZES[fn] * 0.5
            for sx in (-sz[0], sz[0]):
                for szz in (-sz[2], sz[2]):
                    y = (fp + fr_m @ np.array([sx, -sz[1], szz]))[1]
                    if y < min_sole: min_sole = y
        lift = -3.1924 - min_sole
        lt_pos = lt_pos_raw + np.array([0.0, lift, 0.0])
        for p in R15_ORDER:
            wp[p] = (wp[p][0] + np.array([0.0, lift, 0.0]), wp[p][1])
        out_poses.append((lt_pos, local_R, wp))
    return out_poses, ft

# Simple 3D orthographic/perspective shaded R15 blocky renderer in Pillow for instant visual verification!
def render_contact_sheet(title, frames_wp, labels, out_path):
    W, H = 260, 280
    cols = len(frames_wp)
    img = Image.new("RGB", (W * cols, H * 2 + 30), (240, 238, 232))
    draw = ImageDraw.Draw(img)
    draw.text((10, 6), title, fill=(30, 30, 35))

    PART_COLS = {
        "Head": (228, 190, 152), "UpperTorso": (218, 178, 140), "LowerTorso": (40, 42, 52),
        "LeftUpperArm": (222, 182, 144), "LeftLowerArm": (215, 174, 136), "LeftHand": (150, 28, 32),
        "RightUpperArm": (222, 182, 144), "RightLowerArm": (215, 174, 136), "RightHand": (150, 28, 32),
        "LeftUpperLeg": (34, 38, 50), "LeftLowerLeg": (30, 34, 46), "LeftFoot": (22, 24, 30),
        "RightUpperLeg": (34, 38, 50), "RightLowerLeg": (30, 34, 46), "RightFoot": (22, 24, 30),
    }

    views = [
        ("Front 3/4", np.array([4.2, 1.0, -7.2]), np.array([0.0, -0.8, 0.0])),
        ("Side Profile", np.array([7.8, 0.6, -1.0]), np.array([0.0, -0.8, 0.0])),
    ]

    for v_idx, (vname, cam_pos, cam_tgt) in enumerate(views):
        fwd = norm(cam_tgt - cam_pos)
        right = norm(np.cross(fwd, np.array([0.0, 1.0, 0.0])))
        up = np.cross(right, fwd)
        y_off = 30 + v_idx * H

        for c_idx, wp in enumerate(frames_wp):
            x_off = c_idx * W
            # Draw floor grid line at y=-3.1924
            def proj(pt):
                d = pt - cam_pos
                z = np.dot(d, fwd)
                if z < 0.2: z = 0.2
                u = np.dot(d, right) / z * 340.0 + x_off + W * 0.5
                v = -np.dot(d, up) / z * 340.0 + y_off + H * 0.55
                return (u, v, z)

            # Ground horizon cross
            p1, p2 = proj(np.array([-2.2, -3.1924, 0])), proj(np.array([2.2, -3.1924, 0]))
            p3, p4 = proj(np.array([0, -3.1924, -2.2])), proj(np.array([0, -3.1924, 2.2]))
            draw.line([p1[:2], p2[:2]], fill=(180, 178, 172), width=2)
            draw.line([p3[:2], p4[:2]], fill=(180, 178, 172), width=2)

            # Collect faces of all 15 R15 boxes for painter's depth sort
            faces = []
            light = norm(np.array([0.4, 0.8, -0.5]))
            for p_name in R15_ORDER:
                cp, cr = wp[p_name]
                sz = R15_SIZES[p_name] * 0.5
                if p_name in ("LeftHand", "RightHand"):
                    sz = np.array([0.46, 0.44, 0.50]) # visual boxing glove proxy
                corners = []
                for sx in (-1, 1):
                    for sy in (-1, 1):
                        for szz in (-1, 1):
                            corners.append(cp + cr @ (np.array([sx, sy, szz]) * sz))
                # 6 box faces (indices into corners)
                quads = [
                    (0,1,3,2, np.array([-1,0,0])), (4,6,7,5, np.array([1,0,0])),
                    (0,4,5,1, np.array([0,-1,0])), (2,3,7,6, np.array([0,1,0])),
                    (0,2,6,4, np.array([0,0,-1])), (1,5,7,3, np.array([0,0,1])),
                ]
                base_c = np.array(PART_COLS[p_name], dtype=np.float64)
                for a,b,c,d, loc_n in quads:
                    wn = cr @ loc_n
                    center = (corners[a]+corners[b]+corners[c]+corners[d]) * 0.25
                    if np.dot(wn, cam_pos - center) <= 0:
                        continue
                    pts = [proj(corners[k]) for k in (a,b,c,d)]
                    depth = sum(pt[2] for pt in pts) * 0.25
                    shade = 0.55 + 0.45 * max(0.0, float(np.dot(wn, light)))
                    col = tuple(int(min(255, max(0, x * shade))) for x in base_c)
                    faces.append((depth, [pt[:2] for pt in pts], col))
            faces.sort(key=lambda x: -x[0])
            for _, poly, col in faces:
                draw.polygon(poly, fill=col, outline=(35, 35, 42))

            draw.rectangle([x_off, y_off, x_off+W-1, y_off+H-1], outline=(195, 192, 186))
            if v_idx == 0:
                draw.text((x_off + 8, y_off + 6), labels[c_idx], fill=(25, 25, 30))
            else:
                draw.text((x_off + 8, y_off + 6), f"{vname}", fill=(100, 100, 108))

    img.save(out_path)
    print(f"Saved contact sheet: {out_path}")

G_ipose, leg_len, hip_y = calibrate_accad_male2()
print(f"Calibrated ACCAD Male2: bvh_leg_len={leg_len:.2f}cm, hip_rest_y={hip_y:.2f}cm")

# Test 4 diverse real human clips -> Orthodox R15!
tests = [
    ("Male2_E2_JabRight.bvh", True, "Jab (from E2 mirrored)", [12, 19, 22, 24, 27, 34]),
    ("Male2_E4_CrossRight.bvh", False, "Cross (from E4 native Ortho)", [10, 15, 19, 23, 28, 38]),
    ("Male2_E6_HookRight.bvh", True, "LeadHook (from E6 mirrored)", [18, 25, 30, 34, 40, 48]),
    ("Male2_E7_UppercutLeft.bvh", True, "RearUppercut (from E7 mirrored)", [12, 18, 23, 27, 33, 42]),
]
for fn, mir, title, f_list in tests:
    p = glob.glob(os.path.join(BASE, "accad", "**", fn), recursive=True)[0]
    poses, ft = retarget_accad(p, G_ipose, leg_len, hip_y, mirror_to_orthodox=mir)
    wps = [poses[min(f, len(poses)-1)][2] for f in f_list]
    lbs = [f"f{f} ({f*ft:.2f}s)" for f in f_list]
    out_p = os.path.join(OUT_DIR, fn.replace(".bvh", "_sheet.png"))
    render_contact_sheet(title, wps, lbs, out_p)
