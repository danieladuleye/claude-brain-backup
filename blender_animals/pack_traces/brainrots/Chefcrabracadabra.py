# Chefcrabracadabra = the MAGICIAN CHEF CRAB: white chef coat (buttons) as the body, an orange crab head with a toothy
# grimace and stalk eyes wearing a tall CHEF HAT, small raised claws up top, two big PINCER arms at the sides,
# eight arched crab legs underneath. "Abracadabra": cooks and casts kitchen magic.
# Walk = crab SCUTTLE: alternating tetrapod leg groups (lift + sweep), body sways side to side, small claws click.
# Idle = clack-clack with the small claws, STIRS the pot with the right pincer (circles), then ABRACADABRA:
#        both pincers rise and wave, full magic spin, hat tip at the end like a bow.
BONES = {"root": ((0, -3.5, 0), (0, -2.5, 0), None), "body": ((0, -1.62, 0.1), (0, 0.36, 0.1), "root"),
         "head": ((0, 0.36, 0.1), (0, 1.5, 0.1), "body"), "hat": ((0, 1.51, 0.9), (0, 3.4, 0.9), "head"),
         "uclaw_R": ((0.9, 0.85, -0.3), (1.45, 2.2, -1.2), "head"), "uclaw_L": ((-0.9, 0.85, -0.3), (-1.45, 2.2, -1.2), "head"),
         "arm_R": ((0.8, -0.15, 0.2), (2.0, -0.4, -0.2), "body"), "pincer_R": ((2.0, -0.4, -0.3), (2.6, -0.9, -1.6), "arm_R"),
         "arm_L": ((-0.8, -0.15, 0.2), (-2.0, -0.4, -0.2), "body"), "pincer_L": ((-2.0, -0.4, -0.3), (-2.6, -0.9, -1.6), "arm_L")}
LEGI = {}                                                              # (side, rank 1..4 front->back) -> leg bone
for s, sx in (("R", 1), ("L", -1)):
    for i, cz in enumerate((-1.0, -0.3, 0.5, 1.2)):
        n = "leg_%s%d" % (s, i + 1); BONES[n] = ((sx * 0.75, -1.62, cz), (sx * 1.3, -3.4, cz), "body")
def OWNER(mn, mx):
    cx, cz = (mn[0] + mx[0]) / 2, (mn[2] + mx[2]) / 2; s = "R" if cx > 0 else "L"
    if mx[1] < -1.6:
        return "leg_%s%d" % (s, min(range(4), key=lambda i: abs((-1.0, -0.3, 0.5, 1.2)[i] - cz)) + 1)
    if mn[1] > 1.5: return "hat"
    if abs(cx) > 0.6 and mn[1] > 0.7: return "uclaw_" + s
    if abs(cx) > 2.0 or (abs(cx) > 1.3 and mn[2] < -1.0 and mx[1] < 0.7): return "pincer_" + s
    if abs(cx) > 0.6 and mx[1] < 0.65 and mn[1] < -0.1: return "arm_" + s
    if mn[1] > 0.1: return "head"
    return "body"
LEGS = {}; CUTS = {}
GA = ("leg_R1", "leg_L2", "leg_R3", "leg_L4")
def scuttle(g, f, t):
    for n in GA + ("leg_L1", "leg_R2", "leg_L3", "leg_R4"):
        sx = 1 if "_R" in n else -1; u = (t + (0.0 if n in GA else 0.5)) % 1.0
        if u < 0.5: v = u / 0.5; sweep = -1 + 2 * (0.5 - 0.5 * math.cos(math.pi * v)); up = math.sin(math.pi * v)
        else: v = (u - 0.5) / 0.5; sweep = 1 - 2 * v; up = 0.0
        g.rotate(n, f, sx * 14 * sweep, "yaw"); g.rotate(n, f, -sx * 22 * up, "roll")
def walk_sig(g, f, t):
    scuttle(g, f, t)
    g.move("body", f, (0.12 * S(P2 * 2 * t), 0, 0)); g.rotate("body", f, 3 * S(P2 * 2 * t), "roll")
    for s, k in (("R", 1), ("L", -1)):
        g.rotate("uclaw_" + s, f, -k * 10 * max(0.0, S(P2 * 4 * t + (0 if s == "R" else 1.5))) ** 4, "roll")   # click
        g.rotate("arm_" + s, f, 10 + 5 * S(P2 * 2 * t + k), "pitch")
WALK = dict(N=16, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=0, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
WAVE = dict(arm_R={"roll": -55, "pitch": 30}, arm_L={"roll": 55, "pitch": 30}, pincer_R={"pitch": 30}, pincer_L={"pitch": 30}, head={"pitch": 8})
IKEYS = [(0, {}), (26, {}), (34, dict(arm_R={"pitch": 35, "yaw": 20}, pincer_R={"pitch": -30})), (66, dict(arm_R={"pitch": 35, "yaw": 20}, pincer_R={"pitch": -30})),
         (74, {}), (84, WAVE), (112, WAVE), (120, {}), (126, dict(hat={"pitch": -5}, head={"pitch": -10})), (134, dict(hat={"pitch": -5}, head={"pitch": -10})), (142, {}), (144, {})]
def idle_fx(g, f, t):
    if 4 <= f <= 24:                                                   # clack clack
        c = max(0.0, math.sin(2 * math.pi * f / 5)) ** 3
        g.rotate("uclaw_R", f, -14 * c, "roll"); g.rotate("uclaw_L", f, 14 * c, "roll")
    if 36 <= f <= 66:                                                  # stir the pot: circles
        a = 2 * math.pi * (f - 36) / 10.0
        g.rotate("arm_R", f, 10 * math.sin(a), "yaw"); g.rotate("arm_R", f, 8 * math.cos(a), "roll")
    if 86 <= f <= 112:                                                 # magic wave
        w = 14 * math.sin(2 * math.pi * f / 8); g.rotate("arm_R", f, w, "roll"); g.rotate("arm_L", f, w, "roll")
    u = (f - 92) / 20.0                                                # ABRACADABRA spin
    if 0 <= u <= 1: g.rotate("body", f, 360 * (u * u * (3 - 2 * u)), "yaw")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.8, period=36)
