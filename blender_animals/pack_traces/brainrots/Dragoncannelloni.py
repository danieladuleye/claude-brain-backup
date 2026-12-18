# Dragoncannelloni = the PASTA DRAGON: an upright golden-orange dragon whose wing ribs are CANNELLONI tubes with
# orange membranes, toothy snout (upper + lower jaw full of teeth), horns, long neck, little clawed arms, digitigrade
# legs with toes, a long curled tail. Proud and fiery.
# Walk = upright dragon STRUT: hind legs step with lift, body rolls, tail swings, neck pumps, wings half-open bob.
# Idle = looks around, three huge WING FLAPS that lift it into a hop, lands, then FIRE BREATH: neck rears back, lunges
#        forward with the jaw wide and quivering.
BONES = {"root": ((0, -4.62, 0.4), (0, -3.62, 0.4), None), "body": ((0, -1.3, 0.4), (0, 0.9, 0.4), "root"),
         "neck": ((0, 0.3, -1.4), (0, 2.4, -1.9), "body"), "head": ((0, 2.5, -1.7), (0, 3.4, -4.3), "neck"),
         "jaw": ((0, 2.9, -2.55), (0, 2.4, -4.2), "head"),
         "wing_R": ((0.75, 1.3, 0.6), (5.0, 2.5, 0.9), "body"), "wing_L": ((-0.75, 1.3, 0.6), (-5.0, 2.5, 0.9), "body"),
         "arm_R": ((0.8, -0.3, -0.5), (2.5, -0.7, -2.8), "body"), "arm_L": ((-0.8, -0.3, -0.5), (-2.5, -0.7, -2.8), "body"),
         "leg_R": ((1.1, -1.3, 0.4), (1.5, -4.6, 0.3), "body"), "leg_L": ((-1.1, -1.3, 0.4), (-1.5, -4.6, 0.3), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if mn[1] >= 2.2 and mx[1] <= 3.04 and mx[2] < -2.5 and abs(cx) < 1.0: return "jaw"
    if mn[1] > 2.2 and abs(cx) < 1.45: return "head"
    if abs(cx) < 1.0 and mn[2] < -0.6 and mx[2] < -0.6 and mn[1] > -0.6: return "neck"
    if mx[1] < -1.25 and abs(cx) > 0.2 and mn[1] < -3.0: return "leg_" + s
    if abs(cx) > 0.6 and mx[2] < 0.0 and mx[1] < 0.2: return "arm_" + s
    if abs(cx) > 0.7 and mn[1] > -2.1 and mn[2] > -0.6: return "wing_" + s
    return "body"
LEGS = {}; CUTS = {}
PH = {"leg_L": 0.0, "leg_R": 0.5}
def wings(g, f, a, fold=0.0):
    g.rotate("wing_R", f, -a, "roll"); g.rotate("wing_L", f, a, "roll")
    g.rotate("wing_R", f, fold, "yaw"); g.rotate("wing_L", f, -fold, "yaw")
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.35)
    wings(g, f, 6 * S(P2 * 2 * t), -12)
    g.rotate("neck", f, 5 * S(P2 * 2 * (t - 0.05)), "pitch"); g.rotate("head", f, -4 * S(P2 * 2 * (t - 0.12)), "pitch")
    g.rotate("body", f, 6 * S(P2 * t), "yaw")
    g.rotate("arm_R", f, 10 * S(P2 * t), "pitch"); g.rotate("arm_L", f, -10 * S(P2 * t), "pitch")
WALK = dict(N=24, phases=PH, sig=walk_sig,
            kw=dict(amp=26, fold=(0, 0), stance=0.55, roll=5, sway=4, pitch=1.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
REAR = dict(neck={"pitch": 22}, head={"pitch": 12}, body={"pitch": 6}, jaw={"pitch": 8})
FIRE = dict(neck={"pitch": -26}, head={"pitch": -6}, body={"pitch": -6}, jaw={"pitch": 34}, arm_R={"pitch": 20}, arm_L={"pitch": 20})
IKEYS = [(0, {}), (10, dict(neck={"yaw": 20})), (22, dict(neck={"yaw": 20})), (30, dict(neck={"yaw": -20})), (40, dict(neck={"yaw": -20})),
         (46, {}), (84, {}), (94, REAR), (100, REAR), (106, FIRE), (128, FIRE), (136, {}), (144, {})]
def idle_fx(g, f, t):
    u = (f - 48) / 30.0                                                # 3 big flaps
    if 0 <= u <= 1:
        env = math.sin(math.pi * u); wings(g, f, env * 38 * math.sin(2 * math.pi * 3 * u - 0.6))
        g.rotate("leg_R", f, 18 * env, "pitch"); g.rotate("leg_L", f, 18 * env, "pitch")
    if 106 <= f <= 128: g.rotate("jaw", f, 4 * math.sin(2 * math.pi * f / 2.5), "pitch"); g.rotate("head", f, 2 * math.sin(2 * math.pi * f / 3), "roll")
def idle_lift(t):
    u = (t * 144 - 50) / 26.0
    return 1.3 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=1.0, period=48)
