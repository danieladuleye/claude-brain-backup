import os, math
import numpy as np
from scipy.spatial.transform import Rotation

MOCAP_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\mocap"

def rot_axis(axis, deg):
    r = math.radians(deg); c, s = math.cos(r), math.sin(r)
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

# 1. Inspect CMU 90_16_knockdown trajectory (120Hz -> 60Hz stride 2, matching compile_boxing_v2.py)
print("=== 1. CMU 90_16_knockdown.bvh TRAJECTORY (60Hz subsampled frame idx) ===")
js, fr, ft = parse_bvh(os.path.join(MOCAP_DIR, "cmu", "90_16_knockdown.bvh"))
fr60 = fr[::2]; ft60 = ft * 2
pos, _ = compute_fk(js, fr60)
jm = {j["name"]: i for i, j in enumerate(js)}
for f in range(150, 360, 15):
    sh_l = norm(pos[f, jm["LeftArm"]] - pos[f, jm["RightArm"]])
    up = norm(pos[f, jm["Head"]] - pos[f, jm["Spine1"]])
    chest_front = norm(np.cross(sh_l, up))
    print(f"  f60={f:3d} ({f*ft60:4.2f}s): hipY={pos[f,jm['Hips'],1]:5.1f} hdY={pos[f,jm['Head'],1]:5.1f} "
          f"LFy={pos[f,jm['LeftFoot'],1]:5.1f} RFy={pos[f,jm['RightFoot'],1]:5.1f} | chestFrontY={chest_front[1]:+.2f}")

# 2. Check Male2_E8_UppercutRight & Male2_E3_CrossLeft & Male2_Extended_1 exact peak frames
print("\n=== 2. Male2_E8_UppercutRight (30Hz) & Male2_E3_CrossLeft (30Hz) ===")
js8, fr8, _ = parse_bvh(os.path.join(MOCAP_DIR, "accad", "Male2_E8_UppercutRight.bvh"))
p8, _ = compute_fk(js8, fr8); m8 = {j["name"]: i for i, j in enumerate(js8)}
lh8 = p8[6, m8["LeftUpLeg"]] - p8[6, m8["RightUpLeg"]]; lh8[1] = 0; lh8 = norm(lh8)
fw8 = norm(np.array([-lh8[2], 0, lh8[0]]))
for f in range(6, 38, 2):
    ry = p8[f, m8["RightHand"], 1] - p8[f, m8["Hips"], 1]
    rf = np.dot(p8[f, m8["RightHand"]] - p8[f, m8["RightArm"]], fw8)
    print(f"  E8_UppercutRight f{f:02d}: handRelY={ry:+5.1f}cm fwd={rf:+5.1f}cm hipY={p8[f,m8['Hips'],1]:5.1f}")

js3, fr3, _ = parse_bvh(os.path.join(MOCAP_DIR, "accad", "Male2_E3_CrossLeft.bvh"))
p3, _ = compute_fk(js3, fr3); m3 = {j["name"]: i for i, j in enumerate(js3)}
lh3 = p3[10, m3["LeftUpLeg"]] - p3[10, m3["RightUpLeg"]]; lh3[1] = 0; lh3 = norm(lh3)
fw3 = norm(np.array([-lh3[2], 0, lh3[0]]))
for f in range(12, 42, 2):
    rf = np.dot(p3[f, m3["LeftHand"]] - p3[f, m3["LeftArm"]], fw3)
    ext = np.linalg.norm(p3[f, m3["LeftHand"]] - p3[f, m3["LeftArm"]])
    print(f"  E3_CrossLeft     f{f:02d}: fwd={rf:+5.1f}cm ext={ext:5.1f}cm")

# 3. Check Male2_Extended_1 combo peaks (Combo_1232 f132..176 and Combo_PeekABoo f276..346)
print("\n=== 3. Male2_Extended_1 COMBO PEAK SCAN (30Hz) ===")
jse, fre, fte = parse_bvh(os.path.join(MOCAP_DIR, "accad", "Male2_Extended_1.bvh"))
pe, _ = compute_fk(jse, fre); me = {j["name"]: i for i, j in enumerate(jse)}
for tag, f0, f1 in [("Combo_1232 (f132..176)", 132, 176), ("Combo_PeekABoo (f276..346)", 276, 346)]:
    lh = pe[f0, me["LeftUpLeg"]] - pe[f0, me["RightUpLeg"]]; lh[1] = 0; lh = norm(lh)
    fw = norm(np.array([-lh[2], 0, lh[0]]))
    print(f"  --- {tag} ---")
    for f in range(f0, f1 + 1, 2):
        lf = np.dot(pe[f, me["LeftHand"]] - pe[f, me["LeftArm"]], fw)
        rf = np.dot(pe[f, me["RightHand"]] - pe[f, me["RightArm"]], fw)
        ly = pe[f, me["LeftHand"], 1] - pe[f, me["Hips"], 1]
        ry = pe[f, me["RightHand"], 1] - pe[f, me["Hips"], 1]
        print(f"    f{f:03d}: L_fwd={lf:+5.1f} L_y={ly:+5.1f} | R_fwd={rf:+5.1f} R_y={ry:+5.1f}")

# 4. Prove 0.0000-stud flush supine KO pose with Waist lumbar lift & Head rest on BOTH R15 rigs!
print("\n=== 4. ZERO-GAP / ZERO-SINK SUPINE KO POSE PROOF (ALL 4 CONTACT POINTS) ===")
R15_ORDER = [
    "LowerTorso", "UpperTorso", "Head",
    "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
    "RightUpperLeg", "RightLowerLeg", "RightFoot",
]
RIGS = {
    "StandardBlocky_HH2.0_C0-0.65": (2.0000, 2.0000, -0.6500, -0.2000,
        {"LowerTorso": (0, -0.65, 0, 0, -0.20, 0), "UpperTorso": (0, 0.20, 0, 0, -0.80, 0), "Head": (0, 0.80, 0, 0, -0.60, 0),
         "RightUpperArm": (1.0, 0.55, 0, -0.5, 0.4, 0), "RightLowerArm": (0, -0.35, 0, 0, 0.275, 0), "RightHand": (0, -0.53, 0, 0, 0.13, 0),
         "LeftUpperArm": (-1.0, 0.55, 0, 0.5, 0.4, 0), "LeftLowerArm": (0, -0.35, 0, 0, 0.275, 0), "LeftHand": (0, -0.53, 0, 0, 0.13, 0),
         "RightUpperLeg": (0.5, -0.20, 0, 0, 0.50, 0), "RightLowerLeg": (0, -0.50, 0, 0, 0.40, 0), "RightFoot": (0, -0.55, 0, 0, 0.15, 0),
         "LeftUpperLeg": (-0.5, -0.20, 0, 0, 0.50, 0), "LeftLowerLeg": (0, -0.50, 0, 0, 0.40, 0), "LeftFoot": (0, -0.55, 0, 0, 0.15, 0)},
        {"LowerTorso": [2.0,0.4,1.0], "UpperTorso": [2.0,1.6,1.0], "Head": [1.2,1.2,1.2],
         "RightUpperArm": [1.0,1.2,1.0], "RightLowerArm": [1.0,1.05,1.0], "RightHand": [1.0,0.3,1.0],
         "LeftUpperArm": [1.0,1.2,1.0], "LeftLowerArm": [1.0,1.05,1.0], "LeftHand": [1.0,0.3,1.0],
         "RightUpperLeg": [1.0,1.3,1.0], "RightLowerLeg": [1.0,1.15,1.0], "RightFoot": [1.0,0.3,1.0],
         "LeftUpperLeg": [1.0,1.3,1.0], "LeftLowerLeg": [1.0,1.15,1.0], "LeftFoot": [1.0,0.3,1.0]}),
    "Place1_HH2.1924_C0-1.00": (2.1924, 2.0000, -1.0000, -0.2002,
        {"LowerTorso": (0, -1.0, 0, 0, -0.2002, 0), "UpperTorso": (0, 0.2003, 0, 0, -0.8490, 0), "Head": (0, 0.8490, 0, 0, -0.5758, 0),
         "RightUpperArm": (0.9716, 0.5975, 0, -0.5005, 0.4189, 0), "RightLowerArm": (0, -0.3550, 0, 0, 0.2747, 0), "RightHand": (0, -0.5322, 0, 0, 0.1316, 0),
         "LeftUpperArm": (-0.9716, 0.5975, 0, 0.5005, 0.4189, 0), "LeftLowerArm": (0.0005, -0.3549, 0, 0.0005, 0.2748, 0), "LeftHand": (0.0005, -0.5322, 0, 0.0005, 0.1316, 0),
         "RightUpperLeg": (0.4979, -0.2002, 0, 0, 0.4714, 0), "RightLowerLeg": (0, -0.4492, 0, 0, 0.4134, 0), "RightFoot": (0, -0.5965, 0, 0, 0.1060, 0),
         "LeftUpperLeg": (-0.4979, -0.2002, 0, 0, 0.4714, 0), "LeftLowerLeg": (0, -0.4493, 0, 0, 0.4132, 0), "LeftFoot": (0, -0.5965, 0, 0, 0.1060, 0)},
        {"LowerTorso": [1.94,0.4,1.0], "UpperTorso": [1.94,1.7,1.0], "Head": [1.16,1.18,1.16],
         "RightUpperArm": [1.0,1.19,1.0], "RightLowerArm": [1.0,1.06,1.0], "RightHand": [1.0,0.3,1.0],
         "LeftUpperArm": [1.0,1.19,1.0], "LeftLowerArm": [1.0,1.06,1.0], "LeftHand": [1.0,0.3,1.0],
         "RightUpperLeg": [1.0,1.38,1.0], "RightLowerLeg": [1.0,1.24,1.0], "RightFoot": [1.0,0.31,1.0],
         "LeftUpperLeg": [1.0,1.38,1.0], "LeftLowerLeg": [1.0,1.24,1.0], "LeftFoot": [1.0,0.31,1.0]}),
}
PAR = {
    "LowerTorso": "HumanoidRootPart", "UpperTorso": "LowerTorso", "Head": "UpperTorso",
    "RightUpperArm": "UpperTorso", "RightLowerArm": "RightUpperArm", "RightHand": "RightLowerArm",
    "LeftUpperArm": "UpperTorso", "LeftLowerArm": "LeftUpperArm", "LeftHand": "LeftLowerArm",
    "RightUpperLeg": "LowerTorso", "RightLowerLeg": "RightUpperLeg", "RightFoot": "RightLowerLeg",
    "LeftUpperLeg": "LowerTorso", "LeftLowerLeg": "LeftUpperLeg", "LeftFoot": "LeftLowerLeg",
}

for rname, (hh, hrp_y, c0y, c1y, jts, szs) in RIGS.items():
    floor_rel = -(hh + hrp_y * 0.5)
    ty = -(hh + hrp_y * 0.5 + c0y - 0.50)
    # Waist Rx(-3.5 deg): lifts upper back gently so thicker Head (1.16-1.20) clears floor with 0.00 sink while Waist back edge touches floor!
    # Head: Rx(+3.5 deg) counter-levels Head back parallel to floor (world pitch = +90 deg flat!) + slight limp Ry(+18 deg) head turn!
    #Wait: check if Waist Rx(-3.5) + Head Rx(+3.5) makes Head world pitch = 90 deg -> Head back is flat and raised by H_UT * sin(3.5 deg) = 1.65*0.061 = +0.100 studs!!
    # EXACTLY compensating the 0.10 stud thickness difference between 1.20 Head and 1.00 Torso!!
    waist_deg = -3.6 if szs["Head"][2] >= 1.19 else -2.7
    rots = {p: np.eye(3) for p in R15_ORDER}
    rots["LowerTorso"] = rot_axis("X", +90.0)
    rots["UpperTorso"] = rot_axis("X", waist_deg)
    rots["Head"]       = rot_axis("X", -waist_deg) @ rot_axis("Y", 18.0) # limp sideways roll, flat back on floor!
    rots["LeftUpperArm"]  = rot_axis("Z", -58.0) @ rot_axis("X", -waist_deg)
    rots["LeftLowerArm"]  = rot_axis("Z", -16.0)
    rots["RightUpperArm"] = rot_axis("Z", +64.0) @ rot_axis("X", -waist_deg)
    rots["RightLowerArm"] = rot_axis("Z", +14.0)
    # Left leg straight flat on canvas (slight natural outward splay), Right leg gentle knee tent with heel flat!
    rots["LeftUpperLeg"]  = rot_axis("Z", -8.0)
    rots["RightUpperLeg"] = rot_axis("Z", +10.0) @ rot_axis("X", +14.0)
    rots["RightLowerLeg"] = rot_axis("X", -28.0)
    rots["RightFoot"]     = rot_axis("X", +14.0)

    wp = {"HumanoidRootPart": (np.zeros(3), np.eye(3))}
    for p in R15_ORDER:
        c0 = np.array(jts[p][:3]); c1 = np.array(jts[p][3:])
        p_pos, p_rot = wp[PAR[p]]
        t_pos = np.array([0.0, ty, 0.0]) if p == "LowerTorso" else np.zeros(3)
        c_rot = p_rot @ rots[p]
        c_pos = p_pos + p_rot @ (c0 + t_pos) - c_rot @ c1
        wp[p] = (c_pos, c_rot)

    print(f"\n  [{rname}] ty={ty:.4f}, waist_deg={waist_deg:.1f}:")
    for p in ["LowerTorso", "UpperTorso", "Head", "LeftUpperArm", "RightUpperArm", "LeftHand", "RightHand", "LeftFoot", "RightFoot"]:
        cp, cr = wp[p]
        sz = np.array(szs[p]) * 0.5
        ys = [(cp + cr @ np.array([sx, sy, szz]))[1] for sx in (-sz[0], sz[0]) for sy in (-sz[1], sz[1]) for szz in (-sz[2], sz[2])]
        print(f"    {p:14s}: minY={min(ys):+.4f} | floorGap={min(ys)-floor_rel:+.4f} studs")
