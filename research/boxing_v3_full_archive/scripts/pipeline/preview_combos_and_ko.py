import os, glob, math
import numpy as np
from test_retarget_calibration import (
    BASE, OUT_DIR, parse_bvh, compute_fk, jmap, norm, rot_axis,
    R15_JOINTS, R15_SIZES, R15_ORDER, calibrate_accad_male2,
    retarget_accad, render_contact_sheet
)

G_ipose, leg_len, hip_y = calibrate_accad_male2()

# 1. Preview Male2_Extended_1 real 3-hit & 5-hit boxing flurries (mirrored to Orthodox!)
p_ext1 = glob.glob(os.path.join(BASE, "accad", "**", "Male2_Extended_1.bvh"), recursive=True)[0]
poses_ext1, ft_e = retarget_accad(p_ext1, G_ipose, leg_len, hip_y, mirror_to_orthodox=True)

render_contact_sheet(
    "Extended_1 Burst A (f136..168, mirrored Ortho)",
    [poses_ext1[f][2] for f in [136, 141, 147, 152, 158, 162]],
    [f"f{f}" for f in [136, 141, 147, 152, 158, 162]],
    os.path.join(OUT_DIR, "Ext1_BurstA_sheet.png")
)
render_contact_sheet(
    "Extended_1 Burst B (f280..338, mirrored Ortho)",
    [poses_ext1[f][2] for f in [284, 296, 304, 314, 322, 334]],
    [f"f{f}" for f in [284, 296, 304, 314, 322, 334]],
    os.path.join(OUT_DIR, "Ext1_BurstB_sheet.png")
)

# 2. Preview 4-way directional boxing footwork (Advance, Retreat, SideStepLeft, SideStepRight mirrored!)
for fn, title, flist in [
    ("Male2_E4_QuickAdvance.bvh", "FootworkFwd (E4 mirrored)", [25, 32, 38, 44, 50, 56]),
    ("Male2_E9_SideStepLeft.bvh", "FootworkRight (E9 mirrored)", [14, 19, 23, 27, 32, 38]),
]:
    p = glob.glob(os.path.join(BASE, "accad", "**", fn), recursive=True)[0]
    poses, ft = retarget_accad(p, G_ipose, leg_len, hip_y, mirror_to_orthodox=True)
    render_contact_sheet(
        title,
        [poses[min(f, len(poses)-1)][2] for f in flist],
        [f"f{f}" for f in flist],
        os.path.join(OUT_DIR, fn.replace(".bvh", "_sheet.png"))
    )

# 3. Retarget & preview CMU 90_16_knockdown (120Hz T-pose -> I-pose -> R15, canvas clamped!)
CMU_MAP = {
    "LowerTorso": "Hips", "UpperTorso": "Spine1", "Head": "Head",
    "LeftUpperArm": "LeftArm", "LeftLowerArm": "LeftForeArm", "LeftHand": "LeftHand",
    "RightUpperArm": "RightArm", "RightLowerArm": "RightForeArm", "RightHand": "RightHand",
    "LeftUpperLeg": "LeftUpLeg", "LeftLowerLeg": "LeftLeg", "LeftFoot": "LeftFoot",
    "RightUpperLeg": "RightUpLeg", "RightLowerLeg": "RightLeg", "RightFoot": "RightFoot",
}

def retarget_cmu(path, step=2):
    js, fr, ft = parse_bvh(path)
    fr = fr[::step]
    ft = ft * step
    pos, rot = compute_fk(js, fr)
    jm = jmap(js)
    nF = len(fr)

    # CMU zero-angle T-pose -> I-pose exact analytic calibration:
    # CMU world: +X=Left, +Y=Up, +Z=Forward
    # Arms extend along +/-X in T-pose: LeftArm +X -> -Y via Rz(-90), RightArm -X -> -Y via Rz(+90)
    # Legs splay slightly in X: measure exact angle from LeftLeg offset
    lleg_off = js[jm["LeftLeg"]]["offset"]
    leg_splay = math.degrees(math.atan2(abs(lleg_off[0]), abs(lleg_off[1])))
    G_ip = {}
    for bvh_n in set(CMU_MAP.values()):
        if bvh_n in ("LeftArm", "LeftForeArm", "LeftHand"):
            G_ip[bvh_n] = rot_axis("Z", -90.0)
        elif bvh_n in ("RightArm", "RightForeArm", "RightHand"):
            G_ip[bvh_n] = rot_axis("Z", +90.0)
        elif bvh_n in ("LeftUpLeg", "LeftLeg"):
            G_ip[bvh_n] = rot_axis("Z", -leg_splay)
        elif bvh_n in ("RightUpLeg", "RightLeg"):
            G_ip[bvh_n] = rot_axis("Z", +leg_splay)
        else:
            G_ip[bvh_n] = np.eye(3)

    # Align frame 0 facing to Roblox -Z
    lh0 = pos[0, jm["LeftUpLeg"]] - pos[0, jm["RightUpLeg"]]
    lh0[1] = 0; lh0 = norm(lh0)
    fwd0 = norm(np.array([-lh0[2], 0.0, lh0[0]]))
    up_w = np.array([0.0, 1.0, 0.0])
    z_rblx = -fwd0
    x_rblx = norm(np.cross(up_w, z_rblx))
    B = np.vstack([x_rblx, up_w, z_rblx])

    bvh_leg_len = np.linalg.norm(js[jm["LeftLeg"]]["offset"]) + np.linalg.norm(js[jm["LeftFoot"]]["offset"])
    scale = 1.9305 / bvh_leg_len
    hip0 = B @ pos[0, jm["Hips"]]

    out = []
    for f in range(nF):
        deltas = {}
        for r15_p, bvh_n in CMU_MAP.items():
            d_bvh = rot[f, jm[bvh_n]] @ G_ip[bvh_n].T
            deltas[r15_p] = B @ d_bvh @ B.T
        local_R = {}
        for p in R15_ORDER:
            par = R15_JOINTS[p][0]
            local_R[p] = deltas[p] if par == "HumanoidRootPart" else deltas[par].T @ deltas[p]

        hp = B @ pos[f, jm["Hips"]]
        lt_raw = (hp - hip0) * scale

        # Exact R15 FK + whole-body canvas floor clamp (no part sinks under -3.1924!)
        wp = {"HumanoidRootPart": (np.zeros(3), np.eye(3))}
        for p in R15_ORDER:
            par, c0, c1 = R15_JOINTS[p]
            p_pos, p_rot = wp[par]
            t_pos = lt_raw if p == "LowerTorso" else np.zeros(3)
            c_rot = p_rot @ local_R[p]
            c_pos = p_pos + p_rot @ (c0 + t_pos) - c_rot @ c1
            wp[p] = (c_pos, c_rot)

        min_y = 1e9
        for p in R15_ORDER:
            cp, cr = wp[p]
            sz = R15_SIZES[p] * 0.5
            for sx in (-sz[0], sz[0]):
                for sy in (-sz[1], sz[1]):
                    for szz in (-sz[2], sz[2]):
                        y = (cp + cr @ np.array([sx, sy, szz]))[1]
                        if y < min_y: min_y = y
        lift = max(0.0, -3.1924 - min_y) if f > 165 else (-3.1924 - min_y)
        lt_pos = lt_raw + np.array([0.0, lift, 0.0])
        for p in R15_ORDER:
            wp[p] = (wp[p][0] + np.array([0.0, lift, 0.0]), wp[p][1])
        out.append((lt_pos, local_R, wp))
    return out, ft

ko_poses, ko_ft = retarget_cmu(os.path.join(BASE, "cmu", "90_16_knockdown.bvh"), step=2)
render_contact_sheet(
    "CMU 90_16 Knockdown @60Hz (f145..250)",
    [ko_poses[f][2] for f in [145, 168, 190, 210, 228, 250]],
    [f"f{f}" for f in [145, 168, 190, 210, 228, 250]],
    os.path.join(OUT_DIR, "CMU_90_16_KO_sheet.png")
)
