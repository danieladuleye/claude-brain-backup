import sys, json, math, os, random
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
from sakuga_rig import solve_pose, interp_pose_params, ease, lerp, clamp, VerletScarf

OUT_DIR = r"C:\Users\Eriol\KritaMCP"

def catmull_rom_p(pts, segs=6):
    if len(pts) < 2:
        return [[round(pts[0][0], 1), round(pts[0][1], 1), round(pts[0][2], 3)]]
    p = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for j in range(segs):
            t = j / segs
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            pr = p1[2] + (p2[2] - p1[2]) * t
            out.append([round(x, 1), round(y, 1), round(clamp(pr, 0.05, 1.0), 3)])
    out.append([round(pts[-1][0], 1), round(pts[-1][1], 1), round(clamp(pts[-1][2], 0.05, 1.0), 3)])
    return out

def circle_poly(cx, cy, rx, ry, rot_deg=0, steps=20):
    rot = math.radians(rot_deg)
    cr, sr = math.cos(rot), math.sin(rot)
    return [[round(cx + rx * math.cos(2 * math.pi * i / steps) * cr - ry * math.sin(2 * math.pi * i / steps) * sr, 1),
             round(cy + rx * math.cos(2 * math.pi * i / steps) * sr + ry * math.sin(2 * math.pi * i / steps) * cr, 1)]
            for i in range(steps)]

def organic_blob(cx, cy, rx, ry, seed=1, steps=16):
    rng = random.Random(seed)
    p1, p2, p3 = rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    a1, a2, a3 = rng.uniform(0.08, 0.18), rng.uniform(0.06, 0.14), rng.uniform(0.03, 0.08)
    pts = []
    for i in range(steps):
        ang = 2 * math.pi * i / steps
        mod = 1.0 + a1 * math.sin(2 * ang + p1) + a2 * math.cos(3 * ang + p2) + a3 * math.sin(5 * ang + p3)
        pts.append([round(cx + rx * mod * math.cos(ang), 1), round(cy + ry * mod * math.sin(ang), 1)])
    return pts

class Cam:
    def __init__(self, cx=960, cy=560, zoom=1.0, tilt=0.0):
        self.cx, self.cy, self.zoom, self.tilt = cx, cy, zoom, tilt
    def xform(self, x, y):
        dx = (x - self.cx) * self.zoom
        dy = (y - self.cy) * self.zoom
        if abs(self.tilt) > 0.01:
            r = math.radians(self.tilt)
            cr, sr = math.cos(r), math.sin(r)
            dx, dy = dx * cr - dy * sr, dx * sr + dy * cr
        return (960 + dx, 540 + dy)
    def xform_p(self, pts):
        return [(*self.xform(p[0], p[1]), p[2]) for p in pts]
    def xform_xy(self, pts):
        return [[round(self.xform(p[0], p[1])[0], 1), round(self.xform(p[0], p[1])[1], 1)] for p in pts]

def op_stroke(layer, pts, color, size, opacity=1.0, preset="b) Basic-5 Size"):
    return {"tool": "brush_stroke", "args": {
        "layer": layer, "preset": preset, "color": color, "size": round(min(990.0, max(1.5, size)), 1),
        "opacity": round(opacity, 3), "points": catmull_rom_p(pts, 6), "smooth": True
    }}

def op_fill(layer, pts, color, opacity=1.0):
    return {"tool": "brush_stroke", "args": {
        "layer": layer, "preset": "b) Basic-1", "color": color, "size": 2,
        "opacity": round(opacity, 3), "points": [[round(p[0], 1), round(p[1], 1)] for p in pts],
        "closed": True, "fill": True, "outline": False
    }}

def op_ink_multi(layer, strokes):
    return {"tool": "ink_stroke", "args": {"layer": layer, "strokes": strokes}}

def mk_stroke(pts, color, width, taper_s=0.0, taper_e=0.0, opacity=1.0, smoothing=2):
    return {
        "points": [[round(p[0], 1), round(p[1], 1)] if len(p) == 2 else [round(p[0], 1), round(p[1], 1), round(p[2], 2)] for p in pts],
        "width": round(max(1.5, width), 1),
        "color": color,
        "taper_start": taper_s,
        "taper_end": taper_e,
        "opacity": round(opacity, 3),
        "smoothing": smoothing,
    }

def ground_lock(p, ground_y=800.0):
    if not p.get("feet_on", True):
        return p
    s = solve_pose(p)
    low_y = max(s["legF"][-1][1], s["legB"][-1][1])
    dy = (ground_y - 4.0) - low_y
    out = dict(p)
    out["hip"] = (p["hip"][0], p["hip"][1] + dy)
    return out

def draw_solved_fighter(ops, layer, cam, col_f, col_b, col_acc, s, scarf_pts=None):
    z = cam.zoom * s["scale"]
    hc = cam.xform(*s["head_c"])
    nk = cam.xform(*s["neck"])
    ch = cam.xform(*s["chest"])
    wa = cam.xform(*s["waist"])
    hp = cam.xform(*s["hip"])
    fb = cam.xform(*s["fistB"][:2])
    ff = cam.xform(*s["fistF"][:2])

    # Single painter's-order multi-stroke list (back limbs + fist -> torso + neck + scarf -> front limbs + fist)
    strokes = [
        mk_stroke(catmull_rom_p(cam.xform_p(s["legB"])), col_b, 32 * z),
    ]
    if s["footB"]:
        f0, f1 = cam.xform_xy(s["footB"])
        strokes.append(mk_stroke([[f0[0], f0[1], 0.9], [f1[0], f1[1], 0.45]], col_b, 16 * z, 0.0, 0.25, smoothing=1))
    strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(s["armB"])), col_b, 26 * z))
    strokes.append(mk_stroke([[fb[0], fb[1], 1.0], [fb[0] + 0.6, fb[1] + 0.6, 1.0]], col_b, s["fistB"][2] * 2.0 * cam.zoom, smoothing=0))

    # Neck + Sculpted Torso
    strokes.append(mk_stroke(catmull_rom_p([(*hc, 0.52), (*nk, 0.72), (*ch, 0.78)]), col_f, 25 * z))
    strokes.append(mk_stroke(catmull_rom_p([(*nk, 0.62), (*ch, 1.0), (*wa, 0.66), (*hp, 0.78)]), col_f, 46 * z))

    if scarf_pts:
        strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(scarf_pts)), col_acc, 22 * z, 0.0, 0.65))

    # Front limbs + fist
    strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(s["legF"])), col_f, 33 * z))
    if s["footF"]:
        f0, f1 = cam.xform_xy(s["footF"])
        strokes.append(mk_stroke([[f0[0], f0[1], 0.9], [f1[0], f1[1], 0.45]], col_f, 16 * z, 0.0, 0.25, smoothing=1))
    strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(s["armF"])), col_f, 27 * z))
    strokes.append(mk_stroke([[ff[0], ff[1], 1.0], [ff[0] + 0.6, ff[1] + 0.6, 1.0]], col_f, s["fistF"][2] * 2.0 * cam.zoom, smoothing=0))

    if s.get("bladeF", 0.0) > 0.1:
        bl = s["bladeF"] * 130.0 * z
        ang = math.radians(s["fF_dir"])
        tip = cam.xform(s["fistF"][0] + math.sin(ang) * bl / cam.zoom, s["fistF"][1] + math.cos(ang) * bl / cam.zoom)
        strokes.append(mk_stroke([ff, tip], "#e0f2fe", 16 * z, 0.05, 0.85, 0.92, smoothing=1))
        strokes.append(mk_stroke([ff, tip], "#ffffff", 7 * z, 0.05, 0.85, 1.0, smoothing=1))

    ops.append(op_ink_multi(layer, strokes))
    hr = s["head_r"] * cam.zoom
    ops.append(op_fill(layer, circle_poly(hc[0], hc[1], hr * 0.92, hr * 1.04, rot_deg=s["head_tilt"] + cam.tilt), col_f))

def draw_bg(ops, cam, ground_y=800, mode="arena", f=0, shadows=()):
    if mode == "sky_orbit":
        ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0b1324"))
        ops.append(op_stroke("BG_Arena", [(200, 920, 0.5), (960, 520, 1.0), (1740, 140, 0.5)], "#1d4ed8", 680, opacity=0.32, preset="b) Airbrush Soft"))
        rng = random.Random(550 + f * 5)
        ang = math.radians(-26 + cam.tilt * 0.9)
        lines = []
        for i in range(14):
            y0 = rng.randint(-100, 1180)
            x0 = rng.randint(-200, 1450)
            ln = rng.randint(520, 1150)
            lines.append(mk_stroke([[x0, y0], [x0 + ln * math.cos(ang), y0 + ln * math.sin(ang)]],
                                   rng.choice(["#334155", "#475569", "#64748b", "#38bdf8"]), rng.randint(5, 16), 0.45, 0.45, rng.uniform(0.35, 0.72), 1))
        ops.append(op_ink_multi("BG_Arena", lines))
        for bx, by, bw, bh, rot in [(310, 260, 58, 42, f * 2.5), (1540, 290, 74, 52, -f * 2.0), (1410, 820, 48, 36, f * 3.1), (390, 780, 62, 46, -f * 1.8)]:
            c = cam.xform(bx, by)
            ops.append(op_fill("BG_Arena", circle_poly(c[0], c[1], bw * cam.zoom, bh * cam.zoom, rot_deg=rot, steps=5), "#111827", opacity=0.88))
        return

    if mode == "birdseye":
        ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#090d16"))
        bcx, bcy = cam.xform(960, 560)
        ops.append(op_fill("BG_Arena", circle_poly(bcx, bcy, 720 * cam.zoom, 540 * cam.zoom, steps=32), "#111827"))
        lines = [
            mk_stroke(circle_poly(bcx, bcy, 560 * cam.zoom, 420 * cam.zoom, steps=28) + [[bcx + 560 * cam.zoom, bcy]], "#1e293b", 5, opacity=0.75),
            mk_stroke(circle_poly(bcx, bcy, 310 * cam.zoom, 230 * cam.zoom, steps=24) + [[bcx + 310 * cam.zoom, bcy]], "#334155", 4, opacity=0.70),
        ]
        for deg in range(0, 360, 45):
            r = math.radians(deg)
            lines.append(mk_stroke([[bcx + 80 * math.cos(r), bcy + 60 * math.sin(r)], [bcx + 680 * math.cos(r), bcy + 500 * math.sin(r)]], "#1e293b", 4, opacity=0.65))
        ops.append(op_ink_multi("BG_Arena", lines))
        return

    ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0c111c"))
    hz = cam.xform(960, ground_y)
    ops.append(op_stroke("BG_Arena", [(hz[0] - 540, hz[1] - 40, 0.6), (hz[0], hz[1] - 80, 1.0), (hz[0] + 540, hz[1] - 40, 0.6)],
                         "#2b3d5e", 720 * cam.zoom, opacity=0.42, preset="b) Airbrush Soft"))
    for mx, mw, mh in [(180, 95, 250), (420, 55, 165), (1490, 75, 210), (1710, 110, 290)]:
        pts = cam.xform_xy([(mx, ground_y + 15), (mx + 10, ground_y - mh), (mx + mw * 0.65, ground_y - mh - 24), (mx + mw, ground_y - mh + 18), (mx + mw + 12, ground_y + 15)])
        ops.append(op_fill("BG_Arena", pts, "#090d16", opacity=0.95))
    ops.append(op_fill("BG_Arena", cam.xform_xy([(-1500, ground_y), (3500, ground_y), (3500, ground_y + 2200), (-1500, ground_y + 2200)]), "#06080d"))
    lines = [mk_stroke(cam.xform_xy([(-400, ground_y), (960, ground_y - 2), (2300, ground_y + 1)]), "#334155", 4 * cam.zoom, opacity=0.58)]
    for rx_off in (-360, 0, 360):
        lines.append(mk_stroke(cam.xform_xy([(960 + rx_off, ground_y), (960 + rx_off * 1.9, ground_y + 260)]), "#161d2e", 3 * cam.zoom, opacity=0.55))
    ops.append(op_ink_multi("BG_Arena", lines))
    for sx, sc_w in shadows:
        c = cam.xform(sx, ground_y + 4)
        ops.append(op_fill("BG_Arena", circle_poly(c[0], c[1], 92 * cam.zoom * sc_w, 12 * cam.zoom * sc_w, cam.tilt), "#030407", 0.85))

def draw_smooth_impact(ops, cam, stage, focal, f, sc, sy, sc_scarf):
    fx, fy = cam.xform(*focal)
    rng = random.Random(1000 + f * 29)
    if stage == "flare":
        ops.append(op_fill("Impact_Flash", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#070910"))
        draw_solved_fighter(ops, "Impact_Flash", cam, "#ef233c", "#9b1126", "#ff758f", sc, sc_scarf)
        draw_solved_fighter(ops, "Impact_Flash", cam, "#06d6e0", "#087f8c", "#a5f3fc", sy)
        ops.append(op_stroke("Impact_Flash", [(fx, fy, 1.0), (fx + 2, fy + 2, 1.0)], "#ffffff", 290, opacity=0.88, preset="b) Airbrush Soft"))
        bursts = []
        for k in range(12):
            a = math.radians(k * 30 + rng.uniform(-7, 7))
            bursts.append(mk_stroke([[fx + 20 * math.cos(a), fy + 20 * math.sin(a)], [fx + 380 * math.cos(a), fy + 380 * math.sin(a)]], "#ffffff", 11, 0.1, 0.7, smoothing=1))
        ops.append(op_ink_multi("Impact_Flash", bursts))
        return

    if stage in ("black", "white"):
        bg_c = "#030407" if stage == "black" else "#f8fafc"
        fg_c = "#f8fafc" if stage == "black" else "#05070c"
        acc_c = "#fb7185" if stage == "black" else "#0284c7"
        ops.append(op_fill("Impact_Flash", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], bg_c))
        strokes = []
        for i in range(28):
            a = math.radians(i * (360.0 / 28.0) + rng.uniform(-5, 5))
            r_in = rng.uniform(220, 420) if stage == "black" else rng.uniform(160, 340)
            r_out = 1350.0
            w = rng.uniform(4, 18) if (i % 3 != 0) else rng.uniform(22, 40)
            strokes.append(mk_stroke([[fx + r_in * math.cos(a), fy + r_in * math.sin(a)], [fx + r_out * math.cos(a), fy + r_out * math.sin(a)]], fg_c, w, 0.75, 0.05, smoothing=1))
        for k in range(5):
            a0 = math.radians(rng.uniform(0, 360))
            pts = [[fx + 35 * math.cos(a0), fy + 35 * math.sin(a0)]]
            for st in range(1, 5):
                r = 35 + st * rng.uniform(85, 145)
                pts.append([fx + r * math.cos(a0 + rng.uniform(-0.22, 0.22)), fy + r * math.sin(a0 + rng.uniform(-0.22, 0.22))])
            strokes.append(mk_stroke(pts, acc_c, rng.uniform(6, 12), 0.2, 0.6, smoothing=0))
        ops.append(op_ink_multi("Impact_Flash", strokes))
        if sc:
            draw_solved_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, sc, sc_scarf)
        if sy:
            draw_solved_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, sy)
        return

    # stage == "rim"
    ops.append(op_ink_multi("Scene_FX", [
        mk_stroke(circle_poly(fx, fy, 210, 210, steps=24) + [[fx + 210, fy]], "#ffffff", 14, opacity=0.85),
        mk_stroke(circle_poly(fx, fy, 260, 260, steps=24) + [[fx + 260, fy]], "#38bdf8", 8, opacity=0.70),
    ]))
    ops.append(op_stroke("Scene_FX", [(fx, fy, 1.0), (fx + 2, fy + 2, 1.0)], "#fb7185", 220, opacity=0.45, preset="b) Airbrush Soft"))

def draw_ducvu_explosion(ops, cam, cx, ground_y, t_norm, f):
    expand = math.sin(min(1.0, t_norm * 1.1) * math.pi * 0.5)
    rise = lerp(0, 240, t_norm ** 1.1)
    smoke_fade = clamp(1.0 - max(0.0, t_norm - 0.52) / 0.52, 0.12, 1.0)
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
        sr = rng.uniform(7, 16) * (1.0 - 0.3 * t_norm)
        ops.append(op_fill("Scene_FX", cam.xform_xy([[sx - sr, sy], [sx, sy - sr * 1.3], [sx + sr * 1.1, sy - sr * 0.2], [sx + sr * 0.2, sy + sr]]), "#0f172a" if s_i % 2 == 0 else "#fda4af", opacity=smoke_fade))

    cracks = []
    for k, (dx, dy) in enumerate([(-210, 42), (-95, 65), (105, 62), (225, 36)]):
        cracks.append(mk_stroke(cam.xform_xy([[cx, ground_y + 4], [cx + dx * 0.52, ground_y + dy * 0.45 + (14 if k % 2 == 0 else -9)], [cx + dx, ground_y + dy]]),
                                "#fb7185" if k % 2 == 0 else "#38bdf8", 7 * smoke_fade, 0.05, 0.8, 0.9 * smoke_fade, 1))
    ops.append(op_ink_multi("Scene_FX", cracks))

# ---------------- ARTICULATED KEY POSES ----------------
def P(hip, sl, sb, ht, tw, aF, eF, aB, eB, lF, kF, lB, kB, fF=90, fB=90, sc=1.0, sq=1.0, aFl=1.0, aBl=1.0, lFl=1.0, lBl=1.0, bl=0.0, feet=True):
    return dict(hip=hip, spine_lean=sl, spine_bend=sb, head_tilt=ht, sh_twist=tw,
                aF_ang=aF, eF_bend=eF, aB_ang=aB, eB_bend=eB,
                lF_ang=lF, kF_bend=kF, lB_ang=lB, kB_bend=kB,
                fF_ang=fF, fB_ang=fB, scale=sc, squash=sq,
                aF_len=aFl, aB_len=aBl, lF_len=lFl, lB_len=lBl, bladeF=bl, feet_on=feet)

CR_STANCE = ground_lock(P((620, 660), 10, 8, -8, 0.75, 42, 102, 24, 114, 34, -46, -30, -10))
CR_COIL   = ground_lock(P((580, 695), 24, 18, -16, 0.85, 25, 118, -32, 118, 56, -78, -36, -24, sq=0.92))
CR_DASH   = P((810, 668), 48, 12, -20, 0.9, -58, 45, 78, 22, 62, -74, -64, -18, fF=80, fB=130, sq=0.96, aFl=1.18, lBl=1.18)
CR_JAB    = ground_lock(P((925, 658), 18, 12, -14, -0.75, -28, 114, 88, 6, 40, -48, -34, -12, aBl=1.12))
CR_CROSS  = ground_lock(P((955, 654), 26, 14, -18, 0.95, 92, 6, -36, 112, 44, -44, -40, -8, aFl=1.15))
CR_KICK_W = ground_lock(P((970, 662), -14, -10, 12, -0.6, -35, 105, 45, 95, 95, -105, -10, -24))
CR_KICK   = ground_lock(P((1005, 660), -34, -14, 18, 0.7, -55, 85, 120, 40, 118, -12, -12, -16, lFl=1.22, feet=True))
CR_PARRY  = ground_lock(P((860, 672), -12, -8, 6, 0.65, 58, 86, 42, 106, 38, -52, -32, -16))
CR_CLASH  = ground_lock(P((900, 658), 22, 14, -14, 0.88, 88, 8, -42, 110, 42, -46, -38, -12, aFl=1.1))
CR_SLIP   = ground_lock(P((805, 712), 42, 24, -22, 0.7, 15, 122, -48, 105, 68, -96, -42, -36, sq=0.88))
CR_UP_SMEAR = ground_lock(P((875, 635), 8, -10, -14, 0.9, 156, 16, -24, 95, 22, -26, -38, -14, aFl=1.22, sq=1.06))
CR_UPPER  = ground_lock(P((905, 622), -12, -18, -16, 0.95, 168, 8, -32, 85, 18, -18, -42, -10, aFl=1.18, sq=1.08))
CR_AIR_KNEE = P((860, 520), 22, 14, -12, 0.7, -36, 95, 65, 60, 105, -110, -28, -22, feet=False)
CR_AIR_HEEL = P((940, 460), -32, -14, 18, 0.85, -60, 75, 130, 30, 128, -10, -25, -45, lFl=1.18, feet=False)
CR_CRATER_STR = P((785, 610), 28, 14, -12, 0.8, 145, 22, -45, 90, 48, -28, -35, -45, feet=False)
CR_FLIP_MID = P((680, 470), -145, 24, 14, 0.5, 130, 60, 155, 50, 95, -108, 70, -96, feet=False)
CR_FLIP_END = P((570, 560), -255, 22, 12, 0.6, 80, 65, 100, 65, 85, -105, 50, -92, feet=False)
CR_HERO_CROUCH = ground_lock(P((540, 718), 32, 22, -18, 0.78, 18, 30, -38, 105, 66, -98, -38, -32, sq=0.88))
CR_HERO_RISE   = ground_lock(P((540, 662), 8, 6, -4, 0.65, 34, 96, -18, 114, 32, -44, -28, -12, sq=1.0))

CY_STANCE = ground_lock(P((1280, 660), -10, -8, 8, -0.75, -42, -102, -24, -114, -34, 46, 30, 10, fF=-90, fB=-90, bl=0.6))
CY_COIL   = ground_lock(P((1305, 692), -20, -16, 14, -0.82, -30, -112, 32, -112, -52, 72, 34, 22, fF=-90, fB=-90, sq=0.92, bl=0.85))
CY_WEAVE  = ground_lock(P((1285, 678), -28, -14, 16, -0.65, -48, -96, 35, -108, -42, 62, 32, 18, fF=-90, fB=-90, bl=0.75))
CY_DUCK   = ground_lock(P((1275, 714), -44, -22, 24, -0.7, -25, -108, 44, -108, -66, 94, 42, 36, fF=-90, fB=-90, sq=0.86, bl=0.7))
CY_COUNTER= ground_lock(P((1205, 662), -24, -12, 14, -0.95, -94, -6, 38, -108, -42, 46, 38, 10, fF=-90, fB=-90, aFl=1.15, bl=1.05))
CY_CLASH  = ground_lock(P((1160, 658), -22, -14, 14, -0.88, -88, -8, 42, -110, -42, 46, 38, 12, fF=-90, fB=-90, aFl=1.1, bl=1.0))
CY_CLEAVE_UP = ground_lock(P((1190, 654), 10, 8, -10, -0.8, -148, -28, 35, -95, -38, 42, 32, 12, fF=-90, fB=-90, bl=1.1))
CY_CLEAVE_DN = ground_lock(P((1150, 668), -32, -18, 16, -0.9, -68, -14, 48, -98, -48, 58, 36, 16, fF=-90, fB=-90, aFl=1.12, bl=1.15))
CY_UP_HIT = P((1075, 380), 46, 32, 28, -0.5, -135, -25, 110, -40, 28, 50, -18, 55, sq=0.95, feet=False)
CY_DOWNED = P((1240, 788), 86, 8, 12, 0.2, 72, 20, 95, -25, 84, 18, 96, -10, feet=False)

def cy_air(cx, cy, rot_deg, scale=1.0):
    return P((cx, cy), rot_deg, 18, 15, -0.4, rot_deg - 120, -35, rot_deg + 115, -40, rot_deg + 28, 48, rot_deg - 24, 52, sc=scale, feet=False)

# ---------------- TIMELINE (3 LAYERS FOR SPEED & CLARITY!) ----------------
scarf = VerletScarf()
ops = [
    {"tool": "create_layer", "args": {"name": "BG_Arena", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "Scene_FX", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "Impact_Flash", "type": "paintlayer"}},
]
all_layers = ["BG_Arena", "Scene_FX", "Impact_Flash"]

def emit_frame(f, cam, cr_p, cy_p, bg_mode="arena", ground_y=800.0, wind=(-14.0, 2.0),
               vfx=None, impact=None, explosion=None):
    ops.append({"tool": "animation_set", "args": {"frame": f}})
    for l in all_layers:
        ops.append({"tool": "keyframe", "args": {"frame": f, "kind": "blank", "layer": l}})

    sc = solve_pose(cr_p) if cr_p else None
    sy = solve_pose(cy_p) if cy_p else None
    sc_scarf = scarf.step(sc["neck"], wind_x=wind[0], wind_y=wind[1], scale=sc["scale"], phase=f * 0.42) if sc else None

    if impact:
        stage, focal = impact
        draw_smooth_impact(ops, cam, stage, focal, f, sc, sy, sc_scarf)
        if stage != "rim":
            return

    shadows = []
    if bg_mode == "arena":
        if sc and cr_p.get("feet_on", True):
            shadows.append((sc["hip"][0], sc["scale"]))
        if sy and cy_p.get("feet_on", True):
            shadows.append((sy["hip"][0], sy["scale"]))
    draw_bg(ops, cam, ground_y, bg_mode, f, shadows=shadows)

    if explosion is not None:
        draw_ducvu_explosion(ops, cam, 1085, ground_y, explosion, f)

    for item in (vfx or []):
        if item[0] == "back_fill":
            ops.append(op_fill("Scene_FX", cam.xform_xy(item[1]), item[2], item[3]))

    if sc:
        draw_solved_fighter(ops, "Scene_FX", cam, "#ef233c", "#9b1126", "#ff758f", sc, sc_scarf)
    if sy:
        draw_solved_fighter(ops, "Scene_FX", cam, "#06d6e0", "#087f8c", "#a5f3fc", sy)

    ink_vfx = []
    for item in (vfx or []):
        k = item[0]
        if k == "fill":
            ops.append(op_fill("Scene_FX", cam.xform_xy(item[1]), item[2], item[3]))
        elif k == "ink":
            ink_vfx.append(mk_stroke(cam.xform_xy(item[1]), item[2], item[3] * cam.zoom, 0.35, 0.35, item[4], 1))
        elif k == "glow":
            pts = [(cam.xform(p[0], p[1])[0], cam.xform(p[0], p[1])[1], 1.0) for p in item[1]]
            ops.append(op_stroke("Scene_FX", pts, item[2], item[3] * cam.zoom, opacity=item[4], preset="b) Airbrush Soft"))
    if ink_vfx:
        ops.append(op_ink_multi("Scene_FX", ink_vfx))

for f in range(240):
    if f <= 13:
        t = f / 13.0
        br = math.sin(f * 0.45) * 4.5
        cr = dict(CR_STANCE); cr["spine_bend"] = CR_STANCE["spine_bend"] + br * 0.4
        cy = dict(CY_STANCE); cy["spine_bend"] = CY_STANCE["spine_bend"] - br * 0.4
        cam = Cam(960, 560, 1.00 + 0.04 * ease(t, "io"), 0)
        fx = solve_pose(cy)["fistF"][:2]
        emit_frame(f, cam, cr, cy, wind=(-15, 1.5),
                   vfx=[("glow", [fx, (fx[0]+1, fx[1]+1)], "#22d3ee", 95 + 20 * math.sin(f * 0.6), 0.35),
                        ("ink", [fx, (fx[0]-28, fx[1]-32 + (f%3)*5), (fx[0]-14, fx[1]-58), (fx[0]-42, fx[1]-82)], "#ffffff", 7, 0.9)])
    elif f <= 27:
        u = ease((f - 14) / 13.0, "io")
        cam = Cam(lerp(960, 820, u), lerp(560, 535, u), lerp(1.04, 1.48, u), lerp(0, -3.5, u))
        cr = dict(CR_STANCE); cr["scale"] = lerp(1.0, 1.28, u); cr["sh_twist"] = lerp(0.75, 1.05, u)
        cy = dict(CY_STANCE); cy["scale"] = lerp(1.0, 0.88, u)
        fx = solve_pose(cy)["fistF"][:2]
        emit_frame(f, cam, cr, cy, wind=(-22, 3.0),
                   vfx=[("glow", [fx, (fx[0]+1, fx[1]+1)], "#22d3ee", 130, 0.45),
                        ("ink", [fx, (fx[0]-30, fx[1]-36 + (f%2)*10), (fx[0]-12, fx[1]-70)], "#ffffff", 8, 0.95)])
    elif f <= 35:
        u = ease((f - 28) / 7.0, "coil")
        cam = Cam(lerp(820, 960, u), lerp(535, 582, u), lerp(1.48, 1.12, u), lerp(-3.5, 0.0, u))
        emit_frame(f, cam, interp_pose_params(CR_STANCE, CR_COIL, u, 0.18), interp_pose_params(CY_STANCE, CY_COIL, u, 0.18), wind=(-10, -2.0))
    elif f <= 41:
        u = ease((f - 36) / 5.0, "snap")
        cam = Cam(lerp(960, 1010, u), 576, lerp(1.12, 1.16, u), lerp(0, -2.0, u))
        vfx = [("ink", [(500, 620), (840, 595)], "#fda4af", 20 * (1 - u * 0.4), 0.85),
               ("ink", [(560, 670), (880, 650)], "#ffffff", 10, 0.8)] if f in (37, 38, 39) else []
        emit_frame(f, cam, interp_pose_params(CR_COIL, CR_DASH, u, 0.15), interp_pose_params(CY_COIL, CY_WEAVE, u * 0.6), wind=(-32, 4.0), vfx=vfx)
    elif f <= 46:
        u = ease((f - 42) / 4.0, "snap")
        cam = Cam(lerp(1010, 1025, u), 570, 1.18, lerp(-2.0, 1.0, u))
        vfx = [("ink", [(920, 540), (1080, 530)], "#ffffff", 10, 0.85)] if f in (44, 45) else []
        emit_frame(f, cam, interp_pose_params(CR_DASH, CR_JAB, u, 0.22), CY_WEAVE, wind=(-22, 2.0), vfx=vfx)
    elif f <= 51:
        u = ease((f - 47) / 4.0, "snap")
        cam = Cam(1030, 566, 1.20, lerp(1.0, 2.0, u))
        vfx = [("ink", [(950, 545), (1120, 532)], "#fda4af", 14, 0.88)] if f in (49, 50) else []
        emit_frame(f, cam, interp_pose_params(CR_JAB, CR_CROSS, u, 0.24), interp_pose_params(CY_WEAVE, CY_DUCK, u * 0.45, 0.18), wind=(-18, 2.0), vfx=vfx)
    elif f <= 57:
        cam = Cam(lerp(1030, 1055, ease((f - 52) / 5.0, "snap")), 564, 1.20, lerp(2.0, 3.0, (f - 52) / 5.0))
        if f <= 54:
            cr = interp_pose_params(CR_CROSS, CR_KICK_W, (f - 52) / 2.0, 0.2)
            cy = interp_pose_params(CY_DUCK, CY_DUCK, 0.6)
        else:
            cr = interp_pose_params(CR_KICK_W, CR_KICK, ease((f - 54) / 3.0, "snap"), 0.25)
            cy = CY_DUCK
        vfx = [("fill", [[950, 615], [1040, 465], [1185, 405], [1300, 432], [1255, 485], [1145, 468], [1035, 540]], "#ef233c", 0.72),
               ("ink", [[980, 520], [1080, 430], [1210, 398], [1315, 438]], "#ffffff", 15, 0.95)] if f in (56, 57) else []
        emit_frame(f, cam, cr, cy, wind=(-24, 0.0), vfx=vfx)
    elif f <= 63:
        u = ease((f - 58) / 5.0, "snap")
        cam = Cam(lerp(1055, 1015, u), 568, 1.20, lerp(3.0, -1.5, u))
        vfx = [("ink", [[1160, 540], [1020, 515], [945, 540]], "#ffffff", 13, 0.9)] if f in (61, 62) else []
        emit_frame(f, cam, interp_pose_params(CR_KICK, CR_PARRY, u, 0.2), interp_pose_params(CY_DUCK, CY_COUNTER, u, 0.24), wind=(-14, 2.0), vfx=vfx)
    elif f <= 72:
        if f == 64:
            emit_frame(f, Cam(1020, 562, 1.24, 0), interp_pose_params(CR_PARRY, CR_CLASH, 0.75), interp_pose_params(CY_COUNTER, CY_CLASH, 0.75))
        elif f == 65:
            emit_frame(f, Cam(1025, 560, 1.26, 0.5), CR_CLASH, CY_CLASH, impact=("flare", (1025, 540)))
        elif f == 66:
            emit_frame(f, Cam(1028, 556, 1.29, -1.5), CR_CLASH, CY_CLASH, impact=("black", (1025, 540)))
        elif f == 67:
            emit_frame(f, Cam(1016, 564, 1.32, 1.5), CR_CLASH, CY_CLASH, impact=("white", (1025, 540)))
        elif f == 68:
            emit_frame(f, Cam(1022, 560, 1.24, -1.0), CR_CLASH, CY_CLASH, impact=("rim", (1025, 540)))
        else:
            u = ease((f - 69) / 3.0, "out")
            sh = (1.0 - u) * (10 if f % 2 == 0 else -10)
            emit_frame(f, Cam(1015 + sh, 570 - sh * 0.5, lerp(1.22, 1.16, u), -1.0),
                       interp_pose_params(CR_CLASH, CR_PARRY, u * 0.7), interp_pose_params(CY_CLASH, CY_CLEAVE_UP, u * 0.6))
    elif f <= 85:
        u = ease((f - 73) / 12.0, "io")
        cam = Cam(lerp(1010, 975, u), lerp(572, 602, u), lerp(1.16, 1.20, u), lerp(-1.0, -4.0, u))
        if f <= 78:
            cu = ease((f - 73) / 5.0, "coil")
            cr, cy, vfx = interp_pose_params(CR_PARRY, CR_SLIP, cu * 0.7, 0.2), interp_pose_params(CY_CLEAVE_UP, CY_CLEAVE_UP, cu), []
        else:
            cu = ease((f - 78) / 7.0, "snap")
            cr, cy = CR_SLIP, interp_pose_params(CY_CLEAVE_UP, CY_CLEAVE_DN, clamp(cu * 1.4, 0, 1), 0.25)
            vfx = [("ink", [[1170, 420], [1010, 480], [860, 585]], "#22d3ee", 20, 0.9),
                   ("ink", [[1145, 445], [1000, 505], [875, 598]], "#ffffff", 10, 0.95)] if f in (80, 81, 82) else []
        emit_frame(f, cam, cr, cy, wind=(-18, -3.0), vfx=vfx)
    elif f <= 95:
        if f <= 88:
            u = ease((f - 86) / 2.0, "snap")
            cam = Cam(985, lerp(590, 520, u), lerp(1.20, 1.26, u), lerp(-4.0, -12.0, u))
            emit_frame(f, cam, interp_pose_params(CR_SLIP, CR_UP_SMEAR, u, 0.2), interp_pose_params(CY_CLEAVE_DN, CY_UP_HIT, u * 0.45), wind=(-12, 14.0),
                       vfx=[("fill", [[850, 700], [925, 510], [990, 360], [1035, 345], [995, 520], [915, 670]], "#ef233c", 0.78),
                            ("ink", [[880, 680], [960, 480], [1015, 345]], "#ffffff", 16, 0.95)])
        elif f == 89:
            emit_frame(f, Cam(990, 510, 1.28, -12.5), CR_UPPER, CY_UP_HIT, impact=("flare", (1020, 325)))
        elif f == 90:
            emit_frame(f, Cam(994, 504, 1.31, -13.5), CR_UPPER, CY_UP_HIT, impact=("black", (1020, 325)))
        elif f == 91:
            emit_frame(f, Cam(984, 514, 1.34, -11.5), CR_UPPER, CY_UP_HIT, impact=("white", (1020, 325)))
        elif f == 92:
            emit_frame(f, Cam(990, 508, 1.27, -12.0), CR_UPPER, CY_UP_HIT, impact=("rim", (1020, 325)))
        else:
            u = (f - 92) / 3.0
            emit_frame(f, Cam(990 + (8 if f%2 else -8), 500 - u * 45, 1.22, -10.0 + u * 4),
                       interp_pose_params(CR_UPPER, CR_COIL, u * 0.5), cy_air(1080 + u * 60, 360 - u * 160, -40 - u * 60))
    elif f <= 137:
        u = (f - 96) / 41.0
        cam = Cam(960, 540, 1.0 + 0.08 * math.sin(u * math.pi), -16.0 * math.sin(u * math.pi * 2.0))
        cy_pos = cy_air(lerp(1160, 1080, u), lerp(520, 480, u) - math.sin(u * math.pi) * 140, 120 + f * 12)
        if f <= 104:
            du = ease((f - 96) / 8.0, "snap")
            cr_p = P((lerp(420, 840, du), lerp(880, 535, du)), 32, 16, -15, 0.8, -40, 95, 70, 55, 108, -110, -32, -20, feet=False)
            emit_frame(f, cam, cr_p, cy_pos, bg_mode="sky_orbit", wind=(-26, 18.0),
                       vfx=[("ink", [[340, 880], [640, 660], [820, 530]], "#ef233c", 20, 0.85)] if f >= 100 else [])
        elif f <= 110:
            st = {105:"flare", 106:"black", 107:"white", 108:"rim"}.get(f)
            if st:
                emit_frame(f, cam, CR_AIR_KNEE, cy_air(1020, 470, 45), bg_mode="sky_orbit", impact=(st, (970, 480)))
            else:
                emit_frame(f, cam, interp_pose_params(CR_AIR_KNEE, CR_AIR_HEEL, (f-108)/2.0), cy_air(1040, 450, 80), bg_mode="sky_orbit")
        elif f <= 122:
            hu = ease((f - 111) / 11.0, "snap")
            vfx = [("fill", [[860, 320], [1030, 370], [1160, 480], [1120, 580], [1000, 470]], "#ef233c", 0.78),
                   ("ink", [[880, 330], [1050, 390], [1165, 510]], "#ffffff", 16, 0.95)] if f in (118, 119, 120) else []
            emit_frame(f, cam, interp_pose_params(CR_AIR_KNEE, CR_AIR_HEEL, hu, 0.22), cy_air(lerp(1050, 1210, hu), lerp(440, 580, hu), 90 + hu * 140), bg_mode="sky_orbit", wind=(-28, -10.0), vfx=vfx)
        else:
            lu = ease((f - 123) / 14.0, "io")
            cr_p = interp_pose_params(CR_AIR_HEEL, P((760, 310), 135, 14, -12, 0.8, 145, 18, -125, 40, 22, -38, -24, -48, feet=False), lu, 0.18)
            emit_frame(f, cam, cr_p, cy_air(lerp(1220, 1150, lu), lerp(590, 680, lu), 230 + lu * 90), bg_mode="sky_orbit", wind=(-16, -24.0))
    elif f <= 168:
        u = ease((f - 138) / 30.0, "in")
        cam = Cam(960, 560, lerp(0.95, 1.18, u), lerp(-4, 6, u))
        cy_p = cy_air(lerp(1140, 995, u), lerp(640, 575, u), 320 + f * 8, scale=lerp(1.02, 0.42, u))
        cr_p = interp_pose_params(
            P((720, 360), 144, 14, -15, 0.85, 155, 14, -135, 36, 18, -34, -22, -46, sc=1.58, aFl=1.22, feet=False),
            P((910, 490), 152, 16, -12, 0.90, 162, 10, -142, 30, 16, -32, -20, -44, sc=1.18, aFl=1.28, feet=False), u, 0.16)
        fx = solve_pose(cr_p)["fistF"][:2]
        emit_frame(f, cam, cr_p, cy_p, bg_mode="birdseye", wind=(-8, -34.0),
                   vfx=[("glow", [fx, (fx[0]+2, fx[1]+2)], "#ef233c", lerp(150, 240, u), 0.55),
                        ("ink", [(cr_p["hip"][0]-160, cr_p["hip"][1]-220), fx], "#ffffff", 14, 0.9),
                        ("ink", [(cr_p["hip"][0]-200, cr_p["hip"][1]-180), (fx[0]-20, fx[1]+20)], "#fda4af", 18, 0.82)])
    elif f <= 176:
        u = ease((f - 169) / 7.0, "in")
        cr_p = dict(CR_CRATER_STR); cr_p["hip"] = (lerp(660, 785, u), lerp(110, 610, u))
        emit_frame(f, Cam(960, 560, lerp(1.06, 1.18, u), -3.0), cr_p, cy_air(lerp(940, 1070, u), lerp(160, 745, u), 75),
                   wind=(-12, -28.0), vfx=[("ink", [(840, 120), (1055, 720)], "#38bdf8", 16, 0.9), ("ink", [(720, 80), (960, 640)], "#ef233c", 20, 0.88)])
    elif f <= 183:
        if f == 177:
            emit_frame(f, Cam(960, 560, 1.20, -4.0), CR_CRATER_STR, CY_DOWNED, vfx=[("glow", [(1060, 785), (1062, 785)], "#ffffff", 280, 0.85)])
        elif f == 178:
            emit_frame(f, Cam(965, 555, 1.24, -4.5), CR_CRATER_STR, CY_DOWNED, impact=("flare", (1065, 785)))
        elif f == 179:
            emit_frame(f, Cam(955, 568, 1.28, -5.0), CR_CRATER_STR, CY_DOWNED, impact=("black", (1065, 785)))
        elif f == 180:
            emit_frame(f, Cam(968, 550, 1.32, 4.0), CR_CRATER_STR, CY_DOWNED, impact=("white", (1065, 785)))
        elif f == 181:
            emit_frame(f, Cam(952, 570, 1.20, -3.0), CR_CRATER_STR, CY_DOWNED, impact=("rim", (1065, 785)), explosion=0.06)
        else:
            emit_frame(f, Cam(972, 548, 1.15, 2.5), CR_CRATER_STR, CY_DOWNED, explosion=0.14)
    else:
        u_exp = clamp((f - 184) / 48.0, 0.0, 1.0)
        shake = max(0.0, 1.0 - (f - 184) / 14.0) * 16.0
        sx, sy_sh = shake * math.sin(f * 2.5), shake * math.cos(f * 3.1)
        cam = Cam(960 + sx, 560 + sy_sh, lerp(1.12, 1.00, ease(clamp((f - 184) / 30.0, 0, 1), "out")), sx * 0.14)
        if f <= 196:
            fu = ease((f - 184) / 12.0, "out")
            cr_p = interp_pose_params(CR_CRATER_STR, CR_FLIP_MID, fu)
            cr_p["hip"] = (lerp(785, 680, fu), lerp(610, 470, fu) - math.sin(fu * math.pi * 0.5) * 60)
            w = (-18, -6)
        elif f <= 205:
            fu = (f - 196) / 9.0
            cr_p = interp_pose_params(CR_FLIP_MID, CR_FLIP_END, fu)
            cr_p["hip"] = (lerp(680, 570, fu), lerp(470, 560, fu))
            w = (-18, -10)
        elif f <= 214:
            cr_p = interp_pose_params(CR_FLIP_END, CR_HERO_CROUCH, ease((f - 205) / 9.0, "in"), 0.18)
            w = (-16, -12)
        elif f <= 223:
            cr_p, w = CR_HERO_CROUCH, (-14, 1.0)
        else:
            cr_p, w = interp_pose_params(CR_HERO_CROUCH, CR_HERO_RISE, ease((f - 224) / 15.0, "io"), 0.14), (-12, 1.5)
        emit_frame(f, cam, cr_p, CY_DOWNED, bg_mode="arena", wind=w, explosion=u_exp)

for fn in os.listdir(OUT_DIR):
    if fn.startswith("epic_chunk_") and fn.endswith(".json"):
        os.remove(os.path.join(OUT_DIR, fn))

chunks = [ops[i:i + 195] for i in range(0, len(ops), 195)]
for idx, ch in enumerate(chunks):
    with open(os.path.join(OUT_DIR, f"epic_chunk_{idx}.json"), "w", encoding="utf-8") as fp:
        json.dump(ch, fp)
print(f"Generated 240 frames, {len(ops)} total ops across {len(chunks)} chunks")
