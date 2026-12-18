# Glorbofruttodrillo = the WATERMELON CROCODILE: a fat striped watermelon barrel for a body, a long croc snout poking
# out the front (upper jaw, lower jaw, rows of white teeth, bulging eyes), four stubby legs with white claws.
# Walk = croc HIGH-WALK: diagonal pairs, body snakes side to side (lateral wave), snout swings the other way, lazy jaw.
# Idle = BASKS with the jaw gaping wide open (crocodile gape), SNAPS at a fly (fast double snap), then a full
#        DEATH ROLL - the round melon body rolls 360 over and back on its feet.
BONES = {"root": ((0, -2.58, 1.7), (0, -1.58, 1.7), None), "body": ((0, 0.53, 1.8), (0, 0.53, -0.5), "root"),
         "head": ((0, 0.5, -0.6), (0, 0.9, -4.2), "body"), "jaw": ((0, 0.45, -1.5), (0, 0.0, -4.1), "head"),
         "fleg_R": ((1.06, -0.9, 0.44), (1.06, -2.58, 0.44), "body"), "fleg_L": ((-1.16, -0.9, 0.44), (-1.16, -2.58, 0.44), "body"),
         "bleg_R": ((1.0, -0.9, 2.93), (1.0, -2.58, 2.93), "body"), "bleg_L": ((-1.11, -0.9, 2.93), (-1.11, -2.58, 2.93), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; s = "R" if c[0] > 0 else "L"
    if mx[1] < -0.8: return ("fleg_" if c[2] < 1.6 else "bleg_") + s
    if mx[2] < -1.4 and mx[1] < 0.5: return "jaw"                    # lower jaw + lower teeth
    if mx[2] < -1.4 and c[1] < 0.37: return "jaw"
    if mx[2] < 0.0 and mn[1] > -0.45: return "head"
    return "body"
LEGS = {}; CUTS = {}
TROT = {"fleg_L": 0.0, "bleg_R": 0.0, "fleg_R": 0.5, "bleg_L": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, TROT, 0.55, 0.3)
    g.rotate("body", f, 7 * S(P2 * t), "yaw"); g.rotate("head", f, -10 * S(P2 * t - 0.4), "yaw")
    g.rotate("jaw", f, 3 + 3 * S(P2 * 2 * t), "pitch")
WALK = dict(N=20, phases=TROT, sig=walk_sig,
            kw=dict(amp=26, fold=(0, 0), stance=0.55, roll=4, sway=2, pitch=0.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
GAPE = dict(head={"pitch": 12}, jaw={"pitch": 30})
IKEYS = [(0, {}), (10, GAPE), (40, GAPE), (48, {}), (56, dict(head={"pitch": 10, "yaw": 14})), (58, dict(head={"yaw": 14})),
         (61, dict(head={"pitch": 10, "yaw": 14})), (63, dict(head={"yaw": 14})), (72, {}), (144, {})]
def idle_fx(g, f, t):
    for a in (56, 61):                                                   # snap snap at the fly
        if a <= f <= a + 3: g.rotate("jaw", f, 34 * math.sin(math.pi * (f - a) / 3) ** 0.5 if f < a + 3 else 0, "pitch")
    u = (f - 90) / 30.0                                                  # DEATH ROLL
    if 0 <= u <= 1:
        e = u * u * (3 - 2 * u); g.rotate("body", f, 360 * e, "roll")
        g.rotate("head", f, 8 * math.sin(math.pi * u), "pitch")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.6, period=48)
