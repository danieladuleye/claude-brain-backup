# Blueberrinnioctopusini = a BLUEBERRY OCTOPUS in black SUNGLASSES: round blueberry head-body with a little smile,
# six curled tentacles with copper suckers. Cool guy.
# Walk = tripod tentacle crawl: groups A (FR, L, BR) / B (FL, R, BL) alternate - lift + swing forward, then plant and
#        sweep back; body bobs low and sways like it's vibing.
# Idle = grooves (body roll on the beat) while the tentacles tap in a wave around the circle, one tentacle pushes the
#        shades up, then a smooth cool SPIN, settle.
T = {"t_FR": (1, -1), "t_FL": (-1, -1), "t_R": (1, 0), "t_L": (-1, 0), "t_BR": (1, 1), "t_BL": (-1, 1)}   # (x, z) directions
BONES = {"root": ((0, -2.91, 0), (0, -1.91, 0), None), "body": ((0, -1.7, 0), (0, 2.9, 0), "root")}
DIR = {}
for n, (dx, dz) in T.items():
    r = math.hypot(dx, dz); ux, uz = dx / r, dz / r
    BONES[n] = ((1.5 * ux, -0.4, 1.5 * uz), (3.4 * ux, -0.4, 3.4 * uz), "body")
    DIR[n] = (ux, -uz)                                     # (sideways +right, forward)
def OWNER(mn, mx):
    cx, cz = (mn[0] + mx[0]) / 2, (mn[2] + mx[2]) / 2
    if mn[1] > -1.75 and math.hypot(cx, cz) < 2.3: return "body"   # head-body, shades, smile
    a = math.atan2(cz, cx)
    return min(T, key=lambda n: abs(math.remainder(a - math.atan2(T[n][1], T[n][0]), 2 * math.pi)))
LEGS = {}; CUTS = {}
def lift(g, f, n, a):
    sx, sf = DIR[n]; g.rotate(n, f, a * sf, "pitch"); g.rotate(n, f, -a * sx, "roll")
GRP = {"t_FR": 0.0, "t_L": 0.0, "t_BR": 0.0, "t_FL": 0.5, "t_R": 0.5, "t_BL": 0.5}
def walk_sig(g, f, t):
    for n, ph in GRP.items():
        u = (t - ph) % 1; sx = DIR[n][0] or 1
        if u < 0.5: th = 12 * (1 - 4 * u); up = 0.0                 # planted: sweep back
        else: w = (u - 0.5) / 0.5; th = -12 * math.cos(math.pi * w); up = math.sin(math.pi * w)
        g.rotate(n, f, (1 if sx > 0 else -1) * th, "yaw"); lift(g, f, n, 16 * up)
    g.rotate("body", f, 4 * S(P2 * 2 * t), "roll"); g.rotate("body", f, 3 * S(P2 * 2 * (t + 0.1)), "pitch")
WALK = dict(N=20, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=3, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
IKEYS = [(0, {}), (144, {})]
ORDER = ["t_FR", "t_R", "t_BR", "t_BL", "t_L", "t_FL"]
def env(f, a, b, r=6):
    return 0.0 if f < a or f > b else min(1.0, (f - a) / r, (b - f) / r)
def idle_fx(g, f, t):
    d = env(f, 14, 72)
    g.rotate("body", f, 6 * d * S(P2 * f / 24), "roll"); g.rotate("body", f, 2.5 * d * abs(S(P2 * f / 24)), "pitch")
    for k, n in enumerate(ORDER):                                    # tap wave
        u = ((f - 18) - 6 * k) % 36 / 8.0
        tap = math.sin(math.pi * u) if (u <= 1 and 18 <= f <= 72) else 0.0
        lift(g, f, n, 14 * tap + 2 * S(P2 * f / 48 + k))
    s = env(f, 76, 104, 8)                                           # push the shades up
    if s:
        lift(g, f, "t_FR", 42 * s); g.rotate("t_FR", f, 25 * s, "yaw")
        g.rotate("t_FR", f, 4 * s * math.sin(2 * math.pi * f / 5), "pitch"); g.rotate("body", f, 4 * s, "pitch")
    u = (f - 108) / 24.0                                             # cool spin
    if 0 <= u <= 1: g.rotate("body", f, 360 * (u * u * (3 - 2 * u)), "yaw")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.0, period=48)
