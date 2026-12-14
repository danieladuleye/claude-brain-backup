import json, os, sys
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
from sakuga_rig import solve_pose, VerletScarf
from sakuga_poses import (
    Cam, op_fill, op_ink_multi, mk_stroke, draw_solved_fighter, audit_all_poses
)

named, issues = audit_all_poses()
print(f"Audited {len(named)} poses, issues={len(issues)}")
for iss in issues:
    print("ISSUE:", iss)

# Pair up key poses side-by-side in arena so we can inspect EVERY key pose at a glance in Krita!
pairs = [
    ("0_STANCE", "CR_STANCE", "CY_STANCE"),
    ("1_COIL", "CR_COIL", "CY_COIL"),
    ("2_DASH_WEAVE", "CR_DASH", "CY_WEAVE"),
    ("3_JAB_WEAVE", "CR_JAB", "CY_WEAVE"),
    ("4_CROSS_DUCK", "CR_CROSS", "CY_DUCK"),
    ("5_KICK_W_DUCK", "CR_KICK_W", "CY_DUCK"),
    ("6_KICK_COUNTER", "CR_KICK", "CY_COUNTER"),
    ("7_PARRY_CLASH", "CR_PARRY", "CY_CLASH"),
    ("8_CLASH_SYMM", "CR_CLASH", "CY_CLASH"),
    ("9_SLIP_CLEAVE_UP", "CR_SLIP", "CY_CLEAVE_UP"),
    ("10_SLIP_CLEAVE_DN", "CR_SLIP", "CY_CLEAVE_DN"),
    ("11_UP_SMEAR", "CR_UP_SMEAR", "CY_UP_HIT"),
    ("12_UPPERCUT", "CR_UPPER", "CY_UP_HIT"),
    ("13_AIR_KNEE", "CR_AIR_KNEE", "CY_UP_HIT"),
    ("14_AIR_HEEL", "CR_AIR_HEEL", "CY_UP_HIT"),
    ("15_CRATER_STR", "CR_CRATER_STR", "CY_DOWNED"),
    ("16_FLIP_MID", "CR_FLIP_MID", "CY_DOWNED"),
    ("17_HERO_CROUCH", "CR_HERO_CROUCH", "CY_DOWNED"),
    ("18_HERO_RISE", "CR_HERO_RISE", "CY_DOWNED"),
]

import sakuga_poses as sp
ops = [{"tool": "create_layer", "args": {"name": "PoseCheck", "type": "paintlayer"}}]
cam = Cam(960, 560, 1.0, 0.0)
scarf = VerletScarf()

for f, (label, cr_n, cy_n) in enumerate(pairs):
    ops.append({"tool": "animation_set", "args": {"frame": f}})
    ops.append({"tool": "keyframe", "args": {"frame": f, "kind": "blank", "layer": "PoseCheck"}})
    ops.append(op_fill("PoseCheck", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0c111c"))
    ops.append(op_fill("PoseCheck", [[0, 800], [1920, 800], [1920, 1080], [0, 1080]], "#06080d"))
    ops.append(op_ink_multi("PoseCheck", [mk_stroke([[0, 800], [1920, 800]], "#475569", 4.0)]))
    cr = getattr(sp, cr_n)
    cy = getattr(sp, cy_n)
    sc = solve_pose(cr)
    sy = solve_pose(cy)
    sc_scarf = scarf.step(sc["neck"], wind_x=-14.0, wind_y=4.0, scale=sc["scale"], phase=f * 0.4)
    # Faint plumb-line indicator under heads so we can literally see balance in the sheet
    ops.append(op_ink_multi("PoseCheck", [
        mk_stroke([[sc["head_c"][0], sc["head_c"][1]], [sc["head_c"][0], 815]], "#475569", 2.0, opacity=0.45),
        mk_stroke([[sy["head_c"][0], sy["head_c"][1]], [sy["head_c"][0], 815]], "#475569", 2.0, opacity=0.45),
    ]))
    draw_solved_fighter(ops, "PoseCheck", cam, "#ef233c", "#9b1126", "#ff758f", sc, sc_scarf)
    draw_solved_fighter(ops, "PoseCheck", cam, "#06d6e0", "#087f8c", "#a5f3fc", sy)

with open(r"C:\Users\Eriol\KritaMCP\pose_verify_chunk.json", "w", encoding="utf-8") as fp:
    json.dump(ops, fp)
print(f"Wrote {len(pairs)} pose verification frames, {len(ops)} ops")
