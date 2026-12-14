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

def scalloped_cloud(cx, cy, rx, ry, lobes=11, seed=1, bias_up=0.0):
    rng = random.Random(seed)
    pts = []
    steps = lobes * 5
    for i in range(steps):
        ang = 2 * math.pi * i / steps
        lobe = abs(math.sin(lobes * ang * 0.5))
        jitter = 0.85 + 0.30 * rng.random() if i % 5 == 0 else 1.0
        r_scale = 0.74 + 0.30 * lobe
        if i % 5 == 0:
            r_scale *= 0.88
        lx = rx * r_scale * math.cos(ang) * (0.95 + 0.1 * math.sin(ang * 2 + seed))
        ly = ry * r_scale * math.sin(ang) - bias_up * ry * max(0, -math.sin(ang)) * 0.35
        pts.append([round(cx + lx, 1), round(cy + ly, 1)])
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

    # Back limbs first (darker tone for clean 3D separation)
    for pts, sz in pose.get("back_limbs", []):
        ops.append(op_stroke(layer, cam.xform_p(pts), col_b, sz * z))

    # Flat planted foot wedges (avoiding upward elf-shoe curls!)
    for fx, fy, dx, dy, is_back in pose.get("feet", []):
        p0 = cam.xform(fx, fy)
        p1 = cam.xform(fx + dx, fy + dy)
        ops.append(op_ink(layer, [p0, p1], col_b if is_back else col_f, 15 * z, taper_s=0.1, taper_e=0.35))

    # Neck bridge + sculpted athletic torso
    ops.append(op_stroke(layer, [(*hc, 0.52), (*nk, 0.72), (*ch, 0.78)], col_f, 28 * z))
    ops.append(op_stroke(layer, [(*nk, 0.64), (*ch, 1.0), (*wa, 0.66), (*hp, 0.78)], col_f, 52 * z))

    # Flowing scarf (for Crimson)
    if pose.get("scarf"):
        ops.append(op_stroke(layer, cam.xform_p(pose["scarf"]), col_acc, 24 * z))

    # Organic head
    ops.append(op_fill(layer, circle_poly(hc[0], hc[1], hr * 0.92, hr * 1.04, rot_deg=htilt + cam.tilt), col_f))

    # Front limbs
    for pts, sz in pose.get("front_limbs", []):
        ops.append(op_stroke(layer, cam.xform_p(pts), col_f, sz * z))

    # Expressive fists
    for fx, fy, fr, is_back in pose.get("fists", []):
        fc = cam.xform(fx, fy)
        ops.append(op_fill(layer, circle_poly(fc[0], fc[1], fr * z, fr * 0.90 * z), col_b if is_back else col_f))

def draw_bg(ops, cam, ground_y=800, mode="arena", f=0):
    if mode == "sky_speed":
        ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0c1424"))
        # Soft diagonal atmospheric bloom
        ops.append(op_stroke("BG_Arena", [(200, 920, 0.5), (960, 520, 1.0), (1760, 140, 0.5)], "#1e3a5f", 620, opacity=0.45, preset="b) Airbrush Soft"))
        # Dynamic animated diagonal wind streaks scrolling with f!
        rng = random.Random(400 + f)
        for i in range(14):
            y0 = rng.randint(40, 1060)
            x0 = rng.randint(-200, 1400)
            ln = rng.randint(420, 1100)
            ang = math.radians(-28 + rng.uniform(-2.0, 2.0))
            x1 = x0 + ln * math.cos(ang)
            y1 = y0 + ln * math.sin(ang)
            col = rng.choice(["#334155", "#475569", "#64748b", "#38bdf8"])
            w = rng.randint(4, 16)
            op = rng.uniform(0.28, 0.65)
            ops.append(op_ink("BG_Arena", [[x0, y0], [x1, y1]], col, w, taper_s=0.45, taper_e=0.45, opacity=op))
        return

    ops.append(op_fill("BG_Arena", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], "#0d121d"))
    hz = cam.xform(960, ground_y)
    ops.append(op_stroke("BG_Arena", [(hz[0] - 500, hz[1] - 40, 0.6), (hz[0], hz[1] - 70, 1.0), (hz[0] + 500, hz[1] - 40, 0.6)],
                         "#2b3d5e", 720 * cam.zoom, opacity=0.42, preset="b) Airbrush Soft"))
    peaks = [(-900, ground_y + 20), (-900, ground_y - 240), (-620, ground_y - 310), (-360, ground_y - 185),
             (-120, ground_y - 265), (240, ground_y - 140), (620, ground_y - 95), (960, ground_y - 68),
             (1320, ground_y - 115), (1680, ground_y - 240), (2080, ground_y - 175), (2400, ground_y - 320),
             (2900, ground_y - 220), (2900, ground_y + 20)]
    ops.append(op_fill("BG_Arena", cam.xform_xy(peaks), "#0a0e17", opacity=0.95))
    g_pts = cam.xform_xy([(-1500, ground_y), (3500, ground_y), (3500, ground_y + 2200), (-1500, ground_y + 2200)])
    ops.append(op_fill("BG_Arena", g_pts, "#06080d"))
    ops.append(op_stroke("BG_Arena", cam.xform_p([(-400, ground_y, 0.5), (960, ground_y, 0.9), (2300, ground_y, 0.5)]),
                         "#3b4f73", 95 * cam.zoom, opacity=0.22, preset="b) Airbrush Soft"))
    ops.append(op_ink("BG_Arena", cam.xform_xy([(-400, ground_y), (960, ground_y - 2), (2300, ground_y + 1)]),
                      "#334155", 4 * cam.zoom, opacity=0.55))

def draw_impact(ops, cam, kind, focal, f, crimson, cyan):
    fx, fy = cam.xform(*focal)
    bg_c = "#040508" if kind == "black" else "#f8fafc"
    fg_c = "#f8fafc" if kind == "black" else "#05070c"
    acc_c = "#fb7185" if kind == "black" else "#0ea5e9"
    ops.append(op_fill("Impact_Flash", [[0, 0], [1920, 0], [1920, 1080], [0, 1080]], bg_c))

    # Chaotic non-uniform radial fracture spikes
    rng = random.Random(900 + f * 31)
    ang = 0.0
    while ang < 360.0:
        step = rng.uniform(7.0, 26.0)
        r1 = rng.uniform(55.0, 210.0)
        r2 = 1350.0
        spread = rng.uniform(1.2, 5.5)
        rad1 = math.radians(ang)
        rad2 = math.radians(ang + spread)
        pts = [
            [fx + r1 * math.cos(rad1), fy + r1 * math.sin(rad1)],
            [fx + r2 * math.cos(rad1), fy + r2 * math.sin(rad1)],
            [fx + r2 * math.cos(rad2), fy + r2 * math.sin(rad2)],
        ]
        ops.append(op_fill("Impact_Flash", pts, fg_c))
        ang += step

    # Jagged secondary lightning / crack arcs radiating off focal point
    for k in range(5):
        a0 = math.radians(rng.uniform(0, 360))
        pts = [[fx + 40 * math.cos(a0), fy + 40 * math.sin(a0)]]
        for step_i in range(1, 5):
            r = 40 + step_i * rng.uniform(80, 145)
            aj = a0 + rng.uniform(-0.22, 0.22)
            pts.append([fx + r * math.cos(aj), fy + r * math.sin(aj)])
        ops.append(op_ink("Impact_Flash", pts, acc_c, rng.uniform(6, 12), taper_s=0.2, taper_e=0.6, smoothing=0))

    # Stark silhouettes
    if crimson:
        draw_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, crimson)
    if cyan:
        draw_fighter(ops, "Impact_Flash", cam, fg_c, fg_c, fg_c, cyan)

def draw_ducvu_explosion(ops, cam, cx, ground_y, t_norm, f):
    # t_norm: 0.0 (initial burst) -> 1.0 (rising billowing plume dissipating)
    seed = 700 + (f // 2) * 13
    rng = random.Random(seed)
    scale = lerp(0.55, 1.45, math.sin(min(1.0, t_norm * 1.15) * math.pi * 0.5))
    fade = clamp(1.0 - max(0.0, t_norm - 0.55) / 0.45, 0.15, 1.0)
    rise = lerp(0, 130, t_norm)

    # Ground shockwave dust wave rolling left and right
    wave_w = lerp(120, 520, t_norm)
    wave_h = lerp(45, 90, t_norm) * fade
    for dir_s in (-1, 1):
        wx = cx + dir_s * wave_w * 0.72
        c_pts = scalloped_cloud(wx, ground_y - wave_h * 0.35, wave_w * 0.45, wave_h, lobes=7, seed=seed + dir_s)
        ops.append(op_fill("FX_Back", cam.xform_xy(c_pts), "#334155", opacity=0.75 * fade))

    # Layer 1 (FX_Back): Outer crimson-indigo smoke billows (upward-lit plume!)
    main_rx = 210 * scale
    main_ry = 240 * scale
    cy_main = ground_y - main_ry * 0.62 - rise * 0.55
    outer_pts = scalloped_cloud(cx, cy_main, main_rx, main_ry, lobes=11, seed=seed, bias_up=0.45)
    ops.append(op_fill("FX_Back", cam.xform_xy(outer_pts), "#9f1239", opacity=0.92 * fade))

    # Side billowing lobes
    for off_x, off_y, s_m, sd in [(-155, -75, 0.62, 2), (165, -90, 0.58, 3), (-65, -210, 0.55, 4), (95, -190, 0.50, 5)]:
        lp = scalloped_cloud(cx + off_x * scale, ground_y + off_y * scale - rise * 0.7, 135 * s_m * scale, 125 * s_m * scale, lobes=8, seed=seed + sd)
        ops.append(op_fill("FX_Back", cam.xform_xy(lp), "#be123c", opacity=0.88 * fade))

    # Layer 2 (VFX_Front): Hot orange-rose & white-hot core underneath (upward-lit underside!)
    mid_pts = scalloped_cloud(cx, ground_y - 110 * scale - rise * 0.3, 155 * scale, 145 * scale, lobes=9, seed=seed + 11)
    ops.append(op_fill("VFX_Front", cam.xform_xy(mid_pts), "#fb7185", opacity=0.90 * fade))

    if t_norm < 0.65:
        core_f = 1.0 - t_norm / 0.65
        core_pts = scalloped_cloud(cx, ground_y - 60 * scale, 105 * scale * core_f, 88 * scale * core_f, lobes=7, seed=seed + 22)
        ops.append(op_fill("VFX_Front", cam.xform_xy(core_pts), "#fff1f2", opacity=0.95))

    # Layer 3 (VFX_Front): Upward-lit DARK INDIGO SHADOW CAPS wrapping TOP of smoke billows + negative cutouts!
    cap1 = scalloped_cloud(cx - 25 * scale, cy_main - main_ry * 0.48, main_rx * 0.85, main_ry * 0.42, lobes=8, seed=seed + 33)
    ops.append(op_fill("VFX_Front", cam.xform_xy(cap1), "#1e1b4b", opacity=0.82 * fade))
    # Negative-space dark cutout holes inside mid plume (revealing depth!)
    cut1 = scalloped_cloud(cx + 42 * scale, cy_main - 20 * scale, 48 * scale, 36 * scale, lobes=5, seed=seed + 44)
    ops.append(op_fill("VFX_Front", cam.xform_xy(cut1), "#131726", opacity=0.75 * fade))

    # Flying rock shards & sparks arcing upward and outward
    for s_i in range(9):
        ang = math.radians(-165 + s_i * 19 + rng.uniform(-6, 6))
        dist = lerp(90, 440, t_norm) * rng.uniform(0.75, 1.35)
        sx = cx + dist * math.cos(ang)
        sy = ground_y - 30 + dist * math.sin(ang) + 90 * (t_norm ** 2)
        sr = rng.uniform(8, 20) * (1.0 - 0.35 * t_norm)
        shard = [[sx - sr, sy], [sx, sy - sr * 1.3], [sx + sr * 1.1, sy - sr * 0.2], [sx + sr * 0.2, sy + sr]]
        ops.append(op_fill("VFX_Front", cam.xform_xy(shard), "#0f172a" if s_i % 2 == 0 else "#fda4af", opacity=fade))

    # Glowing ground cracks at crater center
    for k, (dx, dy) in enumerate([(-190, 42), (-95, 62), (110, 58), (215, 38)]):
        mid_x = cx + dx * 0.55
        mid_y = ground_y + dy * 0.45 + (12 if k % 2 == 0 else -8)
        ops.append(op_ink("VFX_Front", cam.xform_xy([[cx, ground_y + 4], [mid_x, mid_y], [cx + dx, ground_y + dy]]),
                          "#fb7185" if k % 2 == 0 else "#38bdf8", 7 * fade, taper_s=0.05, taper_e=0.8, opacity=0.9 * fade))

def pose_interp(p1, p2, t):
    # Smoothly interpolate pose dictionaries for breakdown frames (keeping curves organic!)
    res = {}
    for k in ("head_c", "neck", "chest", "waist", "hip"):
        res[k] = lerp_pt(p1[k], p2[k], t)
    res["head_r"] = lerp(p1.get("head_r", 35), p2.get("head_r", 35), t)
    res["head_tilt"] = lerp(p1.get("head_tilt", 0), p2.get("head_tilt", 0), t)
    for lk in ("back_limbs", "front_limbs"):
        l1, l2 = p1.get(lk, []), p2.get(lk, [])
        out = []
        for (pts1, sz1), (pts2, sz2) in zip(l1, l2):
            if len(pts1) == len(pts2):
                out.append(([lerp_pt(a, b, t) for a, b in zip(pts1, pts2)], lerp(sz1, sz2, t)))
            else:
                out.append((pts1 if t < 0.5 else pts2, sz1 if t < 0.5 else sz2))
        res[lk] = out
    if p1.get("scarf") and p2.get("scarf") and len(p1["scarf"]) == len(p2["scarf"]):
        res["scarf"] = [lerp_pt(a, b, t) for a, b in zip(p1["scarf"], p2["scarf"])]
    elif p1.get("scarf"):
        res["scarf"] = p1["scarf"]
    if p1.get("fists") and p2.get("fists") and len(p1["fists"]) == len(p2["fists"]):
        res["fists"] = [(lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t), a[3]) for a, b in zip(p1["fists"], p2["fists"])]
    elif p1.get("fists"):
        res["fists"] = p1["fists"]
    if p1.get("feet") and p2.get("feet") and len(p1["feet"]) == len(p2["feet"]):
        res["feet"] = [(lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t), lerp(a[3], b[3], t), a[4]) for a, b in zip(p1["feet"], p2["feet"])]
    elif p1.get("feet"):
        res["feet"] = p1["feet"]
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

# ---------------- MASTER CHOREOGRAPHY (120 FRAMES @ 24 FPS) ----------------
# Canonical hero poses
CR_STANCE = dict(
    head_c=(674, 474), head_r=35, neck=(654, 514), chest=(644, 556), waist=(628, 616), hip=(624, 658), head_tilt=-6,
    back_limbs=[([(624,658,0.95),(568,724,0.72),(532,794,0.46)], 34), ([(638,554,0.82),(578,578,0.64),(546,536,0.72)], 28)],
    front_limbs=[([(624,658,1.0),(700,708,0.76),(724,794,0.46)], 35), ([(650,554,0.85),(710,572,0.68),(754,522,0.76)], 29)],
    feet=[(532,796,-28,0,True), (724,796,34,0,False)],
    scarf=[(654,516,0.85),(588,504,1.0),(502,474,0.82),(425,495,0.55),(360,468,0.22)],
    fists=[(546,536,15,True),(754,522,16,False)]
)
CY_STANCE = dict(
    head_c=(1236, 472), head_r=35, neck=(1256, 512), chest=(1266, 554), waist=(1282, 614), hip=(1286, 658), head_tilt=6,
    back_limbs=[([(1286,658,0.95),(1344,724,0.72),(1382,794,0.46)], 34), ([(1272,552,0.82),(1328,584,0.64),(1358,542,0.72)], 28)],
    front_limbs=[([(1286,658,1.0),(1206,708,0.76),(1182,794,0.46)], 35), ([(1260,554,0.85),(1202,576,0.68),(1156,526,0.76)], 29)],
    feet=[(1382,796,28,0,True), (1182,796,-34,0,False)],
    fists=[(1358,542,15,True),(1156,526,16,False)]
)

CR_COIL = dict(
    head_c=(636, 548), head_r=35, neck=(610, 580), chest=(594, 614), waist=(570, 668), hip=(566, 704), head_tilt=-12,
    back_limbs=[([(566,704,0.95),(520,750,0.74),(494,794,0.46)], 35), ([(586,614,0.82),(518,622,0.66),(482,590,0.74)], 28)],
    front_limbs=[([(566,704,1.0),(666,718,0.78),(688,794,0.48)], 36), ([(602,612,0.85),(664,638,0.68),(698,602,0.78)], 29)],
    feet=[(494,796,-26,0,True), (688,796,36,0,False)],
    scarf=[(610,582,0.85),(554,548,1.0),(470,515,0.82),(382,535,0.55),(312,502,0.2)],
    fists=[(482,590,15,True),(698,602,16,False)]
)
CY_COIL = dict(
    head_c=(1256, 534), head_r=35, neck=(1280, 568), chest=(1294, 604), waist=(1312, 658), hip=(1318, 696), head_tilt=10,
    back_limbs=[([(1318,696,0.95),(1375,746,0.72),(1405,794,0.46)], 35), ([(1302,604,0.82),(1362,625,0.66),(1392,588,0.74)], 28)],
    front_limbs=[([(1318,696,1.0),(1224,718,0.78),(1198,794,0.48)], 36), ([(1286,604,0.85),(1226,612,0.68),(1182,576,0.78)], 29)],
    feet=[(1405,796,26,0,True), (1198,796,-34,0,False)],
    fists=[(1392,588,15,True),(1182,576,16,False)]
)

CR_DASH = dict(
    head_c=(935, 558), head_r=36, neck=(900, 578), chest=(870, 598), waist=(815, 628), hip=(770, 652), head_tilt=18,
    back_limbs=[([(770,652,0.9),(650,692,0.65),(520,730,0.35)], 32), ([(855,600,0.8),(740,595,0.6),(640,588,0.35)], 26)],
    front_limbs=[([(770,652,1.0),(895,698,0.76),(965,786,0.48)], 35), ([(880,598,0.88),(965,595,0.72),(1038,572,0.84)], 30)],
    feet=[(965,788,36,8,False)],
    scarf=[(900,580,0.9),(760,558,0.95),(590,545,0.7),(410,552,0.35),(250,538,0.12)],
    fists=[(1038,572,18,False)]
)

CR_HOOKKICK = dict(
    head_c=(945, 522), head_r=35, neck=(968, 552), chest=(986, 588), waist=(1008, 636), hip=(1020, 668), head_tilt=-18,
    back_limbs=[([(1020,668,0.95),(1002,734,0.74),(985,794,0.48)], 35), ([(978,592,0.8),(924,620,0.64),(882,588,0.72)], 28)],
    front_limbs=[([(1020,668,1.0),(1112,566,0.82),(1228,468,0.62),(1265,445,0.48)], 38), ([(995,586,0.85),(942,542,0.68),(905,498,0.74)], 28)],
    feet=[(985,796,34,0,True)],
    scarf=[(968,554,0.85),(895,560,0.95),(802,520,0.75),(718,538,0.45),(645,515,0.18)],
    fists=[(882,588,14,True),(905,498,15,False)]
)
CY_DUCK = dict(
    head_c=(1195, 622), head_r=35, neck=(1226, 638), chest=(1256, 652), waist=(1288, 682), hip=(1304, 712), head_tilt=22,
    back_limbs=[([(1304,712,0.95),(1368,754,0.72),(1405,794,0.46)], 35), ([(1262,654,0.82),(1325,686,0.66),(1358,660,0.74)], 28)],
    front_limbs=[([(1304,712,1.0),(1198,734,0.78),(1174,794,0.48)], 36), ([(1248,652,0.85),(1182,672,0.72),(1132,632,0.8)], 30)],
    feet=[(1405,796,26,0,True), (1174,796,-32,0,False)],
    fists=[(1358,660,15,True),(1132,632,16,False)]
)

CY_PALM_COUNTER = dict(
    head_c=(1135, 505), head_r=35, neck=(1158, 540), chest=(1174, 578), waist=(1200, 632), hip=(1212, 672), head_tilt=8,
    back_limbs=[([(1212,672,0.95),(1278,732,0.72),(1320,794,0.46)], 35), ([(1182,576,0.82),(1238,605,0.66),(1270,568,0.72)], 28)],
    front_limbs=[([(1212,672,1.0),(1125,720,0.78),(1096,794,0.48)], 36), ([(1164,578,0.88),(1078,560,0.78),(990,545,0.86)], 32)],
    feet=[(1320,796,28,0,True), (1096,796,-34,0,False)],
    fists=[(990,545,18,False)]
)
CR_PARRY = dict(
    head_c=(890, 515), head_r=35, neck=(870, 550), chest=(856, 588), waist=(840, 642), hip=(838, 680), head_tilt=-10,
    back_limbs=[([(838,680,0.95),(768,734,0.74),(728,794,0.46)], 35), ([(848,588,0.82),(898,554,0.68),(942,526,0.76)], 29)],
    front_limbs=[([(838,680,1.0),(918,722,0.78),(940,794,0.48)], 36), ([(864,588,0.86),(928,576,0.74),(954,545,0.82)], 31)],
    feet=[(728,796,-28,0,True), (940,796,34,0,False)],
    scarf=[(870,552,0.88),(802,528,0.98),(712,504,0.78),(628,522,0.5),(558,496,0.2)],
    fists=[(942,526,16,True),(954,545,17,False)]
)

CR_CLASH = dict(
    head_c=(880, 488), head_r=36, neck=(898, 526), chest=(914, 566), waist=(896, 622), hip=(892, 662), head_tilt=6,
    back_limbs=[([(892,662,0.95),(820,725,0.72),(776,794,0.46)], 35), ([(906,568,0.82),(850,592,0.64),(815,552,0.74)], 28)],
    front_limbs=[([(892,662,1.0),(962,718,0.78),(974,794,0.48)], 36), ([(922,564,0.88),(972,554,0.76),(1016,536,0.86)], 32)],
    feet=[(776,796,-28,0,True), (974,796,34,0,False)],
    scarf=[(898,528,0.88),(830,496,0.98),(745,465,0.8),(658,485,0.5),(588,458,0.2)],
    fists=[(1016,536,18,False)]
)
CY_CLASH = dict(
    head_c=(1160, 488), head_r=36, neck=(1142, 526), chest=(1126, 566), waist=(1144, 622), hip=(1148, 662), head_tilt=-6,
    back_limbs=[([(1148,662,0.95),(1220,725,0.72),(1264,794,0.46)], 35), ([(1134,568,0.82),(1190,592,0.64),(1225,552,0.74)], 28)],
    front_limbs=[([(1148,662,1.0),(1078,718,0.78),(1066,794,0.48)], 36), ([(1118,564,0.88),(1068,554,0.76),(1024,536,0.86)], 32)],
    feet=[(1264,796,28,0,True), (1066,796,-34,0,False)],
    fists=[(1024,536,18,False)]
)

CR_SLIP_COIL = dict(
    head_c=(852, 624), head_r=35, neck=(826, 650), chest=(804, 676), waist=(784, 718), hip=(780, 744), head_tilt=12,
    back_limbs=[([(780,744,0.95),(734,768,0.74),(706,794,0.48)], 35), ([(796,676,0.82),(748,708,0.68),(724,744,0.8)], 30)],
    front_limbs=[([(780,744,1.0),(878,738,0.78),(906,794,0.48)], 36), ([(812,676,0.85),(866,704,0.68),(898,672,0.76)], 29)],
    feet=[(706,796,-26,0,True), (906,796,34,0,False)],
    scarf=[(826,650,0.88),(770,602,0.95),(702,542,0.78),(625,555,0.45),(558,522,0.2)],
    fists=[(724,744,17,True),(898,672,15,False)]
)
CY_OVERHEAD_SLASH = dict(
    head_c=(1132, 488), head_r=35, neck=(1146, 528), chest=(1152, 570), waist=(1168, 626), hip=(1174, 666), head_tilt=-15,
    back_limbs=[([(1174,666,0.95),(1238,726,0.72),(1276,794,0.46)], 35), ([(1160,568,0.82),(1215,595,0.66),(1245,556,0.72)], 28)],
    front_limbs=[([(1174,666,1.0),(1082,716,0.78),(1062,794,0.48)], 36), ([(1144,568,0.85),(1035,550,0.72),(920,564,0.82)], 30)],
    feet=[(1276,796,28,0,True), (1062,796,-34,0,False)],
    fists=[(920,564,16,False)]
)

CR_UPPERCUT = dict(
    head_c=(948, 412), head_r=36, neck=(938, 452), chest=(926, 496), waist=(908, 558), hip=(902, 600), head_tilt=-22,
    back_limbs=[([(902,600,0.95),(850,695,0.74),(815,794,0.48)], 36), ([(916,496,0.82),(876,545,0.66),(842,580,0.72)], 28)],
    front_limbs=[([(902,600,1.0),(962,672,0.78),(968,754,0.52),(952,794,0.44)], 36), ([(936,492,0.88),(988,412,0.82),(1028,318,0.92)], 34)],
    feet=[(815,796,-26,0,True)],
    scarf=[(938,454,0.9),(886,515,1.0),(825,585,0.82),(772,665,0.5),(732,738,0.22)],
    fists=[(1028,318,22,False)]
)
CY_LAUNCHED = dict(
    head_c=(1132, 224), head_r=35, neck=(1095, 255), chest=(1056, 294), waist=(1032, 348), hip=(1046, 396), head_tilt=-42,
    back_limbs=[([(1046,396,0.95),(1106,465,0.72),(1162,518,0.48)], 35), ([(1062,286,0.82),(1138,242,0.66),(1198,215,0.72)], 28)],
    front_limbs=[([(1046,396,1.0),(1012,482,0.76),(1038,548,0.5)], 36), ([(1048,298,0.85),(1006,240,0.68),(968,185,0.74)], 28)],
)

# Aerial tumble (Shot 4)
def cy_tumble(cx, cy, ang_deg):
    r = math.radians(ang_deg)
    cr, sr = math.cos(r), math.sin(r)
    def R(dx, dy):
        return (cx + dx * cr - dy * sr, cy + dx * sr + dy * cr)
    return dict(
        head_c=R(0, -105), head_r=31, neck=R(8, -72), chest=R(16, -34), waist=R(24, 18), hip=R(16, 56), head_tilt=ang_deg,
        back_limbs=[([(*R(16,56),0.95), (*R(58,118),0.72), (*R(96,162),0.48)], 31),
                    ([(*R(16,-34),0.82), (*R(68,-72),0.64), (*R(106,-106),0.72)], 25)],
        front_limbs=[([(*R(16,56),1.0), (*R(-22,126),0.76), (*R(-42,182),0.5)], 32),
                     ([(*R(14,-34),0.85), (*R(-36,-78),0.68), (*R(-72,-112),0.74)], 26)],
    )

CR_AXE_CHARGE = dict(
    head_c=(670, 290), head_r=46, neck=(642, 336), chest=(610, 388), waist=(590, 462), hip=(605, 514), head_tilt=15,
    back_limbs=[([(605,514,0.95),(520,578,0.72),(465,645,0.48)], 44), ([(600,388,0.82),(515,365,0.66),(455,328,0.76)], 36)],
    front_limbs=[([(605,514,1.0),(735,442,0.86),(815,315,0.78),(850,245,0.65)], 50), ([(622,390,0.88),(712,438,0.76),(778,482,0.9)], 40)],
    scarf=[(642,338,0.9),(550,265,1.0),(435,195,0.82),(315,155,0.5),(200,95,0.22)],
    fists=[(778,482,24,False)]
)
CR_AXE_SLAM = dict(
    head_c=(770, 360), head_r=44, neck=(754, 405), chest=(732, 458), waist=(708, 526), hip=(706, 578), head_tilt=22,
    back_limbs=[([(706,578,0.95),(624,624,0.72),(552,664,0.48)], 42), ([(722,458,0.82),(634,424,0.66),(568,382,0.74)], 34)],
    front_limbs=[([(706,578,1.0),(878,618,0.9),(1035,686,0.78),(1092,718,0.62)], 48), ([(742,460,0.88),(818,510,0.74),(868,548,0.86)], 38)],
    scarf=[(754,408,0.9),(670,322,1.0),(565,248,0.8),(455,198,0.5),(355,135,0.2)],
    fists=[(868,548,22,False)]
)
CY_AXE_CRUSHED = dict(
    head_c=(1125, 762), head_r=32, neck=(1160, 748), chest=(1194, 725), waist=(1232, 692), hip=(1272, 686), head_tilt=45,
    back_limbs=[([(1272,686,0.95),(1354,668,0.72),(1418,645,0.48)], 31), ([(1198,725,0.82),(1250,664,0.64),(1292,616,0.72)], 25)],
    front_limbs=[([(1272,686,1.0),(1336,756,0.76),(1392,812,0.5)], 32), ([(1188,726,0.85),(1132,680,0.68),(1088,645,0.74)], 26)],
)

# Shot 5 Crater slam & Hero crouch
CR_LAND_AIR = dict(
    head_c=(740, 420), head_r=36, neck=(722, 456), chest=(704, 496), waist=(682, 548), hip=(678, 588), head_tilt=18,
    back_limbs=[([(678,588,0.95),(622,648,0.72),(590,715,0.48)], 35), ([(694,496,0.82),(634,475,0.66),(592,438,0.74)], 28)],
    front_limbs=[([(678,588,1.0),(762,642,0.78),(795,718,0.5)], 36), ([(712,496,0.85),(772,535,0.7),(812,568,0.78)], 30)],
    scarf=[(722,456,0.9),(655,402,0.98),(568,358,0.8),(478,365,0.5),(395,332,0.2)],
)
CR_HERO_CROUCH = dict(
    head_c=(556, 608), head_r=36, neck=(536, 640), chest=(520, 672), waist=(502, 718), hip=(496, 746), head_tilt=12,
    back_limbs=[([(496,746,0.95),(442,768,0.74),(412,794,0.48)], 36), ([(512,672,0.82),(455,664,0.66),(416,625,0.74)], 28)],
    front_limbs=[([(496,746,1.0),(592,732,0.78),(614,794,0.50)], 37), ([(528,672,0.85),(582,728,0.7),(614,792,0.76)], 30)],
    feet=[(412,796,-28,0,True), (614,796,36,0,False)],
    scarf=[(536,642,0.9),(472,598,1.0),(382,566,0.82),(296,584,0.52),(212,555,0.22)],
    fists=[(614,792,16,False)]
)
CR_HERO_RISE = dict(
    head_c=(558, 562), head_r=36, neck=(540, 598), chest=(526, 634), waist=(510, 686), hip=(506, 722), head_tilt=6,
    back_limbs=[([(506,722,0.95),(448,758,0.74),(416,794,0.48)], 36), ([(518,634,0.82),(462,648,0.66),(428,615,0.74)], 28)],
    front_limbs=[([(506,722,1.0),(586,736,0.78),(612,794,0.50)], 37), ([(534,634,0.85),(588,672,0.7),(620,645,0.76)], 30)],
    feet=[(416,796,-28,0,True), (612,796,36,0,False)],
    scarf=[(540,600,0.9),(472,584,1.0),(384,562,0.82),(296,582,0.52),(210,564,0.22)],
    fists=[(620,645,16,False)]
)
CY_DOWNED = dict(
    head_c=(1195, 788), head_r=30, neck=(1235, 792), chest=(1278, 794), waist=(1328, 794), hip=(1368, 796), head_tilt=85,
    back_limbs=[([(1368,796,0.9),(1438,788,0.7),(1492,796,0.48)], 31), ([(1282,794,0.8),(1315,775,0.62),(1345,786,0.68)], 24)],
    front_limbs=[([(1368,796,0.95),(1445,796,0.74),(1508,792,0.48)], 32), ([(1274,794,0.8),(1238,798,0.64),(1200,796,0.68)], 25)],
)

# Build the timeline frame-by-frame (selected exact drawn keyframes on 3s, 2s, and 1s!)
FRAMES = []

def emit(f, cam, bg_mode="arena", ground_y=800, crimson=None, cyan=None, vfx=None, impact=None, shadows=None, explosion=None):
    FRAMES.append(dict(f=f, cam=cam, bg_mode=bg_mode, ground_y=ground_y,
                       crimson=add_scarf_wave(crimson, f) if crimson else None,
                       cyan=cyan, vfx=vfx or [], impact=impact, shadows=shadows or [], explosion=explosion))

# SHOT 1 (0..17): Tense standoff -> slow push-in -> deep coil + micro stutter
for idx, f in enumerate([0, 3, 6, 9]):
    z = 1.00 + idx * 0.015
    br = math.sin(idx * 1.1) * 4.0
    cr = dict(CR_STANCE); cr["head_c"] = (674, 474 + br); cr["chest"] = (644, 556 + br * 0.6)
    cy = dict(CY_STANCE); cy["head_c"] = (1236, 472 - br * 0.6)
    sparks = [
        ("glow", [(1156, 526), (1158, 526)], "#22d3ee", 95 + idx * 12, 0.35 + idx * 0.05),
        ("ink", [[1156, 526], [1124 + (idx % 2) * 14, 492 - idx * 4], [1142, 466], [1110, 438]], "#ffffff", 8, 0.95),
    ]
    emit(f, Cam(960, 560, z, 0), crimson=cr, cyan=cy, vfx=sparks, shadows=[(650, 100), (1270, 100)])

for idx, f in enumerate([12, 14, 16, 17]):
    t = [0.45, 0.85, 1.0, 0.96][idx]  # f17 has tiny coil stutter!
    cr = pose_interp(CR_STANCE, CR_COIL, t)
    cy = pose_interp(CY_STANCE, CY_COIL, t)
    emit(f, Cam(960, 560 + 18 * t, 1.05 + 0.04 * t, 0), crimson=cr, cyan=cy,
         vfx=[("glow", [(1182, 576), (1184, 576)], "#22d3ee", 145, 0.45),
              ("ink", [[1182, 576], [1148, 540 + (idx % 2) * 12], [1165, 512]], "#ffffff", 9, 0.95)],
         shadows=[(lerp(650, 610, t), 110), (lerp(1270, 1290, t), 110)])

# SHOT 2 (18..45): Explosive dash -> spinning hook kick -> Cyan counter -> CLASH! -> Slip!
# f18: Takeoff burst!
cr18 = pose_interp(CR_COIL, CR_DASH, 0.65)
emit(18, Cam(970, 582, 1.10, -1.0), crimson=cr18, cyan=CY_COIL,
     vfx=[("back_fill", scalloped_cloud(580, 775, 90, 38, 7, 18), "#475569", 0.75),
          ("ink", [[520, 650], [720, 635], [840, 622]], "#fda4af", 18, 0.85)],
     shadows=[(740, 120), (1280, 110)])

# f19: Full horizontal dash smear!
emit(19, Cam(995, 582, 1.13, -1.5), crimson=CR_DASH, cyan=CY_COIL,
     vfx=[("ink", [[340, 630], [640, 618], [910, 605]], "#fda4af", 24, 0.9),
          ("ink", [[380, 680], [690, 670], [950, 655]], "#ffffff", 11, 0.85),
          ("ink", [[480, 550], [780, 542], [980, 535]], "#ef233c", 16, 0.8)],
     shadows=[(920, 130), (1260, 110)])

# f20: Plant pivot & kick windup
emit(20, Cam(1025, 572, 1.15, 0.5), crimson=pose_interp(CR_DASH, CR_HOOKKICK, 0.45), cyan=pose_interp(CY_COIL, CY_DUCK, 0.4),
     shadows=[(980, 100), (1250, 115)])

# f21: Spinning hook kick ARC-FILL SMEAR!
emit(21, Cam(1050, 565, 1.18, 2.0), crimson=CR_HOOKKICK, cyan=CY_DUCK,
     vfx=[("fill", [[950, 615], [1040, 465], [1185, 405], [1300, 432], [1255, 485], [1145, 468], [1035, 540]], "#ef233c", 0.75),
          ("ink", [[980, 520], [1080, 430], [1210, 398], [1315, 438]], "#ffffff", 15, 0.95),
          ("ink", [[1020, 480], [1130, 415], [1255, 418]], "#fda4af", 9, 0.85)],
     shadows=[(1010, 95), (1245, 125)])

# f23: Kick follow-through
emit(23, Cam(1045, 565, 1.17, 1.2), crimson=pose_interp(CR_HOOKKICK, CR_PARRY, 0.35), cyan=pose_interp(CY_DUCK, CY_PALM_COUNTER, 0.35),
     vfx=[("ink", [[1140, 420], [1260, 440], [1330, 490]], "#fda4af", 8, 0.5)],
     shadows=[(990, 95), (1235, 120)])

# f25: Cyan counter lightning palm smear + Crimson brace parry!
emit(25, Cam(1025, 568, 1.19, -1.5), crimson=CR_PARRY, cyan=CY_PALM_COUNTER,
     vfx=[("fill", [[1180, 570], [1085, 515], [975, 535], [1045, 575]], "#06d6e0", 0.7),
          ("ink", [[1175, 550], [1065, 520], [970, 542]], "#ffffff", 14, 0.95),
          ("glow", [(970, 540), (972, 540)], "#22d3ee", 140, 0.55)],
     shadows=[(890, 110), (1210, 110)])

# f27..30: Crimson parry skid back with dust & sparks -> both load for CLASH
emit(27, Cam(1015, 570, 1.16, -0.5), crimson=pose_interp(CR_PARRY, CR_COIL, 0.35), cyan=pose_interp(CY_PALM_COUNTER, CY_COIL, 0.4),
     vfx=[("back_fill", scalloped_cloud(940, 786, 55, 22, 6, 27), "#475569", 0.7),
          ("ink", [[945, 540], [985, 510], [1010, 495]], "#38bdf8", 7, 0.85)],
     shadows=[(870, 110), (1200, 110)])

emit(29, Cam(1015, 568, 1.19, 0.0), crimson=pose_interp(CR_PARRY, CR_CLASH, 0.45), cyan=pose_interp(CY_PALM_COUNTER, CY_CLASH, 0.45),
     shadows=[(850, 110), (1180, 110)])

# f31: Pre-clash lunge smear
emit(31, Cam(1020, 562, 1.23, 0.0), crimson=pose_interp(CR_PARRY, CR_CLASH, 0.82), cyan=pose_interp(CY_PALM_COUNTER, CY_CLASH, 0.82),
     vfx=[("ink", [[860, 550], [980, 540]], "#fda4af", 14, 0.8),
          ("ink", [[1180, 550], [1060, 540]], "#67e8f9", 14, 0.8)],
     shadows=[(890, 110), (1150, 110)])

# f32, f33, f34: THE CLASH IMPACT RUN (1s!)
emit(32, Cam(1020, 560, 1.25, 0.0), crimson=CR_CLASH, cyan=CY_CLASH, impact=("black", (1020, 536)))
emit(33, Cam(1024, 556, 1.28, 1.5), crimson=CR_CLASH, cyan=CY_CLASH, impact=("white", (1020, 536)))
emit(34, Cam(1016, 564, 1.22, -1.5), crimson=CR_CLASH, cyan=CY_CLASH,
     vfx=[("glow", [(1020, 536), (1022, 536)], "#ffffff", 240, 0.7),
          ("ink", circle_poly(1020, 536, 150, 150, steps=20) + [[1170, 536]], "#ffffff", 12, 0.9),
          ("ink", [[1020, 536], [940, 440], [880, 395]], "#fda4af", 9, 0.9),
          ("ink", [[1020, 536], [1110, 445], [1175, 405]], "#67e8f9", 9, 0.9)],
     shadows=[(892, 105), (1148, 105)])

# f36, f38: Recoil bounce apart -> Cyan raises glowing blade for overhead slash
emit(36, Cam(1000, 575, 1.18, -1.0), crimson=pose_interp(CR_CLASH, CR_SLIP_COIL, 0.3), cyan=pose_interp(CY_CLASH, CY_OVERHEAD_SLASH, 0.35),
     shadows=[(860, 105), (1160, 105)])
emit(38, Cam(990, 585, 1.17, -2.0), crimson=pose_interp(CR_CLASH, CR_SLIP_COIL, 0.65), cyan=pose_interp(CY_CLASH, CY_OVERHEAD_SLASH, 0.65),
     vfx=[("ink", [[1140, 415], [1085, 445]], "#22d3ee", 12, 0.8)],
     shadows=[(830, 110), (1170, 110)])

# f40: Cyan overhead slash misses as Crimson slips deep underneath!
emit(40, Cam(980, 600, 1.18, -3.5), crimson=CR_SLIP_COIL, cyan=CY_OVERHEAD_SLASH,
     vfx=[("ink", [[1160, 440], [1010, 485], [880, 565], [785, 638]], "#22d3ee", 20, 0.9),
          ("ink", [[1140, 465], [1000, 510], [880, 582]], "#ffffff", 10, 0.95)],
     shadows=[(820, 115), (1180, 110)])

# f42, f44, f45: Crimson deep spring coil loading up + micro stutter!
for idx, f in enumerate([42, 44, 45]):
    cr = dict(CR_SLIP_COIL)
    if idx == 2:
        cr["chest"] = (808, 679); cr["head_c"] = (856, 627)
    emit(f, Cam(985, 590 - idx * 8, 1.20 + idx * 0.02, -4.5 - idx * 0.8),
         crimson=cr, cyan=pose_interp(CY_OVERHEAD_SLASH, CY_STANCE, 0.45 + idx * 0.1),
         shadows=[(825, 115), (1175, 110)])

# SHOT 3 (46..63): RISING DRAGON UPPERCUT! (Low angle looking UP, Dutch tilt!)
# f46: Explosive vertical uppercut SMEAR!
emit(46, Cam(990, 540, 1.22, -6.5), crimson=pose_interp(CR_SLIP_COIL, CR_UPPERCUT, 0.58), cyan=pose_interp(CY_STANCE, CY_LAUNCHED, 0.25),
     vfx=[("fill", [[850, 700], [925, 510], [990, 360], [1035, 345], [995, 520], [915, 670]], "#ef233c", 0.78),
          ("ink", [[880, 680], [960, 480], [1015, 345]], "#ffffff", 16, 0.95)],
     shadows=[(855, 95)])

# f47: DIRECT UPPERCUT CONTACT!
emit(47, Cam(990, 515, 1.24, -7.5), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED,
     vfx=[("fill", [[870, 660], [940, 480], [1000, 320], [1058, 280], [1025, 440], [955, 610]], "#ef233c", 0.75),
          ("ink", [[915, 610], [978, 440], [1032, 295]], "#ffffff", 18, 0.95),
          ("glow", [(1030, 310), (1032, 312)], "#fb7185", 170, 0.6)],
     shadows=[(860, 90)])

# f48, f49, f50: UPPERCUT IMPACT RUN (1s!)
emit(48, Cam(992, 510, 1.28, -8.5), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED, impact=("black", (1028, 310)))
emit(49, Cam(986, 502, 1.32, -8.0), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED, impact=("white", (1028, 310)))
emit(50, Cam(995, 512, 1.25, -7.0), crimson=CR_UPPERCUT, cyan=CY_LAUNCHED,
     vfx=[("glow", [(1028, 310), (1030, 312)], "#ffffff", 220, 0.7),
          ("ink", [[1028, 310], [1120, 180], [1190, 110]], "#67e8f9", 10, 0.9),
          ("ink", [[1028, 310], [935, 195], [875, 125]], "#fda4af", 10, 0.9)],
     shadows=[(860, 85)])

# f52, f54, f56, f58, f60, f62: Cyan blasts skyward; Crimson springs into pursuit!
for idx, f in enumerate([52, 54, 56, 58, 60, 62]):
    t = (idx + 1) / 6.0
    cy_fly = cy_tumble(lerp(1080, 1340, t), lerp(280, -140, t), lerp(-40, 130, t))
    if idx < 3:
        cr_p = pose_interp(CR_UPPERCUT, CR_COIL, idx * 0.35)
        cam_c = Cam(990 + idx * 15, 500 - idx * 35, 1.20 - idx * 0.04, -6 + idx * 1.5)
        vfx_l = [("ink", [[1040, 300], [1140 + idx * 45, 160 - idx * 55]], "#38bdf8", 8, 0.7)]
    else:
        # Crimson rocket leap!
        u = (idx - 2) / 3.0
        cr_p = dict(CR_LAND_AIR)
        shift_y = lerp(120, -420, u)
        shift_x = lerp(210, 380, u)
        for k in ("head_c", "neck", "chest", "waist", "hip"):
            cr_p[k] = (cr_p[k][0] + shift_x, cr_p[k][1] + shift_y)
        cr_p["back_limbs"] = [([(pt[0]+shift_x, pt[1]+shift_y, pt[2]) for pt in pts], sz) for pts, sz in cr_p["back_limbs"]]
        cr_p["front_limbs"] = [([(pt[0]+shift_x, pt[1]+shift_y, pt[2]) for pt in pts], sz) for pts, sz in cr_p["front_limbs"]]
        cr_p["scarf"] = [(pt[0]+shift_x, pt[1]+shift_y, pt[2]) for pt in cr_p["scarf"]]
        cam_c = Cam(1050 + u * 80, 380 - u * 160, 1.05, 0)
        vfx_l = [("ink", [[860 + shift_x*0.3, 720], [920 + shift_x*0.6, 380], [960 + shift_x*0.8, 120]], "#ef233c", 20, 0.85),
                 ("ink", [[890 + shift_x*0.3, 700], [950 + shift_x*0.6, 360], [990 + shift_x*0.8, 100]], "#ffffff", 10, 0.9)]
    emit(f, cam_c, crimson=cr_p, cyan=cy_fly, vfx=vfx_l)

# SHOT 4 (64..90): Diagonal Speed-Line Aerial Sky + Foreshortened Axe-Kick Charge + Meteor Slam!
for idx, f in enumerate([64, 66, 68, 70, 72]):
    t = idx / 4.0
    cy_a = cy_tumble(lerp(820, 1210, t), lerp(440, 685, t), lerp(140, 290, t))
    emit(f, Cam(960, 540, 1.0, 0), bg_mode="sky_speed", cyan=cy_a,
         vfx=[("ink", [[cy_a["chest"][0] - 180, cy_a["chest"][1] - 110], [cy_a["chest"][0] - 40, cy_a["chest"][1] - 25]], "#38bdf8", 7, 0.65)])

# f74: 1-frame Crimson teleport streak above Cyan!
emit(74, Cam(960, 540, 1.0, 0), bg_mode="sky_speed", cyan=cy_tumble(1215, 685, 300),
     vfx=[("ink", [[180, 80], [490, 210], [720, 310]], "#ef233c", 26, 0.9),
          ("ink", [[240, 105], [530, 230], [740, 320]], "#ffffff", 13, 0.95)])

# f75, f77, f79, f80: Foreshortened Overhead Axe-Kick Charge!
for idx, f in enumerate([75, 77, 79, 80]):
    t = idx / 3.0
    cr_c = dict(CR_AXE_CHARGE)
    if idx == 3:
        cr_c["head_c"] = (666, 286)  # micro anticipation stutter!
    emit(f, Cam(960, 540, 1.0 + 0.03 * t, 0), bg_mode="sky_speed",
         crimson=cr_c, cyan=cy_tumble(1220 + idx * 8, 690 + idx * 5, 305 + idx * 6),
         vfx=[("glow", [(850, 245), (852, 246)], "#fb7185", 130 + idx * 25, 0.45 + idx * 0.08),
              ("ink", [[850, 245], [885 + idx * 12, 205 - idx * 8], [945, 175]], "#ffffff", 10 + idx * 2, 0.9)])

# f81: Razor pre-swing crescent smear!
emit(81, Cam(960, 540, 1.04, 1.5), bg_mode="sky_speed",
     crimson=pose_interp(CR_AXE_CHARGE, CR_AXE_SLAM, 0.45), cyan=CY_AXE_CRUSHED,
     vfx=[("ink", [[850, 220], [1020, 290], [1120, 440]], "#ffffff", 16, 0.95),
          ("ink", [[870, 240], [1045, 315], [1140, 470]], "#ef233c", 24, 0.8)])

# f82: METEOR AXE-SLAM CRESCENT WEDGE SMEAR!
emit(82, Cam(960, 540, 1.06, 3.0), bg_mode="sky_speed",
     crimson=CR_AXE_SLAM, cyan=CY_AXE_CRUSHED,
     vfx=[("fill", [[820, 175], [1040, 260], [1175, 465], [1145, 715], [1045, 675], [1075, 485], [965, 305]], "#ef233c", 0.82),
          ("ink", [[855, 195], [1055, 290], [1165, 485], [1120, 715]], "#ffffff", 20, 0.95),
          ("ink", [[915, 245], [1090, 365], [1135, 585]], "#fda4af", 12, 0.85),
          ("glow", [(1095, 695), (1098, 698)], "#ffffff", 190, 0.6)])

# f83: AERIAL SLASH IMPACT FRAME (1s!)
emit(83, Cam(965, 535, 1.12, 4.0), crimson=CR_AXE_SLAM, cyan=CY_AXE_CRUSHED, impact=("black", (1095, 695)))

# f84, f86, f88, f90: Cyan rockets diagonally toward arena floor, Crimson diving behind!
for idx, f in enumerate([84, 86, 88, 90]):
    u = idx / 3.0
    cx_p = lerp(1150, 1580, u)
    cy_p = lerp(700, 1120, u)
    cr_d = pose_interp(CR_AXE_SLAM, CR_LAND_AIR, min(1.0, u * 0.8))
    emit(f, Cam(960, 540, 1.0, 0), bg_mode="sky_speed", crimson=cr_d, cyan=cy_tumble(cx_p, cy_p, 40 + idx * 15),
         vfx=[("ink", [[1060, 620], [cx_p - 60, cy_p - 40], [cx_p + 40, cy_p + 30]], "#38bdf8", 18, 0.85),
              ("ink", [[1080, 635], [cx_p - 40, cy_p - 25], [cx_p + 60, cy_p + 45]], "#ffffff", 10, 0.9)])

# SHOT 5 (91..119): Crater Contact -> Impact Run -> DucVu Multi-Pass Upward-Lit Explosion + Hero Crouch!
CR_CRATER_STRIKE = dict(
    head_c=(810, 480), head_r=36, neck=(802, 520), chest=(792, 562), waist=(774, 616), hip=(772, 656), head_tilt=24,
    back_limbs=[([(772,656,0.95),(710,720,0.72),(676,785,0.48)], 35), ([(784,562,0.82),(725,525,0.66),(686,480,0.74)], 28)],
    front_limbs=[([(772,656,1.0),(878,708,0.8),(996,782,0.6)], 36), ([(800,562,0.85),(866,595,0.7),(906,625,0.8)], 30)],
    scarf=[(802,520,0.88),(742,455,0.95),(665,392,0.78),(582,360,0.45),(496,320,0.2)]
)
CY_CRATER_SPLAT = dict(
    head_c=(1030, 775), head_r=34, neck=(1075, 782), chest=(1125, 786), waist=(1182, 784), hip=(1228, 786), head_tilt=75,
    back_limbs=[([(1228,786,0.95),(1290,745,0.72),(1340,705,0.48)], 34), ([(1128,784,0.82),(1148,725,0.64),(1172,682,0.72)], 26)],
    front_limbs=[([(1228,786,1.0),(1308,782,0.76),(1375,775,0.5)], 35), ([(1122,786,0.85),(1068,750,0.68),(1015,725,0.74)], 28)],
)

# f91: Contact splat
emit(91, Cam(960, 560, 1.15, -3.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT,
     vfx=[("glow", [(1060, 785), (1062, 785)], "#ffffff", 260, 0.8),
          ("ink", [[1060, 795], [890, 830]], "#38bdf8", 9, 0.9),
          ("ink", [[1060, 795], [1260, 835]], "#fb7185", 9, 0.9)])

# f92, f93, f94: CRATER IMPACT RUN (1s!)
emit(92, Cam(965, 555, 1.22, -4.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT, impact=("black", (1060, 785)))
emit(93, Cam(954, 566, 1.26, 3.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT, impact=("white", (1060, 785)))
emit(94, Cam(972, 548, 1.16, -2.5), crimson=CR_CRATER_STRIKE, cyan=CY_CRATER_SPLAT, explosion=0.10)

# f96..118 (on 2s/3s): DucVu Explosion billows + decaying camera shake + Crimson flips to hero crouch!
exp_frames = [(96, 0.22, (950, 572, 1.10, 2.0)), (98, 0.36, (968, 558, 1.07, -1.5)),
              (100, 0.50, (956, 564, 1.05, 0.8)), (102, 0.64, (962, 562, 1.04, 0.0)),
              (104, 0.76, (960, 562, 1.03, 0.0)), (106, 0.85, (960, 560, 1.02, 0.0)),
              (109, 0.92, (960, 560, 1.01, 0.0)), (112, 0.96, (960, 560, 1.00, 0.0)),
              (115, 0.99, (960, 560, 1.00, 0.0)), (118, 1.00, (960, 560, 1.00, 0.0))]

for idx, (f, ex_t, (cx_c, cy_c, cz_c, ct_c)) in enumerate(exp_frames):
    if idx == 0:
        cr_p = CR_LAND_AIR
    elif idx == 1:
        cr_p = pose_interp(CR_LAND_AIR, CR_HERO_CROUCH, 0.52)
    elif idx <= 5:
        cr_p = CR_HERO_CROUCH
    else:
        u = (idx - 5) / 4.0
        cr_p = pose_interp(CR_HERO_CROUCH, CR_HERO_RISE, u)
    emit(f, Cam(cx_c, cy_c, cz_c, ct_c), crimson=cr_p, cyan=CY_DOWNED,
         shadows=[(540, 125)] if idx >= 2 else [(640, 100)], explosion=ex_t)

# Emit Krita batch operations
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

chunks = [ops[i:i + 170] for i in range(0, len(ops), 170)]
for idx, ch in enumerate(chunks):
    with open(os.path.join(OUT_DIR, f"duel_chunk_{idx}.json"), "w", encoding="utf-8") as fp:
        json.dump(ch, fp)
print(f"Generated {len(FRAMES)} keyframes, {len(ops)} total ops across {len(chunks)} chunks")
