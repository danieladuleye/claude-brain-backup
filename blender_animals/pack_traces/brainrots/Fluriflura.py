# Fluriflura = the COOL CROW: black bird with gold-rimmed aviator SUNGLASSES, a big orange hooked beak, a spiky black
# crest, a biscuit-coloured chest patch, long flat wings, orange legs with toes.
# Walk = pigeon-style STRUT: head HOLD-AND-THRUST (head stays put then snaps forward each step), wings folded at the
#        sides with a little flutter, crest bounces.
# Idle = folded-wing stance, CAW (beak wide, head up), preens under the wing, then spreads and gives three big FLAPS
#        that lift it into a hop, refolds, cool head nod.
BONES = {"root": ((0, -3.85, 0.1), (0, -2.85, 0.1), None), "body": ((0, -1.3, 0.2), (0, 1.2, 0.2), "root"),
         "head": ((0, 1.2, 0.1), (0, 3.0, 0.1), "body"), "jaw": ((0, 1.3, -0.4), (0, 0.9, -1.6), "head"),
         "wing_R": ((1.05, 0.5, 0.17), (4.5, 0.5, 0.17), "body"), "wing_L": ((-1.05, 0.5, 0.17), (-4.5, 0.5, 0.17), "body"),
         "leg_R": ((0.78, -1.3, 0.26), (0.78, -3.85, 0.26), "body"), "leg_L": ((-0.78, -1.3, 0.26), (-0.78, -3.85, 0.26), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if abs(cx) > 1.5: return "wing_" + s
    if mx[1] < -1.25: return "leg_" + s
    if mn[2] < -1.0 and mx[1] < 1.5: return "jaw"
    if mn[1] > 0.8: return "head"
    return "body"
LEGS = {}; CUTS = {}
FOLD = 72
def wings(g, f, fold, flap=0.0):
    g.rotate("wing_R", f, fold - flap, "roll"); g.rotate("wing_L", f, -(fold - flap), "roll")
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.35)
    u = (2 * t) % 1.0                                                   # hold then thrust, twice per cycle
    z = -0.35 + 0.7 * (u / 0.25 if u < 0.25 else 1.0) if u < 0.25 else 0.35 - 0.7 * (u - 0.25) / 0.75
    g.move("head", f, (0, z, 0))
    wings(g, f, FOLD, 6 * max(0.0, S(P2 * 2 * t)))
    g.rotate("body", f, 4 * S(P2 * t), "yaw")
WALK = dict(N=20, phases=PH, sig=walk_sig,
            kw=dict(amp=24, fold=(0, 0), stance=0.55, roll=4, sway=3, pitch=1.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
CAW = dict(head={"pitch": 18}, jaw={"pitch": 30}, body={"pitch": 4})
PREEN = dict(head={"yaw": -50, "pitch": -18, "roll": 8}, body={"roll": -6})
IKEYS = [(0, {}), (12, {}), (18, CAW), (22, dict(head={"pitch": 10}, jaw={"pitch": 4})), (26, CAW), (34, {}),
         (44, PREEN), (60, PREEN), (68, {}), (112, {}), (118, dict(head={"pitch": -10})), (124, {}), (130, dict(head={"pitch": -10})), (136, {}), (144, {})]
def idle_fx(g, f, t):
    u = (f - 72) / 34.0
    if 0 <= u <= 1:
        spread = math.sin(math.pi * min(1.0, u * 1.6)) if u < 0.62 else math.sin(math.pi * u)
        wings(g, f, FOLD * (1 - spread), spread * 35 * math.sin(2 * math.pi * 3 * u - 0.6))
        g.rotate("leg_R", f, 15 * spread, "pitch"); g.rotate("leg_L", f, 15 * spread, "pitch")
    else:
        wings(g, f, FOLD)
    if 46 <= f <= 60: g.rotate("head", f, 6 * math.sin(2 * math.pi * f / 3), "pitch")      # preen nibble
def idle_lift(t):
    u = (t * 144 - 78) / 24.0
    return 1.2 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=0.8, period=36)
