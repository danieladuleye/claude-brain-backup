import os, math
import numpy as np
from scipy.spatial.transform import Rotation

MOCAP_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\mocap"

def rot_axis(axis, deg):
    r = math.radians(deg); c, s = math.cos(r), math.sin(r)
    if axis == "X": return np.array([[1,0,0],[0,c,-s],[0,s,c]], dtype=np.float64)
    if axis == "Y": return np.array([[c,0,s],[0,1,0],[-s,0,c]], dtype=np.float64)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]], dtype=np.float64)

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

def norm(v):
    n = np.linalg.norm(v)
    return v / n if n > 1e-8 else np.array([0.0, 1.0, 0.0])

# 1. Exact Punch Peak Extension Analysis on ACCAD Male2 punches
print("=== 1. ACCAD MALE2 PUNCH PEAK EXTENSION & VELOCITY PROFILES (30Hz src) ===")
punches = [
    ("Jab",          "Male2_E2_JabRight.bvh",       "RightHand", "RightArm"),
    ("Cross",        "Male2_E4_CrossRight.bvh",     "RightHand", "RightArm"),
    ("LeadHook",     "Male2_E6_HookRight.bvh",      "RightHand", "RightArm"),
    ("RearUppercut", "Male2_E7_UppercutLeft.bvh",   "LeftHand",  "LeftArm"),
    ("LiverHook",    "Male2_E10_BodyHookRight.bvh", "RightHand", "RightArm"),
    ("OverhandRight","Male2_E5_HookLeft.bvh",       "LeftHand",  "LeftArm"),
]
for label, fn, h_name, s_name in punches:
    js, fr, ft = parse_bvh(os.path.join(MOCAP_DIR, "accad", fn))
    pos, _ = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}
    iH, iHa, iSh = jm["Hips"], jm[h_name], jm[s_name]
    # Forward axis from hips at frame 10
    lh = pos[10, jm["LeftUpLeg"]] - pos[10, jm["RightUpLeg"]]; lh[1] = 0; lh = norm(lh)
    fwd = norm(np.array([-lh[2], 0.0, lh[0]]))
    rel = pos[:, iHa] - pos[:, iSh]
    ext_dist = np.linalg.norm(rel, axis=1)
    fwd_proj = rel @ fwd
    y_rel = rel[:, 1]
    spd = np.linalg.norm(np.diff(pos[:, iHa] - pos[:, iH], axis=0), axis=1) / ft / 100.0
    f_max_fwd = int(np.argmax(fwd_proj))
    f_max_ext = int(np.argmax(ext_dist))
    f_max_spd = int(np.argmax(spd))
    # Find frames within 92% of max forward reach (or max extension)
    near_peak = np.where(fwd_proj >= fwd_proj[f_max_fwd] * 0.90)[0]
    print(f"  {label:13s} ({fn:27s}): nF={len(fr):2d} | maxFwd@{f_max_fwd:2d}({fwd_proj[f_max_fwd]:5.1f}cm) "
          f"maxExt@{f_max_ext:2d}({ext_dist[f_max_ext]:5.1f}cm) maxSpd@{f_max_spd:2d}({spd[f_max_spd]:4.1f}m/s) "
          f"| >=90%fwd frames={list(near_peak)}")
    # Print compact profile around peak
    w0, w1 = max(0, f_max_fwd - 10), min(len(fr) - 1, f_max_fwd + 12)
    prof = " ".join(f"{f}:{fwd_proj[f]:.0f}" for f in range(w0, w1 + 1, 2))
    print(f"     fwd_cm: {prof}")

# 2. Jump / Fall / Land exact frame landmarks
print("\n=== 2. ACCAD JUMP / LEAP / RUN / ADVANCE / RETREAT / SIDESTEP LANDMARKS ===")
loco = [
    "Male2_C19_RunToJumpToWalk.bvh",
    "Male2_B18_WalkToLeapToWalk.bvh",
    "Male2_E3_Advance.bvh",
    "Male2_E4_QuickAdvance.bvh",
    "Male2_E7_SuperFastAdvance.bvh",
    "Male2_E5_Retreat.bvh",
    "Male2_E6_QuickRetreat.bvh",
    "Male2_E9_SideStepLeft.bvh",
    "Male2_E10_SideStepRight.bvh",
    "Male2_C3_Run.bvh",
]
for fn in loco:
    js, fr, ft = parse_bvh(os.path.join(MOCAP_DIR, "accad", fn))
    pos, _ = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}
    iH, iLF, iRF = jm["Hips"], jm["LeftFoot"], jm["RightFoot"]
    hy = pos[:, iH, 1]
    lfy = pos[:, iLF, 1]
    rfy = pos[:, iRF, 1]
    min_fy = np.minimum(lfy, rfy)
    h_spd = np.linalg.norm(np.diff(pos[:, iH, [0, 2]], axis=0), axis=1) / ft / 100.0 # m/s
    # Roblox studs/s approx = m/s / 0.28
    print(f"\n  [{fn}] nF={len(fr)} ({len(fr)*ft:.2f}s @ {1/ft:.0f}Hz) | avgSpd={h_spd.mean():.2f}m/s ({h_spd.mean()/0.28:.1f} st/s) maxSpd={h_spd.max():.2f}m/s ({h_spd.max()/0.28:.1f} st/s)")
    if "Jump" in fn or "Leap" in fn:
        for f in range(0, len(fr), 2):
            if min_fy[f] > 10.0 or (f > 5 and abs(hy[f] - hy[0]) > 10.0):
                print(f"    f{f:03d} ({f*ft:4.2f}s): hipY={hy[f]:5.1f} LF_y={lfy[f]:5.1f} RF_y={rfy[f]:5.1f} hSpd={h_spd[min(f,len(h_spd)-1)]:4.2f}m/s")
    else:
        # Print foot lift peaks (step cycle detection)
        lf_v = np.linalg.norm(np.diff(pos[:, iLF, [0,2]], axis=0), axis=1) / ft / 100.0
        rf_v = np.linalg.norm(np.diff(pos[:, iRF, [0,2]], axis=0), axis=1) / ft / 100.0
        # Check foot crossing (projection onto hip left-right axis)
        lh_v = pos[:, jm["LeftUpLeg"]] - pos[:, jm["RightUpLeg"]]
        lh_v[:, 1] = 0
        lh_v = np.array([norm(v) for v in lh_v])
        lr_sep = np.sum((pos[:, iLF] - pos[:, iRF]) * lh_v, axis=1) # >0 means L foot is left of R foot
        print(f"    L-R lateral separation (cm): min={lr_sep.min():+.1f}, max={lr_sep.max():+.1f} (crossed={lr_sep.min() < 0})")
        # Find local peaks of lf_v and rf_v (swing phases)
        l_sw = [f for f in range(2, len(lf_v)-2) if lf_v[f] > 1.2 and lf_v[f] == np.max(lf_v[f-2:f+3])]
        r_sw = [f for f in range(2, len(rf_v)-2) if rf_v[f] > 1.2 and rf_v[f] == np.max(rf_v[f-2:f+3])]
        print(f"    L-foot swing peaks: {l_sw[:8]} | R-foot swing peaks: {r_sw[:8]}")

# 3. Check Male2_A9_Lie.bvh, Male2_A8_CrouchToLie.bvh, CMU 90_16_knockdown.bvh, and Male2_Extended_3.bvh (why hipY dropped to 28.4?!)
print("\n=== 3. LIE / KNOCKDOWN / EXTENDED_3 LOW-HIP SCAN ===")
for sub, fn in [("accad", "Male2_A9_Lie.bvh"), ("accad", "Male2_A8_CrouchToLie.bvh"), ("accad", "Male2_Extended_3.bvh"), ("cmu", "90_16_knockdown.bvh")]:
    js, fr, ft = parse_bvh(os.path.join(MOCAP_DIR, sub, fn))
    pos, _ = compute_fk(js, fr)
    jm = {j["name"]: i for i, j in enumerate(js)}
    iH, iHd, iSp = jm["Hips"], jm["Head"], jm.get("Spine1", jm.get("Spine", 1))
    iLF, iRF = jm["LeftFoot"], jm["RightFoot"]
    iLH, iRH = jm["LeftHand"], jm["RightHand"]
    hy = pos[:, iH, 1]
    low_fs = np.where(hy < hy.min() + 15.0)[0]
    f_mid = int(low_fs[len(low_fs)//2]) if len(low_fs) else 0
    print(f"  {sub}/{fn}: low-hip frames [{low_fs[0]}..{low_fs[-1]}] (n={len(low_fs)}) | sample f={f_mid} ({f_mid*ft:.2f}s):")
    print(f"    Y heights: Hips={pos[f_mid,iH,1]:.1f} Spine1={pos[f_mid,iSp,1]:.1f} Head={pos[f_mid,iHd,1]:.1f} "
          f"LF={pos[f_mid,iLF,1]:.1f} RF={pos[f_mid,iRF,1]:.1f} LH={pos[f_mid,iLH,1]:.1f} RH={pos[f_mid,iRH,1]:.1f}")
    # Spine vector (Hips -> Head)
    sv = norm(pos[f_mid, iHd] - pos[f_mid, iH])
    # Chest facing: cross(LeftArm - RightArm, Head - Spine1)
    sh_l = norm(pos[f_mid, jm["LeftArm"]] - pos[f_mid, jm["RightArm"]])
    chest_fwd = norm(np.cross(sh_l, norm(pos[f_mid, iHd] - pos[f_mid, iSp])))
    print(f"    SpineDir={np.round(sv,2)} | ChestNormal(front)={np.round(chest_fwd,2)} (+Y=Supine/face-up, -Y=Prone/face-down)")
