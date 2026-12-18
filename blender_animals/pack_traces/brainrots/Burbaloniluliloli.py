# Burbaloniluliloli = a CAPYBARA living in a COCONUT: big brown coconut-shell body, the capybara head (snout, whiskers,
# little ears, eyes) poking out of the white coconut-flesh front, four stubby feet with toes, a tail at the back.
# Capybara = the chillest animal alive.
# Walk = little trot (diagonal pairs), feet lift, the coconut rocks, head bobs, tail wags.
# Idle = slow chill look around, then a shy HIDE into the coconut (head slides back in), slow peek out, chews, tail wag.
BONES = {"root": ((0, -2.48, 0.3), (0, -1.48, 0.3), None), "body": ((0, -1.4, 0.3), (0, 2.4, 0.3), "root"),
         "head": ((0, 0.2, -1.6), (0, 0.2, -3.6), "body"), "tail": ((0, 0.9, 2.3), (0, -0.7, 3.6), "body"),
         "fleg_R": ((0.98, -0.9, -1.0), (0.98, -2.48, -1.0), "body"), "fleg_L": ((-1.05, -0.9, -1.0), (-1.05, -2.48, -1.0), "body"),
         "bleg_R": ((0.94, -0.9, 1.4), (0.94, -2.48, 1.4), "body"), "bleg_L": ((-1.0, -0.9, 1.4), (-1.0, -2.48, 1.4), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; s = "R" if c[0] > 0 else "L"
    if mx[1] < -0.7 and abs(c[0]) > 0.3 and c[2] > -2.2: return ("fleg_" if c[2] < 0 else "bleg_") + s
    if c[2] > 2.0 and abs(c[0]) < 0.6: return "tail"
    if mx[2] < -1.2 and (mx[0] - mn[0]) < 2.5: return "head"
    return "body"
LEGS = {}; CUTS = {}
TROT = {"fleg_L": 0.0, "bleg_R": 0.0, "fleg_R": 0.5, "bleg_L": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, TROT, 0.55, 0.28)
    g.rotate("body", f, 3 * S(P2 * 2 * t), "pitch")
    g.rotate("head", f, -4 * S(P2 * 2 * (t - 0.08)), "pitch")
    g.rotate("tail", f, 14 * S(P2 * 2 * (t - 0.15)), "yaw")
WALK = dict(N=16, phases=TROT, sig=walk_sig,
            kw=dict(amp=24, fold=(0, 0), stance=0.55, roll=4, sway=3, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
IKEYS = [(0, {}), (14, {}), (30, dict(head={"yaw": 28})), (44, dict(head={"yaw": 28})), (58, dict(head={"yaw": -26})), (70, dict(head={"yaw": -26})),
         (78, {}), (144, {})]
def idle_fx(g, f, t):
    h = 0.0                                                     # hide: slide back into the shell, hold, slow peek out
    if 80 <= f <= 86: h = (f - 80) / 6.0
    elif 86 < f <= 104: h = 1.0
    elif 104 < f <= 122: h = 1.0 - (f - 104) / 18.0
    h = h * h * (3 - 2 * h)
    g.move("head", f, (0, -1.35 * h, 0))
    if 122 <= f <= 138: g.rotate("head", f, 3 * math.sin(2 * math.pi * f / 5), "pitch")          # chew chew
    wag = 4 + (12 if 124 <= f <= 144 else 0)
    g.rotate("tail", f, wag * S(P2 * f / 12), "yaw")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.2, period=60)
