# Ballerinolololo = a latte TAKEAWAY CUP ballerino: cup body (face on the cup), lid + bent straw on top, white tutu,
# chunky bent arms with fists, thin legs, white ballet shoes. Proud, show-off, sings "lololo".
# Walk = high-knee ballet prance on the toes, arms held in second and pulsing, straw sways, cup bobs proudly.
# Idle = arabesque (leg back, lean, arms long) -> entrechat (jump with scissor-beating legs) x2 -> deep bow, straw droops.
BONES = {"root": ((0, -3.79, 0), (0, -2.79, 0), None), "body": ((0, -1.6, 0), (0, 1.8, 0), "root"),
         "straw": ((0.1, 1.9, 0), (0.1, 3.7, 0), "body"),
         "arm_R": ((1.2, 0.1, -0.05), (1.9, -0.35, -0.05), "body"), "farm_R": ((1.9, -0.35, -0.05), (2.3, -1.8, -0.05), "arm_R"),
         "arm_L": ((-1.2, 0.1, -0.05), (-1.9, -0.35, -0.05), "body"), "farm_L": ((-1.9, -0.35, -0.05), (-2.3, -1.8, -0.05), "arm_L"),
         "leg_R": ((0.45, -1.47, -0.13), (0.45, -3.79, -0.13), "body"), "leg_L": ((-0.45, -1.47, -0.13), (-0.45, -3.79, -0.13), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2
    if mn[1] > 1.6 and mx[1] > 3.0: return "straw"
    if mn[1] > 3.1: return "straw"
    if abs(cx) > 1.3 and mn[1] > -0.4: return "arm_R" if cx > 0 else "arm_L"           # upper arm
    if abs(cx) > 1.5: return "farm_R" if cx > 0 else "farm_L"                          # forearm pieces + fist
    if mx[1] < -1.4 and abs(cx) < 1.0 and mx[0] - mn[0] < 1.5: return "leg_R" if cx > 0 else "leg_L"
    return "body"
LEGS = {"leg_L": ("shin_L", "front"), "leg_R": ("shin_R", "front")}
CUTS = {"fleg": -2.55, "bleg": -2.55}
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.5, 0.25)
    for s_, a_, fa in ((-1, "arm_R", "farm_R"), (1, "arm_L", "farm_L")):
        g.rotate(a_, f, s_ * (38 + 5 * S(P2 * 2 * t)), "roll"); g.rotate(fa, f, s_ * (30 - 6 * S(P2 * 2 * (t - 0.1))), "roll")
    g.rotate("straw", f, 6 * S(P2 * (t - 0.15)), "roll"); g.rotate("straw", f, 3 * S(P2 * 2 * (t - 0.1)), "pitch")
    g.rotate("body", f, -3, "pitch")                                 # chest proud
WALK = dict(N=20, phases=PH, sig=walk_sig,
            kw=dict(amp=20, fold=(0, 85), stance=0.5, roll=4, sway=4, pitch=1.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
def arms(r, fr, p=0.0, pl=None):
    pl = p if pl is None else pl
    return {"arm_R": {"roll": -r, "pitch": p}, "arm_L": {"roll": r, "pitch": pl}, "farm_R": {"roll": -fr}, "farm_L": {"roll": fr}}
ARAB = dict(arms(30, 10, 60, -40), leg_L={"pitch": -70}, shin_L={"pitch": 10}, body={"pitch": -16}, straw={"pitch": -6})
IKEYS = [(0, {}), (10, {}), (24, ARAB), (44, ARAB), (54, dict(arms(70, 40))),
         (60, dict(arms(80, 60))), (92, dict(arms(80, 60))),                               # arms up-ish for the entrechats
         (100, {}), (110, dict(arms(10, 20, 50, 50), body={"pitch": -32}, leg_R={"pitch": 18}, straw={"pitch": -14})),   # bow
         (126, dict(arms(10, 20, 50, 50), body={"pitch": -32}, leg_R={"pitch": 18}, straw={"pitch": -18})), (140, {}), (144, {})]
def jumps(f):
    for a in (62, 78):
        u = (f - a) / 12.0
        if 0 <= u <= 1: return u
    return None
def idle_fx(g, f, t):
    u = jumps(f)
    if u is not None:
        beat = 14 * math.sin(4 * math.pi * u)                        # legs beat (scissor) in the air
        g.rotate("leg_R", f, beat, "pitch"); g.rotate("leg_L", f, -beat, "pitch")
        g.rotate("straw", f, -8 * math.sin(math.pi * u), "pitch")
def idle_lift(t):
    u = jumps(t * 144)
    return 0.9 * math.sin(math.pi * u) if u is not None else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=0.8, period=48)
