# Bambinicrostini = a FAWN whose body is a CROISSANT (seven baked crescent segments with sugar spots), fawn legs with
# dark hooves, long fawn head on a neck, open mouth (jaw piece), big fluffy ears. Young, wobbly, sweet.
# Walk = springy lateral-sequence fawn walk, head bobs on the neck, ears flop, the croissant tip wiggles like a tail.
# Idle = wobbly knees, sniffs the ground, BLEATS (jaw opens), ear flicks, looks around, a happy PRONK (four-leg hop).
BONES = {"root": ((0, -3.73, 0.8), (0, -2.73, 0.8), None), "body": ((0, -0.8, 3.5), (0, -0.8, -1.6), "root"),
         "neck": ((0, 0.0, -1.0), (0, 1.3, -2.0), "body"), "head": ((0, 1.3, -1.4), (0, 1.3, -4.1), "neck"),
         "jaw": ((0, 1.0, -2.6), (0, 0.8, -4.0), "head"),
         "ear_R": ((0.7, 2.3, -1.4), (1.3, 3.6, -1.4), "head"), "ear_L": ((-0.7, 2.3, -1.4), (-1.3, 3.6, -1.4), "head"),
         "tail": ((0, -0.8, 2.9), (0, -2.4, 4.1), "body"),
         "fleg_R": ((0.72, -0.8, -0.48), (0.72, -3.73, -0.48), "body"), "fleg_L": ((-0.73, -0.8, -0.48), (-0.73, -3.73, -0.48), "body"),
         "bleg_R": ((0.72, -0.8, 2.18), (0.72, -3.73, 2.18), "body"), "bleg_L": ((-0.73, -0.8, 2.18), (-0.73, -3.73, 2.18), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; side = "R" if c[0] > 0 else "L"
    if abs(c[0]) > 0.3 and mn[1] < -3.0: return ("fleg_" if c[2] < 0.6 else "bleg_") + side
    if mn[1] > 2.2 and abs(c[0]) > 0.5: return "ear_" + side
    if mx[1] < 1.2 and mn[2] < -3.5: return "jaw"
    if mn[1] > 1.5 and abs(c[0]) > 0.85: return "head"                 # eyes on the head sides
    if mn[2] < -3.8 or (mn[1] > 0.7 and mn[2] < -3.5): return "head"
    if mn[1] > 0.7 and mx[2] < -0.9 and mn[2] < -4: return "head"
    if mn[0] > -0.5 and mx[0] < 0.55 and mx[2] < -0.2: return "neck"
    if mn[2] > 2.9: return "tail"                                          # croissant tip
    return "body"
# the leg blocks run down THROUGH the hooves, so level paws would grab the whole leg: FK knees instead (hoof rides the shin)
LEGS = {}; CUTS = {}
KNEES = {"fleg_L": ("fshin_L", -2.3), "fleg_R": ("fshin_R", -2.3), "bleg_L": ("bshin_L", -2.3), "bleg_R": ("bshin_R", -2.3)}
LS = {"bleg_L": 0.0, "fleg_L": 0.25, "bleg_R": 0.5, "fleg_R": 0.75}
def walk_sig(g, f, t):
    g.rotate("ear_R", f, -6 - 8 * max(0.0, S(P2 * 2 * (t - 0.1))), "roll"); g.rotate("ear_L", f, 6 + 8 * max(0.0, S(P2 * 2 * (t - 0.14))), "roll")
    g.rotate("tail", f, 4 * S(P2 * 2 * (t - 0.2)), "yaw")
    g.rotate("jaw", f, 3 + 2 * S(P2 * 2 * t), "pitch")
WALK = dict(N=24, phases=LS, sig=walk_sig,
            kw=dict(amp=20, fold=(55, 50), stance=0.6, roll=2.5, sway=2, pitch=1.5, neck=(5, 0.06), head=(4, 0.12), tail=(0, 0, 0.2), ears=0))
SNIFF = dict(neck={"pitch": -35}, head={"pitch": -15}, fleg_L={"pitch": 6}, fleg_R={"pitch": 6})
IKEYS = [(0, {}), (10, {}), (24, SNIFF), (40, SNIFF), (50, {}),
         (56, dict(neck={"pitch": 12}, head={"pitch": 10}, jaw={"pitch": 26})),          # BLEAT
         (66, dict(neck={"pitch": 12}, head={"pitch": 10}, jaw={"pitch": 26})), (72, dict(jaw={"pitch": 0})),
         (84, dict(neck={"yaw": 25}, head={"yaw": 12, "roll": -8})), (96, dict(neck={"yaw": 25}, head={"yaw": 12, "roll": -8})),
         (104, {}), (144, {})]
def idle_fx(g, f, t):
    w = 2.0 * S(P2 * f / 9) if 4 <= f <= 22 else 0.0                     # wobbly fawn knees
    for b in ("fshin_L", "fshin_R"): g.rotate(b, f, w, "pitch")
    for a, b_, s in ((30, 33, 1), (88, 91, -1), (126, 129, 1)):           # ear flicks
        if a <= f <= b_: g.rotate("ear_R" if s > 0 else "ear_L", f, s * -20, "roll")
    u = (f - 112) / 12.0                                                    # PRONK
    if 0 <= u <= 1:
        e = math.sin(math.pi * u)
        for leg in ("fshin_L", "fshin_R", "bshin_L", "bshin_R"): g.rotate(leg, f, (-28 if leg[0] == "f" else 28) * e, "pitch")
        g.rotate("tail", f, 10 * e, "pitch"); g.rotate("ear_R", f, -14 * e, "roll"); g.rotate("ear_L", f, 14 * e, "roll")
def idle_lift(t):
    u = (t * 144 - 112) / 12.0
    return 0.8 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=1.0, period=48)
