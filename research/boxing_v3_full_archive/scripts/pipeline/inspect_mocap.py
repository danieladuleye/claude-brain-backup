import os, glob, math
import numpy as np

BASE = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\mocap"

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
            name = toks[1]
            parent = stack[-1] if stack else -1
            idx = len(joints)
            joints.append({
                "name": name, "parent": parent, "offset": np.zeros(3),
                "channels": [], "end_offset": None
            })
            stack.append(idx)
        elif cmd == "End":
            # End Site
            stack.append(-2)
        elif cmd == "OFFSET":
            off = np.array([float(toks[1]), float(toks[2]), float(toks[3])])
            if stack[-1] == -2:
                # attach to previous real joint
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
    frame_time = float(lines[i].split(":")[1].strip()); i += 1
    data = []
    for k in range(n_frames):
        if i + k < len(lines):
            data.append([float(x) for x in lines[i + k].split()])
    arr = np.array(data, dtype=np.float64)
    return joints, arr, frame_time

def dump_skeleton(label, path):
    joints, arr, ft = parse_bvh(path)
    print(f"\n=== {label}: {os.path.basename(path)} | frames={len(arr)} | fps={1/ft:.1f} | dur={len(arr)*ft:.2f}s ===")
    for idx, j in enumerate(joints):
        p_name = joints[j["parent"]]["name"] if j["parent"] >= 0 else "NONE"
        off = j["offset"]
        end = f" end={np.round(j['end_offset'],2).tolist()}" if j["end_offset"] is not None else ""
        print(f"  [{idx:2d}] {j['name']:18s} <- {p_name:15s} | off={np.round(off,2).tolist()}{end} | ch={j['channels']}")

# Inspect one file from each dataset
accad_jab = glob.glob(os.path.join(BASE, "accad", "**", "Male2_E1_JabLeft.bvh"), recursive=True)[0]
dump_skeleton("ACCAD Male2", accad_jab)
dump_skeleton("GMR Xsens 120Hz", os.path.join(BASE, "gmr", "xsens_boxing_120hz.bvh"))
dump_skeleton("CMU 90_16 KO", os.path.join(BASE, "cmu", "90_16_knockdown.bvh"))
dump_skeleton("InHAC Hit", os.path.join(BASE, "inhac", "inhac_hit_left_52_C1.bvh"))

# List duration/frames of all key ACCAD Male2 boxing files
print("\n=== ACCAD MALE2 BOXING CATALOG ===")
wanted = [
    "Male2_E8_Bounce.bvh", "Male2_D1_StandToReady.bvh",
    "Male2_E1_JabLeft.bvh", "Male2_E2_JabRight.bvh",
    "Male2_E3_CrossLeft.bvh", "Male2_E4_CrossRight.bvh",
    "Male2_E5_HookLeft.bvh", "Male2_E6_HookRight.bvh",
    "Male2_E7_UppercutLeft.bvh", "Male2_E8_UppercutRight.bvh",
    "Male2_E9_BodyHookLeft.bvh", "Male2_E10_BodyHookRight.bvh",
    "Male2_E13_BodyCrossLeft.bvh", "Male2_E14_BodyCrossRight.bvh",
    "Male2_E17_BlockMiddleHigh.bvh", "Male2_E11_BlockLeftHigh.bvh", "Male2_E13_BlockRightHigh.bvh",
    "Male2_E19_DodgeLeft.bvh", "Male2_E20_DodgeRight.bvh",
    "Male2_E21_DuckLeft.bvh", "Male2_E22_DuckRight.bvh",
    "Male2_E3_Advance.bvh", "Male2_E4_QuickAdvance.bvh",
    "Male2_E5_Retreat.bvh", "Male2_E6_QuickRetreat.bvh",
    "Male2_E9_SideStepLeft.bvh", "Male2_E10_SideStepRight.bvh",
    "Male2_D11_ReadyToTaunt1ToReady.bvh", "Male2_D9_Victory1.bvh",
    "Male2_Extended_1.bvh", "Male2_Extended_2.bvh", "Male2_Extended_3.bvh",
]
for fn in wanted:
    matches = glob.glob(os.path.join(BASE, "accad", "**", fn), recursive=True)
    if matches:
        j, a, ft = parse_bvh(matches[0])
        print(f"  {fn:36s} | {len(a):4d} frames | {len(a)*ft:5.2f}s @ {1/ft:.0f}fps")
    else:
        print(f"  {fn:36s} | NOT FOUND")
