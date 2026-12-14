import math

# Sleek, athletic Sakuga stickman proportions (tuned from Hyun / Alan Becker / Sparky studies)
# Narrower limb strokes let negative space between torso, arms, and knees read cleanly.
BONES = dict(
    HEAD_R=21.0,
    NECK=15.0,
    CHEST=36.0,
    WAIST=40.0,
    PELVIS=24.0,
    UA=48.0,      # upper arm
    FA=47.0,      # forearm
    TH=62.0,      # thigh
    SH=60.0,      # shin
    FOOT=22.0,
    FIST_R=9.0,
)

def lerp(a, b, t):
    return a + (b - a) * t

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

def ease(t, kind="io"):
    t = clamp(t, 0.0, 1.0)
    if kind == "lin":
        return t
    if kind == "in":
        return t * t * t
    if kind == "out":
        return 1.0 - (1.0 - t) ** 3
    if kind == "snap":
        return 1.0 - (1.0 - t) ** 4
    if kind == "coil":
        return t * t * (2.2 - 1.2 * t)
    return t * t * (3.0 - 2.0 * t)

def ang_diff(a, b):
    return (b - a + 180.0) % 360.0 - 180.0

def lerp_ang(a, b, t):
    return a + ang_diff(a, b) * t

def up_vec(deg, length, facing=1):
    # Forward-relative upward vector: 0 deg = straight UP, +deg = lean FORWARD toward opponent.
    r = math.radians(deg)
    return (facing * math.sin(r) * length, -math.cos(r) * length)

def down_vec(deg, length, facing=1):
    # Forward-relative downward vector: 0 deg = straight DOWN, +deg = swing FORWARD toward opponent, 180 = straight UP.
    r = math.radians(deg)
    return (facing * math.sin(r) * length, math.cos(r) * length)

def solve_pose(p, scale=1.0):
    facing = 1 if p.get("facing", 1) >= 0 else -1
    S = scale * p.get("scale", 1.0)
    hx, hy = p["hip"]
    lean = p.get("spine_lean", 0.0)
    bend = p.get("spine_bend", 0.0)
    squash = p.get("squash", 1.0)

    # Multi-segment S-curve spine: pelvis holds base stability while chest pitches/curves into the action.
    pel_ang = lean * 0.55
    wst_ang = lean + bend * 0.45
    chs_ang = lean + bend

    d_pel = up_vec(pel_ang, BONES["PELVIS"] * S * squash, facing)
    waist = (hx + d_pel[0], hy + d_pel[1])

    d_wst = up_vec(wst_ang, BONES["WAIST"] * S * squash, facing)
    chest = (waist[0] + d_wst[0], waist[1] + d_wst[1])

    d_chs = up_vec(chs_ang, BONES["CHEST"] * S * squash, facing)
    neck = (chest[0] + d_chs[0], chest[1] + d_chs[1])

    # Tuck head slightly forward over chest unless explicitly tilted back on impact/kick.
    hd_ang = chs_ang + p.get("head_tilt", 0.0) * 0.6
    d_nk = up_vec(hd_ang, (BONES["NECK"] + BONES["HEAD_R"] * 0.72) * S, facing)
    head_c = (neck[0] + d_nk[0], neck[1] + d_nk[1])

    # Shoulder & hip twist in forward coordinates: tw > 0 pushes lead/front shoulder slightly forward toward opponent.
    tw = p.get("sh_twist", 0.0) * 14.0 * S
    sh_axis = up_vec(chs_ang, 1.0, facing)
    # Orthogonal right/forward normal from spine axis:
    fwd_nx, fwd_ny = (-sh_axis[1] * facing, sh_axis[0] * facing)
    # Fallback cleanly to horizontal facing vector weighted with perpendicular so upper torso twists naturally:
    sh_off_x = facing * tw
    sh_off_y = fwd_ny * abs(tw) * 0.2

    shF = (chest[0] + sh_off_x * 0.45, chest[1] + sh_off_y)
    shB = (chest[0] - sh_off_x * 0.55, chest[1] - sh_off_y)

    hpF = (hx + facing * tw * 0.22, hy)
    hpB = (hx - facing * tw * 0.28, hy)

    def build_arm(root, u_ang, e_bend, len_mul=1.0):
        # u_ang: 0=down, +90=forward punch, -40=cocked back, +160=overhead.
        # e_bend: elbow flex in anatomical forward direction (0=straight, +115=bent guard).
        ua_l = BONES["UA"] * S * len_mul
        fa_l = BONES["FA"] * S * len_mul
        du = down_vec(u_ang, ua_l, facing)
        elbow = (root[0] + du[0], root[1] + du[1])
        f_ang = u_ang + e_bend
        df = down_vec(f_ang, fa_l, facing)
        wrist = (elbow[0] + df[0], elbow[1] + df[1])
        # Tight anchors right around the elbow keep the joint crisp instead of rubbery
        e_in = (lerp(root[0], elbow[0], 0.86), lerp(root[1], elbow[1], 0.86))
        e_out = (lerp(elbow[0], wrist[0], 0.14), lerp(elbow[1], wrist[1], 0.14))
        return [(*root, 0.90), (*e_in, 0.78), (*elbow, 0.72), (*e_out, 0.82), (*wrist, 0.72)], f_ang

    armF, fF_dir = build_arm(shF, p["aF_ang"], p["eF_bend"], p.get("aF_len", 1.0))
    armB, fB_dir = build_arm(shB, p["aB_ang"], p["eB_bend"], p.get("aB_len", 1.0))

    def build_leg(root, t_ang, k_bend, f_ang, len_mul=1.0, draw_foot=True):
        # t_ang: 0=down, +40=stepped forward, -30=trailing behind.
        # k_bend: anatomical knee flexion (>= 0 always! Calf folds backward relative to thigh: s_ang = t_ang - k_bend).
        th_l = BONES["TH"] * S * len_mul
        sh_l = BONES["SH"] * S * len_mul
        dt = down_vec(t_ang, th_l, facing)
        knee = (root[0] + dt[0], root[1] + dt[1])
        s_ang = t_ang - k_bend
        ds = down_vec(s_ang, sh_l, facing)
        ankle = (knee[0] + ds[0], knee[1] + ds[1])
        k_in = (lerp(root[0], knee[0], 0.88), lerp(root[1], knee[1], 0.88))
        k_out = (lerp(knee[0], ankle[0], 0.14), lerp(knee[1], ankle[1], 0.14))
        foot = None
        if draw_foot:
            df = down_vec(f_ang, BONES["FOOT"] * S, facing)
            foot = (ankle, (ankle[0] + df[0], ankle[1] + df[1]))
        return [(*root, 1.0), (*k_in, 0.86), (*knee, 0.78), (*k_out, 0.76), (*ankle, 0.56)], foot

    legF, footF = build_leg(hpF, p["lF_ang"], p["kF_bend"], p.get("fF_ang", 90.0), p.get("lF_len", 1.0), p.get("feet_on", True))
    legB, footB = build_leg(hpB, p["lB_ang"], p["kB_bend"], p.get("fB_ang", 90.0), p.get("lB_len", 1.0), p.get("feet_on", True))

    return dict(
        facing=facing,
        scale=S,
        hip=(hx, hy), waist=waist, chest=chest, neck=neck, head_c=head_c,
        head_r=BONES["HEAD_R"] * S,
        head_tilt=hd_ang * facing,
        armF=armF, armB=armB,
        fistF=(armF[-1][0], armF[-1][1], BONES["FIST_R"] * S * p.get("fistF_mul", 1.0)),
        fistB=(armB[-1][0], armB[-1][1], BONES["FIST_R"] * S * p.get("fistB_mul", 1.0)),
        legF=legF, legB=legB,
        footF=footF, footB=footB,
        bladeF=p.get("bladeF", 0.0),
        fF_dir=fF_dir,
        shF=shF, shB=shB,
    )

def interp_pose_params(p1, p2, t, arm_lag=0.0):
    res = {}
    res["facing"] = p1.get("facing", 1) if t < 0.5 else p2.get("facing", 1)
    res["hip"] = (lerp(p1["hip"][0], p2["hip"][0], t), lerp(p1["hip"][1], p2["hip"][1], t))
    ang_keys = ("spine_lean", "spine_bend", "head_tilt", "aF_ang", "eF_bend", "aB_ang", "eB_bend",
                "lF_ang", "kF_bend", "lB_ang", "kB_bend", "fF_ang", "fB_ang")
    for k in ang_keys:
        v1 = p1.get(k, 0.0)
        v2 = p2.get(k, 0.0)
        tk = t
        if arm_lag != 0.0 and k in ("eF_bend", "eB_bend", "head_tilt"):
            tk = clamp(t - arm_lag * math.sin(math.pi * t), 0.0, 1.0)
        res[k] = lerp_ang(v1, v2, tk)

    scalar_keys = ("scale", "squash", "sh_twist", "aF_len", "aB_len", "lF_len", "lB_len", "fistF_mul", "fistB_mul", "bladeF")
    for k in scalar_keys:
        dflt = 1.0 if k in ("scale", "squash", "aF_len", "aB_len", "lF_len", "lB_len", "fistF_mul", "fistB_mul") else 0.0
        res[k] = lerp(p1.get(k, dflt), p2.get(k, dflt), t)
    res["feet_on"] = p1.get("feet_on", True) if t < 0.5 else p2.get("feet_on", True)
    return res

class VerletScarf:
    def __init__(self, n_links=6, link_len=24.0):
        self.n = n_links
        self.L = link_len
        self.pts = None
        self.prev = None

    def step(self, neck, wind_x=-14.0, wind_y=4.0, scale=1.0, phase=0.0):
        L = self.L * scale
        if self.pts is None:
            # Start trailing naturally behind & slightly below neck (gravity!) so it never arches like an antenna
            self.pts = [(neck[0] - i * L * 0.92, neck[1] + i * 3.5 * scale) for i in range(self.n)]
            self.prev = list(self.pts)
            return self.to_stroke()

        new_pts = [neck]
        for i in range(1, self.n):
            px, py = self.pts[i]
            vx = (px - self.prev[i][0]) * 0.72
            vy = (py - self.prev[i][1]) * 0.72
            wob = math.sin(phase - i * 0.9) * 2.8 * scale
            nx = px + vx + wind_x * scale * 0.42
            # Always include subtle positive downward gravity pull (+3.2) so scarf drapes below neck in calm moments
            ny = py + vy + (wind_y + 3.2) * scale * 0.38 + wob
            new_pts.append((nx, ny))

        self.prev = list(self.pts)
        for _ in range(6):
            new_pts[0] = neck
            for i in range(1, self.n):
                ax, ay = new_pts[i - 1]
                bx, by = new_pts[i]
                dx, dy = bx - ax, by - ay
                d = math.hypot(dx, dy) or 1e-4
                diff = (d - L) / d
                new_pts[i] = (bx - dx * diff, by - dy * diff)
        self.pts = new_pts
        return self.to_stroke()

    def to_stroke(self):
        pressures = [0.85, 0.95, 0.80, 0.62, 0.42, 0.18]
        return [(self.pts[i][0], self.pts[i][1], pressures[min(i, len(pressures)-1)]) for i in range(self.n)]
