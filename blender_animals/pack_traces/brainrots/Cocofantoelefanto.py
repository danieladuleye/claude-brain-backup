# Cocofantoelefanto = the COCONUT ELEPHANT: a huge brown coconut-shell body, a grey elephant head on the front with big
# flappy ears, square eyes, tusks and a long trunk, four short grey legs with toenails, a little trunk-like tail behind.
# Walk = heavy elephant AMBLE (lateral sequence), coconut sways, trunk swings like a pendulum with a lag, ears flap
#        slowly, tail swishes.
# Idle = ear-fan flapping, sniffs the ground with the trunk, then rears the trunk up for a big TRUMPET (head up, ears
#        spread, front foot stomp), settles with a swish.
BONES = {"root": ((0, -2.61, 0.7), (0, -1.61, 0.7), None), "body": ((0, -0.9, 0.7), (0, 2.5, 0.7), "root"),
         "head": ((0, 0.6, -1.3), (0, 0.6, -3.2), "body"),
         "trunk": ((0, 1.2, -3.5), (0, -0.1, -3.8), "head"),          "ear_R": ((1.0, 1.0, -1.4), (2.5, 1.0, -1.4), "head"), "ear_L": ((-1.0, 1.0, -1.4), (-2.5, 1.0, -1.4), "head"),
         "tail": ((0, 1.6, 3.2), (0, -0.8, 4.3), "body"),
         "fleg_R": ((1.05, -0.95, -0.45), (1.05, -2.61, -0.45), "body"), "fleg_L": ((-1.1, -0.95, -0.45), (-1.1, -2.61, -0.45), "body"),
         "bleg_R": ((1.0, -0.95, 2.0), (1.0, -2.61, 2.0), "body"), "bleg_L": ((-1.05, -0.95, 2.0), (-1.05, -2.61, 2.0), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; s = "R" if c[0] > 0 else "L"
    if mx[1] < -0.85: return ("fleg_" if c[2] < 0.6 else "bleg_") + s
    if c[2] > 2.6 and abs(c[0]) < 0.6: return "tail"
    if abs(c[0]) > 0.9 and mn[1] < 0 and mx[1] > 2.0: return "ear_" + s
    if mn[2] < -4.0 and abs(c[0]) < 0.5: return "trunk"
    if mx[2] < -1.0 or mn[2] < -2.0: return "head"
    return "body"
LEGS = {}; CUTS = {}
def POST_RIG(ob, rig):
    add_joint(ob, rig, "trunk", "trunk2", -0.1)                       # bendy trunk: one island, real mid joint
LS = {"bleg_L": 0.0, "fleg_L": 0.25, "bleg_R": 0.5, "fleg_R": 0.75}
def walk_sig(g, f, t):
    lift_legs(g, f, t, LS, 0.6, 0.22)
    g.rotate("trunk", f, 10 * S(P2 * t - 0.8), "yaw"); g.rotate("trunk2", f, 12 * S(P2 * t - 1.4), "yaw")
    g.rotate("trunk", f, 4 * S(P2 * 2 * t), "pitch")
    g.rotate("ear_R", f, -(4 + 7 * S(P2 * t)), "yaw"); g.rotate("ear_L", f, 4 + 7 * S(P2 * t + 0.5), "yaw")
    g.rotate("tail", f, 18 * S(P2 * t - 1.0), "yaw"); g.rotate("head", f, 3 * S(P2 * 2 * (t - 0.1)), "pitch")
WALK = dict(N=32, phases=LS, sig=walk_sig,
            kw=dict(amp=20, fold=(0, 0), stance=0.6, roll=3, sway=3, pitch=1.2, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
SNIFF = dict(head={"pitch": -10}, trunk={"pitch": 18}, trunk2={"pitch": 12})
TRUMPET = dict(head={"pitch": 16}, trunk={"pitch": -75}, trunk2={"pitch": -60}, ear_R={"yaw": -30}, ear_L={"yaw": 30},
               fleg_R={"pitch": 35}, body={"pitch": 5})
IKEYS = [(0, {}), (30, {}), (40, SNIFF), (52, dict(head={"pitch": -10, "yaw": 10}, trunk={"pitch": 18, "yaw": -12}, trunk2={"pitch": 12})),
         (62, SNIFF), (70, {}), (80, TRUMPET), (100, TRUMPET), (104, dict(fleg_R={"pitch": -4}, head={"pitch": 4})), (112, {}), (144, {})]
def idle_fx(g, f, t):
    if 4 <= f <= 30:                                                   # ear fan
        w = 16 * math.sin(2 * math.pi * (f - 4) / 13); g.rotate("ear_R", f, -abs(w), "yaw"); g.rotate("ear_L", f, abs(w), "yaw")
    if 82 <= f <= 100: g.rotate("trunk2", f, 6 * math.sin(2 * math.pi * f / 3), "pitch")      # trumpet blast quiver
    g.rotate("tail", f, 10 * S(P2 * f / 36), "yaw")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.4, period=48)
