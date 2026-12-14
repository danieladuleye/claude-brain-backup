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
    # Lock the lower of the two feet (including toe tip if tilted down) right to ground_y - 2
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

def draw_solved_fighter(ops, layer, cam, col_f, col_b, col_acc, s, scarf_pts=None):
    z = cam.zoom * s["scale"]
    hc = cam.xform(*s["head_c"])
    nk = cam.xform(*s["neck"])
    ch = cam.xform(*s["chest"])
    wa = cam.xform(*s["waist"])
    hp = cam.xform(*s["hip"])
    fb = cam.xform(*s["fistB"][:2])
    ff = cam.xform(*s["fistF"][:2])

    # Crisp, sleek Sakuga widths: torso ~28 max (slim waist ~16), legs ~19, arms ~15 -> clean negative space!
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
        bl = s["bladeF"] * 105.0 * s["scale"]
        dx, dy = down_vec(s["fF_dir"], bl, s["facing"])
        tip = cam.xform(s["fistF"][0] + dx, s["fistF"][1] + dy)
        strokes.append(mk_stroke([ff, tip], "#e0f2fe", 11 * z, 0.05, 0.88, 0.94, smoothing=1))
        strokes.append(mk_stroke([ff, tip], "#ffffff", 5 * z, 0.05, 0.88, 1.0, smoothing=1))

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
CR_STANCE      = ground_lock(P((620, 680), 1, 10, 6, 4, 0.65,   34, 112,  16, 118,   30, 36, -18, 10))
CR_COIL        = ground_lock(P((590, 705), 1, 22, 12, 6, 0.75,  40, 104, -40, 118,   52, 76, -24, 32, fB=64, sq=0.92))
CR_DASH        = P((815, 695), 1, 38, 10, 6, 0.80,              54,  88, -56,  52,   56, 72, -56, 12, fF=80, fB=55, sq=0.96, aFl=1.10, lBl=1.12, feet=False)
CR_JAB         = ground_lock(P((905, 685), 1, 16, 8, 4, -0.75,  22, 120,  92,   8,   36, 42, -24, 10, fB=66, aBl=1.12))
CR_CROSS       = ground_lock(P((935, 682), 1, 22, 10, 4, 0.95,  92,   6,  14, 122,   40, 46, -26, 10, fB=62, aFl=1.14))
CR_KICK_W      = ground_lock(P((945, 686), 1, 6, 6, 2, -0.50,   32, 112, -20, 110,  104, 104, -8, 14, fB=88))
CR_KICK        = ground_lock(P((975, 686), 1, -16, -6, 12, 0.75, 28, 115, -48, 48,  114,  8, -10, 12, lFl=1.18, fB=88, allow_back=True))
CR_PARRY       = ground_lock(P((875, 686), 1, 12, 6, 4, 0.70,   64,  88,  28, 114,   34, 42, -22, 12, fB=76))
CR_CLASH       = ground_lock(P((910, 682), 1, 20, 10, 4, 0.90,  90,   8,  16, 122,   38, 44, -24, 12, fB=68, aFl=1.10))
CR_SLIP        = ground_lock(P((845, 718), 1, 32, 16, 8, 0.60,  14, 116, -24, 118,   56, 82, -24, 34, fB=62, sq=0.90))
CR_UP_SMEAR    = ground_lock(P((880, 670), 1, 6, -4, 4, 0.92,  156,  14,  10, 112,   24, 24, -28, 10, fB=68, aFl=1.18, sq=1.04))
CR_UPPER       = ground_lock(P((900, 660), 1, -6, -8, 6, 0.95, 168,   8, -18, 98,   18, 16, -30, 10, fB=64, aFl=1.16, sq=1.06, allow_back=True))
CR_AIR_KNEE    = P((865, 535), 1, 18, 10, 4, 0.65,              28, 110,  58, 72,   104, 108, -24, 20, feet=False)
CR_AIR_HEEL    = P((935, 480), 1, -18, -6, 10, 0.80,            22, 114, -46, 52,  122,  10, -20, 38, lFl=1.16, feet=False, allow_back=True)
CR_CRATER_STR  = P((805, 635), 1, 28, 12, 4, 0.80,             140,  18, -32, 95,   42, 32, -26, 42, feet=False)
CR_FLIP_MID    = P((680, 470), 1, -145, 22, 10, 0.45,          125,  65, 150, 55,   92, 108,  68, 96, feet=False, allow_back=True)
CR_FLIP_END    = P((560, 560), 1, -255, 20, 8, 0.55,            75,  70,  95, 70,   82, 104,  48, 92, feet=False, allow_back=True)
CR_HERO_CROUCH = ground_lock(P((540, 725), 1, 28, 16, 6, 0.72,  48,  34, -26, 108,  58, 86, -24, 34, fB=62, sq=0.88))
CR_HERO_RISE   = ground_lock(P((540, 682), 1, 8,  5,  3, 0.60,  30, 112,  14, 118,  28, 34, -18, 10))

# CYAN RIVAL (facing = -1, crisp mirror & distinct plasma-blade guard angles!)
CY_STANCE      = ground_lock(P((1260, 680), -1, 10, 6, 4, 0.65,  34, 112,  16, 118,  30, 36, -18, 10, bl=0.60))
CY_COIL        = ground_lock(P((1285, 705), -1, 20, 12, 6, 0.75, 42, 100, -34, 115,  50, 74, -24, 32, fB=64, sq=0.92, bl=0.85))
CY_WEAVE       = ground_lock(P((1260, 696), -1, 24, 12, 6, 0.60, 26, 116,  14, 122,  40, 54, -20, 20, fB=74, bl=0.75))
CY_DUCK        = ground_lock(P((1245, 720), -1, 34, 16, 8, 0.65, 22, 118, -22, 114,  56, 82, -22, 34, fB=62, sq=0.88, bl=0.70))
CY_COUNTER     = ground_lock(P((1190, 684), -1, 20, 10, 4, 0.90, 88,  10,  16, 120,  38, 44, -24, 10, fB=66, aFl=1.12, bl=1.05))
CY_CLASH       = ground_lock(P((1160, 682), -1, 20, 10, 4, 0.90, 84,  14,  16, 122,  38, 44, -24, 12, fB=68, aFl=1.10, bl=1.05))
CY_CLEAVE_UP   = ground_lock(P((1185, 678), -1, 6,  4,  4, 0.75, 152, 26,  18, 112,  32, 36, -20, 10, bl=1.12))
CY_CLEAVE_DN   = ground_lock(P((1145, 692), -1, 30, 14, 6, 0.88, 60,  14, -24, 108,  46, 56, -24, 14, fB=68, aFl=1.12, bl=1.18))
CY_UP_HIT      = P((1075, 420), -1, -28, -20, -18, 0.45,        128, 32,  95, 45,   44, 52,  12, 48, sq=0.95, feet=False, allow_back=True)
CY_DOWNED      = P((1240, 792), -1, 84, 6, 10, 0.20,            72,  24,  95, 28,   82, 18,  94, 12, feet=False, allow_back=True)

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
            aFx = s["legF"][-1][0]
            aBx = s["legB"][-1][0]
            lo_x, hi_x = min(aFx, aBx) - 18, max(aFx, aBx) + 28
            if not p.get("allow_back", False) and not (lo_x <= s["head_c"][0] <= hi_x):
                issues.append(f"{name}: COM head_x={s['head_c'][0]:.1f} outside foot base [{lo_x:.1f}, {hi_x:.1f}]")
            fy_diff = abs(s["legF"][-1][1] - s["legB"][-1][1])
            if fy_diff > 28 and "KICK" not in name:
                issues.append(f"{name}: uneven foot height delta={fy_diff:.1f}")
    return named, issues
