# Cachorritomelonito = a WATERMELON PUPPY: green striped rind body, red melon-flesh head with big shiny eyes, buck teeth,
# floppy green RIND EARS, red legs in red-and-white SNEAKERS, curly red tail. Pure happy puppy energy.
# Walk = bouncy puppy trot, ears flop on every step, tail wags fast, head bobs.
# Idle = PLAY BOW (front down, butt up, tail going crazy), a little bark, then spins round CHASING ITS TAIL, flops back.
BONES = {"root": ((0, -2.65, -0.4), (0, -1.65, -0.4), None), "body": ((0, -0.8, 1.2), (0, -0.8, -1.8), "root"),
         "head": ((0, 0.1, -1.0), (0, 2.5, -1.6), "body"),
         "ear_R": ((1.0, 2.5, -1.7), (1.3, 0.4, -1.7), "head"), "ear_L": ((-1.0, 2.5, -1.7), (-1.3, 0.4, -1.7), "head"),
         "tail": ((0, -0.7, 1.6), (0, 0.6, 2.7), "body"),
         "fleg_R": ((1.17, -0.5, -1.35), (1.17, -2.65, -1.35), "body"), "fleg_L": ((-1.17, -0.5, -1.35), (-1.17, -2.65, -1.35), "body"),
         "bleg_R": ((0.85, -0.7, 0.85), (0.85, -2.65, 0.85), "body"), "bleg_L": ((-0.85, -0.7, 0.85), (-0.85, -2.65, 0.85), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; s = "R" if c[0] > 0 else "L"
    if mx[1] < -0.25 and abs(c[0]) > 0.3: return ("fleg_" if c[2] < -0.4 else "bleg_") + s
    if c[2] > 1.0 and abs(c[0]) < 0.5 and mn[1] > -1.3: return "tail"
    if mn[1] > 0.25 and abs(c[0]) > 0.9 and mx[1] > 2.4: return "ear_" + s
    if mn[1] > 0.2 or (mn[1] > -0.3 and mx[2] < -0.4 and mx[0] - mn[0] < 1.7): return "head"
    return "body"
LEGS = {}; CUTS = {}
KNEES = {"fleg_R": ("fshin_R", -1.5), "fleg_L": ("fshin_L", -1.5), "bleg_R": ("bshin_R", -1.6), "bleg_L": ("bshin_L", -1.6)}
TROT = {"fleg_L": 0.0, "bleg_R": 0.0, "fleg_R": 0.5, "bleg_L": 0.5}
def walk_sig(g, f, t):
    g.rotate("ear_R", f, -(5 + 10 * max(0.0, S(P2 * 2 * (t - 0.1)))), "roll"); g.rotate("ear_L", f, 5 + 10 * max(0.0, S(P2 * 2 * (t - 0.12))), "roll")
    g.rotate("tail", f, 22 * S(P2 * 3 * t), "yaw")
    g.rotate("head", f, -3 * S(P2 * 2 * (t - 0.06)), "pitch")
WALK = dict(N=16, phases=TROT, sig=walk_sig,
            kw=dict(amp=24, fold=(45, 40), stance=0.55, roll=2, sway=2, pitch=2.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
BOW = dict(body={"pitch": -14}, fleg_R={"pitch": 30}, fleg_L={"pitch": 30}, fshin_R={"pitch": -20}, fshin_L={"pitch": -20},
           bleg_R={"pitch": 14}, bleg_L={"pitch": 14}, head={"pitch": 20}, tail={"pitch": 20})
IKEYS = [(0, {}), (10, {}), (20, BOW), (46, BOW), (54, {}),
         (60, dict(head={"pitch": 14})), (63, dict(head={"pitch": -4})), (66, dict(head={"pitch": 14})), (70, {}), (144, {})]
def idle_fx(g, f, t):
    fast = 30 if 20 <= f <= 50 else (24 if 76 <= f <= 108 else 8)
    g.rotate("tail", f, fast * S(P2 * f / 5), "yaw")
    if 58 <= f <= 68: g.rotate("ear_R", f, -12, "roll"); g.rotate("ear_L", f, 12, "roll")     # bark: ears jump
    u = (f - 80) / 26.0                                               # tail chase: two quick spins
    if 0 <= u <= 1:
        e = u * u * (3 - 2 * u); g.rotate("body", f, 720 * e, "yaw"); g.rotate("head", f, -25 * math.sin(math.pi * u), "yaw")
        for b in ("ear_R", "ear_L"): g.rotate(b, f, (20 if b == "ear_R" else -20) * math.sin(math.pi * u), "roll")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.4, period=36)
