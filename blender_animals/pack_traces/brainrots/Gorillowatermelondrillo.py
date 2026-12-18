# Gorillowatermelondrillo = the WATERMELON GORILLA: a black gorilla (grey face, brow, muzzle, round ears) wearing a
# watermelon-rind shell around its torso, huge long arms with grey knuckled fists, short legs with grey feet.
# Walk = heavy gorilla SWAGGER: big shoulder roll, long arms swing wide with bent elbows, head low and forward.
# Idle = the classic CHEST BEAT (fists alternating on the melon chest, head up), a grunt, then a two-fist GROUND
#        POUND (crouch + slam), glances around.
BONES = {"root": ((0, -3.82, 0), (0, -2.82, 0), None), "body": ((0, -1.3, 0), (0, 1.4, 0), "root"),
         "head": ((0, 1.4, -0.2), (0, 3.8, -0.2), "body"),
         "arm_R": ((2.57, 1.2, 0), (2.7, -2.9, -0.2), "body"), "arm_L": ((-2.57, 1.2, 0), (-2.7, -2.9, -0.2), "body"),
         "leg_R": ((0.8, -1.3, 0.3), (0.8, -3.82, 0.3), "body"), "leg_L": ((-0.8, -1.3, 0.3), (-0.8, -3.82, 0.3), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if abs(cx) > 1.9: return "arm_" + s
    if mx[1] < -1.2: return "leg_" + s
    if mn[1] > 0.95: return "head"
    return "body"
LEGS = {}; CUTS = {}
def POST_RIG(ob, rig):
    add_joint(ob, rig, "arm_R", "farm_R", -0.45); add_joint(ob, rig, "arm_L", "farm_L", -0.45)
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.3)
    w = S(P2 * (t - 0.05))
    g.rotate("arm_R", f, 22 * w, "pitch"); g.rotate("arm_L", f, -22 * w, "pitch")
    g.rotate("farm_R", f, 15 + 10 * w, "pitch"); g.rotate("farm_L", f, 15 - 10 * w, "pitch")
    g.rotate("body", f, 7 * S(P2 * t), "yaw"); g.rotate("body", f, 5 * S(P2 * t), "roll"); g.rotate("body", f, -6, "pitch")
    g.rotate("head", f, 8 - 4 * S(P2 * 2 * t), "pitch")
WALK = dict(N=24, phases=PH, sig=walk_sig,
            kw=dict(amp=24, fold=(0, 0), stance=0.55, roll=0, sway=3, pitch=1.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
def beat(side_up):                      # one fist on the chest, the other pulled back
    up, dn = ("R", "L") if side_up == "R" else ("L", "R")
    sg = 1 if up == "R" else -1
    return {"arm_" + up: {"pitch": 40, "roll": -20 * sg}, "farm_" + up: {"pitch": 95, "yaw": 60 * sg},   # solved numerically: fist on the chest front
            "arm_" + dn: {"pitch": 14, "roll": -10 * sg}, "farm_" + dn: {"pitch": 30}, "head": {"pitch": 12}, "body": {"pitch": 4}}
POUND_UP = dict(arm_R={"pitch": 150, "roll": -10}, arm_L={"pitch": 150, "roll": 10}, farm_R={"pitch": 20}, farm_L={"pitch": 20}, body={"pitch": 6}, head={"pitch": 10})
POUND = dict(arm_R={"pitch": 40}, arm_L={"pitch": 40}, body={"pitch": -22}, head={"pitch": -8},
             leg_R={"pitch": 25}, leg_L={"pitch": 25})
IKEYS = [(0, {}), (14, beat("R")), (18, beat("L")), (22, beat("R")), (26, beat("L")), (30, beat("R")), (34, beat("L")),
         (38, beat("R")), (42, beat("L")), (50, {}), (56, dict(head={"pitch": -8})), (62, {}),
         (76, POUND_UP), (84, POUND_UP), (88, POUND), (100, POUND), (112, {}), (122, dict(head={"yaw": 25})), (132, dict(head={"yaw": -20})), (144, {})]
IDLE = dict(N=144, keys=IKEYS, extra=None, breathe=0.8, period=48)
