import math, random
from sakuga_rig import solve_pose, interp_pose_params, down_vec, up_vec, clamp, lerp, BONES

def catmull_rom_p(pts, segs=5):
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
        "width": round(min(990.0, max(1.5, width)), 1),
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
    ys = [s["legF"][-1][1], s["legB"][-1][1]]
    if s["footF"]:
        ys.append(s["footF"][1][1])
    if s["footB"]:
        ys.append(s["footB"][1][1])
    low_y = max(ys)
    dy = (ground_y - 2.0) - low_y
    out = dict(p)
    out["hip"] = (p["hip"][0], p["hip"][1] + dy)
    return out

def draw_solved_fighter(ops, layer, cam, col_f, col_b, col_acc, s, scarf_pts=None, rim_col=None):
    z = cam.zoom * s["scale"]
    hc = cam.xform(*s["head_c"])
    nk = cam.xform(*s["neck"])
    ch = cam.xform(*s["chest"])
    wa = cam.xform(*s["waist"])
    hp = cam.xform(*s["hip"])
    fb = cam.xform(*s["fistB"][:2])
    ff = cam.xform(*s["fistF"][:2])

    strokes = [
        mk_stroke(catmull_rom_p(cam.xform_p(s["legB"]), 4), col_b, 19 * z),
    ]
    if s["footB"]:
        f0, f1 = cam.xform_xy(s["footB"])
        strokes.append(mk_stroke([[f0[0], f0[1], 0.92], [f1[0], f1[1], 0.50]], col_b, 11 * z, 0.0, 0.2, smoothing=1))
    strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(s["armB"]), 4), col_b, 15 * z))
    strokes.append(mk_stroke([[fb[0], fb[1], 1.0], [fb[0] + 0.5, fb[1] + 0.5, 1.0]], col_b, s["fistB"][2] * 2.0 * cam.zoom, smoothing=0))

    # Neck + Sleek Athletic Torso
    strokes.append(mk_stroke(catmull_rom_p([(*hc, 0.45), (*nk, 0.72), (*ch, 0.78)], 4), col_f, 13 * z))
    strokes.append(mk_stroke(catmull_rom_p([(*nk, 0.55), (*ch, 0.96), (*wa, 0.58), (*hp, 0.72)], 4), col_f, 28 * z))

    if rim_col:
        # Subtle directional rim highlight along the forward chest/collar edge
        f_off = s["facing"] * 6.0 * z
        strokes.append(mk_stroke([[ch[0] + f_off, ch[1] - 4 * z], [wa[0] + f_off * 0.7, wa[1]]], rim_col, 4.5 * z, 0.25, 0.55, 0.62, 1))

    if scarf_pts:
        strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(scarf_pts), 4), col_acc, 14 * z, 0.0, 0.70))

    # Front limbs + fist
    strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(s["legF"]), 4), col_f, 20 * z))
    if s["footF"]:
        f0, f1 = cam.xform_xy(s["footF"])
        strokes.append(mk_stroke([[f0[0], f0[1], 0.92], [f1[0], f1[1], 0.50]], col_f, 11 * z, 0.0, 0.2, smoothing=1))
    strokes.append(mk_stroke(catmull_rom_p(cam.xform_p(s["armF"]), 4), col_f, 15.5 * z))
    strokes.append(mk_stroke([[ff[0], ff[1], 1.0], [ff[0] + 0.5, ff[1] + 0.5, 1.0]], col_f, s["fistF"][2] * 2.0 * cam.zoom, smoothing=0))

    if s.get("bladeF", 0.0) > 0.1:
        bl = s["bladeF"] * 108.0 * s["scale"]
        dx, dy = down_vec(s["fF_dir"], bl, s["facing"])
        tip = cam.xform(s["fistF"][0] + dx, s["fistF"][1] + dy)
        strokes.append(mk_stroke([ff, tip], "#38bdf8", 15 * z, 0.05, 0.85, 0.55, smoothing=1))
        strokes.append(mk_stroke([ff, tip], "#e0f2fe", 10 * z, 0.05, 0.88, 0.95, smoothing=1))
        strokes.append(mk_stroke([ff, tip], "#ffffff", 4.5 * z, 0.05, 0.90, 1.0, smoothing=1))

    ops.append(op_ink_multi(layer, strokes))
    hr = s["head_r"] * cam.zoom
    ops.append(op_fill(layer, circle_poly(hc[0], hc[1], hr * 0.92, hr * 1.05, rot_deg=s["head_tilt"] + cam.tilt), col_f))

# ---------------- CLEAN FACING-RELATIVE POSES ----------------
def P(hip, facing, sl, sb, ht, tw, aF, eF, aB, eB, lF, kF, lB, kB,
      fF=88, fB=82, sc=1.0, sq=1.0, aFl=1.0, aBl=1.0, lFl=1.0, lBl=1.0, bl=0.0, feet=True, allow_back=False):
    return dict(hip=hip, facing=facing, spine_lean=sl, spine_bend=sb, head_tilt=ht, sh_twist=tw,
                aF_ang=aF, eF_bend=eF, aB_ang=aB, eB_bend=eB,
                lF_ang=lF, kF_bend=kF, lB_ang=lB, kB_bend=kB,
                fF_ang=fF, fB_ang=fB, scale=sc, squash=sq,
                aF_len=aFl, aB_len=aBl, lF_len=lFl, lB_len=lBl, bladeF=bl, feet_on=feet, allow_back=allow_back)

# CRIMSON HERO (facing = +1)
CR_STANCE      = ground_lock(P((620, 680), 1, 10, 6, 4, 0.65,   44,  98,  18, 126,   30, 36, -18, 10))
CR_COIL        = ground_lock(P((590, 705), 1, 20, 10, 5, 0.75,  42, 104, -38, 118,   52, 76, -24, 32, fB=64, sq=0.92))
CR_DASH        = P((825, 695), 1, 40, 10, 6, 0.80,              54,  88, -56,  52,   56, 72, -56, 12, fF=80, fB=55, sq=0.96, aFl=1.10, lBl=1.12, feet=False)
CR_JAB         = ground_lock(P((925, 685), 1, 16, 8, 4, -0.78,  22, 120,  92,   8,   36, 42, -24, 10, fB=66, aBl=1.12))
CR_CROSS       = ground_lock(P((975, 682), 1, 22, 10, 4, 0.95,  94,   6,  14, 122,   40, 46, -26, 10, fB=62, aFl=1.14))
CR_KICK_W      = ground_lock(P((960, 686), 1, 6, 6, 2, -0.50,   34, 110, -20, 110,  104, 104, -8, 14, fB=88))
CR_KICK        = ground_lock(P((985, 686), 1, -15, -5, 10, 0.75, 30, 112, -48, 48,  114,  8, -10, 12, lFl=1.18, fB=88, allow_back=True))
CR_PARRY       = ground_lock(P((890, 686), 1, 12, 6, 4, 0.70,   68,  88,  28, 114,   34, 42, -22, 12, fB=76))
CR_CLASH       = ground_lock(P((925, 682), 1, 20, 10, 4, 0.90,  90,   8,  16, 122,   38, 44, -24, 12, fB=68, aFl=1.10))
CR_SLIP        = ground_lock(P((905, 718), 1, 34, 16, 8, 0.65,  14, 116, -24, 118,   56, 82, -24, 34, fB=62, sq=0.90))
CR_UP_SMEAR    = ground_lock(P((920, 670), 1, 6, -4, 4, 0.92,  156,  14,  10, 112,   24, 24, -28, 10, fB=68, aFl=1.18, sq=1.04))
CR_UPPER       = ground_lock(P((935, 660), 1, -5, -7, 6, 0.95, 168,   8, -36,  52,   18, 16, -30, 10, fB=64, aFl=1.16, sq=1.06, allow_back=True))
CR_AIR_KNEE    = P((885, 535), 1, 18, 10, 4, 0.65,              28, 110,  58, 72,   104, 108, -24, 20, feet=False)
CR_AIR_HEEL    = P((955, 480), 1, -18, -6, 10, 0.80,            22, 114, -46, 52,  122,  10, -20, 38, lFl=1.16, feet=False, allow_back=True)

# Ground-slam downward punch (arms reach forward-DOWN into floor crater!), then smooth 4-waypoint 360 backflip + 3-pt hero landing
CR_CRATER_STR  = P((885, 645), 1, 48, 14, 6, 0.85,              32,  10, -145, 42,   38, 44, -26, 26, aFl=1.15, feet=False)
CR_FLIP_A      = P((790, 560), 1, -70, 22, 10, 0.45,           120,  85,  140, 75,  145, 115, 125, 110, feet=False, allow_back=True)
CR_FLIP_B      = P((685, 465), 1, -185, 28, 12, 0.45,          210,  90,  230, 85, -130, 118,-150, 112, feet=False, allow_back=True)
CR_FLIP_C      = P((590, 575), 1, -290, 18, 8, 0.55,           -25,  70,   10, 80,  -30,  95, -55,  88, feet=False, allow_back=True)
CR_HERO_CROUCH = ground_lock(P((540, 738), 1, 26, 14, 6, 0.72,  20,  10, -28, 110,   62, 92, -26, 40, fB=60, sq=0.84, aFl=1.12))
CR_HERO_RISE   = ground_lock(P((540, 682), 1, 8,  5,  3, 0.60,  34, 106,  16, 120,   28, 34, -18, 10))

# CYAN RIVAL (facing = -1, crisp low-forward plasma blade silhouette & balanced stances)
CY_STANCE      = ground_lock(P((1260, 680), -1, 10, 6, 4, 0.65,  18,  66,  20, 124,  30, 36, -18, 10, bl=0.68))
CY_COIL        = ground_lock(P((1275, 705), -1, 20, 10, 5, 0.75, 12,  68, -28, 114,  50, 74, -24, 32, fB=64, sq=0.92, bl=0.88))
CY_WEAVE       = ground_lock(P((1235, 696), -1, 24, 12, 6, 0.60, 18,  72,  16, 122,  40, 54, -20, 20, fB=74, bl=0.78))
CY_DUCK        = ground_lock(P((1210, 720), -1, 34, 14, 8, 0.65, 16,  74, -20, 114,  56, 82, -22, 34, fB=62, sq=0.88, bl=0.74))
CY_COUNTER     = ground_lock(P((1165, 684), -1, 18, 8, 4, 0.90, 104,  24,  18, 122,  38, 44, -24, 10, fB=66, aFl=1.08, bl=1.05))
CY_CLASH       = ground_lock(P((1135, 682), -1, 20, 10, 4, 0.90, 86,  12,  16, 122,  38, 44, -24, 12, fB=68, aFl=1.10, bl=1.08))
CY_CLEAVE_UP   = ground_lock(P((1165, 678), -1, 6,  4,  4, 0.75, 154, 24,  18, 114,  32, 36, -20, 10, bl=1.15))
CY_CLEAVE_DN   = ground_lock(P((1125, 692), -1, 30, 12, 6, 0.88, 52,  12, -24, 108,  46, 56, -24, 14, fB=68, aFl=1.12, bl=1.20))
CY_UP_HIT      = P((1075, 420), -1, -24, -24, -18, 0.45,       126, 36,  92, 48,   48, 58,  14, 52, sq=0.95, feet=False, allow_back=True)
CY_DOWNED      = P((1240, 792), -1, 84, 6, 10, 0.20,            72, 24,  95, 28,   82, 18,  94, 12, feet=False, allow_back=True)

def cy_air(cx, cy, rot_deg, scale=1.0):
    return P((cx, cy), -1, rot_deg, 14, 12, 0.35, rot_deg + 110, 35, rot_deg - 40, 45,
             rot_deg + 24, 46, rot_deg - 18, 48, sc=scale, feet=False, allow_back=True)

def audit_all_poses():
    named = [(k, v) for k, v in globals().items() if (k.startswith("CR_") or k.startswith("CY_")) and isinstance(v, dict)]
    issues = []
    for name, p in named:
        s = solve_pose(p)
        if p["kF_bend"] < 0 or p["kB_bend"] < 0:
            issues.append(f"{name}: negative knee bend ({p['kF_bend']}, {p['kB_bend']})")
        if p["eF_bend"] < 0 or p["eB_bend"] < 0:
            issues.append(f"{name}: negative elbow bend ({p['eF_bend']}, {p['eB_bend']})")
        if p.get("feet_on", True):
            f_dir = p["facing"]
            hdx = (s["head_c"][0] - s["hip"][0]) * f_dir
            if not p.get("allow_back", False) and hdx < -6:
                issues.append(f"{name}: leaning BACKWARD while grounded (head_dx={hdx:.1f})")
            fy_diff = abs(s["legF"][-1][1] - s["legB"][-1][1])
            if fy_diff > 28 and "KICK" not in name:
                issues.append(f"{name}: uneven foot height delta={fy_diff:.1f}")
    return named, issues
