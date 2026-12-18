# Chillinchili = the CHILL CHILI PEPPER: a red chili body/head in one with a curly green stem on top, black SUNGLASSES,
# big grin with tongue out, long arms throwing ROCK-ON / devil-horn hands up, short legs in green-soled shoes.
# Lore: too cool, spicy, party pepper.
# Walk = cool-guy SWAGGER: lean-back strut, shoulders roll, rock-on hands bob to the beat, stem bounces.
# Idle = head-bang to the beat with horns up, a hot "TSSS" shiver (spicy shake), shades-down look, pointing pose.
BONES = {"root": ((0, -3.07, 0.1), (0, -2.07, 0.1), None), "body": ((0, -1.45, 0.15), (0, 1.9, 0.15), "root"),
         "stem": ((0, 1.85, 0.2), (0, 3.05, 0.2), "body"),
         "arm_R": ((0.95, 0.15, 0.2), (2.8, 1.0, 0.2), "body"), "arm_L": ((-0.95, 0.15, 0.2), (-2.8, 1.0, 0.2), "body"),
         "leg_R": ((0.42, -1.4, 0.22), (0.42, -3.07, 0.22), "body"), "leg_L": ((-0.42, -1.4, 0.22), (-0.42, -3.07, 0.22), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if mn[1] > 1.75: return "stem"
    if abs(cx) > 1.5 or (abs(cx) > 1.2 and mx[1] < 0.9 and mn[1] > -0.6): return "arm_" + s
    if mx[1] < -1.3: return "leg_" + s
    return "body"
LEGS = {}; CUTS = {}
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.5, 0.3)
    g.rotate("body", f, 6, "pitch"); g.rotate("leg_R", f, -6, "pitch"); g.rotate("leg_L", f, -6, "pitch")      # lean back, cool
    g.rotate("body", f, 7 * S(P2 * t), "yaw")
    b = max(0.0, S(P2 * 2 * t))
    g.rotate("arm_R", f, -10 * b, "roll"); g.rotate("arm_L", f, 10 * b, "roll")
    g.rotate("arm_R", f, 12 * S(P2 * t), "pitch"); g.rotate("arm_L", f, -12 * S(P2 * t), "pitch")
    g.rotate("stem", f, 10 * S(P2 * 2 * (t - 0.12)), "pitch")
WALK = dict(N=20, phases=PH, sig=walk_sig,
            kw=dict(amp=26, fold=(0, 0), stance=0.55, roll=4, sway=3, pitch=1.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
POINT = dict(arm_R={"roll": 40, "yaw": 30, "pitch": 30}, arm_L={"roll": -45}, body={"yaw": -12, "roll": -4})
IKEYS = [(0, {}), (40, {}), (50, dict(body={"pitch": -6})), (70, dict(body={"pitch": -6})), (76, {}),
         (104, POINT), (128, POINT), (136, {}), (144, {})]
def idle_fx(g, f, t):
    if 4 <= f <= 40:                                                   # head-bang, horns up
        h = max(0.0, math.sin(2 * math.pi * (f - 4) / 9)) ** 2
        g.rotate("body", f, -9 * h, "pitch"); g.rotate("arm_R", f, -12 * h, "roll"); g.rotate("arm_L", f, 12 * h, "roll")
        g.rotate("stem", f, 16 * h, "pitch")
    if 78 <= f <= 98:                                                  # TSSS spicy shiver
        k = math.sin(math.pi * (f - 78) / 20)
        g.rotate("body", f, 4 * k * math.sin(2 * math.pi * f / 2.2), "roll"); g.rotate("stem", f, 14 * k * math.sin(2 * math.pi * f / 2.6), "roll")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.0, period=36)
