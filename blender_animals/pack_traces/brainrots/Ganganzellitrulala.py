# Ganganzellitrulala = the GENTLEMAN GIRAFFE-ORANGE: a giraffe head (spots, ossicone ears, curly black MUSTACHE) wearing
# an orange straw hat with a band, on a short neck, a big ORANGE-SLICE body (segments on the front), long jointed arms,
# jointed legs in sandals. A dapper Italian gentleman.
# Walk = dapper STROLL: upright, slight swagger, elbows swinging, head nods politely, hat steady.
# Idle = HAT TIP greeting (hand to brim, hat tilts, little bow), hand-on-heart (gentleman), giraffe NECK STRETCH (head rises
#        to peek around), ear flicks.
BONES = {"root": ((0, -4.45, 0.3), (0, -3.45, 0.3), None), "body": ((0, -1.9, 0.3), (0, 1.25, 0.3), "root"),
         "neck": ((0, 1.2, 0.3), (0, 2.1, 0.3), "body"), "head": ((0, 2.1, 0.2), (0, 3.7, 0.2), "neck"),
         "hat": ((0, 3.7, 0.2), (0, 4.4, 0.2), "head"),
         "ear_R": ((0.5, 3.6, -0.05), (1.3, 3.9, -0.05), "head"), "ear_L": ((-0.5, 3.6, -0.05), (-1.4, 3.9, -0.05), "head"),
         "arm_R": ((2.1, 0.6, 0.3), (2.4, -2.9, 0.35), "body"), "arm_L": ((-2.1, 0.6, 0.3), (-2.4, -2.9, 0.35), "body"),
         "leg_R": ((0.97, -1.9, 0.3), (0.97, -4.45, 0.3), "body"), "leg_L": ((-0.97, -1.9, 0.3), (-0.97, -4.45, 0.3), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if mn[1] > 3.0 and abs(cx) > 0.8: return "ear_" + s
    if mn[1] > 3.66: return "hat"
    if mn[1] > 2.0: return "head"
    if mn[1] > 1.1 and mx[1] < 2.4 and abs(cx) < 0.5: return "neck"
    if abs(cx) > 1.5: return "arm_" + s
    if mx[1] < -1.8: return "leg_" + s
    return "body"
LEGS = {}; CUTS = {}
KNEES = {"leg_R": ("shin_R", -3.15), "leg_L": ("shin_L", -3.15)}
def POST_RIG(ob, rig):
    add_joint(ob, rig, "arm_R", "farm_R", -0.95); add_joint(ob, rig, "arm_L", "farm_L", -0.95)
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    w = S(P2 * (t - 0.04))
    g.rotate("arm_R", f, 16 * w, "pitch"); g.rotate("arm_L", f, -16 * w, "pitch")
    g.rotate("farm_R", f, 12 + 10 * w, "pitch"); g.rotate("farm_L", f, 12 - 10 * w, "pitch")
    g.rotate("body", f, 4 * S(P2 * t), "yaw"); g.rotate("head", f, 4 * S(P2 * 2 * (t - 0.1)), "pitch")
    g.rotate("ear_R", f, -5 * S(P2 * 2 * t), "roll"); g.rotate("ear_L", f, 5 * S(P2 * 2 * t), "roll")
WALK = dict(N=24, phases=PH, sig=walk_sig,
            kw=dict(amp=22, fold=(0, 45), stance=0.55, roll=3, sway=2.5, pitch=1.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
TIP = dict(arm_R={"pitch": 118, "roll": -26}, farm_R={"pitch": 58}, hat={"pitch": -10, "roll": 4},
           head={"pitch": -12}, neck={"pitch": -6}, body={"pitch": -8})
TWIRL = dict(arm_L={"pitch": 70, "roll": 30, "yaw": -30}, farm_L={"pitch": 62, "yaw": -30}, head={"roll": 8, "yaw": 10})
STRETCH = dict(head={"pitch": 6, "yaw": -22}, neck={"pitch": -4})
IKEYS = [(0, {}), (8, {}), (20, TIP), (34, TIP), (44, {}), (54, TWIRL), (78, TWIRL), (88, {}), (98, STRETCH), (118, STRETCH), (128, {}), (144, {})]
def idle_fx(g, f, t):
    if 56 <= f <= 78: g.rotate("farm_L", f, 12 * math.sin(2 * math.pi * f / 5), "yaw")       # twirl twirl
    u = (f - 90) / 38.0                                                                         # neck stretch
    if 0 <= u <= 1: g.move("head", f, (0, 0, 0.32 * math.sin(math.pi * u)))
    for a, b in ((100, "ear_R"), (112, "ear_L")):
        if a <= f <= a + 5: g.rotate(b, f, (-1 if b == "ear_R" else 1) * 22 * math.sin(math.pi * (f - a) / 5), "roll")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.8, period=48)
