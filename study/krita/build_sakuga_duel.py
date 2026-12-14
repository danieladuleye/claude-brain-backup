import json, math, os, random

OUT_DIR = r"C:\Users\Eriol\KritaMCP"

def lerp(a, b, t):
    return a + (b - a) * t

def lerp_pt(a, b, t):
    if len(a) == 2:
        return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))
    return (lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t))

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

def catmull_rom_p(pts, segs=7):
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

def circle_poly(cx, cy, rx, ry, rot_deg=0, steps=24):
    rot = math.radians(rot_deg)
    cr, sr = math.cos(rot), math.sin(rot)
    pts = []
    for i in range(steps):
        a = 2 * math.pi * i / steps
        lx, ly = rx * math.cos(a), ry * math.sin(a)
        pts.append([round(cx + lx * cr - ly * sr, 1), round(cy + lx * sr + ly * cr, 1)])
    return pts

def organic_blob(cx, cy, rx, ry, seed=1, steps=20):
    rng = random.Random(seed)
    pts = []
    # Smooth random multi-harmonic organic smoke blob (never periodic daisy petals!)
    p1, p2, p3 = rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    a1, a2, a3 = rng.uniform(0.08, 0.18), rng.uniform(0.06, 0.14), rng.uniform(0.03, 0.08)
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
        "layer": layer, "preset": preset, "color": color, "size": round(max(1.5, size), 1),
        "opacity": round(opacity, 3), "points": catmull_rom_p(pts, 7), "smooth": True
    }}

def op_fill(layer, pts, color, opacity=1.0, preset="b) Basic-1"):
    return {"tool": "brush_stroke", "args": {
        "layer": layer, "preset": preset, "color": color, "size": 2,
        "opacity": round(opacity, 3), "points": [[round(p[0], 1), round(p[1], 1)] for p in pts],
        "closed": True, "fill": True, "outline": False
    }}

def op_ink(layer, pts, color, width, taper_s=0.35, taper_e=0.35, opacity=1.0, smoothing=1):
    return {"tool": "ink_stroke", "args": {
        "layer": layer, "color": color, "width": round(max(1.5, width), 1),
        "taper_start": taper_s, "taper_end": taper_e, "opacity": round(opacity, 3), "smoothing": smoothing,
        "points": [[round(p[0], 1), round(p[1], 1)] if len(p) == 2 else [round(p[0], 1), round(p[1], 1), round(p[2], 2)] for p in pts]
    }}

def draw_fighter(ops, layer, cam, col_f, col_b, col_acc, pose, scale_mul=1.0):
    z = cam.zoom * scale_mul
    hc = cam.xform(*pose["head_c"])
    hr = pose.get("head_r", 35) * z
    nk = cam.xform(*pose["neck"])
    ch = cam.xform(*pose["chest"])
    wa = cam.xform(*pose["waist"])
    hp = cam.xform(*pose["hip"])
    htilt = pose.get("head_tilt", 0.0)

    # Back limbs first: (pts, sz, tip_fist_r) - fists attached directly to arm tip so ZERO floating dots!
    for item in pose.get("back_limbs", []):
        pts, sz = item[0], item[1]
        fist_r = item[2] if len(item) > 2 else 0
        ops.append(op_stroke(layer, cam.xform_p(pts), col_b, sz * z))
        if fist_r > 0:
            fc = cam.xform(pts[-1][0], pts[-1][1])
            ops.append(op_fill(layer, circle_poly(fc[0], fc[1], fist_r * z, fist_r * 0.92 * z), col_b))

    # Flat ground-locked feet
    for fx, fy, dx, dy, is_back in pose.get("feet", []):
        p0 = cam.xform(fx, fy)
        p1 = cam.xform(fx + dx, fy + dy)
        ops.append(op_ink(layer, [p0, p1], col_b if is_back else col_f, 15 * z, taper_s=0.1, taper_e=0.35))

    # Neck bridge + sculpted athletic torso
    ops.append(op_stroke(layer, [(*hc, 0.52), (*nk, 0.72), (*ch, 0.78)], col_f, 28 * z))
    ops.append(op_stroke(layer, [(*nk, 0.64), (*ch, 1.0), (*wa, 0.66), (*hp, 0.78)], col_f, 52 * z))

    if pose.get("scarf"):
        ops.append(op_stroke(layer, cam.xform_p(pose["scarf"]), col_acc, 24 * z))

    ops.append(op_fill(layer, circle_poly(hc[0], hc[1], hr * 0.92, hr * 1.04, rot_deg=htilt + cam.tilt), col_f))

    # Front limbs with attached fists
    for item in pose.get("front_limbs", []):
        pts, sz = item[0], item[1]
        fist_r = item[2] if len(item) > 2 else 0
        ops.append(op_stroke(layer, cam.xform_p(pts), col_f, sz * z))
        if fist_r > 0:
            fc = cam.xform(pts[-1][0], pts[-1][1])
            ops.append(op_fill(layer, circle_poly(fc[0], fc[1], fist_r * z, fist_r * 0.92 * z), col_f))

def draw_bg(ops, cam, ground_y=800, mode="arena", f=0):
    if mode == "sky_speed":
        ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0c162b"))
        # Sweeping diagonal wind glow
        ops.append(op_stroke("BG_Arena", [(150, 960, 0.5), (960, 520, 1.0), (1800, 110, 0.5)], "#1e40af", 680, opacity=0.38, preset="b) Airbrush Soft"))
        # Bold scrolling diagonal wind streaks (always clearly visible!)
        rng = random.Random(500 + f * 7)
        for i in range(18):
            y0 = rng.randint(-100, 1180)
            x0 = rng.randint(-300, 1450)
            ln = rng.randint(520, 1250)
            ang = math.radians(-26 + rng.uniform(-1.5, 1.5))
            x1 = x0 + ln * math.cos(ang)
            y1 = y0 + ln * math.sin(ang)
            col = rng.choice(["#475569", "#64748b", "#94a3b8", "#38bdf8", "#7dd3fc"])
            w = rng.randint(5, 18)
            op = rng.uniform(0.35, 0.72)
            ops.append(op_ink("BG_Arena", [[x0, y0], [x1, y1]], col, w, taper_s=0.45, taper_e=0.45, opacity=op))
        return

    ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0d121d"))
    hz = cam.xform(960, ground_y)
    ops.append(op_stroke("BG_Arena", [(hz[0] - 520, hz[1] - 40, 0.6), (hz[0], hz[1] - 75, 1.0), (hz[0] + 520, hz[1] - 40, 0.6)],
                         "#2b3d5e", 720 * cam.zoom, opacity=0.44, preset="b) Airbrush Soft"))
    peaks = [(-900, ground_y + 20), (-900, ground_y - 240), (-620, ground_y - 310), (-360, ground_y - 185),
             (-120, ground_y - 265), (240, ground_y - 140), (620, ground_y - 95), (960, ground_y - 68),
             (1320, ground_y - 115), (1680, ground_y - 240), (2080, ground_y - 175), (2400, ground_y - 320),
             (2900, ground_y - 220), (2900, ground_y + 20)]
    ops.append(op_fill("BG_Arena", cam.xform_xy(peaks), "#0a0e17", opacity=0.95))
    g_pts = cam.xform_xy([(-1500, ground_y), (3500, ground_y), (3500, ground_y + 2200), (-1500, ground_y + 2200)])
    ops.append(op_fill("BG_Arena", g_pts, "#06080d"))
    ops.append(op_stroke("BG_Arena", cam.xform_p([(-400, ground_y, 0.5), (960, ground_y, 0.9), (2300, ground_y, 0.5)]),
                         "#3b4f73", 95 * cam.zoom, opacity=0.24, preset="b) Airbrush Soft"))
    ops.append(op_ink("BG_Arena", cam.xform_xy([(-400, ground_y), (960, ground_y - 2), (2300, ground_y + 1)]),
                      "#334155", 4 * cam.zoom, opacity=0.55))

def draw_impact(ops, cam, kind, focal, f, crimson, cyan):
    fx, fy = cam.xform(*focal)
    bg_c = "#040508" if kind == "black" else "#f8fafc"
    fg_c = "#f8fafc" if kind == "black" else "#05070c"
    acc_c = "#fb7185" if kind == "black" else "#0ea5e9"
    ops.append(op_fill("Impact_Flash", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], bg_c))

    rng = random.Random(900 + f * 37)
    ang = 0.0
    while ang < 360.0:
        step = rng.uniform(7.5, 25.0)
        r1 = rng.uniform(55.0, 220.0)
        r2 = 1400.0
        spread = rng.uniform(1.2, 5.2)
        rad1 = math.radians(ang)
        rad2 = math.radians(ang + spread)
        pts = [
            [fx + r1 * math.cos(rad1), fy + r1 * math.sin(rad1)],
            [fx + r2 * math.cos(rad1), fy + r2 * math.sin(rad1)],
            [fx + r2 * math.cos(rad2), fy + r2 * math.sin(rad2)],
        ]
        ops.append(op_fill("Impact_Flash", pts, fg_c))
        ang += step

    for k in range(6):
        a0 = math.radians(rng.uniform(0, 360))
        pts = [[fx + 40 * math.cos(a0), fy + 40 * math.sin(a0)]]
        for step_i in range(1, 5):
            r = 40 + step_i * rng.uniform(80, 150)
            aj = a0 + rng.uniform(-0.24, 0.24)
            pts.append([fx + r * math.cos(aj), fy + r * math.sin(aj)])
        ops.append(op_ink("Impact_Flash", pts, acc_c, rng.uniform(6, 13), taper_s=0.2, taper_e=0.6, smoothing=0))

    if crimson:
        draw_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, crimson)
    if cyan:
        draw_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, cyan)

def draw_ducvu_explosion(ops, cam, cx, ground_y, t_norm, f):
    # True billowing multi-puff turbulent explosion (NO symmetric flower ring!)
    # t_norm: 0.0 -> 1.0 (burst -> rising turbulent billows -> breaking into wisps & clearing)
    expand = math.sin(min(1.0, t_norm * 1.1) * math.pi * 0.5)
    rise = lerp(0, 220, t_norm ** 1.1)
    smoke_fade = clamp(1.0 - max(0.0, t_norm - 0.50) / 0.55, 0.14, 1.0)
    fire_fade = clamp(1.0 - max(0.0, t_norm - 0.15) / 0.50, 0.0, 1.0)

    # Expanding horizontal ground dust shockwave rolling left and right
    for dir_s in (-1, 1):
        for p_i, (off_d, r_d, y_d) in enumerate([(120, 68, -28), (240, 52, -18), (360, 38, -10)]):
            dx = dir_s * (40 + off_d * (0.35 + 1.15 * t_norm))
            rad = r_d * (0.6 + 0.55 * expand) * (1.0 - 0.35 * t_norm)
            pts = organic_blob(cx + dx, ground_y + y_d - rise * 0.15, rad * 1.4, rad * 0.65, seed=300 + p_i * 7 + dir_s)
            ops.append(op_fill("FX_Back", cam.xform_xy(pts), "#1e293b", opacity=0.82 * smoke_fade))

    # Turbulent outer dark-indigo & crimson smoke billows (rising & drifting apart!)
    puffs = [
        # (dx, dy, rx, ry, rise_mul, spread_mul, seed)
        (-130, -90, 95, 85, 0.65, 1.1, 11),
        (140, -105, 92, 82, 0.70, 1.15, 12),
        (-55, -205, 115, 105, 1.05, 0.85, 13),
        (75, -225, 110, 98, 1.10, 0.90, 14),
        (10, -295, 125, 110, 1.35, 0.65, 15),
        (-185, -180, 75, 68, 0.95, 1.35, 16),
        (195, -195, 72, 65, 1.00, 1.40, 17),
    ]
    for dx, dy, rx, ry, rm, sm, sd in puffs:
        px = cx + dx * (0.35 + 0.85 * expand + 0.35 * t_norm * sm)
        py = ground_y + dy * (0.30 + 0.75 * expand) - rise * rm
        prx = rx * (0.55 + 0.65 * expand) * (1.0 + 0.18 * t_norm)
        pry = ry * (0.55 + 0.65 * expand)
        # Outer smoke shadow mass
        ops.append(op_fill("FX_Back", cam.xform_xy(organic_blob(px, py, prx, pry, seed=sd)), "#1e1b4b", opacity=0.88 * smoke_fade))
        # Upward-lit crimson underside of each puff (shifts brighter near bottom center!)
        if fire_fade > 0.05:
            ops.append(op_fill("FX_Back", cam.xform_xy(organic_blob(px * 0.98 + cx * 0.02, py + pry * 0.22, prx * 0.78, pry * 0.68, seed=sd + 50)),
                               "#be123c", opacity=0.88 * fire_fade))

    # Hot core flame tongues at ground zero (early frames only -> fades cleanly into smoke!)
    if fire_fade > 0.05:
        for dx, dy, rx, ry, sd in [(-55, -75, 78, 72, 21), (65, -80, 74, 68, 22), (0, -135, 88, 92, 23)]:
            px = cx + dx * (0.4 + 0.6 * expand)
            py = ground_y + dy * (0.4 + 0.6 * expand) - rise * 0.3
            ops.append(op_fill("VFX_Front", cam.xform_xy(organic_blob(px, py, rx * fire_fade, ry * fire_fade, seed=sd)),
                               "#fb7185", opacity=0.92 * fire_fade))
        core_r = 78 * (1.0 - 0.55 * t_norm) * fire_fade
        ops.append(op_fill("VFX_Front", cam.xform_xy(organic_blob(cx, ground_y - 45 * expand, core_r * 1.15, core_r * 0.9, seed=99)),
                           "#fff1f2", opacity=0.98 * fire_fade))

    # Upward-lit dark cap cutouts breaking up the inner flame silhouette (DucVu technique!)
    if t_norm < 0.75:
        for dx, dy, rx, ry, sd in [(-45, -165, 55, 38, 41), (60, -145, 48, 34, 42)]:
            px = cx + dx * (0.4 + 0.8 * expand)
            py = ground_y + dy * (0.4 + 0.8 * expand) - rise * 0.6
            ops.append(op_fill("VFX_Front", cam.xform_xy(organic_blob(px, py, rx * (0.6 + 0.5 * expand), ry, seed=sd)),
                               "#0f172a", opacity=0.72 * smoke_fade))

    # Flying rock debris & sparks arcing out
    rng = random.Random(777)
    for s_i in range(10):
        ang = math.radians(-168 + s_i * 18 + rng.uniform(-5, 5))
        spd = rng.uniform(220, 480)
        sx = cx + spd * t_norm * math.cos(ang)
        sy = ground_y - 25 + spd * t_norm * math.sin(ang) + 210 * (t_norm ** 2)
        sr = rng.uniform(7, 17) * (1.0 - 0.3 * t_norm)
        shard = [[sx - sr, sy], [sx, sy - sr * 1.3], [sx + sr * 1.1, sy - sr * 0.2], [sx + sr * 0.2, sy + sr]]
        ops.append(op_fill("VFX_Front", cam.xform_xy(shard), "#0f172a" if s_i % 2 == 0 else "#fda4af", opacity=smoke_fade))

    # Glowing ground cracks at crater center
    for k, (dx, dy) in enumerate([(-210, 42), (-105, 65), (115, 62), (225, 36)]):
        mid_x = cx + dx * 0.52
        mid_y = ground_y + dy * 0.45 + (14 if k % 2 == 0 else -9)
        ops.append(op_ink("VFX_Front", cam.xform_xy([[cx, ground_y + 4], [mid_x, mid_y], [cx + dx, ground_y + dy]]),
                          "#fb7185" if k % 2 == 0 else "#38bdf8", 7 * smoke_fade, taper_s=0.05, taper_e=0.8, opacity=0.9 * smoke_fade))

def pose_interp(p1, p2, t):
    res = {}
    for k in ("head_c", "neck", "chest", "waist", "hip"):
        res[k] = lerp_pt(p1[k], p2[k], t)
    res["head_r"] = lerp(p1.get("head_r", 35), p2.get("head_r", 35), t)
    res["head_tilt"] = lerp(p1.get("head_tilt", 0), p2.get("head_tilt", 0), t)
    for lk in ("back_limbs", "front_limbs"):
        l1, l2 = p1.get(lk, []), p2.get(lk, [])
        out = []
        for it1, it2 in zip(l1, l2):
            pts1, sz1 = it1[0], it1[1]
            fr1 = it1[2] if len(it1) > 2 else 0
            pts2, sz2 = it2[0], it2[1]
            fr2 = it2[2] if len(it2) > 2 else 0
            if len(pts1) == len(pts2):
                out.append(([lerp_pt(a, b, t) for a, b in zip(pts1, pts2)], lerp(sz1, sz2, t), lerp(fr1, fr2, t)))
            else:
                out.append(it1 if t < 0.5 else it2)
        res[lk] = out
    if p1.get("scarf") and p2.get("scarf") and len(p1["scarf"]) == len(p2["scarf"]):
        res["scarf"] = [lerp_pt(a, b, t) for a, b in zip(p1["scarf"], p2["scarf"])]
    elif p1.get("scarf"):
        res["scarf"] = p1["scarf"]
    if p1.get("feet") and p2.get("feet") and len(p1["feet"]) == len(p2["feet"]):
        res["feet"] = [(lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t), lerp(a[3], b[3], t), a[4]) for a, b in zip(p1["feet"], p2["feet"])]
    elif p1.get("feet"):
        res["feet"] = p1["feet"] if t < 0.5 else p2.get("feet", [])
    return res

def add_scarf_wave(pose, f, amp=16.0):
    if not pose.get("scarf"):
        return pose
    p = dict(pose)
    sc = list(pose["scarf"])
    new_sc = [sc[0]]
    for i, pt in enumerate(sc[1:], 1):
        dy = amp * math.sin(f * 0.45 - i * 1.1) * (i / len(sc))
        new_sc.append((pt[0], pt[1] + dy, pt[2]))
    p["scarf"] = new_sc
    return p

def shift_pose(pose, dx, dy):
    p = dict(pose)
    for k in ("head_c", "neck", "chest", "waist", "hip"):
        p[k] = (pose[k][0] + dx, pose[k][1] + dy)
    for lk in ("back_limbs", "front_limbs"):
        out = []
        for item in pose.get(lk, []):
            pts, sz = item[0], item[1]
            fr = item[2] if len(item) > 2 else 0
            out.append(([(pt[0] + dx, pt[1] + dy, pt[2]) for pt in pts], sz, fr))
        p[lk] = out
    if pose.get("scarf"):
        p["scarf"] = [(pt[0] + dx, pt[1] + dy, pt[2]) for pt in pose["scarf"]]
    if pose.get("feet"):
        p["feet"] = [(fx + dx, fy + dy, fdx, fdy, ib) for fx, fy, fdx, fdy, ib in pose["feet"]]
    return p

# ---------------- CANONICAL HERO POSES (NO DETACHED FISTS!) ----------------
CR_STANCE = dict(
    head_c=(674, 474), head_r=35, neck=(654, 514), chest=(644, 556), waist=(628, 616), hip=(624, 658), head_tilt=-6,
    back_limbs=[([(624,658,0.95),(568,724,0.72),(532,794,0.46)], 34, 0), ([(638,554,0.82),(578,578,0.64),(546,536,0.72)], 28, 15)],
    front_limbs=[([(624,658,1.0),(700,708,0.76),(724,794,0.46)], 35, 0), ([(650,554,0.85),(710,572,0.68),(754,522,0.76)], 29, 16)],
    feet=[(532,796,-28,0,True), (724,796,34,0,False)],
    scarf=[(654,516,0.85),(588,504,1.0),(502,474,0.82),(425,495,0.55),(360,468,0.22)],
)
CY_STANCE = dict(
    head_c=(1236, 472), head_r=35, neck=(1256, 512), chest=(1266, 554), waist=(1282, 614), hip=(1286, 658), head_tilt=6,
    back_limbs=[([(1286,658,0.95),(1344,724,0.72),(1382,794,0.46)], 34, 0), ([(1272,552,0.82),(1328,584,0.64),(1358,542,0.72)], 28, 15)],
    front_limbs=[([(1286,658,1.0),(1206,708,0.76),(1182,794,0.46)], 35, 0), ([(1260,554,0.85),(1202,576,0.68),(1156,526,0.76)], 29, 16)],
    feet=[(1382,796,28,0,True), (1182,796,-34,0,False)],
)
CR_COIL = dict(
    head_c=(636, 548), head_r=35, neck=(610, 580), chest=(594, 614), waist=(570, 668), hip=(566, 704), head_tilt=-12,
    back_limbs=[([(566,704,0.95),(520,750,0.74),(494,794,0.46)], 35, 0), ([(586,614,0.82),(518,622,0.66),(482,590,0.74)], 28, 15)],
    front_limbs=[([(566,704,1.0),(666,718,0.78),(688,794,0.48)], 36, 0), ([(602,612,0.85),(664,638,0.68),(698,602,0.78)], 29, 16)],
    feet=[(494,796,-26,0,True), (688,796,36,0,False)],
    scarf=[(610,582,0.85),(554,548,1.0),(470,515,0.82),(382,535,0.55),(312,502,0.2)],
)
CY_COIL = dict(
    head_c=(1256, 534), head_r=35, neck=(1280, 568), chest=(1294, 604), waist=(1312, 658), hip=(1318, 696), head_tilt=10,
    back_limbs=[([(1318,696,0.95),(1375,746,0.72),(1405,794,0.46)], 35, 0), ([(1302,604,0.82),(1362,625,0.66),(1392,588,0.74)], 28, 15)],
    front_limbs=[([(1318,696,1.0),(1224,718,0.78),(1198,794,0.48)], 36, 0), ([(1286,604,0.85),(1226,612,0.68),(1182,576,0.78)], 29, 16)],
    feet=[(1405,796,26,0,True), (1198,796,-34,0,False)],
)
CR_DASH = dict(
    head_c=(935, 558), head_r=36, neck=(900, 578), chest=(870, 598), waist=(815, 628), hip=(770, 652), head_tilt=18,
    back_limbs=[([(770,652,0.9),(650,692,0.65),(520,730,0.35)], 32, 0), ([(855,600,0.8),(740,595,0.6),(640,588,0.35)], 26, 12)],
    front_limbs=[([(770,652,1.0),(895,698,0.76),(965,786,0.48)], 35, 0), ([(880,598,0.88),(965,595,0.72),(1038,572,0.84)], 30, 18)],
    feet=[(965,788,36,8,False)],
    scarf=[(900,580,0.9),(760,558,0.95),(590,545,0.7),(410,552,0.35),(250,538,0.12)],
)
CR_HOOKKICK = dict(
    head_c=(945, 522), head_r=35, neck=(968, 552), chest=(986, 588), waist=(1008, 636), hip=(1020, 668), head_tilt=-18,
    back_limbs=[([(1020,668,0.95),(1002,734,0.74),(985,794,0.48)], 35, 0), ([(978,592,0.8),(924,620,0.64),(882,588,0.72)], 28, 14)],
    front_limbs=[([(1020,668,1.0),(1112,566,0.82),(1228,468,0.62),(1265,445,0.48)], 38, 0), ([(995,586,0.85),(942,542,0.68),(905,498,0.74)], 28, 15)],
    feet=[(985,796,34,0,True)],
    scarf=[(968,554,0.85),(895,560,0.95),(802,520,0.75),(718,538,0.45),(645,515,0.18)],
)
CY_DUCK = dict(
    head_c=(1195, 622), head_r=35, neck=(1226, 638), chest=(1256, 652), waist=(1288, 682), hip=(1304, 712), head_tilt=22,
    back_limbs=[([(1304,712,0.95),(1368,754,0.72),(1405,794,0.46)], 35, 0), ([(1262,654,0.82),(1325,686,0.66),(1358,660,0.74)], 28, 15)],
    front_limbs=[([(1304,712,1.0),(1198,734,0.78),(1174,794,0.48)], 36, 0), ([(1248,652,0.85),(1182,672,0.72),(1132,632,0.8)], 30, 16)],
    feet=[(1405,796,26,0,True), (1174,796,-32,0,False)],
)
CY_PALM_COUNTER = dict(
    head_c=(1135, 505), head_r=35, neck=(1158, 540), chest=(1174, 578), waist=(1200, 632), hip=(1212, 672), head_tilt=8,
    back_limbs=[([(1212,672,0.95),(1278,732,0.72),(1320,794,0.46)], 35, 0), ([(1182,576,0.82),(1238,605,0.66),(1270,568,0.72)], 28, 14)],
    front_limbs=[([(1212,672,1.0),(1125,720,0.78),(1096,794,0.48)], 36, 0), ([(1164,578,0.88),(1078,560,0.78),(990,545,0.86)], 32, 18)],
    feet=[(1320,796,28,0,True), (1096,796,-34,0,False)],
)
CR_PARRY = dict(
    head_c=(890, 515), head_r=35, neck=(870, 550), chest=(856, 588), waist=(840, 642), hip=(838, 680), head_tilt=-10,
    back_limbs=[([(838,680,0.95),(768,734,0.74),(728,794,0.46)], 35, 0), ([(848,588,0.82),(898,554,0.68),(942,526,0.76)], 29, 16)],
    front_limbs=[([(838,680,1.0),(918,722,0.78),(940,794,0.48)], 36, 0), ([(864,588,0.86),(928,576,0.74),(954,545,0.82)], 31, 17)],
    feet=[(728,796,-28,0,True), (940,796,34,0,False)],
    scarf=[(870,552,0.88),(802,528,0.98),(712,504,0.78),(628,522,0.5),(558,496,0.2)],
)
CR_CLASH = dict(
    head_c=(880, 488), head_r=36, neck=(898, 526), chest=(914, 566), waist=(896, 622), hip=(892, 662), head_tilt=6,
    back_limbs=[([(892,662,0.95),(820,725,0.72),(776,794,0.46)], 35, 0), ([(906,568,0.82),(850,592,0.64),(815,552,0.74)], 28, 15)],
    front_limbs=[([(892,662,1.0),(962,718,0.78),(974,794,0.48)], 36, 0), ([(922,564,0.88),(972,554,0.76),(1016,536,0.86)], 32, 18)],
    feet=[(776,796,-28,0,True), (974,796,34,0,False)],
    scarf=[(898,528,0.88),(830,496,0.98),(745,465,0.8),(658,485,0.5),(588,458,0.2)],
)
CY_CLASH = dict(
    head_c=(1160, 488), head_r=36, neck=(1142, 526), chest=(1126, 566), waist=(1144, 622), hip=(1148, 662), head_tilt=-6,
    back_limbs=[([(1148,662,0.95),(1220,725,0.72),(1264,794,0.46)], 35, 0), ([(1134,568,0.82),(1190,592,0.64),(1225,552,0.74)], 28, 15)],
    front_limbs=[([(1148,662,1.0),(1078,718,0.78),(1066,794,0.48)], 36, 0), ([(1118,564,0.88),(1068,554,0.76),(1024,536,0.86)], 32, 18)],
    feet=[(1264,796,28,0,True), (1066,796,-34,0,False)],
)
CR_SLIP_COIL = dict(
    head_c=(852, 624), head_r=35, neck=(826, 650), chest=(804, 676), waist=(784, 718), hip=(780, 744), head_tilt=12,
    back_limbs=[([(780,744,0.95),(734,768,0.74),(706,794,0.48)], 35, 0), ([(796,676,0.82),(748,708,0.68),(724,744,0.8)], 30, 17)],
    front_limbs=[([(780,744,1.0),(878,738,0.78),(906,794,0.48)], 36, 0), ([(812,676,0.85),(866,704,0.68),(898,672,0.76)], 29, 15)],
    feet=[(706,796,-26,0,True), (906,796,34,0,False)],
    scarf=[(826,650,0.88),(770,602,0.95),(702,542,0.78),(625,555,0.45),(558,522,0.2)],
)
CY_OVERHEAD_SLASH = dict(
    head_c=(1132, 488), head_r=35, neck=(1146, 528), chest=(1152, 570), waist=(1168, 626), hip=(1174, 666), head_tilt=-15,
    back_limbs=[([(1174,666,0.95),(1238,726,0.72),(1276,794,0.46)], 35, 0), ([(1160,568,0.82),(1215,595,0.66),(1245,556,0.72)], 28, 14)],
    front_limbs=[([(1174,666,1.0),(1082,716,0.78),(1062,794,0.48)], 36, 0), ([(1144,568,0.85),(1035,550,0.72),(920,564,0.82)], 30, 16)],
    feet=[(1276,796,28,0,True), (1062,796,-34,0,False)],
)
CR_UPPERCUT = dict(
    head_c=(948, 412), head_r=36, neck=(938, 452), chest=(926, 496), waist=(908, 558), hip=(902, 600), head_tilt=-22,
    back_limbs=[([(902,600,0.95),(850,695,0.74),(815,794,0.48)], 36, 0), ([(916,496,0.82),(876,545,0.66),(842,580,0.72)], 28, 14)],
    front_limbs=[([(902,600,1.0),(962,672,0.78),(968,754,0.52),(952,794,0.44)], 36, 0), ([(936,492,0.88),(988,412,0.82),(1028,318,0.92)], 34, 22)],
    feet=[(815,796,-26,0,True)],
    scarf=[(938,454,0.9),(886,515,1.0),(825,585,0.82),(772,665,0.5),(732,738,0.22)],
)
CY_LAUNCHED = dict(
    head_c=(1132, 224), head_r=35, neck=(1095, 255), chest=(1056, 294), waist=(1032, 348), hip=(1046, 396), head_tilt=-42,
    back_limbs=[([(1046,396,0.95),(1106,465,0.72),(1162,518,0.48)], 35, 0), ([(1062,286,0.82),(1138,242,0.66),(1198,215,0.72)], 28, 14)],
    front_limbs=[([(1046,396,1.0),(1012,482,0.76),(1038,548,0.5)], 36, 0), ([(1048,298,0.85),(1006,240,0.68),(968,185,0.74)], 28, 14)],
)

def cy_tumble(cx, cy, ang_deg):
    r = math.radians(ang_deg)
    cr, sr = math.cos(r), math.sin(r)
    def R(dx, dy):
        return (cx + dx * cr - dy * sr, cy + dx * sr + dy * cr)
    return dict(
        head_c=R(0, -105), head_r=31, neck=R(8, -72), chest=R(16, -34), waist=R(24, 18), hip=R(16, 56), head_tilt=ang_deg,
        back_limbs=[([(*R(16,56),0.95), (*R(58,118),0.72), (*R(96,162),0.48)], 31, 0),
                    ([(*R(16,-34),0.82), (*R(68,-72),0.64), (*R(106,-106),0.72)], 25, 13)],
        front_limbs=[([(*R(16,56),1.0), (*R(-22,126),0.76), (*R(-42,182),0.5)], 32, 0),
                     ([(*R(14,-34),0.85), (*R(-36,-78),0.68), (*R(-72,-112),0.74)], 26, 13)],
    )

CR_AXE_CHAMBER = dict(
    head_c=(640, 315), head_r=45, neck=(616, 360), chest=(588, 412), waist=(574, 480), hip=(592, 530), head_tilt=12,
    back_limbs=[([(592,530,0.95),(510,592,0.72),(455,655,0.48)], 43, 0), ([(578,412,0.82),(498,395,0.66),(440,362,0.76)], 35, 18)],
    front_limbs=[([(592,530,1.0),(712,492,0.85),(768,395,0.72),(782,340,0.58)], 48, 0), ([(600,414,0.88),(688,458,0.76),(754,502,0.9)], 38, 22)],
    scarf=[(616,362,0.9),(520,290,1.0),(405,222,0.82),(290,185,0.5),(175,125,0.22)],
)
CR_AXE_PEAK = dict(
    head_c=(670, 290), head_r=46, neck=(642, 336), chest=(610, 388), waist=(590, 462), hip=(605, 514), head_tilt=15,
    back_limbs=[([(605,514,0.95),(520,578,0.72),(465,645,0.48)], 44, 0), ([(600,388,0.82),(515,365,0.66),(455,328,0.76)], 36, 18)],
    front_limbs=[([(605,514,1.0),(735,442,0.86),(815,315,0.78),(850,245,0.65)], 50, 0), ([(622,390,0.88),(712,438,0.76),(778,482,0.9)], 40, 24)],
    scarf=[(642,338,0.9),(550,265,1.0),(435,195,0.82),(315,155,0.5),(200,95,0.22)],
)
CR_AXE_SLAM = dict(
    head_c=(770, 360), head_r=44, neck=(754, 405), chest=(732, 458), waist=(708, 526), hip=(706, 578), head_tilt=22,
    back_limbs=[([(706,578,0.95),(624,624,0.72),(552,664,0.48)], 42, 0), ([(722,458,0.82),(634,424,0.66),(568,382,0.74)], 34, 17)],
    front_limbs=[([(706,578,1.0),(878,618,0.9),(1035,686,0.78),(1092,718,0.62)], 48, 0), ([(742,460,0.88),(818,510,0.74),(868,548,0.86)], 38, 22)],
    scarf=[(754,408,0.9),(670,322,1.0),(565,248,0.8),(455,198,0.5),(355,135,0.2)],
)
CR_HAWK_DIVE = dict(
    head_c=(840, 415), head_r=40, neck=(816, 450), chest=(788, 492), waist=(748, 540), hip=(728, 576), head_tilt=28,
    back_limbs=[([(728,576,0.95),(656,572,0.74),(600,536,0.5)], 38, 0), ([(778,492,0.82),(698,462,0.66),(636,418,0.74)], 32, 16)],
    front_limbs=[([(728,576,1.0),(776,638,0.8),(742,684,0.55)], 40, 0), ([(798,492,0.88),(868,522,0.74),(922,554,0.86)], 34, 19)],
    scarf=[(816,452,0.9),(735,375,1.0),(630,295,0.82),(520,242,0.5),(410,175,0.2)],
)
CY_AXE_CRUSHED = dict(
    head_c=(1125, 762), head_r=32, neck=(1160, 748), chest=(1194, 725), waist=(1232, 692), hip=(1272, 686), head_tilt=45,
    back_limbs=[([(1272,686,0.95),(1354,668,0.72),(1418,645,0.48)], 31, 0), ([(1198,725,0.82),(1250,664,0.64),(1292,616,0.72)], 25, 13)],
    front_limbs=[([(1272,686,1.0),(1336,756,0.76),(1392,812,0.5)], 32, 0), ([(1188,726,0.85),(1132,680,0.68),(1088,645,0.74)], 26, 13)],
)
CR_LAND_AIR = dict(
    head_c=(740, 420), head_r=36, neck=(722, 456), chest=(704, 496), waist=(682, 548), hip=(678, 588), head_tilt=18,
    back_limbs=[([(678,588,0.95),(622,648,0.72),(590,715,0.48)], 35, 0), ([(694,496,0.82),(634,475,0.66),(592,438,0.74)], 28, 14)],
    front_limbs=[([(678,588,1.0),(762,642,0.78),(795,718,0.5)], 36, 0), ([(712,496,0.85),(772,535,0.7),(812,568,0.78)], 30, 16)],
    scarf=[(722,456,0.9),(655,402,0.98),(568,358,0.8),(478,365,0.5),(395,332,0.2)],
)
CR_HERO_CROUCH = dict(
    head_c=(556, 608), head_r=36, neck=(536, 640), chest=(520, 672), waist=(502, 718), hip=(496, 746), head_tilt=12,
    back_limbs=[([(496,746,0.95),(442,768,0.74),(412,794,0.48)], 36, 0), ([(512,672,0.82),(455,664,0.66),(416,625,0.74)], 28, 15)],
    front_limbs=[([(496,746,1.0),(592,732,0.78),(614,794,0.50)], 37, 0), ([(528,672,0.85),(582,728,0.7),(614,792,0.76)], 30, 16)],
    feet=[(412,796,-28,0,True), (614,796,36,0,False)],
    scarf=[(536,642,0.9),(472,598,1.0),(382,566,0.82),(296,584,0.52),(212,555,0.22)],
)
CR_HERO_RISE = dict(
    head_c=(558, 562), head_r=36, neck=(540, 598), chest=(526, 634), waist=(510, 686), hip=(506, 722), head_tilt=6,
    back_limbs=[([(506,722,0.95),(448,758,0.74),(416,794,0.48)], 36, 0), ([(518,634,0.82),(462,648,0.66),(428,615,0.74)], 28, 15)],
    front_limbs=[([(506,722,1.0),(586,736,0.78),(612,794,0.50)], 37, 0), ([(534,634,0.85),(588,672,0.7),(620,645,0.76)], 30, 16)],
    feet=[(416,796,-28,0,True), (612,796,36,0,False)],
    scarf=[(540,600,0.9),(472,584,1.0),(384,562,0.82),(296,582,0.52),(210,564,0.22)],
)
CY_DOWNED = dict(
    head_c=(1195, 788), head_r=30, neck=(1235, 792), chest=(1278, 794), waist=(1328, 794), hip=(1368, 796), head_tilt=85,
    back_limbs=[([(1368,796,0.9),(1438,788,0.7),(1492,796,0.48)], 31, 0), ([(1282,794,0.8),(1315,775,0.62),(1345,786,0.68)], 24, 12)],
    front_limbs=[([(1368,796,0.95),(1445,796,0.74),(1508,792,0.48)], 32, 0), ([(1274,794,0.8),(1238,798,0.64),(1200,796,0.68)], 25, 12)],
)

FRAMES = []
def emit(f, cam, bg_mode="arena", ground_y=800, crimson=None, cyan=None, vfx=None, impact=None, shadows=None, explosion=None):
    FRAMES.append(dict(f=f, cam=cam, bg_mode=bg_mode, ground_y=ground_y,
                       crimson=add_scarf_wave(crimson, f) if crimson else None,
                       cyan=cyan, vfx=vfx or [], impact=impact, shadows=shadows or [], explosion=explosion))

# SHOT 1 (0..13): Tight tense standoff -> breathing + lightning crackle -> deep coil + micro stutter
for idx, f in enumerate([0, 3, 6]):
    z = 1.00 + idx * 0.02
    br = math.sin(idx * 1.4) * 5.0
    cr = dict(CR_STANCE); cr["head_c"] = (674, 474 + br); cr["chest"] = (644, 556 + br * 0.6)
    cy = dict(CY_STANCE); cy["head_c"] = (1236, 472 - br * 0.6)
    emit(f, Cam(960, 560, z, 0), crimson=cr, cyan=cy,
         vfx=[("glow", [(1156, 526), (1158, 526)], "#22d3ee", 95 + idx * 18, 0.38 + idx * 0.06),
              ("ink", [[1156, 526], [1124 + (idx % 2) * 18, 492 - idx * 5], [1144, 464], [1108, 434]], "#ffffff", 8, 0.95)],
         shadows=[(650, 100), (1270, 100)])

for idx, f in enumerate([8, 10, 12, 13]):
    t = [0.45, 0.85, 1.0, 0.95][idx]  # coil + micro stutter at f13!
    cr = pose_interp(CR_STANCE, CR_COIL, t)
    cy = pose_interp(CY_STANCE, CY_COIL, t)
    emit(f, Cam(960, 560 + 20 * t, 1.05 + 0.05 * t, 0), crimson=cr, cyan=cy,
         vfx=[("glow", [(1182, 576), (1184, 576)], "#22d3ee", 145, 0.48),
              ("ink", [[1182, 576], [1148, 540 + (idx % 2) * 14], [1165, 512]], "#ffffff", 9, 0.95)],
         shadows=[(lerp(650, 610, t), 110), (lerp(1270, 1290, t), 110)])

# SHOT 2 (14..43): Explosive dash -> spinning hook kick -> Cyan counter -> Parry skid -> CLASH -> Slip!
emit(14, Cam(970, 582, 1.10, -1.0), crimson=pose_interp(CR_COIL, CR_DASH, 0.62), cyan=CY_COIL,
     vfx=[("back_fill", organic_blob(580, 775, 95, 36, 14), "#475569", 0.78),
          ("ink", [[520, 650], [720, 635], [840, 622]], "#fda4af", 18, 0.85)],
     shadows=[(740, 120), (1280, 110)])

emit(15, Cam(995, 582, 1.13, -1.5), crimson=CR_DASH, cyan=CY_COIL,
     vfx=[("ink", [[340, 630], [640, 618], [910, 605]], "#fda4af", 24, 0.92),
          ("ink", [[380, 680], [690, 670], [950, 655]], "#ffffff", 11, 0.88),
          ("ink", [[480, 550], [780, 542], [980, 535]], "#ef233c", 16, 0.82)],
     shadows=[(920, 130), (1260, 110)])

emit(17, Cam(1025, 572, 1.15, 0.5), crimson=pose_interp(CR_DASH, CR_HOOKKICK, 0.48), cyan=pose_interp(CY_COIL, CY_DUCK, 0.45),
     shadows=[(980, 100), (1250, 115)])

emit(18, Cam(1050, 565, 1.18, 2.0), crimson=CR_HOOKKICK, cyan=CY_DUCK,
     vfx=[("fill", [[950, 615], [1040, 465], [1185, 405], [1300, 432], [1255, 485], [1145, 468], [1035, 540]], "#ef233c", 0.78),
          ("ink", [[980, 520], [1080, 430], [1210, 398], [1315, 438]], "#ffffff", 15, 0.95),
          ("ink", [[1020, 480], [1130, 415], [1255, 418]], "#fda4af", 9, 0.85)],
     shadows=[(1010, 95), (1245, 125)])

emit(20, Cam(1045, 565, 1.17, 1.2), crimson=pose_interp(CR_HOOKKICK, CR_PARRY, 0.38), cyan=pose_interp(CY_DUCK, CY_PALM_COUNTER, 0.38),
     vfx=[("ink", [[1140, 420], [1260, 440], [1330, 490]], "#fda4af", 8, 0.55)],
     shadows=[(990, 95), (1235, 120)])

emit(22, Cam(1025, 568, 1.19, -1.5), crimson=CR_PARRY, cyan=CY_PALM_COUNTER,
     vfx=[("fill", [[1180, 570], [1085, 515], [975, 535], [1045, 575]], "#06d6e0", 0.72),
          ("ink", [[1175, 550], [1065, 520], [970, 542]], "#ffffff", 14, 0.95),
          ("glow", [(970, 540), (972, 540)], "#22d3ee", 145, 0.58)],
     shadows=[(890, 110), (1210, 110)])

emit(24, Cam(1015, 570, 1.16, -0.5), crimson=pose_interp(CR_PARRY, CR_COIL, 0.35), cyan=pose_interp(CY_PALM_COUNTER, CY_COIL, 0.4),
     vfx=[("back_fill", organic_blob(930, 786, 58, 22, 24), "#475569", 0.72),
          ("ink", [[945, 540], [985, 510], [1010, 495]], "#38bdf8", 7, 0.85)],
     shadows=[(870, 110), (1200, 110)])

emit(26, Cam(1015, 568, 1.19, 0.0), crimson=pose_interp(CR_PARRY, CR_CLASH, 0.48), cyan=pose_interp(CY_PALM_COUNTER, CY_CLASH, 0.48),
     shadows=[(850, 110), (1180, 110)])

emit(28, Cam(1020, 562, 1.23, 0.0), crimson=pose_interp(CR_PARRY, CR_CLASH, 0.84), cyan=pose_interp(CY_PALM_COUNTER, CY_CLASH, 0.84),
     vfx=[("ink", [[860, 550], [980, 540]], "#fda4af", 14, 0.82),
          ("ink", [[1180, 550], [1060, 540]], "#67e8f9", 14, 0.82)],
     shadows=[(890, 110), (1150, 110)])

# f29, f30, f31: THE CLASH IMPACT RUN (1s!)
emit(29, Cam(1020, 560, 1.25, 0.0), crimson=CR_CLASH, cyan=CY_CLASH, impact=("black", (1020, 536)))
emit(30, Cam(1024, 556, 1.28, 1.5), crimson=CR_CLASH, cyan=CY_CLASH, impact=("white", (1020, 536)))
emit(31, Cam(1016, 564, 1.22, -1.5), crimson=CR_CLASH, cyan=CY_CLASH,
     vfx=[("glow", [(1020, 536), (1022, 536)], "#ffffff", 240, 0.72),
          ("ink", circle_poly(1020, 536, 155, 155, steps=20) + [[1175, 536]], "#ffffff", 12, 0.9),
          ("ink", [[1020, 536], [940, 440], [880, 395]], "#fda4af", 9, 0.9),
          ("ink", [[1020, 536], [1110, 445], [1175, 405]], "#67e8f9", 9, 0.9)],
     shadows=[(892, 105), (1148, 105)])

# f33, f35, f37: Active recoil slide apart -> Cyan overhead slash!
emit(33, Cam(1002, 574, 1.18, -1.0), crimson=pose_interp(CR_CLASH, CR_SLIP_COIL, 0.35), cyan=pose_interp(CY_CLASH, CY_OVERHEAD_SLASH, 0.35),
     vfx=[("back_fill", organic_blob(830, 788, 52, 20, 33), "#334155", 0.65)],
     shadows=[(860, 105), (1160, 105)])
emit(35, Cam(990, 585, 1.17, -2.0), crimson=pose_interp(CR_CLASH, CR_SLIP_COIL, 0.68), cyan=pose_interp(CY_CLASH, CY_OVERHEAD_SLASH, 0.68),
     vfx=[("ink", [[1140, 415], [1085, 445]], "#22d3ee", 12, 0.8)],
     shadows=[(830, 110), (1170, 110)])

emit(37, Cam(980, 600, 1.18, -3.5), crimson=CR_SLIP_COIL, cyan=CY_OVERHEAD_SLASH,
     vfx=[("ink", [[1160, 440], [1010, 485], [880, 565], [785, 638]], "#22d3ee", 20, 0.92),
          ("ink", [[1140, 465], [1000, 510], [880, 582]], "#ffffff", 10, 0.95)],
     shadows=[(820, 115), (1180, 110)])

for idx, f in enumerate([39, 41, 42]):
    cr = dict(CR_SLIP_COIL)
    if idx == 2:
        cr["chest"] = (808, 679); cr["head_c"] = (856, 627)
    emit(f, Cam(985, 590 - idx * 9, 1.20 + idx * 0.02, -4.5 - idx * 0.8),
         crimson=cr, cyan=pose_interp(CY_OVERHEAD_SLASH, CY_STANCE, 0.45 + idx * 0.12),
         shadows=[(825, 115), (1175, 110)])

# SHOT 3 (43..59): RISING DRAGON UPPERCUT + SKYWARD LAUNCH!
emit(43, Cam(990, 540, 1.22, -6.5), crimson=pose_interp(CR_SLIP_COIL, CR_UPPERCUT, 0.58), cyan=pose_interp(CY_STANCE, CY_LAUNCHED, 0.25),
     vfx=[("fill", [[850, 700], [925, 510], [990, 360], [1035, 345], [995, 520], [915, 670]], "#ef233c", 0.78),
          ("ink", [[880, 680], [960, 480], [1015, 345]], "#ffffff", 16, 0.95)],
     shadows=[(855, 95)])

emit(44, Cam(990, 515, 1.24, -7.5), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED,
     vfx=[("fill", [[870, 660], [940, 480], [1000, 320], [1058, 280], [1025, 440], [955, 610]], "#ef233c", 0.75),
          ("ink", [[915, 610], [978, 440], [1032, 295]], "#ffffff", 18, 0.95),
          ("glow", [(1030, 310), (1032, 312)], "#fb7185", 170, 0.6)],
     shadows=[(860, 90)])

emit(45, Cam(992, 510, 1.28, -8.5), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED, impact=("black", (1028, 310)))
emit(46, Cam(986, 502, 1.32, -8.0), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED, impact=("white", (1028, 310)))
emit(47, Cam(995, 512, 1.25, -7.0), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED,
     vfx=[("glow", [(1028, 310), (1030, 312)], "#ffffff", 220, 0.72),
          ("ink", [[1028, 310], [1120, 180], [1190, 110]], "#67e8f9", 10, 0.9),
          ("ink", [[1028, 310], [935, 195], [875, 125]], "#fda4af", 10, 0.9)],
     shadows=[(860, 85)])

# f49..58: Rapid blast upward & Crimson explosive pursuit leap (NO dead gap!)
for idx, f in enumerate([49, 51, 53, 55, 57, 59]):
    t = (idx + 1) / 6.0
    cy_fly = cy_tumble(lerp(1080, 1360, t), lerp(280, -180, t), lerp(-35, 155, t))
    if idx < 2:
        cr_p = pose_interp(CR_UPPERCUT, CR_COIL, idx * 0.4)
        cam_c = Cam(990 + idx * 15, 500 - idx * 35, 1.20 - idx * 0.04, -6 + idx * 1.5)
        vfx_l = [("ink", [[1040, 300], [1140 + idx * 45, 160 - idx * 55]], "#38bdf8", 9, 0.75)]
    else:
        u = (idx - 2) / 3.0
        cr_p = shift_pose(CR_LAND_AIR, lerp(180, 360, u), lerp(110, -480, u))
        cam_c = Cam(1050 + u * 80, 380 - u * 180, 1.05, 0)
        vfx_l = [("ink", [[860 + u * 160, 740], [940 + u * 220, 340], [990 + u * 280, 60]], "#ef233c", 22, 0.88),
                 ("ink", [[890 + u * 160, 720], [970 + u * 220, 320], [1020 + u * 280, 40]], "#ffffff", 11, 0.92)]
    emit(f, cam_c, crimson=cr_p, cyan=cy_fly, vfx=vfx_l)

# SHOT 4 (61..87): Diagonal Speed-Line Aerial Sky -> Teleport Streak -> Foreshortened Axe-Kick -> Meteor Dive!
for idx, f in enumerate([61, 63, 65, 67, 69]):
    t = idx / 4.0
    cy_a = cy_tumble(lerp(760, 1210, t), lerp(380, 685, t), lerp(110, 310, t))
    emit(f, Cam(960, 540, 1.0, 0), bg_mode="sky_speed", cyan=cy_a,
         vfx=[("ink", [[cy_a["chest"][0] - 210, cy_a["chest"][1] - 125], [cy_a["chest"][0] - 35, cy_a["chest"][1] - 20]], "#38bdf8", 9, 0.78)])

# f71: 1-frame Crimson teleport dash streak above Cyan!
emit(71, Cam(960, 540, 1.0, 0), bg_mode="sky_speed", cyan=cy_tumble(1215, 685, 315),
     vfx=[("ink", [[140, 60], [490, 210], [720, 310]], "#ef233c", 28, 0.92),
          ("ink", [[200, 85], [530, 230], [740, 320]], "#ffffff", 14, 0.95)])

# f72, f74, f76, f78: REAL motion during Axe-Kick charge (chamber -> lift high -> peak coil -> pre-snap!)
for idx, f in enumerate([72, 74, 76, 78]):
    t = idx / 3.0
    cr_c = pose_interp(CR_AXE_CHAMBER, CR_AXE_PEAK, t)
    emit(f, Cam(960, 540, 1.0 + 0.04 * t, 0), bg_mode="sky_speed",
         crimson=cr_c, cyan=cy_tumble(1215 + idx * 6, 688 + idx * 4, 318 + idx * 6),
         vfx=[("glow", [(cr_c["front_limbs"][0][0][-1][0], cr_c["front_limbs"][0][0][-1][1]),
                        (cr_c["front_limbs"][0][0][-1][0] + 2, cr_c["front_limbs"][0][0][-1][1] + 2)], "#fb7185", 120 + idx * 30, 0.45 + idx * 0.08),
              ("ink", [[cr_c["front_limbs"][0][0][-1][0], cr_c["front_limbs"][0][0][-1][1]],
                       [cr_c["front_limbs"][0][0][-1][0] + 55, cr_c["front_limbs"][0][0][-1][1] - 48]], "#ffffff", 10 + idx * 2, 0.92)])

# f79: Pre-swing crescent!
emit(79, Cam(960, 540, 1.04, 1.5), bg_mode="sky_speed",
     crimson=pose_interp(CR_AXE_PEAK, CR_AXE_SLAM, 0.45), cyan=CY_AXE_CRUSHED,
     vfx=[("ink", [[850, 220], [1020, 290], [1120, 440]], "#ffffff", 16, 0.95),
          ("ink", [[870, 240], [1045, 315], [1140, 470]], "#ef233c", 24, 0.82)])

# f80: METEOR AXE-SLAM CRESCENT WEDGE!
emit(80, Cam(960, 540, 1.06, 3.0), bg_mode="sky_speed",
     crimson=CR_AXE_SLAM, cyan=CY_AXE_CRUSHED,
     vfx=[("fill", [[820, 175], [1040, 260], [1175, 465], [1145, 715], [1045, 675], [1075, 485], [965, 305]], "#ef233c", 0.84),
          ("ink", [[855, 195], [1055, 290], [1165, 485], [1120, 715]], "#ffffff", 20, 0.95),
          ("ink", [[915, 245], [1090, 365], [1135, 585]], "#fda4af", 12, 0.85),
          ("glow", [(1095, 695), (1098, 698)], "#ffffff", 195, 0.65)])

# f81, f82: AERIAL IMPACT RUN (1s!)
emit(81, Cam(965, 535, 1.12, 4.0), crimson=CR_AXE_SLAM, cyan=CY_AXE_CRUSHED, impact=("black", (1095, 695)))
emit(82, Cam(955, 545, 1.16, -2.5), crimson=CR_AXE_SLAM, cyan=CY_AXE_CRUSHED, impact=("white", (1095, 695)))

# f83, f85, f87, f89: Crimson snaps into fierce Hawk Dive while Cyan rockets down wrapped in plasma spirals!
for idx, f in enumerate([83, 85, 87, 89]):
    u = idx / 3.0
    cx_p = lerp(1150, 1580, u)
    cy_p = lerp(690, 1080, u)
    cr_d = shift_pose(pose_interp(CR_HAWK_DIVE, CR_LAND_AIR, u * 0.45), u * 130, u * 110)
    emit(f, Cam(960, 540, 1.0, 0), bg_mode="sky_speed", crimson=cr_d, cyan=cy_tumble(cx_p, cy_p, 40 + idx * 18),
         vfx=[("ink", [[cx_p - 260, cy_p - 210], [cx_p - 120, cy_p - 75], [cx_p - 10, cy_p - 10]], "#ef233c", 22, 0.85),
              ("ink", [[cx_p - 230, cy_p - 190], [cx_p - 90, cy_p - 110], [cx_p + 20, cy_p + 15]], "#38bdf8", 16, 0.9),
              ("ink", [[cx_p - 200, cy_p - 165], [cx_p - 65, cy_p - 50], [cx_p + 35, cy_p + 25]], "#ffffff", 9, 0.95)])

# SHOT 5 (90..119): Crater Contact -> Impact Run -> DucVu Turbulent Explosion + Hero Crouch!
CR_CRATER_STRIKE = dict(
    head_c=(810, 480), head_r=36, neck=(802, 520), chest=(792, 562), waist=(774, 616), hip=(772, 656), head_tilt=24,
    back_limbs=[([(772,656,0.95),(710,720,0.72),(676,785,0.48)], 35, 0), ([(784,562,0.82),(725,525,0.66),(686,480,0.74)], 28, 14)],
    front_limbs=[([(772,656,1.0),(878,708,0.8),(996,782,0.6)], 36, 0), ([(800,562,0.85),(866,595,0.7),(906,625,0.8)], 30, 16)],
    scarf=[(802,520,0.88),(742,455,0.95),(665,392,0.78),(582,360,0.45),(496,320,0.2)]
)
CY_CRATER_SPLAT = dict(
    head_c=(1030, 775), head_r=34, neck=(1075, 782), chest=(1125, 786), waist=(1182, 784), hip=(1228, 786), head_tilt=75,
    back_limbs=[([(1228,786,0.95),(1290,745,0.72),(1340,705,0.48)], 34, 0), ([(1128,784,0.82),(1148,725,0.64),(1172,682,0.72)], 26, 12)],
    front_limbs=[([(1228,786,1.0),(1308,782,0.76),(1375,775,0.5)], 35, 0), ([(1122,786,0.85),(1068,750,0.68),(1015,725,0.74)], 28, 12)],
)

emit(90, Cam(960, 560, 1.15, -3.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT,
     vfx=[("glow", [(1060, 785), (1062, 785)], "#ffffff", 260, 0.8),
          ("ink", [[1060, 795], [890, 830]], "#38bdf8", 9, 0.9),
          ("ink", [[1060, 795], [1260, 835]], "#fb7185", 9, 0.9)])

emit(91, Cam(965, 555, 1.22, -4.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT, impact=("black", (1060, 785)))
emit(92, Cam(954, 566, 1.26, 3.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT, impact=("white", (1060, 785)))
emit(93, Cam(972, 548, 1.16, -2.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT, explosion=0.08)

exp_frames = [(95, 0.18, (948, 572, 1.10, 2.2)), (97, 0.30, (968, 556, 1.07, -1.6)),
              (99, 0.42, (955, 565, 1.05, 0.9)), (101, 0.54, (963, 561, 1.04, -0.4)),
              (103, 0.65, (960, 562, 1.03, 0.0)), (105, 0.74, (960, 560, 1.02, 0.0)),
              (108, 0.82, (960, 560, 1.01, 0.0)), (111, 0.89, (960, 560, 1.00, 0.0)),
              (114, 0.95, (960, 560, 1.00, 0.0)), (117, 1.00, (960, 560, 1.00, 0.0))]

for idx, (f, ex_t, (cx_c, cy_c, cz_c, ct_c)) in enumerate(exp_frames):
    if idx == 0:
        cr_p = CR_LAND_AIR
    elif idx == 1:
        cr_p = pose_interp(CR_LAND_AIR, CR_HERO_CROUCH, 0.55)
    elif idx <= 5:
        cr_p = CR_HERO_CROUCH
    else:
        u = (idx - 5) / 4.0
        cr_p = pose_interp(CR_HERO_CROUCH, CR_HERO_RISE, u)
    emit(f, Cam(cx_c, cy_c, cz_c, ct_c), crimson=cr_p, cyan=CY_DOWNED,
         shadows=[(540, 125)] if idx >= 2 else [(640, 100)], explosion=ex_t)

ops = [
    {"tool": "create_layer", "args": {"name": "BG_Arena", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "FX_Back", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "Fighter_Crimson", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "Fighter_Cyan", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "VFX_Front", "type": "paintlayer"}},
    {"tool": "create_layer", "args": {"name": "Impact_Flash", "type": "paintlayer"}},
]
all_layers = ["BG_Arena", "FX_Back", "Fighter_Crimson", "Fighter_Cyan", "VFX_Front", "Impact_Flash"]

for fr in FRAMES:
    f = fr["f"]
    cam = fr["cam"]
    ops.append({"tool": "animation_set", "args": {"frame": f}})
    for l in all_layers:
        ops.append({"tool": "keyframe", "args": {"frame": f, "kind": "blank", "layer": l}})
    if fr["impact"]:
        kind, focal = fr["impact"]
        draw_impact(ops, cam, kind, focal, f, fr["crimson"], fr["cyan"])
        continue

    draw_bg(ops, cam, fr["ground_y"], fr["bg_mode"], f)
    for sx, rx in fr["shadows"]:
        c = cam.xform(sx, fr["ground_y"] + 4)
        ops.append(op_fill("BG_Arena", circle_poly(c[0], c[1], rx * cam.zoom, 13 * cam.zoom, rot_deg=cam.tilt), "#030407", opacity=0.88))

    if fr["explosion"] is not None:
        draw_ducvu_explosion(ops, cam, 1085, fr["ground_y"], fr["explosion"], f)

    for item in fr["vfx"]:
        if item[0] == "back_fill":
            _, pts, col, op = item
            ops.append(op_fill("FX_Back", cam.xform_xy(pts), col, opacity=op))

    if fr["crimson"]:
        draw_fighter(ops, "Fighter_Crimson", cam, "#ef233c", "#9b1126", "#ff758f", fr["crimson"])
    if fr["cyan"]:
        draw_fighter(ops, "Fighter_Cyan", cam, "#06d6e0", "#087f8c", "#a5f3fc", fr["cyan"])

    for item in fr["vfx"]:
        kind = item[0]
        if kind == "fill":
            _, pts, col, op = item
            ops.append(op_fill("VFX_Front", cam.xform_xy(pts), col, opacity=op))
        elif kind == "ink":
            _, pts, col, w, op = item
            ops.append(op_ink("VFX_Front", cam.xform_xy(pts), col, w * cam.zoom, opacity=op))
        elif kind == "glow":
            _, pts, col, sz, op = item
            ops.append(op_stroke("VFX_Front", [(cam.xform(p[0], p[1])[0], cam.xform(p[0], p[1])[1], 1.0) for p in pts],
                                 col, sz * cam.zoom, opacity=op, preset="b) Airbrush Soft"))

# Remove old duel_chunk_*.json first
for fn in os.listdir(OUT_DIR):
    if fn.startswith("duel_chunk_") and fn.endswith(".json"):
        os.remove(os.path.join(OUT_DIR, fn))

chunks = [ops[i:i + 170] for i in range(0, len(ops), 170)]
for idx, ch in enumerate(chunks):
    with open(os.path.join(OUT_DIR, f"duel_chunk_{idx}.json"), "w", encoding="utf-8") as fp:
        json.dump(ch, fp)
print(f"Generated {len(FRAMES)} keyframes, {len(ops)} total ops across {len(chunks)} chunks")
