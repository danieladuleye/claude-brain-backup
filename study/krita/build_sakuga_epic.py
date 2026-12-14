import sys, json, math, os, random
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")

from sakuga_rig import solve_pose, interp_pose_params, ease, lerp, clamp, VerletScarf
from sakuga_poses import (
    Cam, op_stroke, op_fill, op_ink_multi, mk_stroke, organic_blob, circle_poly,
    ground_lock, draw_solved_fighter, P, cy_air,
    CR_STANCE, CR_COIL, CR_DASH, CR_JAB, CR_CROSS, CR_KICK_W, CR_KICK, CR_PARRY,
    CR_CLASH, CR_SLIP, CR_UP_SMEAR, CR_UPPER, CR_AIR_KNEE, CR_AIR_HEEL,
    CR_CRATER_STR, CR_FLIP_A, CR_FLIP_B, CR_FLIP_C, CR_HERO_CROUCH, CR_HERO_RISE,
    CY_STANCE, CY_COIL, CY_WEAVE, CY_DUCK, CY_COUNTER, CY_CLASH,
    CY_CLEAVE_UP, CY_CLEAVE_DN, CY_UP_HIT, CY_DOWNED,
)

OUT_DIR = r"C:\Users\Eriol\KritaMCP"

def draw_bg(ops, cam, ground_y=800, mode="arena", f=0, shadows=(), pitch_blend=0.0):
    if mode == "sky_orbit":
        ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0b1324"))
        ops.append(op_stroke("BG_Arena", [(180, 920, 0.5), (960, 520, 1.0), (1760, 130, 0.5)], "#1d4ed8", 680, opacity=0.34, preset="b) Airbrush Soft"))
        rng = random.Random(550 + f * 5)
        ang = math.radians(-26 + cam.tilt * 0.9)
        lines = []
        for _ in range(16):
            y0 = rng.randint(-120, 1200)
            x0 = rng.randint(-220, 1480)
            ln = rng.randint(520, 1180)
            lines.append(mk_stroke([[x0, y0], [x0 + ln * math.cos(ang), y0 + ln * math.sin(ang)]],
                                   rng.choice(["#334155", "#475569", "#64748b", "#38bdf8"]), rng.randint(4, 15), 0.45, 0.45, rng.uniform(0.32, 0.70), 1))
        ops.append(op_ink_multi("BG_Arena", lines))
        # Shattered airborne arena rock chunks tumbling past in perspective
        for bx, by, bw, bh, rot in [(280, 240, 64, 44, f * 2.8), (1560, 280, 78, 54, -f * 2.2), (1440, 830, 52, 38, f * 3.4), (360, 790, 68, 48, -f * 2.0)]:
            c = cam.xform(bx, by)
            ops.append(op_fill("BG_Arena", circle_poly(c[0], c[1], bw * cam.zoom, bh * cam.zoom, rot_deg=rot, steps=5), "#111827", opacity=0.90))
        return

    if mode == "birdseye":
        ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#080c14"))
        bcx, bcy = cam.xform(960, 560)
        ry_scale = lerp(0.75, 0.34, pitch_blend)
        ops.append(op_fill("BG_Arena", circle_poly(bcx, bcy, 760 * cam.zoom, 760 * ry_scale * cam.zoom, steps=32), "#111827"))
        lines = [
            mk_stroke(circle_poly(bcx, bcy, 580 * cam.zoom, 580 * ry_scale * cam.zoom, steps=28) + [[bcx + 580 * cam.zoom, bcy]], "#1e293b", 5, opacity=0.78),
            mk_stroke(circle_poly(bcx, bcy, 330 * cam.zoom, 330 * ry_scale * cam.zoom, steps=24) + [[bcx + 330 * cam.zoom, bcy]], "#334155", 4, opacity=0.72),
            mk_stroke(circle_poly(bcx, bcy, 150 * cam.zoom, 150 * ry_scale * cam.zoom, steps=20) + [[bcx + 150 * cam.zoom, bcy]], "#475569", 3.5, opacity=0.65),
        ]
        for deg in range(0, 360, 45):
            r = math.radians(deg)
            lines.append(mk_stroke([[bcx + 85 * math.cos(r), bcy + 85 * ry_scale * math.sin(r)],
                                    [bcx + 710 * math.cos(r), bcy + 710 * ry_scale * math.sin(r)]], "#1e293b", 4, opacity=0.66))
        ops.append(op_ink_multi("BG_Arena", lines))
        return

    # Ground Arena with perspective shattered pillars + floor perspective flagstones
    ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0c111c"))
    hz = cam.xform(960, ground_y)
    ops.append(op_stroke("BG_Arena", [(hz[0] - 540, hz[1] - 40, 0.6), (hz[0], hz[1] - 80, 1.0), (hz[0] + 540, hz[1] - 40, 0.6)],
                         "#2b3d5e", 720 * cam.zoom, opacity=0.44, preset="b) Airbrush Soft"))
    # Perspective jagged monolith ruins framing the arena
    for mx, mw, mh in [(140, 105, 285), (390, 68, 175), (610, 48, 118), (1320, 52, 128), (1495, 82, 225), (1715, 118, 305)]:
        pts = cam.xform_xy([(mx, ground_y + 16), (mx + 12, ground_y - mh), (mx + mw * 0.62, ground_y - mh - 28), (mx + mw, ground_y - mh + 18), (mx + mw + 14, ground_y + 16)])
        ops.append(op_fill("BG_Arena", pts, "#090d16", opacity=0.96))
    ops.append(op_fill("BG_Arena", cam.xform_xy([(-1500, ground_y), (3500, ground_y), (3500, ground_y + 2200), (-1500, ground_y + 2200)]), "#06080d"))
    lines = [
        mk_stroke(cam.xform_xy([(-400, ground_y), (960, ground_y - 2), (2300, ground_y + 1)]), "#334155", 4 * cam.zoom, opacity=0.62),
        mk_stroke(cam.xform_xy([(-200, ground_y + 90), (2120, ground_y + 90)]), "#111827", 2.5 * cam.zoom, opacity=0.55),
    ]
    for rx_off in (-520, -260, 0, 260, 520):
        lines.append(mk_stroke(cam.xform_xy([(960 + rx_off, ground_y), (960 + rx_off * 1.95, ground_y + 280)]), "#161d2e", 3 * cam.zoom, opacity=0.58))
    ops.append(op_ink_multi("BG_Arena", lines))
    for sx, sc_w in shadows:
        c = cam.xform(sx, ground_y + 2)
        ops.append(op_fill("BG_Arena", circle_poly(c[0], c[1], 74 * cam.zoom * sc_w, 10 * cam.zoom * sc_w, cam.tilt), "#030407", 0.85))

def draw_smooth_impact(ops, cam, stage, focal, f, sc, sy, sc_scarf):
    fx, fy = cam.xform(*focal)
    rng = random.Random(1000 + f * 29)
    if stage == "flare":
        ops.append(op_fill("Impact_Flash", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#05070e"))
        draw_solved_fighter(ops, "Impact_Flash", cam, "#ef233c", "#9b1126", "#ff758f", sc, sc_scarf)
        draw_solved_fighter(ops, "Impact_Flash", cam, "#06d6e0", "#087f8c", "#a5f3fc", sy)
        ops.append(op_stroke("Impact_Flash", [(fx, fy, 1.0), (fx + 2, fy + 2, 1.0)], "#38bdf8", 210, opacity=0.65, preset="b) Airbrush Soft"))
        # Crisp geometric radial starburst needles (filled wedges always render razor sharp at 24fps!)
        n_rays = 18
        star_pts = []
        for k in range(n_rays * 2):
            a = math.radians(k * (180.0 / n_rays) + (rng.uniform(-4, 4) if k % 2 == 0 else 0))
            if k % 2 == 0:
                r = rng.uniform(220, 440) if (k // 2) % 3 == 0 else rng.uniform(110, 210)
            else:
                r = rng.uniform(24, 42)
            star_pts.append([round(fx + r * math.cos(a), 1), round(fy + r * math.sin(a), 1)])
        ops.append(op_fill("Impact_Flash", star_pts, "#ffffff", opacity=0.96))
        return

    if stage in ("black", "white"):
        bg_c = "#030407" if stage == "black" else "#f8fafc"
        fg_c = "#f8fafc" if stage == "black" else "#05070c"
        acc_c = "#fb7185" if stage == "black" else "#0284c7"
        ops.append(op_fill("Impact_Flash", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], bg_c))
        # High-contrast radial manga speed wedges around the viewport aiming right at focal impact
        for i in range(22):
            a = math.radians(i * (360.0 / 22.0) + rng.uniform(-4.5, 4.5))
            r_in = rng.uniform(230, 460) if stage == "black" else rng.uniform(190, 390)
            r_out = 1350.0
            half_w = rng.uniform(0.012, 0.036) if (i % 3 != 0) else rng.uniform(0.045, 0.075)
            p_tip = [round(fx + r_in * math.cos(a), 1), round(fy + r_in * math.sin(a), 1)]
            p_l = [round(fx + r_out * math.cos(a - half_w), 1), round(fy + r_out * math.sin(a - half_w), 1)]
            p_r = [round(fx + r_out * math.cos(a + half_w), 1), round(fy + r_out * math.sin(a + half_w), 1)]
            ops.append(op_fill("Impact_Flash", [p_tip, p_l, p_r], fg_c, opacity=0.95))

        strokes = []
        # Broken kinetic shockwave ring arcs + jagged lightning cracks
        for arc_s, arc_e, rad in [(15, 115, 240), (140, 245, 275), (270, 350, 235)]:
            arc_pts = [[fx + rad * math.cos(math.radians(a)), fy + rad * math.sin(math.radians(a))] for a in range(arc_s, arc_e, 14)]
            strokes.append(mk_stroke(arc_pts, acc_c, 10, 0.25, 0.25, 0.94, 1))
        for _ in range(5):
            a0 = math.radians(rng.uniform(0, 360))
            pts = [[fx + 35 * math.cos(a0), fy + 35 * math.sin(a0)]]
            for st in range(1, 5):
                r = 35 + st * rng.uniform(85, 145)
                pts.append([fx + r * math.cos(a0 + rng.uniform(-0.22, 0.22)), fy + r * math.sin(a0 + rng.uniform(-0.22, 0.22))])
            strokes.append(mk_stroke(pts, acc_c, rng.uniform(6, 12), 0.15, 0.45, smoothing=0))
        ops.append(op_ink_multi("Impact_Flash", strokes))
        if sc:
            draw_solved_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, sc, sc_scarf)
        if sy:
            draw_solved_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, sy)
        return

    # stage == "rim"
    ops.append(op_ink_multi("Scene_FX", [
        mk_stroke(circle_poly(fx, fy, 215, 215, steps=24) + [[fx + 215, fy]], "#ffffff", 14, opacity=0.88),
        mk_stroke(circle_poly(fx, fy, 275, 275, steps=24) + [[fx + 275, fy]], "#38bdf8", 8, opacity=0.72),
    ]))
    ops.append(op_stroke("Scene_FX", [(fx, fy, 1.0), (fx + 2, fy + 2, 1.0)], "#fb7185", 230, opacity=0.45, preset="b) Airbrush Soft"))

def draw_ducvu_explosion(ops, cam, cx, ground_y, t_norm, f):
    expand = math.sin(min(1.0, t_norm * 1.1) * math.pi * 0.5)
    rise = lerp(0, 265, t_norm ** 1.05)
    smoke_fade = clamp(1.0 - max(0.0, t_norm - 0.44) / 0.54, 0.08, 1.0)
    fire_fade = clamp(1.0 - max(0.0, t_norm - 0.14) / 0.45, 0.0, 1.0)

    for dir_s in (-1, 1):
        for p_i, (off_d, r_d, y_d) in enumerate([(135, 65, -24), (275, 48, -15)]):
            dx = dir_s * (45 + off_d * (0.35 + 1.2 * t_norm))
            rad = r_d * (0.6 + 0.55 * expand) * (1.0 - 0.35 * t_norm)
            ops.append(op_fill("Scene_FX", cam.xform_xy(organic_blob(cx + dx, ground_y + y_d - rise * 0.12, rad * 1.4, rad * 0.65, seed=300 + p_i * 7 + dir_s)), "#1e293b", opacity=0.8 * smoke_fade))

    puffs = [(-135, -90, 96, 85, 0.65, 1.1, 11), (140, -105, 92, 82, 0.70, 1.15, 12),
             (-55, -210, 115, 105, 1.08, 0.85, 13), (75, -225, 110, 98, 1.12, 0.90, 14),
             (10, -305, 125, 110, 1.38, 0.65, 15)]
    for dx, dy, rx, ry, rm, sm, sd in puffs:
        px = cx + dx * (0.35 + 0.85 * expand + 0.35 * t_norm * sm)
        py = ground_y + dy * (0.30 + 0.75 * expand) - rise * rm
        prx = rx * (0.55 + 0.65 * expand) * (1.0 + 0.18 * t_norm)
        pry = ry * (0.55 + 0.65 * expand)
        ops.append(op_fill("Scene_FX", cam.xform_xy(organic_blob(px, py, prx, pry, seed=sd)), "#1e1b4b", opacity=0.88 * smoke_fade))
        if fire_fade > 0.05:
            ops.append(op_fill("Scene_FX", cam.xform_xy(organic_blob(px * 0.98 + cx * 0.02, py + pry * 0.22, prx * 0.78, pry * 0.68, seed=sd + 50)), "#be123c", opacity=0.88 * fire_fade))

    if fire_fade > 0.05:
        for dx, dy, rx, ry, sd in [(-55, -75, 78, 72, 21), (65, -80, 74, 68, 22), (0, -135, 88, 92, 23)]:
            ops.append(op_fill("Scene_FX", cam.xform_xy(organic_blob(cx + dx * (0.4 + 0.6 * expand), ground_y + dy * (0.4 + 0.6 * expand) - rise * 0.3, rx * fire_fade, ry * fire_fade, seed=sd)), "#fb7185", opacity=0.92 * fire_fade))
        core_r = 76 * (1.0 - 0.55 * t_norm) * fire_fade
        ops.append(op_fill("Scene_FX", cam.xform_xy(organic_blob(cx, ground_y - 45 * expand, core_r * 1.15, core_r * 0.9, seed=99)), "#fff1f2", opacity=0.98 * fire_fade))

    rng = random.Random(777)
    for s_i in range(6):
        ang = math.radians(-165 + s_i * 28 + rng.uniform(-5, 5))
        spd = rng.uniform(220, 480)
        sx = cx + spd * t_norm * math.cos(ang)
        sy = ground_y - 25 + spd * t_norm * math.sin(ang) + 210 * (t_norm ** 2)
        sr = rng.uniform(7, 15) * (1.0 - 0.3 * t_norm)
        ops.append(op_fill("Scene_FX", cam.xform_xy([[sx - sr, sy], [sx, sy - sr * 1.3], [sx + sr * 1.1, sy - sr * 0.2], [sx + sr * 0.2, sy + sr]]), "#0f172a" if s_i % 2 == 0 else "#fda4af", opacity=smoke_fade))

    cracks = []
    for k, (dx, dy) in enumerate([(-210, 42), (-95, 65), (105, 62), (225, 36)]):
        cracks.append(mk_stroke(cam.xform_xy([[cx, ground_y + 4], [cx + dx * 0.52, ground_y + dy * 0.45 + (14 if k % 2 == 0 else -9)], [cx + dx, ground_y + dy]]),
                                "#fb7185" if k % 2 == 0 else "#38bdf8", 7 * smoke_fade, 0.05, 0.8, 0.9 * smoke_fade, 1))
    ops.append(op_ink_multi("Scene_FX", cracks))

# ---------------- TIMELINE ORCHESTRATION (PER-FRAME CHUNKING) ----------------
scarf = VerletScarf()
init_ops = [
    {"tool": "create_layer", "args": {"name": "BG_Arena", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "Scene_FX", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "Impact_Flash", "type": "paintlayer"}},
]
all_layers = ["BG_Arena", "Scene_FX", "Impact_Flash"]
frame_ops_list = []

def emit_frame(f, cam, cr_p, cy_p, bg_mode="arena", ground_y=800.0, wind=(-14.0, 4.0),
               vfx=None, impact=None, explosion=None, pitch_blend=0.0):
    fops = [{"tool": "animation_set", "args": {"frame": f}}]
    for l in all_layers:
        fops.append({"tool": "keyframe", "args": {"frame": f, "kind": "blank", "layer": l}})

    sc = solve_pose(cr_p) if cr_p else None
    sy = solve_pose(cy_p) if cy_p else None
    sc_scarf = scarf.step(sc["neck"], wind_x=wind[0], wind_y=wind[1], scale=sc["scale"], phase=f * 0.42) if sc else None

    if impact:
        stage, focal = impact
        draw_smooth_impact(fops, cam, stage, focal, f, sc, sy, sc_scarf)
        if stage != "rim":
            frame_ops_list.append(fops)
            return

    shadows = []
    if bg_mode == "arena":
        if sc and cr_p.get("feet_on", True):
            shadows.append((sc["hip"][0], sc["scale"]))
        if sy and cy_p.get("feet_on", True):
            shadows.append((sy["hip"][0], sy["scale"]))
    draw_bg(fops, cam, ground_y, bg_mode, f, shadows=shadows, pitch_blend=pitch_blend)

    for item in (vfx or []):
        if item[0] == "back_fill":
            fops.append(op_fill("Scene_FX", cam.xform_xy(item[1]), item[2], item[3]))
        elif item[0] == "dust":
            cx_d, cy_d, rx_d, ry_d, sd_d, op_d = item[1:]
            fops.append(op_fill("Scene_FX", cam.xform_xy(organic_blob(cx_d, cy_d, rx_d, ry_d, seed=sd_d)), "#334155", opacity=op_d))

    # Draw Cyan before crater explosion so the billowing blast naturally engulfs Cyan on impact!
    if sy:
        draw_solved_fighter(fops, "Scene_FX", cam, "#06d6e0", "#087f8c", "#a5f3fc", sy, rim_col="#a5f3fc")

    if explosion is not None:
        draw_ducvu_explosion(fops, cam, 1110, ground_y, explosion, f)

    if sc:
        draw_solved_fighter(fops, "Scene_FX", cam, "#ef233c", "#9b1126", "#ff758f", sc, sc_scarf, rim_col="#fda4af")

    ink_vfx = []
    for item in (vfx or []):
        k = item[0]
        if k == "fill":
            fops.append(op_fill("Scene_FX", cam.xform_xy(item[1]), item[2], item[3]))
        elif k == "ink":
            pts_raw = cam.xform_xy(item[1])
            if len(pts_raw) == 2:
                # 2-point ink strokes disappear under high taper; add a midpoint pressure peak for crisp tapered speed streaks
                p0, p1 = pts_raw[0], pts_raw[1]
                pts_p = [[p0[0], p0[1], 0.22], [round((p0[0]+p1[0])*0.5, 1), round((p0[1]+p1[1])*0.5, 1), 1.0], [p1[0], p1[1], 0.16]]
                ink_vfx.append(mk_stroke(pts_p, item[2], item[3] * cam.zoom, 0.0, 0.0, item[4], 1))
            else:
                pts_p = [[p[0], p[1], 0.35 if idx in (0, len(pts_raw)-1) else 0.98] for idx, p in enumerate(pts_raw)]
                ink_vfx.append(mk_stroke(pts_p, item[2], item[3] * cam.zoom, 0.0, 0.0, item[4], 1))
        elif k == "glow":
            pts = [(cam.xform(p[0], p[1])[0], cam.xform(p[0], p[1])[1], 1.0) for p in item[1]]
            fops.append(op_stroke("Scene_FX", pts, item[2], item[3] * cam.zoom, opacity=item[4], preset="b) Airbrush Soft"))
    if ink_vfx:
        fops.append(op_ink_multi("Scene_FX", ink_vfx))

    frame_ops_list.append(fops)

for f in range(240):
    if f <= 13:
        # Beat 0: Balanced martial-arts faceoff with subtle breathing shift & Cyan plasma blade charge
        t = f / 13.0
        br = math.sin(f * 0.45) * 3.0
        cr = dict(CR_STANCE); cr["spine_bend"] = CR_STANCE["spine_bend"] + br * 0.5
        cy = dict(CY_STANCE); cy["spine_bend"] = CY_STANCE["spine_bend"] + br * 0.5
        cam = Cam(960, 560, 1.04 + 0.04 * ease(t, "io"), 0)
        fx = solve_pose(cy)["fistF"][:2]
        emit_frame(f, cam, cr, cy, wind=(-15, 2.5),
                   vfx=[("glow", [fx, (fx[0] + 1, fx[1] + 1)], "#22d3ee", 95 + 18 * math.sin(f * 0.6), 0.36),
                        ("ink", [fx, (fx[0] - 24, fx[1] - 28 + (f % 3) * 4), (fx[0] - 12, fx[1] - 54)], "#ffffff", 6, 0.9)])
    elif f <= 27:
        # Act 1: Dramatic Over-the-Shoulder push-in past Crimson toward Cyan igniting blade
        u = ease((f - 14) / 13.0, "io")
        cam = Cam(lerp(960, 815, u), lerp(560, 550, u), lerp(1.08, 1.48, u), lerp(0, -3.5, u))
        cr = dict(CR_STANCE); cr["scale"] = lerp(1.0, 1.28, u); cr["sh_twist"] = lerp(0.65, 0.98, u)
        cy = dict(CY_STANCE); cy["scale"] = lerp(1.0, 0.88, u)
        fx = solve_pose(cy)["fistF"][:2]
        emit_frame(f, cam, cr, cy, wind=(-22, 3.5),
                   vfx=[("glow", [fx, (fx[0] + 1, fx[1] + 1)], "#22d3ee", 130, 0.48),
                        ("ink", [fx, (fx[0] - 28, fx[1] - 32 + (f % 2) * 8), (fx[0] - 14, fx[1] - 64)], "#ffffff", 7, 0.95)])
    elif f <= 35:
        # Pull back & deep forward athletic Coil
        u = ease((f - 28) / 7.0, "coil")
        cam = Cam(lerp(815, 960, u), lerp(550, 588, u), lerp(1.48, 1.15, u), lerp(-3.5, 0.0, u))
        emit_frame(f, cam, interp_pose_params(CR_STANCE, CR_COIL, u, 0.16), interp_pose_params(CY_STANCE, CY_COIL, u, 0.16), wind=(-10, -1.5))
    elif f <= 41:
        # Act 2.1: Explosive Sprinter Dash-In + takeoff dust clouds
        u = ease((f - 36) / 5.0, "snap")
        cam = Cam(lerp(960, 1005, u), 584, lerp(1.15, 1.22, u), lerp(0, -2.2, u))
        vfx = [("dust", 545 - u * 45, 792, 58 * (1 - u * 0.4), 20, 41, 0.72),
               ("ink", [(510, 625), (840, 600)], "#fda4af", 18 * (1 - u * 0.4), 0.85),
               ("ink", [(560, 675), (890, 655)], "#ffffff", 9, 0.80)] if f in (37, 38, 39, 40) else []
        emit_frame(f, cam, interp_pose_params(CR_COIL, CR_DASH, u, 0.14), interp_pose_params(CY_COIL, CY_WEAVE, u * 0.6), wind=(-34, 4.0), vfx=vfx)
    elif f <= 46:
        # Lead Jab -> Cyan weaves cleanly inside
        u = ease((f - 42) / 4.0, "snap")
        cam = Cam(lerp(1005, 1020, u), 582, 1.24, lerp(-2.2, 1.0, u))
        vfx = [("ink", [(920, 575), (1095, 565)], "#ffffff", 10, 0.88)] if f in (44, 45) else []
        emit_frame(f, cam, interp_pose_params(CR_DASH, CR_JAB, u, 0.22), CY_WEAVE, wind=(-22, 2.5), vfx=vfx)
    elif f <= 52:
        # Heavy Cross whistling OVER ducking Cyan!
        u = ease((f - 47) / 5.0, "snap")
        cam = Cam(1030, 580, 1.26, lerp(1.0, 2.2, u))
        vfx = [("ink", [(945, 572), (1145, 560)], "#fda4af", 15, 0.90),
               ("dust", 910, 795, 48, 16, 52, 0.65)] if f in (49, 50, 51) else []
        emit_frame(f, cam, interp_pose_params(CR_JAB, CR_CROSS, u, 0.24), interp_pose_params(CY_WEAVE, CY_DUCK, clamp(u * 0.85, 0, 1), 0.16), wind=(-18, 2.5), vfx=vfx)
    elif f <= 59:
        # High Roundhouse Kick chamber -> whip snap!
        u_w = ease((f - 53) / 6.0, "io")
        cam = Cam(lerp(1030, 1050, u_w), 576, 1.26, lerp(2.2, 3.2, u_w))
        if f <= 55:
            cr = interp_pose_params(CR_CROSS, CR_KICK_W, (f - 53) / 2.0, 0.2)
            cy = CY_DUCK
        else:
            cr = interp_pose_params(CR_KICK_W, CR_KICK, ease((f - 55) / 4.0, "snap"), 0.25)
            cy = interp_pose_params(CY_DUCK, CY_COUNTER, ease((f - 55) / 4.0, "out") * 0.75)
        vfx = [("fill", [[955, 645], [1035, 510], [1145, 475], [1230, 500], [1195, 540], [1100, 525], [1015, 590]], "#ef233c", 0.74),
               ("ink", [[980, 565], [1075, 490], [1175, 470], [1240, 505]], "#ffffff", 14, 0.96)] if f in (58, 59) else []
        emit_frame(f, cam, cr, cy, wind=(-24, 1.0), vfx=vfx)
    elif f <= 66:
        # Cyan Counters -> Crimson Parries & Coils into Clash
        u = ease((f - 60) / 6.0, "snap")
        cam = Cam(lerp(1050, 1020, u), 580, 1.26, lerp(3.2, -1.5, u))
        vfx = [("ink", [[1145, 575], [1035, 550], [955, 572]], "#38bdf8", 13, 0.90)] if f in (63, 64, 65) else []
        emit_frame(f, cam, interp_pose_params(CR_KICK, CR_PARRY, u, 0.2), interp_pose_params(CY_COUNTER, CY_COUNTER, u), wind=(-14, 3.0), vfx=vfx)
    elif f <= 76:
        # Center Fist-vs-Blade Clash + 4-stage smooth Impact + recoil shake!
        if f == 67:
            emit_frame(f, Cam(1025, 578, 1.30, -0.5), interp_pose_params(CR_PARRY, CR_CLASH, 0.75), interp_pose_params(CY_COUNTER, CY_CLASH, 0.75))
        elif f == 68:
            emit_frame(f, Cam(1028, 575, 1.32, 0.5), CR_CLASH, CY_CLASH, impact=("flare", (1030, 595)))
        elif f == 69:
            emit_frame(f, Cam(1030, 570, 1.36, -1.5), CR_CLASH, CY_CLASH, impact=("black", (1030, 595)))
        elif f == 70:
            emit_frame(f, Cam(1020, 578, 1.38, 1.5), CR_CLASH, CY_CLASH, impact=("white", (1030, 595)))
        elif f == 71:
            emit_frame(f, Cam(1026, 574, 1.30, -1.0), CR_CLASH, CY_CLASH, impact=("rim", (1030, 595)))
        else:
            u = ease((f - 72) / 4.0, "out")
            sh = (1.0 - u) * (11 if f % 2 == 0 else -11)
            emit_frame(f, Cam(1020 + sh, 582 - sh * 0.5, lerp(1.28, 1.20, u), -1.0),
                       interp_pose_params(CR_CLASH, CR_PARRY, u * 0.7), interp_pose_params(CY_CLASH, CY_CLEAVE_UP, u * 0.65))
    elif f <= 87:
        # Cyan overhead blade cleave -> Crimson slips inside!
        u = ease((f - 77) / 10.0, "io")
        cam = Cam(lerp(1015, 995, u), lerp(584, 608, u), lerp(1.20, 1.26, u), lerp(-1.0, -4.0, u))
        if f <= 81:
            cu = ease((f - 77) / 4.0, "coil")
            cr, cy, vfx = interp_pose_params(CR_PARRY, CR_SLIP, cu * 0.75, 0.18), interp_pose_params(CY_CLEAVE_UP, CY_CLEAVE_UP, cu), []
        else:
            cu = ease((f - 81) / 6.0, "snap")
            cr, cy = CR_SLIP, interp_pose_params(CY_CLEAVE_UP, CY_CLEAVE_DN, clamp(cu * 1.2, 0, 1), 0.24)
            vfx = [("ink", [[1165, 455], [1035, 505], [895, 610]], "#22d3ee", 20, 0.92),
                   ("ink", [[1145, 475], [1020, 530], [905, 625]], "#ffffff", 10, 0.96),
                   ("dust", 865, 795, 50, 18, 84, 0.62)] if f in (83, 84, 85) else []
        emit_frame(f, cam, cr, cy, wind=(-18, -1.0), vfx=vfx)
    elif f <= 97:
        # Act 3: Worm's-Eye Rising Uppercut! Camera tilts Dutch -12 deg chasing Cyan skyward
        if f <= 90:
            u = ease((f - 88) / 2.0, "snap")
            cam = Cam(995, lerp(602, 540, u), lerp(1.26, 1.32, u), lerp(-4.0, -12.0, u))
            emit_frame(f, cam, interp_pose_params(CR_SLIP, CR_UP_SMEAR, u, 0.2), interp_pose_params(CY_CLEAVE_DN, CY_UP_HIT, u * 0.45), wind=(-12, 12.0),
                       vfx=[("fill", [[885, 710], [955, 550], [1005, 425], [1045, 415], [1008, 560], [935, 685]], "#ef233c", 0.78),
                            ("ink", [[905, 690], [970, 530], [1025, 420]], "#ffffff", 15, 0.96)])
        elif f == 91:
            emit_frame(f, Cam(998, 534, 1.34, -12.5), CR_UPPER, CY_UP_HIT, impact=("flare", (1025, 410)))
        elif f == 92:
            emit_frame(f, Cam(1004, 528, 1.38, -13.5), CR_UPPER, CY_UP_HIT, impact=("black", (1025, 410)))
        elif f == 93:
            emit_frame(f, Cam(992, 538, 1.40, -11.5), CR_UPPER, CY_UP_HIT, impact=("white", (1025, 410)))
        elif f == 94:
            emit_frame(f, Cam(996, 530, 1.32, -12.0), CR_UPPER, CY_UP_HIT, impact=("rim", (1025, 410)))
        else:
            u = (f - 94) / 3.0
            emit_frame(f, Cam(996 + (7 if f % 2 else -7), 520 - u * 50, 1.24, -10.0 + u * 4),
                       interp_pose_params(CR_UPPER, CR_COIL, u * 0.5), cy_air(1080 + u * 55, 410 - u * 165, -35 - u * 55))
    elif f <= 139:
        # Dynamic Orbiting Aerial Blitz (`sky_orbit`) — banking Dutch roll + flying knee + axe heel slam!
        u = (f - 98) / 41.0
        cam = Cam(960, 540, 1.04 + 0.08 * math.sin(u * math.pi), -17.0 * math.sin(u * math.pi * 2.0))
        cy_pos = cy_air(lerp(1140, 1085, u), lerp(520, 480, u) - math.sin(u * math.pi) * 140, 110 + f * 12)
        if f <= 106:
            du = ease((f - 98) / 8.0, "snap")
            cr_p = P((lerp(440, 865, du), lerp(875, 535, du)), 1, 30, 14, 6, 0.80, 42, 95, -52, 55, 104, 108, -28, 18, feet=False)
            emit_frame(f, cam, cr_p, cy_pos, bg_mode="sky_orbit", wind=(-26, 18.0),
                       vfx=[("ink", [[360, 865], [650, 650], [835, 530]], "#ef233c", 18, 0.86)] if f >= 102 else [])
        elif f <= 112:
            st = {107: "flare", 108: "black", 109: "white", 110: "rim"}.get(f)
            if st:
                emit_frame(f, cam, CR_AIR_KNEE, cy_air(1020, 470, 45), bg_mode="sky_orbit", impact=(st, (970, 485)))
            else:
                emit_frame(f, cam, interp_pose_params(CR_AIR_KNEE, CR_AIR_HEEL, (f - 110) / 2.0), cy_air(1045, 450, 85), bg_mode="sky_orbit")
        elif f <= 124:
            hu = ease((f - 113) / 11.0, "snap")
            vfx = [("fill", [[880, 345], [1035, 390], [1160, 485], [1120, 575], [1005, 485]], "#ef233c", 0.78),
                   ("ink", [[895, 355], [1055, 410], [1165, 515]], "#ffffff", 15, 0.96)] if f in (120, 121, 122) else []
            emit_frame(f, cam, interp_pose_params(CR_AIR_KNEE, CR_AIR_HEEL, hu, 0.22), cy_air(lerp(1055, 1200, hu), lerp(440, 575, hu), 90 + hu * 140), bg_mode="sky_orbit", wind=(-28, -8.0), vfx=vfx)
        else:
            lu = ease((f - 125) / 14.0, "io")
            cr_p = interp_pose_params(CR_AIR_HEEL, P((760, 310), 1, 125, 14, 6, 0.85, 34, 14, -125, 42, 22, 36, -22, 46, feet=False), lu, 0.18)
            emit_frame(f, cam, cr_p, cy_air(lerp(1210, 1140, lu), lerp(585, 675, lu), 230 + lu * 90), bg_mode="sky_orbit", wind=(-16, -22.0))
    elif f <= 165:
        # Act 4: Top-Down Bird's-Eye Foreshortened Meteor Dive with dramatic depth zoom & edge tunnel streaks!
        u = ease((f - 140) / 25.0, "in")
        cam = Cam(960, 560, lerp(0.86, 1.42, u), lerp(-5, 8, u))
        cy_p = cy_air(lerp(1110, 975, u), lerp(615, 565, u), 320 + f * 9, scale=lerp(1.06, 0.36, u))
        cr_p = interp_pose_params(
            P((670, 310), 1, 132, 16, 6, 0.85, 34, 12, -135, 38, 32, 54, -12, 62, sc=1.78, aFl=1.24, feet=False),
            P((925, 505), 1, 144, 18, 6, 0.90, 38,  8, -142, 32, 24, 48, -18, 56, sc=0.82, aFl=1.32, feet=False), u, 0.16)
        fx = solve_pose(cr_p)["fistF"][:2]
        pb = clamp((f - 157) / 8.0, 0.0, 0.72)
        vfx = [("glow", [fx, (fx[0] + 2, fx[1] + 2)], "#ef233c", lerp(155, 245, u), 0.56),
               ("ink", [(cr_p["hip"][0] - 155, cr_p["hip"][1] - 210), fx], "#ffffff", 13, 0.92),
               ("ink", [(cr_p["hip"][0] - 195, cr_p["hip"][1] - 170), (fx[0] - 18, fx[1] + 18)], "#fda4af", 17, 0.84)]
        for sp_i in range(6):
            ang_s = math.radians(sp_i * 60 + (f % 4) * 9)
            r1 = lerp(420, 290, u)
            r2 = 980
            vfx.append(("ink", [(960 + r1 * math.cos(ang_s), 560 + r1 * math.sin(ang_s)), (960 + r2 * math.cos(ang_s), 560 + r2 * math.sin(ang_s))], "#475569", 7, 0.52))
        emit_frame(f, cam, cr_p, cy_p, bg_mode="birdseye", pitch_blend=pb, wind=(-8, -32.0), vfx=vfx)
    elif f <= 176:
        # Wide Sky Plunge Follow-Cam into Arena Crater (keeps both diving fighters framed cleanly mid-screen!)
        u = ease((f - 166) / 10.0, "in")
        dive_p = P((650, 145), 1, 118, 16, 6, 0.85, 36, 12, -142, 38, 30, 46, -18, 52, sc=1.04, aFl=1.24, feet=False)
        cr_p = interp_pose_params(dive_p, CR_CRATER_STR, u)
        cr_p["hip"] = (lerp(650, CR_CRATER_STR["hip"][0], u), lerp(145, CR_CRATER_STR["hip"][1], u))
        cy_y = lerp(215, 775, u)
        cam = Cam(960, lerp(310, 560, u), lerp(1.00, 1.24, u), lerp(-4.0, -3.0, u))
        emit_frame(f, cam, cr_p, cy_air(lerp(990, 1150, u), cy_y, 75),
                   wind=(-12, -26.0), vfx=[("ink", [(850, max(50, cy_y - 240)), (1060, cy_y - 10)], "#38bdf8", 16, 0.92),
                                           ("ink", [(cr_p["hip"][0] - 115, max(30, cr_p["hip"][1] - 230)), (cr_p["hip"][0] + 60, cr_p["hip"][1] + 40)], "#ef233c", 20, 0.90)])
    elif f <= 183:
        # Act 5.1: CRATER SLAM + 4-stage Impact Frame + Explosion ignition
        if f == 177:
            emit_frame(f, Cam(960, 560, 1.24, -4.0), CR_CRATER_STR, CY_DOWNED, vfx=[("glow", [(1035, 760), (1037, 760)], "#ffffff", 220, 0.85)])
        elif f == 178:
            emit_frame(f, Cam(965, 555, 1.28, -4.5), CR_CRATER_STR, CY_DOWNED, impact=("flare", (1035, 760)))
        elif f == 179:
            emit_frame(f, Cam(955, 568, 1.32, -5.0), CR_CRATER_STR, CY_DOWNED, impact=("black", (1035, 760)))
        elif f == 180:
            emit_frame(f, Cam(968, 550, 1.35, 4.0), CR_CRATER_STR, CY_DOWNED, impact=("white", (1035, 760)))
        elif f == 181:
            emit_frame(f, Cam(952, 570, 1.22, -3.0), CR_CRATER_STR, CY_DOWNED, impact=("rim", (1035, 760)), explosion=0.06)
        else:
            emit_frame(f, Cam(972, 548, 1.16, 2.5), CR_CRATER_STR, CY_DOWNED, explosion=0.14)
    else:
        # Act 5.2: Turbulent DucVu Explosion + Smooth 4-stage 360 Backflip -> 3-Pt Hero Crouch -> Rise!
        u_exp = clamp((f - 184) / 48.0, 0.0, 1.0)
        shake = max(0.0, 1.0 - (f - 184) / 14.0) * 15.0
        sx, sy_sh = shake * math.sin(f * 2.5), shake * math.cos(f * 3.1)
        cam = Cam(960 + sx, 560 + sy_sh, lerp(1.14, 1.02, ease(clamp((f - 184) / 30.0, 0, 1), "out")), sx * 0.12)
        vfx = []
        if f <= 190:
            fu = ease((f - 184) / 6.0, "out")
            cr_p = interp_pose_params(CR_CRATER_STR, CR_FLIP_A, fu)
            cr_p["hip"] = (lerp(CR_CRATER_STR["hip"][0], CR_FLIP_A["hip"][0], fu), lerp(CR_CRATER_STR["hip"][1], CR_FLIP_A["hip"][1], fu))
            w = (-18, -5)
        elif f <= 198:
            fu = (f - 190) / 8.0
            cr_p = interp_pose_params(CR_FLIP_A, CR_FLIP_B, fu)
            cr_p["hip"] = (lerp(CR_FLIP_A["hip"][0], CR_FLIP_B["hip"][0], fu), lerp(CR_FLIP_A["hip"][1], CR_FLIP_B["hip"][1], fu) - math.sin(fu * math.pi) * 24)
            w = (-18, -9)
        elif f <= 206:
            fu = (f - 198) / 8.0
            cr_p = interp_pose_params(CR_FLIP_B, CR_FLIP_C, fu)
            cr_p["hip"] = (lerp(CR_FLIP_B["hip"][0], CR_FLIP_C["hip"][0], fu), lerp(CR_FLIP_B["hip"][1], CR_FLIP_C["hip"][1], fu))
            w = (-16, -12)
        elif f <= 214:
            fu = ease((f - 206) / 8.0, "in")
            cr_p = interp_pose_params(CR_FLIP_C, CR_HERO_CROUCH, fu, 0.14)
            w = (-16, -8)
            if f >= 212:
                vfx.append(("dust", 520, 794, 52 * (f - 211) / 3.0, 16, 212, 0.68))
        elif f <= 223:
            cr_p, w = CR_HERO_CROUCH, (-14, 2.5)
            du = (f - 214) / 9.0
            vfx.append(("dust", 495 - du * 45, 792, 62 * (1 - du * 0.4), 18, 215, 0.58 * (1 - du * 0.7)))
        else:
            cr_p, w = interp_pose_params(CR_HERO_CROUCH, CR_HERO_RISE, ease((f - 224) / 15.0, "io"), 0.14), (-11, 2.5)
        emit_frame(f, cam, cr_p, CY_DOWNED, bg_mode="arena", wind=w, vfx=vfx, explosion=u_exp)

for fn in os.listdir(OUT_DIR):
    if fn.startswith("epic_chunk_") and fn.endswith(".json"):
        os.remove(os.path.join(OUT_DIR, fn))

# Pack complete frames into <=195-op chunks (never splitting a frame mid-way!)
chunks = []
cur = list(init_ops)
for fops in frame_ops_list:
    if len(cur) + len(fops) > 195:
        chunks.append(cur)
        cur = []
    cur.extend(fops)
if cur:
    chunks.append(cur)

for idx, ch in enumerate(chunks):
    with open(os.path.join(OUT_DIR, f"epic_chunk_{idx}.json"), "w", encoding="utf-8") as fp:
        json.dump(ch, fp)

total_ops = sum(len(c) for c in chunks)
print(f"Generated {len(frame_ops_list)} frames, {total_ops} total ops across {len(chunks)} frame-aligned chunks")
