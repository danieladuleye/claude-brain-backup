# Bonecaambalabu = FROG head (green top, tan jaw, red mouth line, bulging eyes) on a black CAR-TIRE body, standing on
# green frog legs set one in FRONT, one BEHIND (thigh + shin/foot with toes are separate blocks). Creepy, deadpan.
# Walk = the legs run front/back and the TIRE ROLLS like a wheel while the frog head bobs, deadpan.
# Idle = slow creepy head tilt, CROAK (jaw drops, head lifts), the tire fidget-rolls back and forth, a frog HOP.
C = (0.0, -0.35, 0.11)                                    # tire centre
BONES = {"root": ((0, -2.76, 0), (0, -1.76, 0), None), "body": ((0, -1.2, 0.1), (0, 0.9, 0.1), "root"),
         "tire": ((0, -0.35, 0.11), (0, 0.9, 0.11), "body"),
         "head": ((0, 0.75, 0.2), (0, 2.5, 0.2), "body"), "jaw": ((0, 1.35, 0.75), (0, 1.0, -1.2), "head"),
         "leg_F": ((0.02, -1.2, -0.75), (0.02, -1.9, -0.8), "body"), "shin_F": ((0.02, -1.9, -0.8), (0.02, -2.76, -1.1), "leg_F"),
         "leg_B": ((0.02, -1.15, 1.0), (0.02, -1.8, 1.1), "body"), "shin_B": ((0.02, -1.8, 1.1), (0.02, -2.76, 1.3), "leg_B")}
def OWNER(mn, mx):
    cz = (mn[2] + mx[2]) / 2
    if mx[1] < -1.0:
        s = "F" if cz < 0 else "B"
        return ("leg_" if (mn[1] > -2.05 and mx[1] > -1.3) else "shin_") + s
    if mn[1] > 0.6 and mx[1] < 1.41 and mx[0] - mn[0] > 1.5: return "jaw"
    if mn[1] > 0.6: return "head"
    return "tire"
LEGS = {}; CUTS = {}
PH = {"leg_F": 0.0, "leg_B": 0.5}
def walk_sig(g, f, t):
    g.rotate("tire", f, -720.0 * t, "pitch")                       # rolls 2 turns per cycle
    g.rotate("head", f, 3 * S(P2 * 2 * t), "pitch"); g.rotate("head", f, 2 * S(P2 * t), "roll")
    g.rotate("jaw", f, 2 + 2 * S(P2 * 2 * t), "pitch")
WALK = dict(N=20, phases=PH, sig=walk_sig,
            kw=dict(amp=24, fold=(0, 55), stance=0.55, roll=2, sway=2, pitch=1.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
CROAK = dict(head={"pitch": 10}, jaw={"pitch": 24})
IKEYS = [(0, {}), (10, {}), (34, dict(head={"roll": 26, "yaw": -8})), (52, dict(head={"roll": 26, "yaw": -8})), (60, {}),
         (66, CROAK), (72, dict(jaw={"pitch": 3})), (78, CROAK), (86, {}),
         (106, dict(leg_F={"pitch": 20}, shin_F={"pitch": -40}, leg_B={"pitch": -20}, shin_B={"pitch": 40})),   # crouch
         (110, {}), (128, {}), (144, {})]
def idle_fx(g, f, t):
    u = (f - 88) / 16.0                                             # fidget roll: forward a bit, back
    if 0 <= u <= 1: g.rotate("tire", f, 70 * math.sin(2 * math.pi * u), "pitch")
    v = (f - 110) / 14.0                                            # HOP: legs tuck in the air
    if 0 <= v <= 1:
        e = math.sin(math.pi * v)
        g.rotate("leg_F", f, -25 * e, "pitch"); g.rotate("shin_F", f, 45 * e, "pitch")
        g.rotate("leg_B", f, 25 * e, "pitch"); g.rotate("shin_B", f, -45 * e, "pitch"); g.rotate("jaw", f, 10 * e, "pitch")
def idle_lift(t):
    v = (t * 144 - 110) / 14.0
    return 1.1 * math.sin(math.pi * v) if 0 <= v <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=0.8, period=48)
