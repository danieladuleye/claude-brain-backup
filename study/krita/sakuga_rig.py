import math, random

# Refined athletic Sakuga proportions (sleek limbs, natural elbow/knee articulation)
BONES = dict(
    HEAD_R=30.0,
    NECK=18.0,
    CHEST=42.0,
    WAIST=52.0,
    PELVIS=30.0,
    UA=62.0,      # upper arm
    FA=60.0,      # forearm
    TH=78.0,      # thigh
    SH=76.0,      # shin
    FOOT=26.0,
    FIST_R=12.5,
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

def vec(deg, length):
    r = math.radians(deg)
    return (math.sin(r) * length, math.cos(r) * length)

def solve_pose(p, scale=1.0):
    S = scale * p.get("scale", 1.0)
    hx, hy = p["hip"]
    lean = p.get("spine_lean", 0.0)
    bend = p.get("spine_bend", 0.0)
    squash = p.get("squash", 1.0)

    d_pel = vec(180.0 + lean * 0.55, BONES["PELVIS"] * S * squash)
    waist = (hx + d_pel[0], hy + d_pel[1])

    d_wst = vec(180.0 + lean + bend * 0.45, BONES["WAIST"] * S * squash)
    chest = (waist[0] + d_wst[0], waist[1] + d_wst[1])

    d_chs = vec(180.0 + lean + bend, BONES["CHEST"] * S * squash)
    neck = (chest[0] + d_chs[0], chest[1] + d_chs[1])

    d_nk = vec(180.0 + lean + bend + p.get("head_tilt", 0.0) * 0.55, (BONES["NECK"] + BONES["HEAD_R"] * 0.72) * S)
    head_c = (neck[0] + d_nk[0], neck[1] + d_nk[1])

    tw = p.get("sh_twist", 0.0) * 19.0 * S
    sh_dir = vec(lean + bend + 90.0, 1.0)
    shF = (chest[0] - sh_dir[0] * tw * 0.52, chest[1] - sh_dir[1] * tw * 0.25)
    shB = (chest[0] + sh_dir[0] * tw * 0.72, chest[1] + sh_dir[1] * tw * 0.35)

    hpF = (hx - sh_dir[0] * tw * 0.25, hy)
    hpB = (hx + sh_dir[0] * tw * 0.35, hy)

    def build_arm(root, u_ang, e_bend, len_mul=1.0):
        ua_l = BONES["UA"] * S * len_mul
        fa_l = BONES["FA"] * S * len_mul
        du = vec(u_ang, ua_l)
        elbow = (root[0] + du[0], root[1] + du[1])
        f_ang = u_ang + e_bend
        df = vec(f_ang, fa_l)
        wrist = (elbow[0] + df[0], elbow[1] + df[1])
        # Crisp forearm control anchor right past the elbow keeps elbow crease sharp instead of noodly
        mid_ua = (lerp(root[0], elbow[0], 0.55), lerp(root[1], elbow[1], 0.55))
        mid_fa = (lerp(elbow[0], wrist[0], 0.45), lerp(elbow[1], wrist[1], 0.45))
        return [(*root, 0.88), (*mid_ua, 0.76), (*elbow, 0.66), (*mid_fa, 0.78), (*wrist, 0.74)], f_ang

    armF, fF_dir = build_arm(shF, p["aF_ang"], p["eF_bend"], p.get("aF_len", 1.0))
    armB, fB_dir = build_arm(shB, p["aB_ang"], p["eB_bend"], p.get("aB_len", 1.0))

    def build_leg(root, t_ang, k_bend, f_ang, len_mul=1.0, draw_foot=True):
        th_l = BONES["TH"] * S * len_mul
        sh_l = BONES["SH"] * S * len_mul
        dt = vec(t_ang, th_l)
        knee = (root[0] + dt[0], root[1] + dt[1])
        s_ang = t_ang + k_bend
        ds = vec(s_ang, sh_l)
        ankle = (knee[0] + ds[0], knee[1] + ds[1])
        mid_th = (lerp(root[0], knee[0], 0.52), lerp(root[1], knee[1], 0.52))
        mid_sh = (lerp(knee[0], ankle[0], 0.45), lerp(knee[1], ankle[1], 0.45))
        foot = None
        if draw_foot:
            df = vec(f_ang, BONES["FOOT"] * S)
            foot = (ankle, (ankle[0] + df[0], ankle[1] + df[1]))
        return [(*root, 0.98), (*mid_th, 0.86), (*knee, 0.72), (*mid_sh, 0.66), (*ankle, 0.46)], foot

    legF, footF = build_leg(hpF, p["lF_ang"], p["kF_bend"], p.get("fF_ang", 90.0), p.get("lF_len", 1.0), p.get("feet_on", True))
    legB, footB = build_leg(hpB, p["lB_ang"], p["kB_bend"], p.get("fB_ang", 90.0), p.get("lB_len", 1.0), p.get("feet_on", True))

    return dict(
        scale=S,
        hip=(hx, hy), waist=waist, chest=chest, neck=neck, head_c=head_c,
        head_r=BONES["HEAD_R"] * S,
        head_tilt=lean + bend + p.get("head_tilt", 0.0),
        armF=armF, armB=armB,
        fistF=(armF[-1][0], armF[-1][1], BONES["FIST_R"] * S * p.get("fistF_mul", 1.0)),
        fistB=(armB[-1][0], armB[-1][1], BONES["FIST_R"] * S * p.get("fistB_mul", 1.0)),
        legF=legF, legB=legB,
        footF=footF, footB=footB,
        bladeF=p.get("bladeF", 0.0),
        fF_dir=fF_dir,
    )

def interp_pose_params(p1, p2, t, arm_lag=0.0):
    res = {}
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
    def __init__(self, n_links=6, link_len=34.0):
        self.n = n_links
        self.L = link_len
        self.pts = None
        self.prev = None

    def step(self, neck, wind_x=-14.0, wind_y=2.0, scale=1.0, phase=0.0):
        L = self.L * scale
        if self.pts is None:
            self.pts = [(neck[0] - i * L * 0.95, neck[1] - i * 3.0) for i in range(self.n)]
            self.prev = list(self.pts)
            return self.to_stroke()

        new_pts = [neck]
        for i in range(1, self.n):
            px, py = self.pts[i]
            vx = (px - self.prev[i][0]) * 0.70
            vy = (py - self.prev[i][1]) * 0.70
            wob = math.sin(phase - i * 0.95) * 3.5 * scale
            nx = px + vx + wind_x * scale * 0.45
            ny = py + vy + wind_y * scale * 0.35 + wob
            new_pts.append((nx, ny))

        self.prev = list(self.pts)
        for _ in range(5):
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
        pressures = [0.88, 1.0, 0.85, 0.65, 0.42, 0.18]
        return [(self.pts[i][0], self.pts[i][1], pressures[min(i, len(pressures)-1)]) for i in range(self.n)]
