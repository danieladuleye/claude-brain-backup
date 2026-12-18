# Frigocamelo = the FRIDGE CAMEL: a tall white FRIDGE (door with handles on the left, hinge on the right) with a brown
# camel's long neck and head poking out of the front (ears, square eyes, long muzzle), two camel legs with toes at the back.
# Walk = camel PACE on two legs: the fridge rocks side to side, the long neck bobs forward/back (camel head thrust),
#        muzzle chews, the door rattles a little on its hinge.
# Idle = CHEWS the cud (muzzle grinds side to side), ear flicks, a cold "BRRR" shiver (door rattles), then the camel
#        SPIT: head rears back, thrusts forward with the muzzle up.
BONES = {"root": ((0, -3.68, 1.9), (0, -2.68, 1.9), None), "body": ((0, -0.9, 1.9), (0, 2.8, 1.9), "root"),
         "door": ((1.3, 0.4, 0.57), (1.3, 2.4, 0.57), "body"),
         "neck": ((0, -0.2, 0.4), (0, 1.9, -0.9), "body"), "head": ((0, 1.9, -0.9), (0, 2.2, -2.9), "neck"),
         "muzzle": ((0, 1.75, -1.9), (0, 1.75, -3.1), "head"),
         "ear_R": ((0.7, 2.75, -0.95), (1.1, 3.6, -0.95), "head"), "ear_L": ((-0.7, 2.75, -0.95), (-1.1, 3.6, -0.95), "head"),
         "leg_R": ((0.6, -0.95, 2.1), (0.6, -3.68, 2.1), "body"), "leg_L": ((-0.6, -0.95, 2.1), (-0.6, -3.68, 2.1), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if mx[1] < -0.9: return "leg_" + s
    if mn[1] > 2.6 and abs(cx) > 0.6: return "ear_" + s
    if mn[2] < -2.9: return "muzzle"
    if abs(cx) > 0.9 and mx[2] < 0.7: return "door"                    # handles
    if mx[2] < 0.7 and mn[2] > 0.4 and mx[0] - mn[0] > 2.0: return "door"
    if mn[1] > 1.0 and mx[2] < 0: return "head"
    if mn[2] < -1.0: return "neck"
    return "body"
LEGS = {}; CUTS = {}
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.32)
    g.rotate("body", f, -6 * S(P2 * t), "roll")
    g.rotate("neck", f, 8 * S(P2 * 2 * t), "pitch"); g.rotate("head", f, -8 * S(P2 * 2 * t - 0.4), "pitch")
    g.rotate("muzzle", f, 4 * S(P2 * 3 * t), "yaw")
    g.rotate("door", f, -3 * max(0.0, S(P2 * 2 * t + 1.0)), "yaw")
    g.rotate("ear_R", f, -6 * S(P2 * 2 * t), "roll"); g.rotate("ear_L", f, 6 * S(P2 * 2 * t), "roll")
WALK = dict(N=24, phases=PH, sig=walk_sig,
            kw=dict(amp=24, fold=(0, 0), stance=0.55, roll=0, sway=3, pitch=1.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
REAR = dict(neck={"pitch": 18}, head={"pitch": 14}, muzzle={"pitch": 6})
SPIT = dict(neck={"pitch": -22}, head={"pitch": 10}, muzzle={"pitch": 12})
IKEYS = [(0, {}), (40, {}), (50, dict(head={"yaw": 18})), (58, dict(head={"yaw": 18})), (66, {}), (96, {}),
         (104, REAR), (110, REAR), (113, SPIT), (124, SPIT), (134, {}), (144, {})]
def idle_fx(g, f, t):
    if f <= 40: g.rotate("muzzle", f, 7 * math.sin(2 * math.pi * f / 8), "yaw")              # chewing the cud
    for a, b in ((44, "ear_R"), (60, "ear_L")):
        if a <= f <= a + 5: g.rotate(b, f, (-1 if b == "ear_R" else 1) * 20 * math.sin(math.pi * (f - a) / 5), "roll")
    if 70 <= f <= 92:                                                                         # BRRR cold shiver
        k = math.sin(math.pi * (f - 70) / 22)
        g.rotate("body", f, 2.5 * k * math.sin(2 * math.pi * f / 2.2), "roll"); g.rotate("door", f, -6 * k * abs(math.sin(2 * math.pi * f / 3)), "yaw")
    if 124 <= f <= 144: g.rotate("muzzle", f, 6 * math.sin(2 * math.pi * f / 8), "yaw")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.8, period=48)
