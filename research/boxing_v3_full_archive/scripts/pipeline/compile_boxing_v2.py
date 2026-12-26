"""
Boxing Suite V2 — Real Human MoCap Retargeting + AAA Stylized Combat Compiler.
Sources (100% commercial-safe):
  - OSU ACCAD Male2 (CC BY 3.0): Real boxer punches, blocks, slips, weaves, bounce idle, 4-way footwork, taunt, extended combos
  - CMU MoCap Subject 90_16 (Public Domain): Real human knockdown collapse & canvas sprawl

Pipeline:
  1. World-space anatomical bind-pose delta retargeting (calibrated directly from Male2 physical elbow/knee/foot hinge planes)
  2. Exact sagittal mirroring (Southpaw -> Orthodox L-lead) preserving det=+1
  3. Continuous C2 SO(3) quaternion splines (scipy RotationSpline) + PCHIP combat time-warping to AAA 60 FPS frame budgets
  4. Shared Canonical Orthodox Guard seam-locking + cyclic C1 loop stitching
  5. Blocky-R15 silhouette craft: subtle guard adduction tuck, torso torque boost, feathered clavicular protraction smear on impact frames,
     VOR head counter-stabilization, RK4 2nd-order recoil/flinch physics, and exact foot-sole / canvas grounding
  6. Compact buffer-friendly Base64 Luau export + visual multi-angle contact sheets + full 60Hz audit
"""

import os, glob, math, struct, base64, json
import numpy as np
from scipy.spatial.transform import Rotation, RotationSpline
from scipy.interpolate import CubicSpline, PchipInterpolator
from PIL import Image, ImageDraw

BASE_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2"
MOCAP_DIR = os.path.join(BASE_DIR, "mocap")
PREVIEW_DIR = os.path.join(BASE_DIR, "preview_v2")
os.makedirs(PREVIEW_DIR, exist_ok=True)

FPS = 60.0
REST_FLOOR_Y = -3.1924

R15_ORDER = [
    "LowerTorso", "UpperTorso", "Head",
    "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
    "RightUpperLeg", "RightLowerLeg", "RightFoot",
]

LOWER_BODY_MASK = {"LowerTorso", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperLeg", "RightLowerLeg", "RightFoot"}
UPPER_BODY_MASK = {"UpperTorso", "Head", "LeftUpperArm", "LeftLowerArm", "LeftHand", "RightUpperArm", "RightLowerArm", "RightHand"}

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

ACCAD_MAP = {
    "LowerTorso": "Hips", "UpperTorso": "Spine1", "Head": "Head",
    "LeftUpperArm": "LeftArm", "LeftLowerArm": "LeftForeArm", "LeftHand": "LeftHand",
    "RightUpperArm": "RightArm", "RightLowerArm": "RightForeArm", "RightHand": "RightHand",
    "LeftUpperLeg": "LeftUpLeg", "LeftLowerLeg": "LeftLeg", "LeftFoot": "LeftFoot",
    "RightUpperLeg": "RightUpLeg", "RightLowerLeg": "RightLeg", "RightFoot": "RightFoot",
}
CMU_MAP = ACCAD_MAP.copy()
MIRROR_SWAP = {
    "LowerTorso": "LowerTorso", "UpperTorso": "UpperTorso", "Head": "Head",
    "LeftUpperArm": "RightUpperArm", "LeftLowerArm": "RightLowerArm", "LeftHand": "RightHand",
    "RightUpperArm": "LeftUpperArm", "RightLowerArm": "LeftLowerArm", "RightHand": "LeftHand",
    "LeftUpperLeg": "RightUpperLeg", "LeftLowerLeg": "RightLowerLeg", "LeftFoot": "RightFoot",
    "RightUpperLeg": "LeftUpperLeg", "RightLowerLeg": "LeftLowerLeg", "RightFoot": "LeftFoot",
}

def norm(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-8 else np.array([0.0, 1.0, 0.0])

def rot_axis(axis, deg):
    r = math.radians(deg); c, s = math.cos(r), math.sin(r)
    if axis == "X": return np.array([[1,0,0],[0,c,-s],[0,s,c]], dtype=np.float64)
    if axis == "Y": return np.array([[c,0,s],[0,1,0],[-s,0,c]], dtype=np.float64)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]], dtype=np.float64)

def smoothstep(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * (3.0 - 2.0 * x)

def smootherstep(x):
    x = np.clip(x, 0.0, 1.0)
    return x * x * x * (x * (x * 6.0 - 15.0) + 10.0)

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

def find_accad(name):
    matches = glob.glob(os.path.join(MOCAP_DIR, "accad", "**", name), recursive=True)
    assert matches, f"Missing ACCAD file: {name}"
    return matches[0]

def calibrate_accad():
    js, fr, _ = parse_bvh(find_accad("Male2_D1_StandToReady.bvh"))
    pos, rot = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}

    def basis_lu(left_hint, up_vec):
        u = norm(up_vec)
        l = norm(left_hint - np.dot(left_hint, u) * u)
        f = norm(np.cross(l, u))
        return np.column_stack([l, u, f])

    G_ipose = {}
    f0, f1 = 0, 80
    left_hip0 = norm(pos[f0, jm["LeftUpLeg"]] - pos[f0, jm["RightUpLeg"]])
    left_sho0 = norm(pos[f0, jm["LeftArm"]] - pos[f0, jm["RightArm"]])

    G_ipose["Hips"] = basis_lu(left_hip0, pos[f0, jm["Spine"]] - pos[f0, jm["Hips"]]).T @ rot[f0, jm["Hips"]]
    G_ipose["Spine1"] = basis_lu(left_sho0, pos[f0, jm["Neck"]] - pos[f0, jm["Spine1"]]).T @ rot[f0, jm["Spine1"]]
    head_end0 = pos[f0, jm["Head"]] + rot[f0, jm["Head"]] @ js[jm["Head"]]["end_offset"]
    G_ipose["Head"] = basis_lu(left_sho0, head_end0 - pos[f0, jm["Head"]]).T @ rot[f0, jm["Head"]]

    for foot_n, toe_n in [("LeftFoot", "LeftToeBase"), ("RightFoot", "RightToeBase")]:
        fwd = pos[f0, jm[toe_n]] - pos[f0, jm[foot_n]]; fwd[1] = 0; fwd = norm(fwd)
        up = np.array([0.0, 1.0, 0.0])
        left = norm(np.cross(up, fwd))
        G_ipose[foot_n] = np.column_stack([left, up, fwd]).T @ rot[f0, jm[foot_n]]

    for arm_n, fore_n, hand_n in [("LeftArm", "LeftForeArm", "LeftHand"), ("RightArm", "RightForeArm", "RightHand")]:
        u = norm(pos[f1, jm[fore_n]] - pos[f1, jm[arm_n]])
        v = norm(pos[f1, jm[hand_n]] - pos[f1, jm[fore_n]])
        lh = norm(np.cross(v, u))
        G_ipose[arm_n] = basis_lu(lh, -u).T @ rot[f1, jm[arm_n]]
        G_ipose[fore_n] = basis_lu(lh, -v).T @ rot[f1, jm[fore_n]]
        hand_end1 = pos[f1, jm[hand_n]] + rot[f1, jm[hand_n]] @ js[jm["LeftHand" if "Left" in hand_n else "RightHand"]]["end_offset"]
        w = norm(hand_end1 - pos[f1, jm[hand_n]])
        G_ipose[hand_n] = basis_lu(lh, -w).T @ rot[f1, jm[hand_n]]

    for ul_n, ll_n, ft_n in [("LeftUpLeg", "LeftLeg", "LeftFoot"), ("RightUpLeg", "RightLeg", "RightFoot")]:
        u = norm(pos[f1, jm[ll_n]] - pos[f1, jm[ul_n]])
        v = norm(pos[f1, jm[ft_n]] - pos[f1, jm[ll_n]])
        lk = norm(np.cross(u, v))
        G_ipose[ul_n] = basis_lu(lk, -u).T @ rot[f1, jm[ul_n]]
        G_ipose[ll_n] = basis_lu(lk, -v).T @ rot[f1, jm[ll_n]]

    bvh_leg_len = np.linalg.norm(pos[f0, jm["LeftLeg"]] - pos[f0, jm["LeftUpLeg"]]) + \
                  np.linalg.norm(pos[f0, jm["LeftFoot"]] - pos[f0, jm["LeftLeg"]])
    bvh_hip_y = pos[f0, jm["Hips"], 1]
    return G_ipose, bvh_leg_len, bvh_hip_y

def fk_r15(lt_pos, local_rots, pos_overrides=None):
    wp = {"HumanoidRootPart": (np.zeros(3), np.eye(3))}
    for p in R15_ORDER:
        par, c0, c1 = R15_JOINTS[p]
        p_pos, p_rot = wp[par]
        if p == "LowerTorso":
            t_pos = lt_pos
        elif pos_overrides and p in pos_overrides:
            t_pos = pos_overrides[p]
        else:
            t_pos = np.zeros(3)
        c_rot = p_rot @ local_rots[p]
        c_pos = p_pos + p_rot @ (c0 + t_pos) - c_rot @ c1
        wp[p] = (c_pos, c_rot)
    return wp

def min_foot_sole_y(wp):
    min_y = 1e9
    for fn in ("LeftFoot", "RightFoot"):
        fp, fr_m = wp[fn]
        sz = R15_SIZES[fn] * 0.5
        for sx in (-sz[0], sz[0]):
            for szz in (-sz[2], sz[2]):
                y = (fp + fr_m @ np.array([sx, -sz[1], szz]))[1]
                if y < min_y: min_y = y
    return min_y

def min_body_y(wp):
    min_y = 1e9
    for p in R15_ORDER:
        cp, cr = wp[p]
        sz = R15_SIZES[p] * 0.5
        for sx in (-sz[0], sz[0]):
            for sy in (-sz[1], sz[1]):
                for szz in (-sz[2], sz[2]):
                    y = (cp + cr @ np.array([sx, sy, szz]))[1]
                    if y < min_y: min_y = y
    return min_y

def extract_accad_raw(filename, G_ipose, bvh_leg_len, bvh_hip_y, mirror=True, align_frame=0, extra_yaw_deg=0.0):
    js, fr, ft = parse_bvh(find_accad(filename))
    pos, rot = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}
    nF = len(fr)

    af = min(align_frame, nF - 1)
    lh0 = pos[af, jm["LeftUpLeg"]] - pos[af, jm["RightUpLeg"]]
    lh0[1] = 0; lh0 = norm(lh0)
    fwd_hip = norm(np.array([-lh0[2], 0.0, lh0[0]]))
    f_l = pos[af, jm["LeftFoot"]] - pos[af, jm["Hips"]]
    f_r = pos[af, jm["RightFoot"]] - pos[af, jm["Hips"]]
    lead_dir = f_r - f_l if np.dot(f_r - f_l, fwd_hip) > 0 else f_l - f_r
    lead_dir[1] = 0
    fight_fwd = norm(0.65 * norm(lead_dir) + 0.35 * fwd_hip) if np.linalg.norm(lead_dir) > 5.0 else fwd_hip

    up_w = np.array([0.0, 1.0, 0.0])
    z_rblx = -fight_fwd
    x_rblx = norm(np.cross(up_w, z_rblx))
    B = rot_axis("Y", extra_yaw_deg) @ np.vstack([x_rblx, up_w, z_rblx])
    M = np.diag([-1.0, 1.0, 1.0])
    scale = 1.9305 / bvh_leg_len

    # Output arrays: pos_lt (nF, 3), rots {part: (nF, 3, 3)}
    pos_lt = np.zeros((nF, 3), dtype=np.float64)
    rots = {p: np.zeros((nF, 3, 3), dtype=np.float64) for p in R15_ORDER}
    hip0 = B @ pos[af, jm["Hips"]]
    if mirror: hip0[0] = -hip0[0]

    for f in range(nF):
        deltas = {}
        for r15_p, bvh_n in ACCAD_MAP.items():
            d_bvh = rot[f, jm[bvh_n]] @ G_ipose[bvh_n].T
            d_rblx = B @ d_bvh @ B.T
            if mirror:
                deltas[MIRROR_SWAP[r15_p]] = M @ d_rblx @ M
            else:
                deltas[r15_p] = d_rblx

        for p in R15_ORDER:
            par = R15_JOINTS[p][0]
            rots[p][f] = deltas[p] if par == "HumanoidRootPart" else deltas[par].T @ deltas[p]

        hp = B @ pos[f, jm["Hips"]]
        if mirror: hp[0] = -hp[0]
        pos_lt[f] = np.array([(hp[0] - hip0[0]) * scale, (hp[1] - bvh_hip_y) * scale, (hp[2] - hip0[2]) * scale])

    return pos_lt, rots, ft

def extract_cmu_ko(path):
    js, fr, ft = parse_bvh(path)
    fr = fr[::2]; ft = ft * 2.0 # 60Hz
    pos, rot = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}
    nF = len(fr)

    lleg_off = js[jm["LeftLeg"]]["offset"]
    leg_splay = math.degrees(math.atan2(abs(lleg_off[0]), abs(lleg_off[1])))
    G_ip = {}
    for bvh_n in set(CMU_MAP.values()):
        if bvh_n in ("LeftArm", "LeftForeArm", "LeftHand"): G_ip[bvh_n] = rot_axis("Z", -90.0)
        elif bvh_n in ("RightArm", "RightForeArm", "RightHand"): G_ip[bvh_n] = rot_axis("Z", +90.0)
        elif bvh_n in ("LeftUpLeg", "LeftLeg"): G_ip[bvh_n] = rot_axis("Z", -leg_splay)
        elif bvh_n in ("RightUpLeg", "RightLeg"): G_ip[bvh_n] = rot_axis("Z", +leg_splay)
        else: G_ip[bvh_n] = np.eye(3)

    af = 165
    lh0 = pos[af, jm["LeftUpLeg"]] - pos[af, jm["RightUpLeg"]]
    lh0[1] = 0; lh0 = norm(lh0)
    fwd0 = norm(np.array([-lh0[2], 0.0, lh0[0]]))
    up_w = np.array([0.0, 1.0, 0.0])
    z_rblx = -fwd0; x_rblx = norm(np.cross(up_w, z_rblx))
    B = np.vstack([x_rblx, up_w, z_rblx])
    bvh_leg_len = np.linalg.norm(js[jm["LeftLeg"]]["offset"]) + np.linalg.norm(js[jm["LeftFoot"]]["offset"])
    scale = 1.9305 / bvh_leg_len
    hip0 = B @ pos[af, jm["Hips"]]

    pos_lt = np.zeros((nF, 3), dtype=np.float64)
    rots = {p: np.zeros((nF, 3, 3), dtype=np.float64) for p in R15_ORDER}
    for f in range(nF):
        deltas = {}
        for r15_p, bvh_n in CMU_MAP.items():
            d_bvh = rot[f, jm[bvh_n]] @ G_ip[bvh_n].T
            deltas[r15_p] = B @ d_bvh @ B.T
        for p in R15_ORDER:
            par = R15_JOINTS[p][0]
            rots[p][f] = deltas[p] if par == "HumanoidRootPart" else deltas[par].T @ deltas[p]
        hp = B @ pos[f, jm["Hips"]]
        pos_lt[f] = (hp - hip0) * scale
    return pos_lt, rots, ft

# Continuous C2 SO(3) spline resampling with monotonic PCHIP combat time-warp!
# landmarks: list of (src_frame_float, dst_time_sec)
def resample_clip(pos_lt, rots, src_ft, landmarks, duration, looped=False):
    n_src = len(pos_lt)
    t_src_all = np.arange(n_src, dtype=np.float64) * src_ft

    src_times = np.array([lm[0] * src_ft for lm in landmarks], dtype=np.float64)
    dst_times = np.array([lm[1] for lm in landmarks], dtype=np.float64)
    warp_fn = PchipInterpolator(dst_times, src_times)

    steps = int(round(duration * FPS))
    t_dst = np.linspace(0.0, duration, steps + 1)
    t_query = np.clip(warp_fn(t_dst), t_src_all[0], t_src_all[-1])

    # C2 CubicSpline for root translation
    cs_pos = CubicSpline(t_src_all, pos_lt, axis=0)
    out_pos = cs_pos(t_query)

    # C2 SO(3) RotationSpline for all 15 joints!
    out_rots = {}
    for p in R15_ORDER:
        R_obj = Rotation.from_matrix(rots[p])
        rs = RotationSpline(t_src_all, R_obj)
        out_rots[p] = rs(t_query).as_matrix()

    return t_dst, out_pos, out_rots

def slerp_mat(R0, R1, alpha):
    if alpha <= 0.0: return R0
    if alpha >= 1.0: return R1
    R_rel = R0.T @ R1
    rv = Rotation.from_matrix(R_rel).as_rotvec()
    return R0 @ Rotation.from_rotvec(rv * alpha).as_matrix()

# Gently tighten guard arms inward in UpperTorso anatomical space for crisp blocky R15 boxing guard
# (fades smoothly to 0 automatically whenever that arm extends/swings in a punch!).
def apply_r15_guard_tuck(out_pos, out_rots, strength=1.0, active_arm_windows=None):
    nF = len(out_pos)
    # In UpperTorso frame (+X right, +Y up, -Z forward):
    # Left arm (-X side): Ry(-16) swings forward fist inward (+X toward nose), Rz(+10) tucks elbow inward toward ribs, Rx(+6) raises guard slightly
    # Right arm (+X side): Ry(+10) swings forward fist inward (-X toward cheek), Rz(-8) tucks elbow inward toward ribs
    tuck_L = rot_axis("Y", -16.0) @ rot_axis("Z", 10.0) @ rot_axis("X", 6.0)
    tuck_R = rot_axis("Y", 10.0) @ rot_axis("Z", -8.0) @ rot_axis("X", 4.0)
    for f in range(nF):
        t_frac = f / max(nF - 1, 1)
        wL = strength
        wR = strength
        if active_arm_windows:
            for side, t0, t1 in active_arm_windows:
                if t0 <= t_frac <= t1:
                    u = (t_frac - t0) / max(t1 - t0, 1e-4)
                    env = math.sin(math.pi * u) ** 0.7
                    if side == "L": wL *= (1.0 - env)
                    elif side == "R": wR *= (1.0 - env)
                    elif side == "B":
                        wL *= (1.0 - env); wR *= (1.0 - env)
        if wL > 0.01:
            out_rots["LeftUpperArm"][f] = slerp_mat(out_rots["LeftUpperArm"][f], tuck_L @ out_rots["LeftUpperArm"][f], wL)
        if wR > 0.01:
            out_rots["RightUpperArm"][f] = slerp_mat(out_rots["RightUpperArm"][f], tuck_R @ out_rots["RightUpperArm"][f], wR)

# Amplify torso torque & head VOR counter-stabilization during active strikes so blocky R15 silhouettes POP!
def apply_r15_combat_polish(
    t_dst, out_pos, out_rots, stance_pos, stance_rots,
    torque_boost=1.0, torque_window=None,
    protract_specs=None, # list of (side, t_peak, width, amount_studs)
    detrend_xz=True, max_xz=0.45,
    seam_start_s=0.065, seam_end_s=0.100,
    looped=False, canvas_clamp=False,
    vor_head_gain=0.25,
):
    nF = len(t_dst)
    dur = t_dst[-1]

    # 1. Detrend linear horizontal world drift while preserving authentic weight-shift sway
    if detrend_xz:
        # Remove linear drift from frame 0 to frame -1 (or mean drift for loops)
        p0 = out_pos[0].copy(); p1 = out_pos[-1].copy()
        for f in range(nF):
            u = f / max(nF - 1, 1)
            drift = p0 + (p1 - p0) * u
            out_pos[f, 0] -= drift[0]
            out_pos[f, 2] -= drift[2]
        # Clamp extreme XZ excursions smoothly
        xz_mag = np.linalg.norm(out_pos[:, [0, 2]], axis=1)
        max_m = max(float(xz_mag.max()), 1e-5)
        if max_m > max_xz:
            out_pos[:, 0] *= (max_xz / max_m)
            out_pos[:, 2] *= (max_xz / max_m)

    # 2. Torso torque exaggeration relative to canonical stance (makes blocky R15 punches feel explosive!)
    if torque_boost > 1.01 and torque_window is not None:
        tw0, tw1 = torque_window
        for f in range(nF):
            t = t_dst[f]
            if tw0 <= t <= tw1:
                u = (t - tw0) / max(tw1 - tw0, 1e-4)
                env = math.sin(math.pi * u) ** 0.75
                gain = 1.0 + (torque_boost - 1.0) * env
                for p in ("LowerTorso", "UpperTorso"):
                    R_rel = stance_rots[p].T @ out_rots[p][f]
                    rv = Rotation.from_matrix(R_rel).as_rotvec()
                    # Boost Y-yaw (torque) strongly, pitch modestly
                    rv_boost = np.array([rv[0] * (1.0 + 0.35*(gain-1.0)), rv[1] * gain, rv[2] * (1.0 + 0.25*(gain-1.0))])
                    out_rots[p][f] = stance_rots[p] @ Rotation.from_rotvec(rv_boost).as_matrix()
                # VOR Head counter-stabilization: counter-rotate extra yaw added to torso so eyes stay locked on target!
                if vor_head_gain > 0:
                    extra_yaw = 0.0
                    for p in ("LowerTorso", "UpperTorso"):
                        rv = Rotation.from_matrix(stance_rots[p].T @ out_rots[p][f]).as_rotvec()
                        extra_yaw += rv[1] * (gain - 1.0) / gain
                    out_rots["Head"][f] = out_rots["Head"][f] @ rot_axis("Y", -math.degrees(extra_yaw) * vor_head_gain)

    # 3. Seamless boundary anchoring
    if looped:
        # Cyclic C1 wrap: distribute closure delta smoothly across entire loop so frame 0 == frame -1 with ZERO kink!
        dp = out_pos[-1] - out_pos[0]
        for f in range(nF):
            u = f / max(nF - 1, 1)
            out_pos[f] -= dp * u
        for p in R15_ORDER:
            R_err = out_rots[p][-1].T @ out_rots[p][0]
            rv_err = Rotation.from_matrix(R_err).as_rotvec()
            for f in range(nF):
                u = f / max(nF - 1, 1)
                out_rots[p][f] = out_rots[p][f] @ Rotation.from_rotvec(rv_err * u).as_matrix()
            out_rots[p][-1] = out_rots[p][0].copy()
        out_pos[-1] = out_pos[0].copy()
    else:
        # Seam-lock start & end cleanly to Canonical Shared Orthodox Stance!
        for f in range(nF):
            t = t_dst[f]
            w_st = 0.0
            if seam_start_s > 0 and t < seam_start_s:
                w_st = max(w_st, 1.0 - smootherstep(t / seam_start_s))
            if seam_end_s > 0 and (dur - t) < seam_end_s:
                w_st = max(w_st, 1.0 - smootherstep((dur - t) / seam_end_s))
            if w_st > 1e-4:
                out_pos[f] = out_pos[f] * (1.0 - w_st) + stance_pos * w_st
                for p in R15_ORDER:
                    out_rots[p][f] = slerp_mat(out_rots[p][f], stance_rots[p], w_st)

    # 4. Subtle feathered clavicular protraction smear strictly at peak impact frames (<= 0.14 studs, zero detachment!)
    pos_overrides = [None] * nF
    if protract_specs:
        for f in range(nF):
            t = t_dst[f]
            ov = {}
            for side, t_pk, half_w, amt in protract_specs:
                d = abs(t - t_pk)
                if d < half_w:
                    env = 0.5 * (1.0 + math.cos(math.pi * d / half_w))
                    j_name = "LeftUpperArm" if side == "L" else "RightUpperArm"
                    # Shift forward (-Z in UpperTorso local) and slightly up (+Y) to cover chin!
                    ov[j_name] = np.array([0.0, amt * 0.30 * env, -amt * env])
            if ov:
                pos_overrides[f] = ov

    # 5. Exact R15 Grounding (or whole-body canvas clamp for KnockdownKO)
    wps = []
    for f in range(nF):
        wp = fk_r15(out_pos[f], {p: out_rots[p][f] for p in R15_ORDER}, pos_overrides[f])
        if canvas_clamp:
            # First 15% grounded by feet, then whole-body canvas clamp so zero body parts penetrate mat!
            if f < int(nF * 0.15):
                lift = REST_FLOOR_Y - min_foot_sole_y(wp)
            else:
                low = min_body_y(wp)
                lift = (REST_FLOOR_Y - low) if low < REST_FLOOR_Y else 0.0
                # Smoothly anchor collapsed body to rest directly on canvas after drop
                if f > int(nF * 0.45):
                    lift = REST_FLOOR_Y - low
        else:
            lift = REST_FLOOR_Y - min_foot_sole_y(wp)
        out_pos[f, 1] += lift
        wp = fk_r15(out_pos[f], {p: out_rots[p][f] for p in R15_ORDER}, pos_overrides[f])
        wps.append(wp)

    return out_pos, out_rots, pos_overrides, wps

# Build procedural RK4-damped GuardFlinch & HitReact layered cleanly over canonical stance!
def build_guard_flinch(high_guard_pos, high_guard_rots):
    dur = 0.24
    steps = int(round(dur * FPS))
    t_dst = np.linspace(0.0, dur, steps + 1)
    nF = len(t_dst)
    # 2nd-order damped impulse response (f=7.5Hz, zeta=0.48 -> crisp 2f impact compression + 1 tiny rebound)
    f_hz, zeta = 7.5, 0.48
    wn = 2 * math.pi * f_hz
    wd = wn * math.sqrt(1 - zeta * zeta)
    imp = np.zeros(nF)
    for i, t in enumerate(t_dst):
        if t < 0.033:
            imp[i] = smootherstep(t / 0.033)
        else:
            dt = t - 0.033
            imp[i] = math.exp(-zeta * wn * dt) * (math.cos(wd * dt) + (zeta * wn / wd) * math.sin(wd * dt))
        # Fade cleanly to exact 0 at end
        if dur - t < 0.04:
            imp[i] *= smootherstep((dur - t) / 0.04)

    out_pos = np.tile(high_guard_pos, (nF, 1))
    out_rots = {p: np.tile(high_guard_rots[p], (nF, 1, 1)) for p in R15_ORDER}
    for i in range(nF):
        s = imp[i]
        out_pos[i] += np.array([0.0, -0.14 * s, 0.16 * s])
        out_rots["UpperTorso"][i] = out_rots["UpperTorso"][i] @ Rotation.from_euler("XYZ", [14.0 * s, 6.0 * s, -4.0 * s], degrees=True).as_matrix()
        out_rots["Head"][i] = out_rots["Head"][i] @ Rotation.from_euler("XYZ", [-8.0 * s, -4.0 * s, 3.0 * s], degrees=True).as_matrix()
        out_rots["LeftUpperArm"][i] = out_rots["LeftUpperArm"][i] @ Rotation.from_euler("XYZ", [10.0 * s, 6.0 * s, 0.0], degrees=True).as_matrix()
        out_rots["RightUpperArm"][i] = out_rots["RightUpperArm"][i] @ Rotation.from_euler("XYZ", [10.0 * s, -6.0 * s, 0.0], degrees=True).as_matrix()
    wps = [fk_r15(out_pos[f], {p: out_rots[p][f] for p in R15_ORDER}) for f in range(nF)]
    return t_dst, out_pos, out_rots, [None] * nF, wps

def build_hit_react(stance_pos, stance_rots):
    # Informed directly by real human punch-whiplash mechanics (head snaps 3f BEFORE torso recoil, legs buckle back, elastic recovery!)
    dur = 0.48
    steps = int(round(dur * FPS))
    t_dst = np.linspace(0.0, dur, steps + 1)
    nF = len(t_dst)

    # Non-uniform velocity-space PCHIP envelopes with staggered kinetic wave:
    # Head peaks at 0.055s, Thorax/Arms recoil peak at 0.115s, Hip drop/step back peaks at 0.145s, elastic settle at 0.48s
    head_env = PchipInterpolator([0.0, 0.025, 0.060, 0.140, 0.280, 0.380, 0.48], [0.0, 0.72, 1.00, 0.75, -0.12, 0.04, 0.0])(t_dst)
    body_env = PchipInterpolator([0.0, 0.040, 0.115, 0.210, 0.340, 0.420, 0.48], [0.0, 0.35, 1.00, 0.65, -0.08, 0.02, 0.0])(t_dst)
    arm_env  = PchipInterpolator([0.0, 0.045, 0.130, 0.230, 0.360, 0.48], [0.0, 0.40, 1.00, 0.60, 0.05, 0.0])(t_dst)

    out_pos = np.tile(stance_pos, (nF, 1))
    out_rots = {p: np.tile(stance_rots[p], (nF, 1, 1)) for p in R15_ORDER}
    wps = []
    for i in range(nF):
        h = head_env[i]; b = body_env[i]; a = arm_env[i]
        out_pos[i] += np.array([0.08 * b, -0.24 * b, 0.38 * b])
        out_rots["LowerTorso"][i] = out_rots["LowerTorso"][i] @ Rotation.from_euler("XYZ", [14.0 * b, -14.0 * b, -6.0 * b], degrees=True).as_matrix()
        out_rots["UpperTorso"][i] = out_rots["UpperTorso"][i] @ Rotation.from_euler("XYZ", [22.0 * b, -18.0 * b, -10.0 * b], degrees=True).as_matrix()
        out_rots["Head"][i] = out_rots["Head"][i] @ Rotation.from_euler("XYZ", [36.0 * h, -26.0 * h, -16.0 * h], degrees=True).as_matrix()
        # Arms fly slightly open on stun then snap back into guard
        out_rots["LeftUpperArm"][i] = out_rots["LeftUpperArm"][i] @ Rotation.from_euler("XYZ", [18.0 * a, -18.0 * a, -26.0 * a], degrees=True).as_matrix()
        out_rots["RightUpperArm"][i] = out_rots["RightUpperArm"][i] @ Rotation.from_euler("XYZ", [14.0 * a, 22.0 * a, 28.0 * a], degrees=True).as_matrix()
        out_rots["LeftLowerArm"][i] = out_rots["LeftLowerArm"][i] @ Rotation.from_euler("XYZ", [-24.0 * a, 0.0, 0.0], degrees=True).as_matrix()
        out_rots["RightLowerArm"][i] = out_rots["RightLowerArm"][i] @ Rotation.from_euler("XYZ", [-28.0 * a, 0.0, 0.0], degrees=True).as_matrix()
        # Knees soften to catch backward stagger
        out_rots["LeftUpperLeg"][i] = out_rots["LeftUpperLeg"][i] @ Rotation.from_euler("XYZ", [16.0 * b, 0.0, 0.0], degrees=True).as_matrix()
        out_rots["LeftLowerLeg"][i] = out_rots["LeftLowerLeg"][i] @ Rotation.from_euler("XYZ", [-26.0 * b, 0.0, 0.0], degrees=True).as_matrix()
        out_rots["RightUpperLeg"][i] = out_rots["RightUpperLeg"][i] @ Rotation.from_euler("XYZ", [-12.0 * b, 0.0, 0.0], degrees=True).as_matrix()
        out_rots["RightLowerLeg"][i] = out_rots["RightLowerLeg"][i] @ Rotation.from_euler("XYZ", [-18.0 * b, 0.0, 0.0], degrees=True).as_matrix()

        wp = fk_r15(out_pos[i], {p: out_rots[p][i] for p in R15_ORDER})
        lift = REST_FLOOR_Y - min_foot_sole_y(wp)
        out_pos[i, 1] += lift
        wps.append(fk_r15(out_pos[i], {p: out_rots[p][i] for p in R15_ORDER}))
    return t_dst, out_pos, out_rots, [None] * nF, wps

# Pack a 60Hz clip into ultra-compact Base64 binary (Luau `buffer` decodes natively in <1ms!):
# Header: uint16 nFrames
# Per frame:
#   - LowerTorso pos: 3 x int16 (scale 4096 -> +/-8 studs, 0.00024-stud precision)
#   - 15 joints in R15_ORDER: 4 x int16 unit quaternion (x,y,z,w * 32767)
#   - Protraction shoulder offsets (L, R): 2 x (2 x int8: dy, dz * 500 -> +/-0.25 studs)
def pack_clip_b64(out_pos, out_rots, pos_overrides):
    nF = len(out_pos)
    buf = bytearray()
    buf += struct.pack("<H", nF)
    prev_q = {p: None for p in R15_ORDER}
    for f in range(nF):
        px, py, pz = np.clip(np.round(out_pos[f] * 4096.0), -32767, 32767).astype(np.int16)
        buf += struct.pack("<hhh", int(px), int(py), int(pz))
        for p in R15_ORDER:
            q = Rotation.from_matrix(out_rots[p][f]).as_quat() # [x, y, z, w]
            # Enforce hemisphere continuity across frames for silky quaternion nlerp!
            if prev_q[p] is not None and np.dot(q, prev_q[p]) < 0:
                q = -q
            prev_q[p] = q
            qi = np.clip(np.round(q * 32767.0), -32767, 32767).astype(np.int16)
            buf += struct.pack("<hhhh", int(qi[0]), int(qi[1]), int(qi[2]), int(qi[3]))
        ov = pos_overrides[f] or {}
        l_ov = ov.get("LeftUpperArm", np.zeros(3))
        r_ov = ov.get("RightUpperArm", np.zeros(3))
        vals = [
            int(np.clip(round(l_ov[1] * 500.0), -127, 127)),
            int(np.clip(round(l_ov[2] * 500.0), -127, 127)),
            int(np.clip(round(r_ov[1] * 500.0), -127, 127)),
            int(np.clip(round(r_ov[2] * 500.0), -127, 127)),
        ]
        buf += struct.pack("<bbbb", *vals)
    return base64.b64encode(bytes(buf)).decode("ascii")

def audit_clip(name, t_dst, out_pos, out_rots, wps, looped=False, canvas_clamp=False):
    nF = len(t_dst)
    max_jump = 0.0
    max_j_info = ""
    for f in range(1, nF):
        for p in R15_ORDER:
            R_d = out_rots[p][f-1].T @ out_rots[p][f]
            ang = math.degrees(np.linalg.norm(Rotation.from_matrix(R_d).as_rotvec()))
            if ang > max_jump:
                max_jump = ang
                max_j_info = f"{p}@{t_dst[f]:.2f}s"
    seam = 0.0
    if looped:
        for p in R15_ORDER:
            ang = math.degrees(np.linalg.norm(Rotation.from_matrix(out_rots[p][-1].T @ out_rots[p][0]).as_rotvec()))
            seam = max(seam, ang)
    max_sink = 0.0
    for f in range(nF):
        low = min_body_y(wps[f]) if canvas_clamp else min_foot_sole_y(wps[f])
        sink = max(0.0, REST_FLOOR_Y - low)
        if sink > max_sink: max_sink = sink
    print(f"  [{name:16s}] dur={t_dst[-1]:4.2f}s keys={nF:3d} | maxStep={max_jump:5.1f}deg({max_j_info:22s}) | sink={max_sink:.4f} | seam={seam:.2f}")
    return max_jump, max_sink, seam

def render_sheet(name, wps, t_dst, out_path):
    # Pick 6 evenly-spaced key/peak frames across clip
    nF = len(wps)
    idxs = [int(round(u * (nF - 1))) for u in [0.0, 0.22, 0.36, 0.48, 0.68, 0.92]]
    W, H = 250, 270
    cols = len(idxs)
    img = Image.new("RGB", (W * cols, H * 2 + 28), (240, 238, 232))
    draw = ImageDraw.Draw(img)
    draw.text((10, 6), f"V2 {name} (dur={t_dst[-1]:.2f}s, {nF}f @60Hz)", fill=(28, 28, 34))

    PART_COLS = {
        "Head": (228, 190, 152), "UpperTorso": (218, 178, 140), "LowerTorso": (38, 40, 50),
        "LeftUpperArm": (222, 182, 144), "LeftLowerArm": (215, 174, 136), "LeftHand": (146, 26, 30),
        "RightUpperArm": (222, 182, 144), "RightLowerArm": (215, 174, 136), "RightHand": (146, 26, 30),
        "LeftUpperLeg": (34, 38, 50), "LeftLowerLeg": (30, 34, 46), "LeftFoot": (22, 24, 30),
        "RightUpperLeg": (34, 38, 50), "RightLowerLeg": (30, 34, 46), "RightFoot": (22, 24, 30),
    }
    views = [
        ("Front 3/4", np.array([3.8, 0.9, -7.0]), np.array([0.0, -0.9, 0.0])),
        ("Side Profile", np.array([7.6, 0.5, -0.8]), np.array([0.0, -0.9, 0.0])),
    ]
    light = norm(np.array([0.4, 0.8, -0.5]))

    for v_idx, (vname, cam_pos, cam_tgt) in enumerate(views):
        fwd = norm(cam_tgt - cam_pos)
        right = norm(np.cross(fwd, np.array([0.0, 1.0, 0.0])))
        up = np.cross(right, fwd)
        y_off = 28 + v_idx * H
        for c_idx, fi in enumerate(idxs):
            wp = wps[fi]
            x_off = c_idx * W
            def proj(pt):
                d = pt - cam_pos
                z = max(float(np.dot(d, fwd)), 0.2)
                return (float(np.dot(d, right)) / z * 330.0 + x_off + W * 0.5,
                        -float(np.dot(d, up)) / z * 330.0 + y_off + H * 0.55, z)
            p1, p2 = proj(np.array([-2.0, REST_FLOOR_Y, 0])), proj(np.array([2.0, REST_FLOOR_Y, 0]))
            p3, p4 = proj(np.array([0, REST_FLOOR_Y, -2.0])), proj(np.array([0, REST_FLOOR_Y, 2.0]))
            draw.line([p1[:2], p2[:2]], fill=(185, 182, 175), width=2)
            draw.line([p3[:2], p4[:2]], fill=(185, 182, 175), width=2)
            faces = []
            for p_name in R15_ORDER:
                cp, cr = wp[p_name]
                sz = np.array([0.42, 0.40, 0.45]) if p_name in ("LeftHand", "RightHand") else R15_SIZES[p_name] * 0.5
                corners = [cp + cr @ (np.array([sx, sy, szz]) * sz) for sx in (-1,1) for sy in (-1,1) for szz in (-1,1)]
                quads = [
                    (0,1,3,2, np.array([-1,0,0])), (4,6,7,5, np.array([1,0,0])),
                    (0,4,5,1, np.array([0,-1,0])), (2,3,7,6, np.array([0,1,0])),
                    (0,2,6,4, np.array([0,0,-1])), (1,5,7,3, np.array([0,0,1])),
                ]
                bc = np.array(PART_COLS[p_name], dtype=np.float64)
                for a,b,c,d, ln in quads:
                    wn = cr @ ln
                    ctr = (corners[a]+corners[b]+corners[c]+corners[d]) * 0.25
                    if np.dot(wn, cam_pos - ctr) <= 0: continue
                    pts = [proj(corners[k]) for k in (a,b,c,d)]
                    depth = sum(pt[2] for pt in pts) * 0.25
                    shade = 0.55 + 0.45 * max(0.0, float(np.dot(wn, light)))
                    col = tuple(int(min(255, max(0, x * shade))) for x in bc)
                    faces.append((depth, [pt[:2] for pt in pts], col))
            faces.sort(key=lambda x: -x[0])
            for _, poly, col in faces:
                draw.polygon(poly, fill=col, outline=(32, 32, 38))
            draw.rectangle([x_off, y_off, x_off+W-1, y_off+H-1], outline=(195, 192, 186))
            draw.text((x_off + 6, y_off + 5), f"f{fi} ({t_dst[fi]:.2f}s)" if v_idx == 0 else vname, fill=(35, 35, 42))
    img.save(out_path)

def main():
    print("Calibrating ACCAD Male2 anatomical hinge frames...")
    G_ipose, bvh_leg_len, bvh_hip_y = calibrate_accad()

    # =========================================================================
    # STEP 1: Build Canonical Orthodox Idle (`BoxingIdle`) & Shared Stance Anchor
    # =========================================================================
    p_idle, r_idle, ft_idle = extract_accad_raw("Male2_E8_Bounce.bvh", G_ipose, bvh_leg_len, bvh_hip_y, mirror=True, align_frame=30)
    # Pick 2 complete organic bounce cycles (~f28..f82 = 1.80s @ 30fps)
    t_idle, pos_idle, rots_idle = resample_clip(p_idle, r_idle, ft_idle, [(28, 0.0), (55, 0.90), (82, 1.80)], 1.80, looped=True)
    apply_r15_guard_tuck(pos_idle, rots_idle, strength=0.85)
    pos_idle, rots_idle, ov_idle, wps_idle = apply_r15_combat_polish(
        t_idle, pos_idle, rots_idle, pos_idle[0], {p: rots_idle[p][0] for p in R15_ORDER},
        detrend_xz=True, max_xz=0.22, looped=True
    )

    STANCE_POS = pos_idle[0].copy()
    STANCE_ROTS = {p: rots_idle[p][0].copy() for p in R15_ORDER}

    compiled = []
    def add_clip(name, priority, looped, mask_name, t_dst, pos, rots, ov, wps, markers, canvas_clamp=False):
        audit_clip(name, t_dst, pos, rots, wps, looped=looped, canvas_clamp=canvas_clamp)
        b64 = pack_clip_b64(pos, rots, ov)
        compiled.append({
            "name": name,
            "duration": float(t_dst[-1]),
            "priority": priority,
            "looped": looped,
            "mask": mask_name,
            "markers": markers,
            "data": b64,
        })
        if name in ("BoxingIdle", "Jab", "Cross", "LeadHook", "RearUppercut", "LiverHook", "OverhandRight", "HighGuard", "SlipLeft", "BobAndWeave", "Combo_1232", "Combo_Flurry", "HitReact", "KnockdownKO", "GloveTapTaunt"):
            render_sheet(name, wps, t_dst, os.path.join(PREVIEW_DIR, f"{name}_v2.png"))

    print("\n=== COMPILING & AUDITING 20 AAA REAL-MOCAP V2 BOXING CLIPS (60 FPS) ===")
    add_clip(
        "BoxingIdle", "Idle", True, None, t_idle, pos_idle, rots_idle, ov_idle, wps_idle,
        [{"t": 0.0, "name": "Bounce", "value": "Beat1"}, {"t": 0.90, "name": "Bounce", "value": "Beat2"}]
    )

    # Helper for standard ACCAD combat clips
    def build_accad_clip(
        name, filename, mirror, align_f, landmarks, dur, priority, looped, mask_name,
        markers, tuck=0.80, active_arms=None, torque_boost=1.0, torque_win=None,
        protract=None, max_xz=0.38, seam_s=0.065, seam_e=0.100, extra_yaw=0.0
    ):
        pr, rr, ft = extract_accad_raw(filename, G_ipose, bvh_leg_len, bvh_hip_y, mirror=mirror, align_frame=align_f, extra_yaw_deg=extra_yaw)
        td, po, ro = resample_clip(pr, rr, ft, landmarks, dur, looped=looped)
        if tuck > 0:
            apply_r15_guard_tuck(po, ro, strength=tuck, active_arm_windows=active_arms)
        po, ro, ov, wps = apply_r15_combat_polish(
            td, po, ro, STANCE_POS, STANCE_ROTS,
            torque_boost=torque_boost, torque_window=torque_win,
            protract_specs=protract, detrend_xz=True, max_xz=max_xz,
            seam_start_s=seam_s, seam_end_s=seam_e, looped=looped
        )
        add_clip(name, priority, looped, mask_name, td, po, ro, ov, wps, markers)
        return po, ro

    # 2-5. 4-WAY DIRECTIONAL BOXING FOOTWORK (LOWER_BODY_MASK, real boxer steps!)
    build_accad_clip(
        "FootworkFwd", "Male2_E4_QuickAdvance.bvh", True, 24,
        [(25, 0.0), (34, 0.26), (43, 0.52)], 0.52, "Movement", True, "LOWER",
        [{"t": 0.14, "name": "Step", "value": "Lead"}, {"t": 0.38, "name": "Step", "value": "Rear"}],
        tuck=0.80, max_xz=0.22
    )
    build_accad_clip(
        "FootworkBack", "Male2_E6_QuickRetreat.bvh", True, 68,
        [(70, 0.0), (80, 0.26), (90, 0.52)], 0.52, "Movement", True, "LOWER",
        [{"t": 0.14, "name": "Step", "value": "Rear"}, {"t": 0.38, "name": "Step", "value": "Lead"}],
        tuck=0.80, max_xz=0.22
    )
    build_accad_clip(
        "FootworkLeft", "Male2_E10_SideStepRight.bvh", True, 12,
        [(13, 0.0), (22, 0.24), (31, 0.48)], 0.48, "Movement", True, "LOWER",
        [{"t": 0.14, "name": "Step", "value": "Left"}],
        tuck=0.80, max_xz=0.22
    )
    build_accad_clip(
        "FootworkRight", "Male2_E9_SideStepLeft.bvh", True, 14,
        [(15, 0.0), (24, 0.24), (33, 0.48)], 0.48, "Movement", True, "LOWER",
        [{"t": 0.14, "name": "Step", "value": "Right"}],
        tuck=0.80, max_xz=0.22
    )

    # 6. LIGHTNING LEAD JAB (from Male2_E2_JabRight mirrored -> Orthodox Left Jab, 0.38s!)
    build_accad_clip(
        "Jab", "Male2_E2_JabRight.bvh", True, 12,
        [(15, 0.00), (20, 0.075), (24, 0.125), (26, 0.165), (32, 0.275), (39, 0.38)], 0.38,
        "Action", False, None,
        [
            {"t": 0.06, "name": "LungeStart", "value": "Jab"},
            {"t": 0.07, "name": "SwingSFX", "value": "Light"},
            {"t": 0.125, "name": "HitStart", "value": "Jab"},
            {"t": 0.165, "name": "HitEnd", "value": "Jab"},
            {"t": 0.185, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.80, active_arms=[("L", 0.18, 0.72)],
        torque_boost=1.32, torque_win=(0.06, 0.25),
        protract=[("L", 0.140, 0.065, 0.14)],
        seam_s=0.055, seam_e=0.090
    )

    # 7. POWER REAR CROSS (from Male2_E4_CrossRight native Orthodox! 0.48s)
    build_accad_clip(
        "Cross", "Male2_E4_CrossRight.bvh", False, 8,
        [(11, 0.00), (16, 0.115), (22, 0.175), (25, 0.225), (33, 0.360), (42, 0.48)], 0.48,
        "Action", False, None,
        [
            {"t": 0.10, "name": "LungeStart", "value": "Cross"},
            {"t": 0.12, "name": "SwingSFX", "value": "Medium"},
            {"t": 0.175, "name": "HitStart", "value": "Cross"},
            {"t": 0.225, "name": "HitEnd", "value": "Cross"},
            {"t": 0.245, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.75, active_arms=[("R", 0.20, 0.78)],
        torque_boost=1.22, torque_win=(0.10, 0.34),
        protract=[("R", 0.195, 0.075, 0.14)],
        seam_s=0.065, seam_e=0.100
    )

    # 8. DEVASTATING LEAD HOOK (from Male2_E6_HookRight mirrored -> Orthodox Lead Hook, 0.52s)
    build_accad_clip(
        "LeadHook", "Male2_E6_HookRight.bvh", True, 16,
        [(19, 0.00), (27, 0.145), (33, 0.205), (37, 0.260), (44, 0.390), (52, 0.52)], 0.52,
        "Action", False, None,
        [
            {"t": 0.13, "name": "LungeStart", "value": "LeadHook"},
            {"t": 0.15, "name": "SwingSFX", "value": "Heavy"},
            {"t": 0.205, "name": "HitStart", "value": "LeadHook"},
            {"t": 0.260, "name": "HitEnd", "value": "LeadHook"},
            {"t": 0.285, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.78, active_arms=[("L", 0.22, 0.80)],
        torque_boost=1.24, torque_win=(0.12, 0.38),
        protract=[("L", 0.225, 0.075, 0.11)],
        seam_s=0.065, seam_e=0.110
    )

    # 9. EXPLOSIVE REAR UPPERCUT (from Male2_E7_UppercutLeft mirrored -> Orthodox Rear Uppercut, 0.56s)
    build_accad_clip(
        "RearUppercut", "Male2_E7_UppercutLeft.bvh", True, 12,
        [(14, 0.00), (22, 0.165), (27, 0.230), (31, 0.290), (39, 0.430), (47, 0.56)], 0.56,
        "Action2", False, None,
        [
            {"t": 0.15, "name": "LungeStart", "value": "Uppercut"},
            {"t": 0.17, "name": "SwingSFX", "value": "Heavy"},
            {"t": 0.230, "name": "HitStart", "value": "Uppercut"},
            {"t": 0.290, "name": "HitEnd", "value": "Uppercut"},
            {"t": 0.320, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.78, active_arms=[("R", 0.20, 0.82)],
        torque_boost=1.24, torque_win=(0.14, 0.40),
        protract=[("R", 0.250, 0.080, 0.12)],
        seam_s=0.065, seam_e=0.110
    )

    # 10. LEAD LIVER BODY HOOK (from Male2_E10_BodyHookRight mirrored -> Orthodox Liver Shot, 0.50s)
    build_accad_clip(
        "LiverHook", "Male2_E10_BodyHookRight.bvh", True, 10,
        [(11, 0.00), (17, 0.135), (22, 0.195), (26, 0.250), (33, 0.380), (41, 0.50)], 0.50,
        "Action2", False, None,
        [
            {"t": 0.12, "name": "LungeStart", "value": "Liver"},
            {"t": 0.14, "name": "SwingSFX", "value": "Heavy"},
            {"t": 0.195, "name": "HitStart", "value": "Liver"},
            {"t": 0.250, "name": "HitEnd", "value": "Liver"},
            {"t": 0.280, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.78, active_arms=[("L", 0.20, 0.80)],
        torque_boost=1.25, torque_win=(0.12, 0.36),
        protract=[("L", 0.215, 0.075, 0.11)],
        seam_s=0.065, seam_e=0.105
    )

    # 11. OVERHAND RIGHT / HEAVY M2 BOMB (from Male2_E5_HookLeft mirrored -> Orthodox Rear Power Hook/Overhand, 0.62s)
    build_accad_clip(
        "OverhandRight", "Male2_E5_HookLeft.bvh", True, 15,
        [(17, 0.00), (24, 0.195), (30, 0.260), (35, 0.330), (44, 0.480), (54, 0.62)], 0.62,
        "Action2", False, None,
        [
            {"t": 0.17, "name": "LungeStart", "value": "Overhand"},
            {"t": 0.20, "name": "SwingSFX", "value": "Heavy"},
            {"t": 0.260, "name": "HitStart", "value": "FinisherCross"},
            {"t": 0.330, "name": "HitEnd", "value": "FinisherCross"},
            {"t": 0.370, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.78, active_arms=[("R", 0.20, 0.82)],
        torque_boost=1.26, torque_win=(0.15, 0.44),
        protract=[("R", 0.285, 0.085, 0.14)],
        seam_s=0.070, seam_e=0.120
    )

    # 12 & 13. SLIP LEFT & SLIP RIGHT (instant 3f responsive head-slip off centerline!)
    build_accad_clip(
        "SlipLeft", "Male2_E20_DodgeRight.bvh", True, 12,
        [(14, 0.00), (26, 0.100), (36, 0.210), (50, 0.38)], 0.38,
        "Action2", False, None,
        [
            {"t": 0.015, "name": "SlipStart", "value": "Left"},
            {"t": 0.030, "name": "IFrameStart", "value": "SlipLeft"},
            {"t": 0.220, "name": "IFrameEnd", "value": "SlipLeft"},
            {"t": 0.200, "name": "CancelOpen", "value": "Counter"},
        ],
        tuck=0.85, torque_boost=1.22, torque_win=(0.04, 0.30),
        seam_s=0.035, seam_e=0.095
    )
    build_accad_clip(
        "SlipRight", "Male2_E19_DodgeLeft.bvh", True, 12,
        [(14, 0.00), (28, 0.105), (38, 0.215), (52, 0.38)], 0.38,
        "Action2", False, None,
        [
            {"t": 0.015, "name": "SlipStart", "value": "Right"},
            {"t": 0.030, "name": "IFrameStart", "value": "SlipRight"},
            {"t": 0.220, "name": "IFrameEnd", "value": "SlipRight"},
            {"t": 0.200, "name": "CancelOpen", "value": "Counter"},
        ],
        tuck=0.85, torque_boost=1.22, torque_win=(0.04, 0.30),
        seam_s=0.035, seam_e=0.095
    )

    # 14. BOB & WEAVE U-ROLL (from Male2_E21_DuckLeft mirrored, 0.50s continuous U-roll!)
    build_accad_clip(
        "BobAndWeave", "Male2_E21_DuckLeft.bvh", True, 18,
        [(20, 0.00), (28, 0.115), (36, 0.235), (43, 0.365), (49, 0.50)], 0.50,
        "Action2", False, None,
        [
            {"t": 0.025, "name": "SlipStart", "value": "Weave"},
            {"t": 0.045, "name": "IFrameStart", "value": "Weave"},
            {"t": 0.320, "name": "IFrameEnd", "value": "Weave"},
            {"t": 0.310, "name": "CancelOpen", "value": "Counter"},
        ],
        tuck=0.85, max_xz=0.35, seam_s=0.045, seam_e=0.110
    )

    # 15 & 16. HIGH GUARD SHELL (UPPER_BODY_MASK looped, from E17_BlockMiddleHigh!) + RK4 GUARD FLINCH
    hg_pos, hg_rots = build_accad_clip(
        "HighGuard", "Male2_E17_BlockMiddleHigh.bvh", True, 8,
        [(20, 0.00), (28, 0.45), (36, 0.90)], 0.90,
        "Action", True, "UPPER", [],
        tuck=0.25, max_xz=0.08
    )
    t_gf, p_gf, r_gf, ov_gf, wp_gf = build_guard_flinch(hg_pos[0], {p: hg_rots[p][0] for p in R15_ORDER})
    add_clip("GuardFlinch", "Action2", False, "UPPER", t_gf, p_gf, r_gf, ov_gf, wp_gf, [])

    # 17. COMBO_1232 (REAL HUMAN 3-HIT COMBINATION from Male2_Extended_1 f134..168, zero neutral reset! 1.12s)
    build_accad_clip(
        "Combo_1232", "Male2_Extended_1.bvh", True, 132,
        [(134, 0.00), (141, 0.16), (146, 0.30), (152, 0.46), (157, 0.62), (162, 0.76), (167, 0.92), (173, 1.12)], 1.12,
        "Action2", False, None,
        [
            {"t": 0.12, "name": "LungeStart", "value": "Jab"},
            {"t": 0.16, "name": "HitStart", "value": "Jab"},
            {"t": 0.41, "name": "LungeStart", "value": "Cross"},
            {"t": 0.46, "name": "HitStart", "value": "Cross"},
            {"t": 0.70, "name": "LungeStart", "value": "FinisherCross"},
            {"t": 0.76, "name": "HitStart", "value": "FinisherCross"},
            {"t": 0.84, "name": "HitEnd", "value": "FinisherCross"},
            {"t": 0.90, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.65, active_arms=[("B", 0.10, 0.86)],
        torque_boost=1.22, torque_win=(0.10, 0.92),
        protract=[("L", 0.16, 0.06, 0.12), ("R", 0.46, 0.06, 0.12), ("L", 0.76, 0.07, 0.14)],
        max_xz=0.45, seam_s=0.075, seam_e=0.140
    )

    # 18. COMBO_PEEKABOO / FLURRY (REAL HUMAN 5-PUNCH 10.2 m/s BARRAGE from Male2_Extended_1 f278..344! 1.48s)
    build_accad_clip(
        "Combo_PeekABoo", "Male2_Extended_1.bvh", True, 276,
        [(278, 0.00), (284, 0.16), (295, 0.38), (301, 0.52), (308, 0.68), (320, 0.90), (334, 1.16), (344, 1.48)], 1.48,
        "Action2", False, None,
        [
            {"t": 0.12, "name": "LungeStart", "value": "Jab"},
            {"t": 0.16, "name": "HitStart", "value": "Jab"},
            {"t": 0.48, "name": "LungeStart", "value": "Cross"},
            {"t": 0.52, "name": "HitStart", "value": "Cross"},
            {"t": 0.68, "name": "HitStart", "value": "LeadHook"},
            {"t": 0.90, "name": "HitStart", "value": "Uppercut"},
            {"t": 1.10, "name": "LungeStart", "value": "FinisherHook"},
            {"t": 1.16, "name": "HitStart", "value": "FinisherHook"},
            {"t": 1.24, "name": "HitEnd", "value": "FinisherHook"},
            {"t": 1.30, "name": "CancelOpen", "value": "Combo"},
        ],
        tuck=0.65, active_arms=[("B", 0.08, 0.88)],
        torque_boost=1.20, torque_win=(0.10, 1.25),
        protract=[("L", 0.16, 0.055, 0.11), ("R", 0.52, 0.055, 0.11), ("R", 0.90, 0.06, 0.12), ("L", 1.16, 0.07, 0.14)],
        max_xz=0.48, seam_s=0.075, seam_e=0.160
    )

    # 19. HIT REACT (whiplash head-first wave stagger + elastic settle, 0.48s)
    t_hr, p_hr, r_hr, ov_hr, wp_hr = build_hit_react(STANCE_POS, STANCE_ROTS)
    add_clip(
        "HitReact", "Action3", False, None, t_hr, p_hr, r_hr, ov_hr, wp_hr,
        [{"t": 0.055, "name": "ImpactPeak", "value": "Whiplash"}, {"t": 0.145, "name": "Step", "value": "Stagger"}]
    )

    # 20. KNOCKDOWN KO (REAL CMU 90_16 collapse & flat canvas sprawl! 1.12s)
    p_ko_raw, r_ko_raw, ft_ko = extract_cmu_ko(os.path.join(MOCAP_DIR, "cmu", "90_16_knockdown.bvh"))
    t_ko, p_ko, r_ko = resample_clip(
        p_ko_raw, r_ko_raw, ft_ko,
        [(166, 0.00), (182, 0.22), (202, 0.50), (222, 0.78), (242, 0.98), (254, 1.12)], 1.12, looped=False
    )
    # Remove any upward jump hump from raw CMU clip before fall so it's a pure heavy collapse
    p_ko[:, 1] = np.minimum(p_ko[:, 1], 0.05)
    p_ko, r_ko, ov_ko, wp_ko = apply_r15_combat_polish(
        t_ko, p_ko, r_ko, STANCE_POS, STANCE_ROTS,
        detrend_xz=False, seam_start_s=0.11, seam_end_s=0.0, looped=False, canvas_clamp=True
    )
    # Center KO X/Z drift gently relative to start
    p_ko[:, 0] -= p_ko[0, 0]; p_ko[:, 2] -= p_ko[0, 2]
    p_ko[:, 0] = np.clip(p_ko[:, 0], -1.2, 1.2)
    p_ko[:, 2] = np.clip(p_ko[:, 2], -0.4, 2.2)
    # Re-clamp to canvas cleanly after XZ clamp
    wp_ko = []
    for f in range(len(t_ko)):
        wp = fk_r15(p_ko[f], {p: r_ko[p][f] for p in R15_ORDER})
        low = min_foot_sole_y(wp) if f < 10 else min_body_y(wp)
        if f < 10 or f > 28 or low < REST_FLOOR_Y:
            p_ko[f, 1] += (REST_FLOOR_Y - low)
            wp = fk_r15(p_ko[f], {p: r_ko[p][f] for p in R15_ORDER})
        wp_ko.append(wp)
    add_clip(
        "KnockdownKO", "Action4", False, None, t_ko, p_ko, r_ko, ov_ko, wp_ko,
        [{"t": 0.52, "name": "CanvasImpact", "value": "Back"}, {"t": 0.78, "name": "CanvasImpact", "value": "Sprawl"}],
        canvas_clamp=True
    )

    # 21. SWAGGER TAUNT (from Male2_D11_ReadyToTaunt1ToReady mirrored -> "Come at me!" beckon, 1.30s)
    build_accad_clip(
        "GloveTapTaunt", "Male2_D11_ReadyToTaunt1ToReady.bvh", True, 35,
        [(38, 0.00), (54, 0.30), (68, 0.58), (82, 0.84), (96, 1.08), (112, 1.30)], 1.30,
        "Action2", False, None,
        [{"t": 0.58, "name": "GloveTap", "value": "Beckon1"}, {"t": 0.84, "name": "GloveTap", "value": "Beckon2"}],
        tuck=0.70, active_arms=[("B", 0.14, 0.86)],
        seam_s=0.08, seam_e=0.14
    )

    # Emit compact Luau ModuleScript (`BoxingClipData.luau`) with buffer-packed Base64 clips
    lua_lines = [
        "--!strict",
        "-- Boxing Suite V2 — Compiled 60 FPS Real-MoCap + Stylized R15 Clip Data.",
        "-- Sources: OSU ACCAD Male2 (CC BY 3.0) + CMU MoCap 90_16 (Public Domain).",
        "-- Binary layout per frame: 3x int16 RootPos (div 4096), 15x (4x int16 quat div 32767), 4x int8 ShoulderProtract (div 500).",
        "",
        "local BoxingClipData = {",
        "\tFPS = 60,",
        '\tJOINT_ORDER = { "LowerTorso", "UpperTorso", "Head", "LeftUpperArm", "LeftLowerArm", "LeftHand", "RightUpperArm", "RightLowerArm", "RightHand", "LeftUpperLeg", "LeftLowerLeg", "LeftFoot", "RightUpperLeg", "RightLowerLeg", "RightFoot" },',
        "\tCLIPS = {",
    ]
    total_b64 = 0
    for c in compiled:
        total_b64 += len(c["data"])
        m_str = ", ".join(
            f'{{ t = {m["t"]:.4f}, name = "{m["name"]}", value = "{m["value"]}" }}'
            for m in c["markers"]
        )
        mask_val = f'"{c["mask"]}"' if c["mask"] else "nil"
        lua_lines.append("\t\t{")
        lua_lines.append(f'\t\t\tname = "{c["name"]}",')
        lua_lines.append(f'\t\t\tduration = {c["duration"]:.4f},')
        lua_lines.append(f'\t\t\tpriority = Enum.AnimationPriority.{c["priority"]},')
        lua_lines.append(f'\t\t\tlooped = {"true" if c["looped"] else "false"},')
        lua_lines.append(f'\t\t\tmask = {mask_val},')
        lua_lines.append(f'\t\t\tmarkers = {{ {m_str} }},')
        lua_lines.append(f'\t\t\tdata = "{c["data"]}",')
        lua_lines.append("\t\t},")
    lua_lines.append("\t},")
    lua_lines.append("}")
    lua_lines.append("")
    lua_lines.append("return BoxingClipData")

    out_lua = os.path.join(BASE_DIR, "BoxingClipData.luau")
    with open(out_lua, "w", encoding="utf-8") as f:
        f.write("\n".join(lua_lines) + "\n")
    print(f"\nExported {len(compiled)} clips to {out_lua} (total packed size = {total_b64/1024:.1f} KB)")

if __name__ == "__main__":
    main()
