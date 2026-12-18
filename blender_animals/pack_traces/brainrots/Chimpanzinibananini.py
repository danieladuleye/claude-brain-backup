# Chimpanzinibananini = ONE creature: a chimp top (head + ears + face, green chest) growing out of a peeled banana bottom
# (banana core with curved stem end, 8 peel petals). No legs: it moves on its banana bottom; the peels are its "skirt-legs".
# Walk = rocking banana hop: tips onto one side, hops, peels flare out on landing / tuck on take-off, head lags, ears flap.
# Idle = looks left, looks right, Mexican wave around the peels, happy double bounce with ear flaps.
X0 = 0.49
PEELS = {"peel_F": (0.5, -1.77), "peel_B": (0.48, 1.77), "peel_R": (2.25, 0.01), "peel_L": (-1.21, -0.01),
         "peel_FR": (1.97, -1.37), "peel_FL": (-1.0, -1.37), "peel_BR": (1.97, 1.37), "peel_BL": (-0.99, 1.37)}
BONES = {"root": ((X0, -3.3, 0), (X0, -2.3, 0), None), "body": ((X0, -3.0, 0), (X0, -0.5, 0), "root"),
         "chest": ((X0, -0.6, 0.15), (X0, 1.2, 0.15), "body"), "head": ((0.39, 1.25, -0.4), (0.39, 3.0, -0.4), "chest"),
         "ear_R": ((1.4, 2.2, -1.1), (2.4, 2.2, -1.1), "head"), "ear_L": ((-0.6, 2.2, -1.1), (-1.6, 2.2, -1.1), "head")}
DIR = {}
for n, (cx, cz) in PEELS.items():
    hx, hz = X0 + (cx - X0) * 0.75, cz * 0.75
    yb = -2.8 if n in ("peel_F", "peel_B", "peel_R", "peel_L") else -2.2      # hinge at the petal's own bottom edge
    BONES[n] = ((hx, yb, hz), (hx, -0.6, hz), "body")
    r = math.hypot(cx - X0, cz) or 1.0; DIR[n] = ((cx - X0) / r, -cz / r)      # (sideways +X = right, forward)
def OWNER(mn, mx):
    cx, cz = (mn[0] + mx[0]) / 2, (mn[2] + mx[2]) / 2
    if mn[1] > 1.3 and mn[0] > 1.3: return "ear_R"
    if mn[1] > 1.3 and mx[0] < -0.5: return "ear_L"
    if mn[1] > 1.1: return "head"
    if mn[1] > -1.0 and 1.0 < mx[1] < 1.4: return "chest"
    if mx[1] < 0.0 and mn[1] > -3.0 and mn[0] > -2.0:
        return min(PEELS, key=lambda n: (PEELS[n][0] - cx) ** 2 + (PEELS[n][1] - cz) ** 2)
    return "body"
LEGS = {}; CUTS = {}

def peel(g, f, n, a):                      # open a petal outward by a degrees
    sx, sf = DIR[n]; g.rotate(n, f, -a * sf, "pitch"); g.rotate(n, f, a * sx, "roll")

def walk_sig(g, f, t):
    hop = max(0.0, S(P2 * 2 * t))                         # two hops per cycle (one per side)
    land = max(0.0, S(P2 * 2 * t + 2.2)) ** 3             # impulse right after touchdown
    side = S(P2 * t)                                      # which side it rocks onto
    g.rotate("body", f, 10 * side, "roll"); g.rotate("body", f, -5 * hop + 3 * land, "pitch")
    g.rotate("chest", f, -5 * side, "roll"); g.rotate("chest", f, 4 * land, "pitch")
    g.rotate("head", f, -4 * S(P2 * (t - 0.08)), "roll"); g.rotate("head", f, -7 * land + 3 * hop, "pitch")
    g.rotate("ear_R", f, 18 * hop - 10 * land, "yaw"); g.rotate("ear_L", f, -18 * hop + 10 * land, "yaw")
    for n, (sx, sf) in DIR.items():
        lifted = max(0.0, -sx * side)                     # petals on the lifting side swing out like a stepping leg
        peel(g, f, n, 2 + 5 * land - 3 * hop + 4 * lifted)        # small: neighbouring petals overlap, big swings open gaps
def walk_post(rw, a):
    sys.modules["walks_mod"].add_root_height(rw, a, 24, lambda t: 0.55 * max(0.0, math.sin(2 * math.pi * 2 * t)) ** 1.3)
WALK = dict(N=24, phases={}, sig=walk_sig, post=walk_post,
            kw=dict(amp=0, fold=(0, 0), stance=0.6, roll=0, sway=5, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))

IKEYS = [(0, {}), (12, {}), (22, {"head": {"yaw": 24}, "chest": {"yaw": 6}}), (40, {"head": {"yaw": 24}, "chest": {"yaw": 6}}),
         (50, {"head": {"yaw": -22, "pitch": 4}, "chest": {"yaw": -5}}), (66, {"head": {"yaw": -22, "pitch": 4}, "chest": {"yaw": -5}}),
         (76, {}), (144, {})]
def idle_fx(g, f, t):
    order = ["peel_F", "peel_FR", "peel_R", "peel_BR", "peel_B", "peel_BL", "peel_L", "peel_FL"]
    for k, n in enumerate(order):                         # soft ripple around the banana, f 76..112 (wide, so neighbours move together)
        u = (f - 76 - 3 * k) / 18.0
        w = math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
        peel(g, f, n, 1.5 * S(P2 * f / 48) + 7 * w)
    b = (f - 112) / 32.0                                  # happy double bounce f 112..144
    if 0 <= b <= 1:
        e = abs(math.sin(2 * math.pi * b))
        g.rotate("ear_R", f, 22 * e, "yaw"); g.rotate("ear_L", f, -22 * e, "yaw")
        g.rotate("head", f, 6 * e, "pitch")
def idle_lift(t):
    f = t * 144; b = (f - 112) / 32.0
    return 0.35 * abs(math.sin(2 * math.pi * b)) if 0 <= b <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=1.2, period=48)
