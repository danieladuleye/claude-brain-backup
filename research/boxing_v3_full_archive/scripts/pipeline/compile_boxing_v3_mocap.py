"""
Compiles the 22 real-human OSU ACCAD Male2 (CC BY 3.0) V3 clips into compact
BoxingClipDataA.luau & BoxingClipDataB.luau (~15 KB each).
(The 6 *_Upper moving strikes, 7 Recv_* victim clips, and 2 floor-flush KnockdownKO/Downed clips
are synthesized at 60Hz natively inside BoxingClipBuilderV3.luau directly from these ACCAD stances!)
"""
import os, sys
sys.path.insert(0, r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2")
import compile_boxing_v3 as v3

def main():
    print("Calibrating ACCAD Male2 anatomical hinge frames...")
    G_ipose, bvh_leg_len, bvh_hip_y = v3.calibrate_accad()

    p_id, r_id, ft_id = v3.extract_accad_raw("Male2_E8_Bounce.bvh", G_ipose, bvh_leg_len, bvh_hip_y, mirror=True, align_frame=30)
    t_idle, pos_idle, rots_idle = v3.resample_clip(p_id, r_id, ft_id, [(28, 0.0), (55, 0.90), (82, 1.80)], 1.80)
    v3.apply_r15_guard_tuck(pos_idle, rots_idle, strength=0.85)
    pos_idle, rots_idle, ov_idle, wps_idle = v3.apply_r15_combat_polish(
        t_idle, pos_idle, rots_idle, pos_idle[0], {p: rots_idle[p][0] for p in v3.R15_ORDER},
        detrend_xz=True, max_xz=0.20, looped=True, clamp_pelvis_yaw_deg=10.0
    )
    STANCE_POS = pos_idle[0].copy()
    STANCE_ROTS = {p: rots_idle[p][0].copy() for p in v3.R15_ORDER}

    compiled = []
    def register(name, priority, looped, mask_name, t_dst, pos, rots, ov, wps, markers):
        b64, n_keys = v3.compress_and_pack(pos, rots, ov, mask_name, markers, looped)
        print(f"  [{name:18s}] {t_dst[-1]:4.2f}s | {len(t_dst):3d}f -> {n_keys:2d} keys | {len(b64):4d}b")
        compiled.append({"name": name, "duration": float(t_dst[-1]), "priority": priority, "looped": looped, "mask": mask_name, "markers": markers, "data": b64})
        if name in ("BoxingWalkFwd", "BoxingJump", "Cross", "RearUppercut", "OverhandRight"):
            v3.render_sheet(name, wps, t_dst, os.path.join(v3.PREVIEW_DIR, f"{name}_v3.png"))

    register("BoxingIdle", "Idle", True, None, t_idle, pos_idle, rots_idle, ov_idle, wps_idle,
             [{"t": 0.0, "name": "Bounce", "value": "Beat1"}, {"t": 0.90, "name": "Bounce", "value": "Beat2"}])

    def build_accad(name, fn, mirror, align_f, lms, dur, prio, looped, mask_name, markers,
                    tuck=0.80, active_arms=None, torque=1.0, twin=None, protract=None, elbow_ext=None,
                    max_xz=0.38, seam_s=0.065, seam_e=0.110, clamp_yaw=None, airborne_y=None, ground=True,
                    fuse_guard=False, guard_blend=0.82, bob_deg=5.0, use_hip_fwd=False):
        pr, rr, ft = v3.extract_accad_raw(fn, G_ipose, bvh_leg_len, bvh_hip_y, mirror=mirror, align_frame=align_f, use_hip_fwd=use_hip_fwd)
        td, po, ro = v3.resample_clip(pr, rr, ft, lms, dur)
        if fuse_guard:
            v3.fuse_guard_on_locomotion(ro, STANCE_ROTS, arm_blend=guard_blend, bob_deg=bob_deg, t_dst=td)
        elif tuck > 0:
            v3.apply_r15_guard_tuck(po, ro, strength=tuck, active_arm_windows=active_arms)
        po, ro, ov, wps = v3.apply_r15_combat_polish(
            td, po, ro, STANCE_POS, STANCE_ROTS,
            torque_boost=torque, torque_window=twin, protract_specs=protract, elbow_ext_specs=elbow_ext,
            detrend_xz=True, max_xz=max_xz, seam_start_s=seam_s, seam_end_s=seam_e, looped=looped,
            clamp_pelvis_yaw_deg=clamp_yaw, airborne_y_clamp=airborne_y, ground_feet=ground
        )
        register(name, prio, looped, mask_name, td, po, ro, ov, wps, markers)

    # 8 Full-Body Locomotion Clips (Zero default Roblox fallback!)
    build_accad("BoxingWalkFwd", "Male2_E4_QuickAdvance.bvh", True, 24, [(25,0.0),(34,0.28),(43,0.56)], 0.56,
                "Movement", True, None, [{"t":0.14,"name":"Step","value":"Lead"},{"t":0.42,"name":"Step","value":"Rear"}],
                tuck=0.85, max_xz=0.22, clamp_yaw=8.0)
    build_accad("BoxingWalkBack", "Male2_E6_QuickRetreat.bvh", True, 68, [(70,0.0),(80,0.28),(90,0.56)], 0.56,
                "Movement", True, None, [{"t":0.14,"name":"Step","value":"Rear"},{"t":0.42,"name":"Step","value":"Lead"}],
                tuck=0.85, max_xz=0.22, clamp_yaw=8.0)
    build_accad("BoxingWalkLeft", "Male2_E10_SideStepRight.bvh", True, 12, [(13,0.0),(22,0.25),(31,0.50)], 0.50,
                "Movement", True, None, [{"t":0.14,"name":"Step","value":"Left"}],
                tuck=0.85, max_xz=0.22, clamp_yaw=8.0)
    build_accad("BoxingWalkRight", "Male2_E9_SideStepLeft.bvh", True, 14, [(15,0.0),(24,0.25),(33,0.50)], 0.50,
                "Movement", True, None, [{"t":0.14,"name":"Step","value":"Right"}],
                tuck=0.85, max_xz=0.22, clamp_yaw=8.0)
    build_accad("BoxingRun", "Male2_C3_Run.bvh", False, 20, [(20,0.0),(28,0.26),(36,0.52)], 0.52,
                "Movement", True, None, [{"t":0.13,"name":"Step","value":"RunL"},{"t":0.39,"name":"Step","value":"RunR"}],
                max_xz=0.20, clamp_yaw=10.0, fuse_guard=True, guard_blend=0.82, bob_deg=6.0, use_hip_fwd=True)
    build_accad("BoxingJump", "Male2_C19_RunToJumpToWalk.bvh", False, 12, [(10,0.0),(14,0.10),(18,0.22),(22,0.34)], 0.34,
                "Movement", False, None, [{"t":0.08,"name":"JumpTakeoff","value":"Up"}],
                max_xz=0.14, seam_s=0.04, seam_e=0.0, airborne_y=0.22, ground=False, fuse_guard=True, guard_blend=0.86, bob_deg=2.0, use_hip_fwd=True)
    build_accad("BoxingFall", "Male2_C19_RunToJumpToWalk.bvh", False, 22, [(22,0.0),(26,0.25),(22,0.50)], 0.50,
                "Movement", True, None, [],
                max_xz=0.10, airborne_y=0.14, ground=False, fuse_guard=True, guard_blend=0.86, bob_deg=3.0, use_hip_fwd=True)
    build_accad("BoxingLand", "Male2_C19_RunToJumpToWalk.bvh", False, 34, [(32,0.0),(36,0.10),(41,0.20),(46,0.30)], 0.30,
                "Action", False, None, [{"t":0.06,"name":"LandImpact","value":"Cushion"},{"t":0.0,"name":"CancelOpen","value":"Instant"}],
                max_xz=0.14, seam_s=0.0, seam_e=0.09, fuse_guard=True, guard_blend=0.84, bob_deg=2.0, use_hip_fwd=True)

    # 6 Readable Apex-Hold Punches (with upgraded E3_CrossLeft, E8_UppercutRight, fixed Overhand peak!)
    build_accad("Jab", "Male2_E2_JabRight.bvh", True, 12,
                [(15,0.000),(20.5,0.083),(23.6,0.133),(24.5,0.167),(25.4,0.200),(31,0.317),(39,0.450)], 0.45, "Action", False, None,
                [{"t":0.067,"name":"LungeStart","value":"Jab"},{"t":0.083,"name":"SwingSFX","value":"Light"},
                 {"t":0.133,"name":"HitStart","value":"Jab"},{"t":0.167,"name":"HitApex","value":"Jab"},
                 {"t":0.200,"name":"HitEnd","value":"Jab"},{"t":0.217,"name":"CancelOpen","value":"Combo"}],
                tuck=0.78, active_arms=[("L",0.16,0.76)], torque=1.35, twin=(0.06,0.30),
                protract=[("L",0.167,0.080,0.15)], elbow_ext=[("L",0.167,0.075,-10.0)], seam_s=0.060, seam_e=0.115)
    build_accad("Cross", "Male2_E3_CrossLeft.bvh", True, 12,
                [(14,0.000),(20.5,0.117),(23.0,0.183),(23.8,0.225),(24.5,0.267),(31,0.400),(40,0.550)], 0.55, "Action", False, None,
                [{"t":0.100,"name":"LungeStart","value":"Cross"},{"t":0.117,"name":"SwingSFX","value":"Medium"},
                 {"t":0.183,"name":"HitStart","value":"Cross"},{"t":0.225,"name":"HitApex","value":"Cross"},
                 {"t":0.267,"name":"HitEnd","value":"Cross"},{"t":0.283,"name":"CancelOpen","value":"Combo"}],
                tuck=0.78, active_arms=[("R",0.18,0.80)], torque=1.32, twin=(0.10,0.38),
                protract=[("R",0.225,0.090,0.15)], elbow_ext=[("R",0.225,0.085,-11.0)], seam_s=0.060, seam_e=0.115)
    build_accad("LeadHook", "Male2_E6_HookRight.bvh", True, 16,
                [(19,0.000),(28.5,0.150),(33.0,0.217),(33.8,0.258),(34.5,0.300),(42,0.450),(52,0.600)], 0.60, "Action", False, None,
                [{"t":0.133,"name":"LungeStart","value":"LeadHook"},{"t":0.150,"name":"SwingSFX","value":"Heavy"},
                 {"t":0.217,"name":"HitStart","value":"LeadHook"},{"t":0.258,"name":"HitApex","value":"LeadHook"},
                 {"t":0.300,"name":"HitEnd","value":"LeadHook"},{"t":0.333,"name":"CancelOpen","value":"Combo"}],
                tuck=0.78, active_arms=[("L",0.20,0.82)], torque=1.34, twin=(0.13,0.42),
                protract=[("L",0.258,0.090,0.12)], seam_s=0.060, seam_e=0.115)
    build_accad("RearUppercut", "Male2_E8_UppercutRight.bvh", False, 8,
                [(8,0.000),(14.5,0.167),(19.5,0.233),(20.8,0.283),(22.0,0.333),(30,0.483),(38,0.650)], 0.65, "Action2", False, None,
                [{"t":0.150,"name":"LungeStart","value":"Uppercut"},{"t":0.167,"name":"SwingSFX","value":"Heavy"},
                 {"t":0.233,"name":"HitStart","value":"Uppercut"},{"t":0.283,"name":"HitApex","value":"Uppercut"},
                 {"t":0.333,"name":"HitEnd","value":"Uppercut"},{"t":0.367,"name":"CancelOpen","value":"Combo"}],
                tuck=0.78, active_arms=[("R",0.18,0.82)], torque=1.32, twin=(0.14,0.46),
                protract=[("R",0.283,0.095,0.13)], seam_s=0.060, seam_e=0.115)
    build_accad("LiverHook", "Male2_E10_BodyHookRight.bvh", True, 10,
                [(11,0.000),(18.5,0.133),(21.6,0.200),(22.1,0.242),(22.7,0.283),(30,0.433),(40,0.583)], 0.58, "Action2", False, None,
                [{"t":0.117,"name":"LungeStart","value":"Liver"},{"t":0.133,"name":"SwingSFX","value":"Heavy"},
                 {"t":0.200,"name":"HitStart","value":"Liver"},{"t":0.242,"name":"HitApex","value":"Liver"},
                 {"t":0.283,"name":"HitEnd","value":"Liver"},{"t":0.317,"name":"CancelOpen","value":"Combo"}],
                tuck=0.78, active_arms=[("L",0.18,0.80)], torque=1.34, twin=(0.12,0.40),
                protract=[("L",0.242,0.090,0.12)], seam_s=0.060, seam_e=0.115)
    build_accad("OverhandRight", "Male2_E5_HookLeft.bvh", True, 15,
                [(17,0.000),(24.5,0.217),(27.6,0.300),(28.3,0.350),(29.0,0.400),(39,0.567),(52,0.717)], 0.72, "Action2", False, None,
                [{"t":0.183,"name":"LungeStart","value":"Overhand"},{"t":0.217,"name":"SwingSFX","value":"Heavy"},
                 {"t":0.300,"name":"HitStart","value":"FinisherCross"},{"t":0.350,"name":"HitApex","value":"FinisherCross"},
                 {"t":0.400,"name":"HitEnd","value":"FinisherCross"},{"t":0.450,"name":"CancelOpen","value":"Combo"}],
                tuck=0.78, active_arms=[("R",0.20,0.84)], torque=1.38, twin=(0.18,0.50),
                protract=[("R",0.350,0.100,0.15)], seam_s=0.060, seam_e=0.115)

    # 2 Readable Real-Human Combos
    build_accad("Combo_1232", "Male2_Extended_1.bvh", True, 132,
                [(134,0.00),(140,0.12),(143.3,0.18),(144.3,0.23),(150,0.40),(153.5,0.47),(154.5,0.53),(160,0.68),(162.3,0.75),(163.5,0.85),(169,1.08),(175,1.35)],
                1.35, "Action2", False, None,
                [{"t":0.13,"name":"LungeStart","value":"Jab"},{"t":0.18,"name":"HitStart","value":"Jab"},{"t":0.23,"name":"HitEnd","value":"Jab"},
                 {"t":0.41,"name":"LungeStart","value":"Cross"},{"t":0.47,"name":"HitStart","value":"Cross"},{"t":0.53,"name":"HitEnd","value":"Cross"},
                 {"t":0.69,"name":"LungeStart","value":"FinisherCross"},{"t":0.75,"name":"HitStart","value":"FinisherCross"},{"t":0.85,"name":"HitEnd","value":"FinisherCross"},
                 {"t":0.95,"name":"CancelOpen","value":"Combo"}],
                tuck=0.65, active_arms=[("B",0.08,0.88)], torque=1.28, twin=(0.12,1.05),
                protract=[("L",0.20,0.06,0.13),("R",0.50,0.06,0.13),("L",0.80,0.08,0.15)], max_xz=0.45, seam_s=0.075, seam_e=0.15)
    build_accad("Combo_PeekABoo", "Male2_Extended_1.bvh", True, 276,
                [(278,0.00),(283.5,0.18),(284.8,0.23),(298,0.42),(300.2,0.50),(301.2,0.55),(309.5,0.80),(310.8,0.85),(320,1.08),(321.8,1.18),(323.0,1.28),(334,1.50),(344,1.72)],
                1.72, "Action2", False, None,
                [{"t":0.14,"name":"LungeStart","value":"Jab"},{"t":0.18,"name":"HitStart","value":"Jab"},
                 {"t":0.45,"name":"LungeStart","value":"Cross"},{"t":0.50,"name":"HitStart","value":"Cross"},
                 {"t":0.80,"name":"HitStart","value":"LeadHook"},
                 {"t":1.12,"name":"LungeStart","value":"FinisherHook"},{"t":1.18,"name":"HitStart","value":"FinisherHook"},{"t":1.28,"name":"HitEnd","value":"FinisherHook"},
                 {"t":1.36,"name":"CancelOpen","value":"Combo"}],
                tuck=0.65, active_arms=[("B",0.08,0.90)], torque=1.26, twin=(0.12,1.40),
                protract=[("L",0.20,0.06,0.12),("R",0.52,0.06,0.12),("L",0.82,0.06,0.13),("R",1.22,0.08,0.15)], max_xz=0.48, seam_s=0.075, seam_e=0.16)

    # 5 Defense & Taunt
    build_accad("HighGuard", "Male2_E17_BlockMiddleHigh.bvh", True, 8, [(20,0.0),(28,0.45),(36,0.90)], 0.90,
                "Action", True, "UPPER", [], tuck=0.25, max_xz=0.08)
    build_accad("SlipLeft", "Male2_E20_DodgeRight.bvh", True, 12, [(14,0.0),(26,0.11),(36,0.24),(50,0.42)], 0.42,
                "Action2", False, None, [{"t":0.015,"name":"SlipStart","value":"Left"},{"t":0.030,"name":"IFrameStart","value":"SlipLeft"},{"t":0.240,"name":"IFrameEnd","value":"SlipLeft"},{"t":0.220,"name":"CancelOpen","value":"Counter"}],
                tuck=0.85, torque=1.25, twin=(0.04,0.34), seam_s=0.035, seam_e=0.10)
    build_accad("SlipRight", "Male2_E19_DodgeLeft.bvh", True, 12, [(14,0.0),(28,0.11),(38,0.24),(52,0.42)], 0.42,
                "Action2", False, None, [{"t":0.015,"name":"SlipStart","value":"Right"},{"t":0.030,"name":"IFrameStart","value":"SlipRight"},{"t":0.240,"name":"IFrameEnd","value":"SlipRight"},{"t":0.220,"name":"CancelOpen","value":"Counter"}],
                tuck=0.85, torque=1.25, twin=(0.04,0.34), seam_s=0.035, seam_e=0.10)
    build_accad("BobAndWeave", "Male2_E21_DuckLeft.bvh", True, 18, [(20,0.0),(28,0.13),(36,0.27),(43,0.41),(49,0.56)], 0.56,
                "Action2", False, None, [{"t":0.025,"name":"SlipStart","value":"Weave"},{"t":0.045,"name":"IFrameStart","value":"Weave"},{"t":0.350,"name":"IFrameEnd","value":"Weave"},{"t":0.340,"name":"CancelOpen","value":"Counter"}],
                tuck=0.85, max_xz=0.35, seam_s=0.045, seam_e=0.115)
    build_accad("GloveTapTaunt", "Male2_D11_ReadyToTaunt1ToReady.bvh", True, 35, [(38,0.0),(54,0.30),(68,0.58),(82,0.84),(96,1.08),(112,1.30)], 1.30,
                "Action2", False, None, [{"t":0.58,"name":"GloveTap","value":"Beckon1"},{"t":0.84,"name":"GloveTap","value":"Beckon2"}],
                tuck=0.70, active_arms=[("B",0.14,0.86)], seam_s=0.08, seam_e=0.14)

    # Also render quick visual proof of Floor-Flush KnockdownKO + Recv_LiverShot!
    ko_data, _ = v3.build_supine_ko_suite(STANCE_POS, STANCE_ROTS)
    v3.render_sheet("KnockdownKO", ko_data[4], ko_data[0], os.path.join(v3.PREVIEW_DIR, "KnockdownKO_v3.png"))

    chunks = [("BoxingClipDataA", compiled[:11]), ("BoxingClipDataB", compiled[11:])]
    tot = 0.0
    for mod_name, subset in chunks:
        lines = [
            "--!strict",
            f"-- Boxing Suite V3 Real-MoCap Cubic S^3 Control Keys ({mod_name}).",
            "-- 100% Commercial-Safe: OSU ACCAD Male2 (CC BY 3.0).",
            f"local {mod_name} = {{",
            "\tFPS = 60,",
            "\tCLIPS = {",
        ]
        for c in subset:
            m_str = ", ".join(f'{{ t = {m["t"]:.4f}, name = "{m["name"]}", value = "{m["value"]}" }}' for m in c["markers"])
            mk = f'"{c["mask"]}"' if c["mask"] else "nil"
            lines.append(f'\t\t{{ name = "{c["name"]}", duration = {c["duration"]:.4f}, priority = "{c["priority"]}", looped = {"true" if c["looped"] else "false"}, mask = {mk}, markers = {{ {m_str} }}, data = "{c["data"]}" }},')
        lines += ["\t},", "}", f"return {mod_name}"]
        p = os.path.join(v3.BASE_DIR, f"{mod_name}.luau")
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        sz = os.path.getsize(p) / 1024.0
        tot += sz
        print(f"Wrote {mod_name}.luau ({len(subset)} clips, {sz:.2f} KB)")
    print(f"TOTAL V3 MOCAP PAYLOAD: {len(compiled)} real-mocap clips = {tot:.2f} KB!")

if __name__ == "__main__":
    main()
