import os, json, math, struct, base64, glob
import numpy as np
from scipy.spatial.transform import Rotation

BASE_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2"
MOCAP_DIR = os.path.join(BASE_DIR, "mocap")

# Exact R15 rig from compile_boxing_v2.py (Place1 CreateHumanoidModelFromDescription)
R15_ORDER = [
    "LowerTorso", "UpperTorso", "Head",
    "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
    "RightUpperLeg", "RightLowerLeg", "RightFoot",
]
R15_JOINTS_PLACE1 = {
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

def unpack_full_clip(b64_str):
    raw = base64.b64decode(b64_str)
    nF = struct.unpack_from("<H", raw, 0)[0]
    off = 2
    pos = np.zeros((nF, 3), dtype=np.float64)
    quats = np.zeros((nF, 15, 4), dtype=np.float64)
    for f in range(nF):
        px, py, pz = struct.unpack_from("<hhh", raw, off); off += 6
        pos[f] = [px / 4096.0, py / 4096.0, pz / 4096.0]
        for j in range(15):
            qx, qy, qz, qw = struct.unpack_from("<hhhh", raw, off); off += 8
            q = np.array([qx, qy, qz, qw], dtype=np.float64) / 32767.0
            n = np.linalg.norm(q)
            quats[f, j] = q / n if n > 1e-6 else np.array([0,0,0,1.0])
        off += 4
    return pos, quats

def fk_r15(lt_pos, quats_frame, joints_dict):
    wp = {"HumanoidRootPart": (np.zeros(3), np.eye(3))}
    for idx, p in enumerate(R15_ORDER):
        par, c0, c1 = joints_dict[p]
        p_pos, p_rot = wp[par]
        t_pos = lt_pos if p == "LowerTorso" else np.zeros(3)
        R_loc = Rotation.from_quat(quats_frame[idx]).as_matrix()
        c_rot = p_rot @ R_loc
        c_pos = p_pos + p_rot @ (c0 + t_pos) - c_rot @ c1
        wp[p] = (c_pos, c_rot)
    return wp

def part_min_y(wp, p):
    cp, cr = wp[p]
    sz = R15_SIZES[p] * 0.5
    ys = [(cp + cr @ np.array([sx, sy, szz]))[1] for sx in (-sz[0], sz[0]) for sy in (-sz[1], sz[1]) for szz in (-sz[2], sz[2])]
    return min(ys), max(ys)

print("=== 1. AUDIT V2 KnockdownKO FLOOR CONTACT ===")
with open(os.path.join(BASE_DIR, "boxing_v2_clips.json"), "r", encoding="utf-8") as f:
    src = json.load(f)

for c in src["clips"]:
    if c["name"] == "KnockdownKO":
        pos, quats = unpack_full_clip(c["data"])
        nF = len(pos)
        print(f"KnockdownKO: {nF} frames, dur={c['duration']:.2f}s")
        print(f"  pos Y min={pos[:,1].min():.4f}, max={pos[:,1].max():.4f}, end={pos[-1,1]:.4f}")
        for fi in [0, 15, 25, 35, 45, 55, nF-1]:
            wp = fk_r15(pos[fi], quats[fi], R15_JOINTS_PLACE1)
            part_mins = {p: part_min_y(wp, p)[0] for p in R15_ORDER}
            lowest_p = min(part_mins, key=part_mins.get)
            lt_euler = Rotation.from_quat(quats[fi, 0]).as_euler("XYZ", degrees=True)
            print(f"  f{fi:02d} ({fi/60:.2f}s): lt_tY={pos[fi,1]:+.3f} lt_euler={np.round(lt_euler,1)} | "
                  f"lowest={lowest_p}({part_mins[lowest_p]:+.3f}) | "
                  f"UT_min={part_mins['UpperTorso']:+.3f} LT_min={part_mins['LowerTorso']:+.3f} "
                  f"Hd_min={part_mins['Head']:+.3f} LF_min={part_mins['LeftFoot']:+.3f} RF_min={part_mins['RightFoot']:+.3f}")

        # Now test what happens if this SAME KnockdownKO plays on a standard R15 rig with Root.C0.Y = -0.65, HipHeight = 2.0 (floorY = -3.00)!
        print("\n  --- Simulated on Standard Blocky R15 (HipHeight=2.0, floorY=-3.00, Root.C0.Y=-0.65, C1.Y=-0.20) ---")
        R15_STD = dict(R15_JOINTS_PLACE1)
        R15_STD["LowerTorso"] = ("HumanoidRootPart", np.array([0.0, -0.65, 0.0]), np.array([0.0, -0.20, 0.0]))
        for fi in [0, 45, nF-1]:
            # Note: Roblox Animator also scales pos by HipHeight / 2.0 = 1.0 here!
            wp = fk_r15(pos[fi], quats[fi], R15_STD)
            part_mins = {p: part_min_y(wp, p)[0] for p in R15_ORDER}
            lowest_p = min(part_mins, key=part_mins.get)
            print(f"  f{fi:02d}: floor=-3.000 | lowest={lowest_p}({part_mins[lowest_p]:+.3f}, gap={part_mins[lowest_p]-(-3.000):+.3f}) | "
                  f"UT_gap={part_mins['UpperTorso']+3.0:+.3f} LT_gap={part_mins['LowerTorso']+3.0:+.3f} Hd_gap={part_mins['Head']+3.0:+.3f}")

print("\n=== 2. INSPECT LOCAL MOCAP FILES FOR LOCOMOTION, JUMP/FALL/LAND, LIE, AND HIT REACTS ===")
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

def rot_axis(axis, deg):
    r = math.radians(deg); c, s = math.cos(r), math.sin(r)
    if axis == "X": return np.array([[1,0,0],[0,c,-s],[0,s,c]], dtype=np.float64)
    if axis == "Y": return np.array([[c,0,s],[0,1,0],[-s,0,c]], dtype=np.float64)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]], dtype=np.float64)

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

targets = [
    ("accad", "Male2_C19_RunToJumpToWalk.bvh"),
    ("accad", "Male2_B18_WalkToLeapToWalk.bvh"),
    ("accad", "Male2_B17_WalkToHopToWalk.bvh"),
    ("accad", "Male2_C18_RunToHopToWalk.bvh"),
    ("accad", "Male2_E3_Advance.bvh"),
    ("accad", "Male2_E4_QuickAdvance.bvh"),
    ("accad", "Male2_E7_SuperFastAdvance.bvh"),
    ("accad", "Male2_E5_Retreat.bvh"),
    ("accad", "Male2_E6_QuickRetreat.bvh"),
    ("accad", "Male2_E9_SideStepLeft.bvh"),
    ("accad", "Male2_E10_SideStepRight.bvh"),
    ("accad", "Male2_B3_Walk.bvh"),
    ("accad", "Male2_B5_WalkBackwards.bvh"),
    ("accad", "Male2_B22_SideStepLeft.bvh"),
    ("accad", "Male2_B23_SideStepRight.bvh"),
    ("accad", "Male2_C3_Run.bvh"),
    ("accad", "Male2_C7_RunBackwards.bvh"),
    ("accad", "Male2_A8_CrouchToLie.bvh"),
    ("accad", "Male2_A9_Lie.bvh"),
    ("accad", "Male2_A10_LieToCrouch.bvh"),
    ("accad", "Male2_E17_BlockMiddleHigh.bvh"),
    ("accad", "Male2_E18_BlockMiddleLow.bvh"),
    ("accad", "Male2_E11_BlockLeftHigh.bvh"),
    ("accad", "Male2_E13_BlockRightHigh.bvh"),
    ("accad", "Male2_E15_BlockLeftMiddle.bvh"),
    ("accad", "Male2_E16_BlockRightMiddle.bvh"),
    ("accad", "Male2_Extended_2.bvh"),
    ("accad", "Male2_Extended_3.bvh"),
    ("cmu", "90_16_knockdown.bvh"),
    ("cmu", "13_17_boxing.bvh"),
    ("cmu", "76_04_guard.bvh"),
    ("cmu", "77_09_duck.bvh"),
    ("inhac", "inhac_hit_left_52_C1.bvh"),
    ("inhac", "inhac_hit_right_68_C1.bvh"),
]

for sub, fn in targets:
    p = os.path.join(MOCAP_DIR, sub, fn)
    if not os.path.exists(p):
        print(f"MISSING: {sub}/{fn}")
        continue
    js, fr, ft = parse_bvh(p)
    nF = len(fr)
    jnames = [j["name"] for j in js]
    # Compute hip Y min/max and foot Y min/max if Hips/LeftFoot present
    pos, _ = compute_fk(js, fr[::max(1, nF//120)] if nF > 400 else fr)
    step = max(1, nF//120) if nF > 400 else 1
    jm = {j["name"]: idx for idx, j in enumerate(js)}
    hip_i = jm.get("Hips", 0)
    hy = pos[:, hip_i, 1]
    lf_i = jm.get("LeftFoot", jm.get("LeftAnkle", -1))
    rf_i = jm.get("RightFoot", jm.get("RightAnkle", -1))
    if lf_i >= 0 and rf_i >= 0:
        min_f = np.minimum(pos[:, lf_i, 1], pos[:, rf_i, 1])
        air_idx = np.where(min_f > min_f.min() + 12.0)[0]
        air_str = f"air=[{air_idx[0]*step}..{air_idx[-1]*step}](peakF={min_f.max():.1f})" if len(air_idx) else f"grounded(minF={min_f.min():.1f},maxF={min_f.max():.1f})"
    else:
        air_str = f"joints={jnames[:8]}"
    h_disp = np.linalg.norm((pos[-1, hip_i] - pos[0, hip_i])[[0, 2]])
    print(f"  {sub:5s}/{fn:34s} | {nF:4d}f @{1/ft:5.1f}Hz ({nF*ft:5.2f}s) | hipY=[{hy.min():5.1f}..{hy.max():5.1f}] dXZ={h_disp:5.1f} | {air_str}")
