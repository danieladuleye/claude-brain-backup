import os, glob, math
import numpy as np
from test_retarget_calibration import (
    BASE, OUT_DIR, parse_bvh, compute_fk, jmap, norm, rot_axis,
    R15_JOINTS, R15_SIZES, R15_ORDER, calibrate_accad_male2,
    retarget_accad, render_contact_sheet
)

G_ipose, leg_len, hip_y = calibrate_accad_male2()

# Preview remaining ACCAD clips (all mirrored to Orthodox L-lead)
more_tests = [
    ("Male2_E8_Bounce.bvh", True, "Idle Bounce (E8 mirrored)", [20, 35, 50, 65, 80, 95]),
    ("Male2_E10_BodyHookRight.bvh", True, "LiverHook (E10 mirrored)", [12, 16, 20, 23, 28, 36]),
    ("Male2_E5_HookLeft.bvh", True, "Overhand/RearHook (E5 mirrored)", [16, 22, 27, 31, 38, 48]),
    ("Male2_E17_BlockMiddleHigh.bvh", True, "HighGuard (E17 mirrored)", [8, 14, 22, 32, 42, 52]),
    ("Male2_E19_DodgeLeft.bvh", True, "SlipRight (E19 mirrored)", [12, 18, 24, 32, 42, 52]),
    ("Male2_E20_DodgeRight.bvh", True, "SlipLeft (E20 mirrored)", [12, 18, 24, 32, 42, 52]),
    ("Male2_E21_DuckLeft.bvh", True, "BobWeave (E21 mirrored)", [18, 24, 30, 36, 42, 50]),
    ("Male2_D11_ReadyToTaunt1ToReady.bvh", True, "Taunt (D11 mirrored)", [38, 52, 64, 76, 90, 108]),
]
for fn, mir, title, flist in more_tests:
    p = glob.glob(os.path.join(BASE, "accad", "**", fn), recursive=True)[0]
    poses, ft = retarget_accad(p, G_ipose, leg_len, hip_y, mirror_to_orthodox=mir)
    wps = [poses[min(f, len(poses)-1)][2] for f in flist]
    lbs = [f"f{f} ({f*ft:.2f}s)" for f in flist]
    render_contact_sheet(title, wps, lbs, os.path.join(OUT_DIR, fn.replace(".bvh", "_sheet.png")))

# Also inspect Footwork clips (stride cycles in Advance / Retreat / SideStepLeft / SideStepRight)
for fn in ["Male2_E4_QuickAdvance.bvh", "Male2_E6_QuickRetreat.bvh", "Male2_E9_SideStepLeft.bvh", "Male2_E10_SideStepRight.bvh"]:
    p = glob.glob(os.path.join(BASE, "accad", "**", fn), recursive=True)[0]
    js, fr, ft = parse_bvh(p)
    pos, _ = compute_fk(js, fr)
    jm = jmap(js)
    lf_y = pos[:, jm["LeftFoot"], 1]; rf_y = pos[:, jm["RightFoot"], 1]
    hip_xz = pos[:, jm["Hips"], [0, 2]]
    spd = np.linalg.norm(np.diff(hip_xz, axis=0), axis=1) / ft / 100.0
    act = np.where(spd > 0.35)[0]
    print(f"FOOTWORK {fn:30s} | nF={len(fr):3d} | act=[{act[0] if len(act) else -1}..{act[-1] if len(act) else -1}] | maxHipSpd={spd.max():.2f}m/s | lfY=[{lf_y.min():.1f},{lf_y.max():.1f}] rfY=[{rf_y.min():.1f},{rf_y.max():.1f}]")

# Also inspect CMU 90_16_knockdown (120Hz T-pose -> I-pose) and InHAC hit reaction!
cmu_ko = os.path.join(BASE, "cmu", "90_16_knockdown.bvh")
jk, frk, ftk = parse_bvh(cmu_ko)
posk, rotk = compute_fk(jk, frk[::2]) # 60Hz
jmk = jmap(jk)
hip_yk = posk[:, jmk["Hips"], 1]
print(f"\nCMU 90_16_knockdown @60Hz: nF={len(posk)} ({len(posk)*ftk*2:.2f}s) | hipY start={hip_yk[0]:.1f} min={hip_yk.min():.1f}@{int(np.argmin(hip_yk))} end={hip_yk[-1]:.1f}")
# Find where hip starts dropping and hits floor
drop_f = int(np.where(hip_yk < hip_yk[0] - 1.5)[0][0]) if np.any(hip_yk < hip_yk[0] - 1.5) else 0
low_f = int(np.argmin(hip_yk))
print(f"  drop starts ~f{drop_f} ({drop_f/60:.2f}s), hits lowest ~f{low_f} ({low_f/60:.2f}s)")

# Also check Male2_Extended_1 for real multi-punch combo bursts!
ext_p = glob.glob(os.path.join(BASE, "accad", "**", "Male2_Extended_1.bvh"), recursive=True)[0]
je, fre, fte = parse_bvh(ext_p)
pose, _ = compute_fk(je, fre)
jme = jmap(je)
vL = np.linalg.norm(np.diff(pose[:, jme["LeftHand"]] - pose[:, jme["Hips"]], axis=0), axis=1) / fte / 100.0
vR = np.linalg.norm(np.diff(pose[:, jme["RightHand"]] - pose[:, jme["Hips"]], axis=0), axis=1) / fte / 100.0
print("\nMale2_Extended_1 punch bursts (>4 m/s):")
f = 3
while f < len(vL) - 3:
    vm = max(vL[f], vR[f])
    if vm > 4.0 and vm >= max(vL[f-3:f+4].max(), vR[f-3:f+4].max()):
        h = "L" if vL[f] >= vR[f] else "R"
        print(f"  f={f:3d} ({f*fte:5.2f}s) | {h}-hand | spd={vm:4.1f} m/s")
        f += 6
    else:
        f += 1
