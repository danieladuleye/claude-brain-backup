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

# ==============================================================================
# 1. VERIFY CHEST FRONT ORIENTATION IN ACCAD & CMU LIE/KNOCKDOWN FILES
# ==============================================================================
print("=== 1. VERIFY STANDING CHEST NORMAL SIGN + LIE/KNOCKDOWN ORIENTATION ===")
js0, fr0, _ = parse_bvh(os.path.join(MOCAP_DIR, "accad", "Male2_D1_StandToReady.bvh"))
pos0, _ = compute_fk(js0, fr0[:2])
jm0 = {j["name"]: i for i, j in enumerate(js0)}
sh_l0 = norm(pos0[0, jm0["LeftArm"]] - pos0[0, jm0["RightArm"]])
up0 = norm(pos0[0, jm0["Head"]] - pos0[0, jm0["Spine1"]])
toe0 = norm(pos0[0, jm0["LeftToeBase"]] - pos0[0, jm0["LeftFoot"]])
# Check cross(up, sh_l) vs cross(sh_l, up) against toe0!
c1 = norm(np.cross(sh_l0, up0))
c2 = norm(np.cross(up0, sh_l0))
print(f"  Standing D1 f0: toeDir={np.round(toe0,2)} | cross(L-R, Up)={np.round(c1,2)} (dot={np.dot(c1,toe0):+.2f}) | cross(Up, L-R)={np.round(c2,2)} (dot={np.dot(c2,toe0):+.2f})")
sign_fix = 1.0 if np.dot(c1, toe0) > 0 else -1.0

for sub, fn, f_check in [
    ("accad", "Male2_A9_Lie.bvh", 45),
    ("accad", "Male2_A8_CrouchToLie.bvh", 140),
    ("cmu",   "90_16_knockdown.bvh", 500),
    ("cmu",   "90_16_knockdown.bvh", 600),
]:
    js, fr, ft = parse_bvh(os.path.join(MOCAP_DIR, sub, fn))
    pos, _ = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}
    sh_l = norm(pos[f_check, jm["LeftArm"]] - pos[f_check, jm["RightArm"]])
    up = norm(pos[f_check, jm["Head"]] - pos[f_check, jm.get("Spine1", jm.get("Spine", 1))])
    chest_front = sign_fix * norm(np.cross(sh_l, up))
    # Also check toe direction relative to foot!
    lt = jm.get("LeftToeBase", jm.get("LeftFoot", -1))
    lf = jm.get("LeftFoot", -1)
    toe_y = (pos[f_check, lt, 1] - pos[f_check, lf, 1]) if lt != lf else 0.0
    print(f"  {sub}/{fn} f{f_check}: TRUE ChestFront={np.round(chest_front,2)} ({'SUPINE/FACE-UP' if chest_front[1]>0.5 else 'PRONE/FACE-DOWN' if chest_front[1]<-0.5 else 'SIDE'}) | toeDeltaY={toe_y:+.1f}")

# ==============================================================================
# 2. UPPERCUT & COMBO EXACT PEAK ANALYSIS (ACCAD Male2)
# ==============================================================================
print("\n=== 2. UPPERCUT & EXTENDED COMBO EXACT PEAK FRAMES (30Hz src) ===")
js, fr, ft = parse_bvh(os.path.join(MOCAP_DIR, "accad", "Male2_E7_UppercutLeft.bvh"))
pos, _ = compute_fk(js, fr)
jm = {j["name"]: i for i, j in enumerate(js)}
lh = pos[10, jm["LeftUpLeg"]] - pos[10, jm["RightUpLeg"]]; lh[1] = 0; lh = norm(lh)
fwd = norm(np.array([-lh[2], 0.0, lh[0]]))
rel = pos[:, jm["LeftHand"]] - pos[:, jm["LeftArm"]]
y_hand = pos[:, jm["LeftHand"], 1] - pos[:, jm["Hips"], 1]
fwd_hand = rel @ fwd
print("  Male2_E7_UppercutLeft (f12..44):")
for f in range(12, 45, 2):
    print(f"    f{f:02d}: handRelY={y_hand[f]:+5.1f}cm  fwd={fwd_hand[f]:+5.1f}cm  hipY={pos[f,jm['Hips'],1]:5.1f}cm")

# Check Male2_E8_UppercutRight too!
js8, fr8, _ = parse_bvh(os.path.join(MOCAP_DIR, "accad", "Male2_E8_UppercutRight.bvh"))
pos8, _ = compute_fk(js8, fr8)
jm8 = {j["name"]: i for i, j in enumerate(js8)}
y_h8 = pos8[:, jm8["RightHand"], 1] - pos8[:, jm8["Hips"], 1]
print(f"  Male2_E8_UppercutRight (nF={len(fr8)}): minY={y_h8.min():+.1f}@f{np.argmin(y_h8)} maxY={y_h8.max():+.1f}@f{np.argmax(y_h8)}")

# Check Male2_E1_JabLeft and Male2_E3_CrossLeft too (native Orthodox vs mirrored!)
for fn, hn in [("Male2_E1_JabLeft.bvh", "LeftHand"), ("Male2_E3_CrossLeft.bvh", "LeftHand"), ("Male2_E9_BodyHookLeft.bvh", "LeftHand")]:
    j_, f_, _ = parse_bvh(os.path.join(MOCAP_DIR, "accad", fn))
    p_, _ = compute_fk(j_, f_)
    m_ = {j["name"]: i for i, j in enumerate(j_)}
    lh_ = p_[10, m_["LeftUpLeg"]] - p_[10, m_["RightUpLeg"]]; lh_[1] = 0; lh_ = norm(lh_)
    fw_ = norm(np.array([-lh_[2], 0.0, lh_[0]]))
    r_ = (p_[:, m_[hn]] - p_[:, m_[hn.replace("Hand", "Arm")]]) @ fw_
    print(f"  {fn:28s}: maxFwd={r_.max():+.1f}cm @ f{np.argmax(r_)}")

# ==============================================================================
# 3. CHECK ALL BLOCK CLIPS & EXTENDED_2 / EXTENDED_3 / CMU FOR HIT-REACT CANDIDATES
# ==============================================================================
print("\n=== 3. CHECK ACCAD BLOCKS / DODGES / CMU FOR COMMERCIAL-SAFE HIT-REACT / STAGGER CANDIDATES ===")
for sub, fn in [
    ("accad", "Male2_E17_BlockMiddleHigh.bvh"),
    ("accad", "Male2_E18_BlockMiddleLow.bvh"),
    ("accad", "Male2_E11_BlockLeftHigh.bvh"),
    ("accad", "Male2_E13_BlockRightHigh.bvh"),
    ("accad", "Male2_E19_DodgeLeft.bvh"),
    ("accad", "Male2_E20_DodgeRight.bvh"),
    ("accad", "Male2_E21_DuckLeft.bvh"),
    ("accad", "Male2_E22_DuckRight.bvh"),
    ("accad", "Male2_A7_Crouch.bvh"),
    ("accad", "Male2_D14_ReadyToCrouch.bvh"),
    ("cmu",   "76_04_guard.bvh"),
    ("cmu",   "77_09_duck.bvh"),
]:
    js, fr, ft = parse_bvh(os.path.join(MOCAP_DIR, sub, fn))
    pos, _ = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}
    iH, iHd = jm["Hips"], jm["Head"]
    # Head-to-hip horizontal displacement & vertical drop
    dh = pos[:, iHd] - pos[:, iH]
    hy = pos[:, iH, 1]
    print(f"  {sub:5s}/{fn:32s} | nF={len(fr):4d} ({len(fr)*ft:4.2f}s) | hipY=[{hy.min():5.1f}..{hy.max():5.1f}] | hdRelY=[{dh[:,1].min():4.1f}..{dh[:,1].max():4.1f}]")

# ==============================================================================
# 4. EXACT MATHEMATICAL PROOF & FK VERIFICATION OF SUPINE KNOCKDOWN FLOOR FLUSHNESS
# ==============================================================================
print("\n=== 4. EXACT MATHEMATICAL PROOF & FK CHECK FOR SUPINE KNOCKDOWN KO ===")
R15_ORDER = [
    "LowerTorso", "UpperTorso", "Head",
    "LeftUpperArm", "LeftLowerArm", "LeftHand",
    "RightUpperArm", "RightLowerArm", "RightHand",
    "LeftUpperLeg", "LeftLowerLeg", "LeftFoot",
    "RightUpperLeg", "RightLowerLeg", "RightFoot",
]

# Rig A: Standard Blocky R15 (Prompt spec: HipHeight=2.0, HRP.Size.Y=2.0, Root C0.Y=-0.65, C1.Y=-0.20)
# Rig B: Place1 CreateHumanoidModelFromDescription (HipHeight=2.1924, HRP.Size.Y=2.0, Root C0.Y=-1.0000, C1.Y=-0.2002)
RIGS = {
    "StandardBlocky_HH2.0": {
        "HipHeight": 2.0000,
        "HRP_Y": 2.0000,
        "joints": {
            "LowerTorso":    ("HumanoidRootPart", np.array([ 0.0000, -0.6500, 0]), np.array([ 0.0000, -0.2000, 0])),
            "UpperTorso":    ("LowerTorso",       np.array([ 0.0000,  0.2000, 0]), np.array([ 0.0000, -0.8000, 0])),
            "Head":          ("UpperTorso",       np.array([ 0.0000,  0.8000, 0]), np.array([ 0.0000, -0.6000, 0])),
            "RightUpperArm": ("UpperTorso",       np.array([ 1.0000,  0.5500, 0]), np.array([-0.5000,  0.4000, 0])),
            "RightLowerArm": ("RightUpperArm",    np.array([ 0.0000, -0.3500, 0]), np.array([ 0.0000,  0.2750, 0])),
            "RightHand":     ("RightLowerArm",    np.array([ 0.0000, -0.5300, 0]), np.array([ 0.0000,  0.1300, 0])),
            "LeftUpperArm":  ("UpperTorso",       np.array([-1.0000,  0.5500, 0]), np.array([ 0.5000,  0.4000, 0])),
            "LeftLowerArm":  ("LeftUpperArm",     np.array([ 0.0000, -0.3500, 0]), np.array([ 0.0000,  0.2750, 0])),
            "LeftHand":      ("LeftLowerArm",     np.array([ 0.0000, -0.5300, 0]), np.array([ 0.0000,  0.1300, 0])),
            "RightUpperLeg": ("LowerTorso",       np.array([ 0.5000, -0.2000, 0]), np.array([ 0.0000,  0.5000, 0])),
            "RightLowerLeg": ("RightUpperLeg",    np.array([ 0.0000, -0.5000, 0]), np.array([ 0.0000,  0.4000, 0])),
            "RightFoot":     ("RightLowerLeg",    np.array([ 0.0000, -0.5500, 0]), np.array([ 0.0000,  0.1500, 0])),
            "LeftUpperLeg":  ("LowerTorso",       np.array([-0.5000, -0.2000, 0]), np.array([ 0.0000,  0.5000, 0])),
            "LeftLowerLeg":  ("LeftUpperLeg",     np.array([ 0.0000, -0.5000, 0]), np.array([ 0.0000,  0.4000, 0])),
            "LeftFoot":      ("LeftLowerLeg",     np.array([ 0.0000, -0.5500, 0]), np.array([ 0.0000,  0.1500, 0])),
        },
        "sizes": {
            "LowerTorso": np.array([2.00, 0.40, 1.00]),
            "UpperTorso": np.array([2.00, 1.60, 1.00]),
            "Head":       np.array([1.20, 1.20, 1.20]),
            "RightUpperArm": np.array([1.00, 1.20, 1.00]), "RightLowerArm": np.array([1.00, 1.05, 1.00]), "RightHand": np.array([1.00, 0.30, 1.00]),
            "LeftUpperArm":  np.array([1.00, 1.20, 1.00]), "LeftLowerArm":  np.array([1.00, 1.05, 1.00]), "LeftHand":  np.array([1.00, 0.30, 1.00]),
            "RightUpperLeg": np.array([1.00, 1.30, 1.00]), "RightLowerLeg": np.array([1.00, 1.15, 1.00]), "RightFoot": np.array([1.00, 0.30, 1.00]),
            "LeftUpperLeg":  np.array([1.00, 1.30, 1.00]), "LeftLowerLeg":  np.array([1.00, 1.15, 1.00]), "LeftFoot":  np.array([1.00, 0.30, 1.00]),
        },
    },
    "Place1_CreateHumanoid_HH2.1924": {
        "HipHeight": 2.1924,
        "HRP_Y": 2.0000,
        "joints": {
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
        },
        "sizes": {
            "LowerTorso": np.array([1.94, 0.40, 1.00]),
            "UpperTorso": np.array([1.94, 1.70, 1.00]),
            "Head":       np.array([1.16, 1.18, 1.16]),
            "RightUpperArm": np.array([1.00, 1.19, 1.00]), "RightLowerArm": np.array([1.00, 1.06, 1.00]), "RightHand": np.array([1.00, 0.30, 1.00]),
            "LeftUpperArm":  np.array([1.00, 1.19, 1.00]), "LeftLowerArm":  np.array([1.00, 1.06, 1.00]), "LeftHand":  np.array([1.00, 0.30, 1.00]),
            "RightUpperLeg": np.array([1.00, 1.38, 1.00]), "RightLowerLeg": np.array([1.00, 1.24, 1.00]), "RightFoot": np.array([1.00, 0.31, 1.00]),
            "LeftUpperLeg":  np.array([1.00, 1.38, 1.00]), "LeftLowerLeg":  np.array([1.00, 1.24, 1.00]), "LeftFoot":  np.array([1.00, 0.31, 1.00]),
        },
    }
}

for rname, cfg in RIGS.items():
    hh = cfg["HipHeight"]; hrp_y = cfg["HRP_Y"]
    floor_rel = -(hh + hrp_y * 0.5)
    c0_y = cfg["joints"]["LowerTorso"][1][1]
    c1_y = cfg["joints"]["LowerTorso"][2][1]
    d_torso = cfg["sizes"]["UpperTorso"][2]
    # Standing rest LowerTorso center above floor:
    lt_rest_above_floor = (hh + hrp_y * 0.5) + c0_y - c1_y
    # Exact analytical supine offset at theta = +90 deg (Rx(+90): local +Y -> +Z back, local +Z -> -Y floor)
    ty_exact = -(hh + hrp_y * 0.5 + c0_y - d_torso * 0.5)

    # Test FK with natural supine KO pose:
    # LowerTorso: Rx(+90 deg) (lying flat on back)
    # UpperTorso: Identity (flat back)
    # Head: chin-tuck Rx(-9 deg) so thicker 1.20 head back doesn't dip below 1.00 torso back!
    # Arms: sprawled flat on canvas (splayed out in XY plane, ZERO downward dangle into floor!)
    # Legs: flat or slight knee arch (Hip Rx(-14 deg) flex forward/up, Knee Rx(+28 deg) bend down so heel touches floor!)
    rots = {p: np.eye(3) for p in R15_ORDER}
    rots["LowerTorso"] = rot_axis("X", +90.0)
    rots["UpperTorso"] = np.eye(3)
    # Compute exact Head pitch to make Head min_y == floor_rel!
    # In supine pose (+X right, +Y->+Z, +Z->-Y):
    # Forward chin-tuck around -X tilts Head's local +Y upward (+Y world) and lifts back of skull off floor!
    rots["Head"] = rot_axis("X", -10.0)
    # Arms splayed out flat on canvas (roll out around Z in local space -> spreads along +/-X on floor!)
    rots["LeftUpperArm"]  = rot_axis("Z", -55.0)
    rots["LeftLowerArm"]  = rot_axis("Z", -12.0) @ rot_axis("X", +10.0)
    rots["RightUpperArm"] = rot_axis("Z", +65.0)
    rots["RightLowerArm"] = rot_axis("Z", +15.0) @ rot_axis("X", +10.0)
    # Legs: Left leg straight splayed out slightly (heel flat), Right leg slight natural knee tent (heel flat!)
    rots["LeftUpperLeg"]  = rot_axis("Z", -10.0)
    rots["RightUpperLeg"] = rot_axis("Z", +12.0) @ rot_axis("X", +14.0) # wait check sign!
    # Let's check sign of leg bend in supine pose:
    # Standing: UpperLeg points along -Y. Under LowerTorso Rx(+90), -Y maps to -Z (forward along mat).
    # Local -Z (front of thigh/knee) maps to +Y (UP off mat)!
    # Rotating UpperLeg by Rx(+theta) sends local -Y toward +Z? Wait: Rx(+theta)@[0,-1,0] = [0, -cos, -sin] -> in supine (world = Rx(90)@Rx(+theta)@[0,-1,0] = Rx(90+theta)@[0,-1,0] = [0, sin(theta), -cos(theta)])!
    # YES! Positive Rx(+15) on UpperLeg lifts the knee UP (+Y world) by sin(15)!
    # And Knee flexion is negative Rx(-30) on LowerLeg (bending shin backward relative to thigh), which points shin back DOWN toward the canvas!
    rots["RightUpperLeg"] = rot_axis("Z", +10.0) @ rot_axis("X", +16.0)
    rots["RightLowerLeg"] = rot_axis("X", -32.0)
    rots["RightFoot"]     = rot_axis("X", +16.0)

    wp = {"HumanoidRootPart": (np.zeros(3), np.eye(3))}
    for p in R15_ORDER:
        par, c0, c1 = cfg["joints"][p]
        p_pos, p_rot = wp[par]
        t_pos = np.array([0.0, ty_exact, 0.0]) if p == "LowerTorso" else np.zeros(3)
        c_rot = p_rot @ rots[p]
        c_pos = p_pos + p_rot @ (c0 + t_pos) - c_rot @ c1
        wp[p] = (c_pos, c_rot)

    print(f"\n  [{rname}]")
    print(f"    HipHeight={hh:.4f}, HRP_Y={hrp_y:.4f}, floor_rel={floor_rel:.4f}, C0.Y={c0_y:.4f}, C1.Y={c1_y:.4f}")
    print(f"    Rest LowerTorso center above floor = {lt_rest_above_floor:.4f} studs")
    print(f"    EXACT Supine Root t_y_eff = {ty_exact:.4f} studs")
    for p in ["LowerTorso", "UpperTorso", "Head", "LeftUpperArm", "RightUpperArm", "LeftHand", "RightHand", "LeftFoot", "RightFoot"]:
        cp, cr = wp[p]
        sz = cfg["sizes"][p] * 0.5
        ys = [(cp + cr @ np.array([sx, sy, szz]))[1] for sx in (-sz[0], sz[0]) for sy in (-sz[1], sz[1]) for szz in (-sz[2], sz[2])]
        gap = min(ys) - floor_rel
        print(f"      {p:14s}: centerY={cp[1]:+.4f} | minY={min(ys):+.4f} | floorGap={gap:+.4f} studs")
