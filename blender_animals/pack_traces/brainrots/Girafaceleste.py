# Girafaceleste = the WATERMELON GIRAFFE: a chunky green-rind watermelon body (red flesh with seeds on the front face),
# a spotted giraffe neck and head (ossicones, big pink-lined ears, long muzzle), four spotted legs in brown boots.
# Walk = giraffe PACE (both legs on one side move together), long neck pumps forward/back to balance, ears swing.
# Idle = stretches the neck UP to nibble high leaves (chewing), ear flicks, a slow neck-swing "necking" sway,
#        then a big dog-style SHAKE of the melon body, settles.
BONES = {"root": ((0, -4.28, 1.6), (0, -3.28, 1.6), None), "body": ((0, -1.0, 3.8), (0, -1.0, -0.4), "root"),
         "neck": ((0, 0.0, -0.4), (0, 1.6, -1.9), "body"), "head": ((0, 1.6, -1.9), (0, 1.6, -4.7), "neck"),
         "ear_R": ((0.4, 2.6, -2.95), (1.5, 3.7, -2.95), "head"), "ear_L": ((-0.5, 2.6, -2.95), (-1.6, 3.7, -2.95), "head"),
         "fleg_R": ((1.13, -1.1, 0.35), (1.13, -4.28, 0.35), "body"), "fleg_L": ((-1.21, -1.1, 0.35), (-1.21, -4.28, 0.35), "body"),
         "bleg_R": ((0.9, -1.1, 3.17), (0.9, -4.28, 3.17), "body"), "bleg_L": ((-0.98, -1.1, 3.17), (-0.98, -4.28, 3.17), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; s = "R" if c[0] > 0 else "L"
    if mx[1] < -1.0 and abs(c[0]) > 0.3: return ("fleg_" if c[2] < 1.3 else "bleg_") + s
    if mn[1] > 2.2 and abs(c[0]) > 0.6 and mx[1] - mn[1] > 1.0 and mn[1] < 2.5: return "ear_" + s
    if mn[1] > 0.5 and mx[2] < -1.3: return "head"
    if mn[2] < -1.9 and -0.7 < mn[1] < 0: return "neck"
    return "body"
LEGS = {}; CUTS = {}
KNEES = {"fleg_R": ("fshin_R", -2.55), "fleg_L": ("fshin_L", -2.55), "bleg_R": ("bshin_R", -2.55), "bleg_L": ("bshin_L", -2.55)}
PACE = {"fleg_L": 0.0, "bleg_L": 0.0, "fleg_R": 0.5, "bleg_R": 0.5}
def walk_sig(g, f, t):
    g.rotate("neck", f, 7 * S(P2 * 2 * t), "pitch"); g.rotate("head", f, -6 * S(P2 * 2 * t - 0.5), "pitch")
    g.rotate("body", f, 4 * S(P2 * t), "roll")
    g.rotate("ear_R", f, -8 * S(P2 * 2 * t - 0.6), "roll"); g.rotate("ear_L", f, 8 * S(P2 * 2 * t - 0.6), "roll")
WALK = dict(N=24, phases=PACE, sig=walk_sig,
            kw=dict(amp=22, fold=(45, 45), stance=0.55, roll=0, sway=3, pitch=1.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
REACH = dict(neck={"pitch": 30}, head={"pitch": -12}, body={"pitch": 4})
IKEYS = [(0, {}), (10, REACH), (40, REACH), (50, {}), (60, dict(neck={"yaw": 14}, head={"yaw": 8})), (76, dict(neck={"yaw": -14}, head={"yaw": -8})),
         (90, {}), (128, {}), (144, {})]
def idle_fx(g, f, t):
    if 12 <= f <= 40: g.rotate("head", f, 4 * math.sin(2 * math.pi * f / 6), "pitch")             # nibbling leaves
    for a, b in ((44, "ear_R"), (52, "ear_L"), (84, "ear_R")):
        if a <= f <= a + 5: g.rotate(b, f, (-1 if b == "ear_R" else 1) * 25 * math.sin(math.pi * (f - a) / 5), "roll")
    u = (f - 98) / 24.0                                                                             # body shake
    if 0 <= u <= 1:
        k = math.sin(math.pi * u); g.rotate("body", f, 6 * k * math.sin(2 * math.pi * 5 * u), "yaw")
        g.rotate("neck", f, -9 * k * math.sin(2 * math.pi * 5 * u - 0.8), "yaw"); g.rotate("ear_R", f, -18 * k * math.sin(2 * math.pi * 5 * u - 1.2), "roll")
        g.rotate("ear_L", f, 18 * k * math.sin(2 * math.pi * 5 * u - 1.2), "roll")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.8, period=48)
