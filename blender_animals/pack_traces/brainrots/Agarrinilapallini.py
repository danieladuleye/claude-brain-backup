# Agarrinilapallini = a grumpy SHOVEL: the steel blade IS the face (frowning brows, tired eyes, frown), wooden shaft,
# T-grip on top. No legs. Rigid steel -> moves as a whole, rocking/pogoing on the blade tip; shaft flexes a little behind.
# Walk = grumpy pogo: hops on its tip, leans into each hop, alternating side tilt, shaft + grip lag, brows bounce on landing.
# Idle = digs: rears back, plunges in, scoops + tosses with a hop, then "no no no" head shake, then a slumped sigh.
BONES = {"root": ((0, -3.3, 0), (0, -2.3, 0), None), "blade": ((0, -3.3, 0), (0, 0.16, 0), "root"),
         "shaft": ((0, 0.16, 0), (0, 2.7, 0), "blade"), "grip": ((0, 2.7, 0), (0, 3.3, 0), "shaft"),
         "brow_R": ((0.5, -0.91, -0.3), (0.5, -0.91, -0.7), "blade"), "brow_L": ((-0.5, -0.91, -0.3), (-0.5, -0.91, -0.7), "blade")}
def OWNER(mn, mx):
    if mn[1] > 2.65: return "grip"
    if mn[1] > 0.1: return "shaft"
    if mn[1] > -1.1 and mx[1] < -0.7 and mn[2] < -0.28: return "brow_R" if mn[0] > 0 else "brow_L"
    return "blade"
LEGS = {}; CUTS = {}
def walk_sig(g, f, t):
    hop = max(0.0, S(P2 * 2 * t)); land = max(0.0, S(P2 * 2 * t + 2.3)) ** 3; side = S(P2 * t)
    g.rotate("blade", f, -10 * hop + 4 * land, "pitch"); g.rotate("blade", f, 8 * side, "roll")
    g.rotate("shaft", f, 5 * hop - 6 * land, "pitch"); g.rotate("shaft", f, -3 * side, "roll")
    g.rotate("grip", f, -5 * S(P2 * (t - 0.1)), "roll")
    for b, s in (("brow_R", 1), ("brow_L", -1)):
        g.move(b, f, (0, 0, 0.06 * land)); g.rotate(b, f, s * (10 + 6 * land), "roll")   # furrowed, jolt on landing
def walk_post(rw, a):
    sys.modules["walks_mod"].add_root_height(rw, a, 24, lambda t: 0.7 * max(0.0, math.sin(2 * math.pi * 2 * t)) ** 1.2)
WALK = dict(N=24, phases={}, sig=walk_sig, post=walk_post,
            kw=dict(amp=0, fold=(0, 0), stance=0.6, roll=0, sway=4, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
FURROW = {"brow_R": {"roll": 14}, "brow_L": {"roll": -14}}
IKEYS = [(0, {}), (12, {}),
         (22, dict(blade={"pitch": 16}, shaft={"pitch": 4})),                       # rear back
         (30, dict(blade={"pitch": -24}, shaft={"pitch": -6}, **FURROW)),            # PLUNGE
         (40, dict(blade={"pitch": -22}, shaft={"pitch": -4}, **FURROW)),
         (50, dict(blade={"pitch": 26}, shaft={"pitch": 8})),                         # scoop + toss (hop in lift)
         (58, dict(blade={"pitch": 8})),
         (66, dict(FURROW)),
         (72, dict(blade={"yaw": 22}, **FURROW)), (78, dict(blade={"yaw": -22}, **FURROW)),   # no
         (84, dict(blade={"yaw": 20}, **FURROW)), (90, dict(blade={"yaw": -18}, **FURROW)),   # no
         (96, dict(blade={"yaw": 0}, **FURROW)),
         (112, dict(blade={"pitch": -10, "roll": 6}, shaft={"pitch": -5}, brow_R={"roll": -8}, brow_L={"roll": 8})),  # sigh / slump
         (128, dict(blade={"pitch": -10, "roll": 6}, shaft={"pitch": -5}, brow_R={"roll": -8}, brow_L={"roll": 8})),
         (144, {})]
def idle_lift(t):
    f = t * 144; u = (f - 46) / 12.0
    return 0.5 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, lift=idle_lift, breathe=0.5, period=72)
