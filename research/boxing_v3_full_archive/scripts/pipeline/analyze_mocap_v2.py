import os, glob, math
import numpy as np

BASE = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\mocap"

def rot_axis(axis, deg):
    r = math.radians(deg)
    c, s = math.cos(r), math.sin(r)
    if axis == "X":
        return np.array([[1,0,0],[0,c,-s],[0,s,c]], dtype=np.float64)
    elif axis == "Y":
        return np.array([[c,0,s],[0,1,0],[-s,0,c]], dtype=np.float64)
    else:
        return np.array([[c,-s,0],[s,c,0],[0,0,1]], dtype=np.float64)

def parse_bvh(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        lines = [l.strip() for l in f if l.strip()]
    joints = []
    stack = []
    i = 0
    while i < len(lines):
        toks = lines[i].split()
        cmd = toks[0]
        if cmd in ("ROOT", "JOINT"):
            parent = stack[-1] if stack else -1
            idx = len(joints)
            joints.append({"name": toks[1], "parent": parent, "offset": np.zeros(3), "channels": [], "end_offset": None})
            stack.append(idx)
        elif cmd == "End":
            stack.append(-2)
        elif cmd == "OFFSET":
            off = np.array([float(toks[1]), float(toks[2]), float(toks[3])], dtype=np.float64)
            if stack[-1] == -2:
                for p in reversed(stack[:-1]):
                    if p >= 0:
                        joints[p]["end_offset"] = off
                        break
            else:
                joints[stack[-1]]["offset"] = off
        elif cmd == "CHANNELS":
            n = int(toks[1])
            joints[stack[-1]]["channels"] = toks[2:2+n]
        elif cmd == "}":
            stack.pop()
        elif cmd == "MOTION":
            i += 1
            break
        i += 1
    n_frames = int(lines[i].split(":")[1].strip()); i += 1
    ft = float(lines[i].split(":")[1].strip()); i += 1
    data = [[float(x) for x in lines[i+k].split()] for k in range(n_frames) if i+k < len(lines)]
    return joints, np.array(data, dtype=np.float64), ft

def compute_fk(joints, frames):
    nF = len(frames)
    nJ = len(joints)
    pos = np.zeros((nF, nJ, 3), dtype=np.float64)
    rot = np.zeros((nF, nJ, 3, 3), dtype=np.float64)
    # precompute channel index slices
    ch_slices = []
    col = 0
    for j in joints:
        c = len(j["channels"])
        ch_slices.append((col, j["channels"]))
        col += c

    for f in range(nF):
        row = frames[f]
        for j_idx, j in enumerate(joints):
            c0, chs = ch_slices[j_idx]
            p_local = j["offset"].copy()
            R_local = np.eye(3)
            has_pos = False
            pos_v = np.zeros(3)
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
                pos[f, j_idx] = pos_v if has_pos else p_local
                rot[f, j_idx] = R_local
            else:
                off = pos_v if has_pos else p_local
                pos[f, j_idx] = pos[f, par] + rot[f, par] @ off
                rot[f, j_idx] = rot[f, par] @ R_local
    return pos, rot

def find_j(joints, name):
    for i, j in enumerate(joints):
        if j["name"] == name:
            return i
    return -1

# 1. Inspect ACCAD Male2 anatomical frame on D1_StandToReady (frame 0 = standing, frame -1 = ready stance)
d1_path = glob.glob(os.path.join(BASE, "accad", "**", "Male2_D1_StandToReady.bvh"), recursive=True)[0]
j_m2, fr_m2, ft_m2 = parse_bvh(d1_path)
pos_m2, rot_m2 = compute_fk(j_m2, fr_m2)
print("=== ACCAD Male2 D1_StandToReady (frame 0 standing vs frame 80 ready) ===")
for f in [0, 80]:
    pH = pos_m2[f, find_j(j_m2, "Hips")]
    pL = pos_m2[f, find_j(j_m2, "LeftUpLeg")]
    pR = pos_m2[f, find_j(j_m2, "RightUpLeg")]
    pLF = pos_m2[f, find_j(j_m2, "LeftFoot")]
    pRF = pos_m2[f, find_j(j_m2, "RightFoot")]
    pLT = pos_m2[f, find_j(j_m2, "LeftToeBase")]
    pLH = pos_m2[f, find_j(j_m2, "LeftHand")]
    pRH = pos_m2[f, find_j(j_m2, "RightHand")]
    pHd = pos_m2[f, find_j(j_m2, "Head")]
    right_vec = pR - pL; right_vec[1] = 0; right_vec /= np.linalg.norm(right_vec)
    fwd_vec = np.cross(np.array([0,1,0]), right_vec) # wait: Y x Right = Forward? Let's check toe dir!
    toe_vec = pLT - pLF; toe_vec[1] = 0; toe_vec /= np.linalg.norm(toe_vec)
    print(f"  f={f:2d}: Hips={np.round(pH,1)} | Head-Hips={np.round(pHd-pH,1)} | R-L_hip={np.round(right_vec,2)} | ToeDir={np.round(toe_vec,2)}")
    print(f"        LHand-Hips={np.round(pLH-pH,1)} | RHand-Hips={np.round(pRH-pH,1)} | LFoot-Hips={np.round(pLF-pH,1)} | RFoot-Hips={np.round(pRF-pH,1)}")

# 2. Scan key ACCAD Male2 boxing clips for peak hand velocity & stance (left-lead vs right-lead)
print("\n=== ACCAD MALE2 MOTION WINDOWS & PEAK WRIST SPEED ===")
clips = [
    "Male2_E8_Bounce.bvh",
    "Male2_E1_JabLeft.bvh", "Male2_E2_JabRight.bvh",
    "Male2_E3_CrossLeft.bvh", "Male2_E4_CrossRight.bvh",
    "Male2_E5_HookLeft.bvh", "Male2_E6_HookRight.bvh",
    "Male2_E7_UppercutLeft.bvh", "Male2_E8_UppercutRight.bvh",
    "Male2_E9_BodyHookLeft.bvh", "Male2_E10_BodyHookRight.bvh",
    "Male2_E17_BlockMiddleHigh.bvh",
    "Male2_E19_DodgeLeft.bvh", "Male2_E20_DodgeRight.bvh",
    "Male2_E21_DuckLeft.bvh", "Male2_E22_DuckRight.bvh",
    "Male2_E3_Advance.bvh", "Male2_E4_QuickAdvance.bvh",
    "Male2_E5_Retreat.bvh", "Male2_E6_QuickRetreat.bvh",
    "Male2_E9_SideStepLeft.bvh", "Male2_E10_SideStepRight.bvh",
    "Male2_D11_ReadyToTaunt1ToReady.bvh",
    "Male2_Extended_1.bvh", "Male2_Extended_2.bvh",
]
for fn in clips:
    p = glob.glob(os.path.join(BASE, "accad", "**", fn), recursive=True)[0]
    js, fr, ft = parse_bvh(p)
    pos, _ = compute_fk(js, fr)
    iH = find_j(js, "Hips")
    iLH = find_j(js, "LeftHand"); iRH = find_j(js, "RightHand")
    iLF = find_j(js, "LeftFoot"); iRF = find_j(js, "RightFoot")
    iHd = find_j(js, "Head")
    # Hand speed relative to Hips (cm/s -> m/s)
    vL = np.linalg.norm(np.diff(pos[:, iLH] - pos[:, iH], axis=0), axis=1) / ft / 100.0
    vR = np.linalg.norm(np.diff(pos[:, iRH] - pos[:, iH], axis=0), axis=1) / ft / 100.0
    vHd = np.linalg.norm(np.diff(pos[:, iHd] - pos[:, iH], axis=0), axis=1) / ft / 100.0
    # Check which foot is further forward along toe dir (frame 0)
    pLF0 = pos[0, iLF] - pos[0, iH]; pRF0 = pos[0, iRF] - pos[0, iH]
    toe0 = pos[0, find_j(js, "LeftToeBase")] - pos[0, iLF]; toe0[1] = 0
    if np.linalg.norm(toe0) > 1e-4: toe0 /= np.linalg.norm(toe0)
    lead = "L-lead(Ortho)" if np.dot(pLF0, toe0) > np.dot(pRF0, toe0) else "R-lead(South)"
    # Active window where max(vL,vR,vHd) > 0.8 m/s
    vMax = np.maximum(np.maximum(vL, vR), vHd)
    act = np.where(vMax > 0.7)[0]
    w_str = f"act=[{act[0]}..{act[-1]}]({(act[-1]-act[0])*ft:.2f}s)" if len(act) else "low-vel"
    pkL_f = int(np.argmax(vL)); pkR_f = int(np.argmax(vR))
    hip_disp = np.linalg.norm((pos[-1, iH] - pos[0, iH])[[0,2]]) / 100.0
    print(f"  {fn:34s} | {lead:13s} | vL={vL[pkL_f]:4.1f}@{pkL_f:3d} vR={vR[pkR_f]:4.1f}@{pkR_f:3d} | {w_str:24s} | dXZ={hip_disp:.2f}m")

# 3. Scan GMR Xsens 120Hz boxing clip for punch/action segments
print("\n=== GMR XSENS 120Hz BOXING SEGMENT SCAN ===")
gmr_p = os.path.join(BASE, "gmr", "xsens_boxing_120hz.bvh")
jg, frg, ftg = parse_bvh(gmr_p)
# Subsample by 2 (60 Hz) for fast scan
posg, _ = compute_fk(jg, frg[::2])
ft60 = ftg * 2
iH = find_j(jg, "Hips"); iLH = find_j(jg, "LeftWrist"); iRH = find_j(jg, "RightWrist")
iLF = find_j(jg, "LeftAnkle"); iRF = find_j(jg, "RightAnkle")
vL = np.linalg.norm(np.diff(posg[:, iLH] - posg[:, iH], axis=0), axis=1) / ft60 / 100.0
vR = np.linalg.norm(np.diff(posg[:, iRH] - posg[:, iH], axis=0), axis=1) / ft60 / 100.0
# Find local peaks > 3.0 m/s separated by >= 0.35s
vBoth = np.maximum(vL, vR)
peaks = []
f = 5
while f < len(vBoth) - 5:
    if vBoth[f] > 3.0 and vBoth[f] == np.max(vBoth[f-5:f+6]):
        hand = "L" if vL[f] >= vR[f] else "R"
        # wrist height relative to hips
        iW = iLH if hand == "L" else iRH
        rel = (posg[f, iW] - posg[f, iH]) / 100.0
        peaks.append((f * ft60, hand, vBoth[f], rel[1]))
        f += 20
    else:
        f += 1
print(f"  Total dur={len(posg)*ft60:.2f}s | Found {len(peaks)} punch bursts (>3 m/s):")
for t, h, spd, hy in peaks[:25]:
    print(f"    t={t:5.2f}s | {h}-hand | peak={spd:4.1f} m/s | relY={hy:+.2f}m")
