# Bananitadolphinita = a DOLPHIN rising out of a peeled BANANA (one creature: banana bottom, dolphin top curving forward),
# smiling open beak (upper + lower jaw), dorsal fin, 8 banana peel petals. No legs.
# Walk = porpoising hop: the banana leaps in an arc, dolphin body undulates (vertical wave), squeaks mid-air (jaw opens).
# Idle = dolphin chatter: rapid jaw clicks with head nods, happy side-to-side wiggle, "eee" head-up squeal, settle.
# Lesson (Chimpanzinibananini): peel petals overlap -> only small rotations, neighbours together.
X0, Z0 = 0.38, 1.47
PEELS = {"peel_F": (0.39, 0.09), "peel_B": (0.37, 2.84), "peel_R": (1.75, 1.47), "peel_L": (-0.95, 1.45),
         "peel_FR": (1.52, 0.4), "peel_FL": (-0.77, 0.4), "peel_BR": (1.53, 2.52), "peel_BL": (-0.76, 2.52)}
BONES = {"root": ((X0, -3.07, Z0), (X0, -2.07, Z0), None), "body": ((X0, -3.0, Z0), (X0, -0.8, Z0), "root"),
         "seg1": ((X0, -0.9, 1.4), (X0, 0.5, 1.1), "body"), "seg2": ((X0, 0.3, 1.0), (X0, 1.6, 0.0), "seg1"),
         "head": ((X0, 1.4, 0.0), (X0, 2.3, -2.0), "seg2"), "jaw": ((X0, 1.7, -1.5), (X0, 1.6, -3.1), "head")}
DIR = {}
for n, (cx, cz) in PEELS.items():
    BONES[n] = ((X0 + (cx - X0) * 0.75, -2.6, Z0 + (cz - Z0) * 0.75), (X0 + (cx - X0) * 0.75, -0.7, Z0 + (cz - Z0) * 0.75), "body")
    r = math.hypot(cx - X0, cz - Z0) or 1.0; DIR[n] = ((cx - X0) / r, -(cz - Z0) / r)
def OWNER(mn, mx):
    cx, cz = (mn[0] + mx[0]) / 2, (mn[2] + mx[2]) / 2
    if mn[2] < -3.0 and mn[1] < 1.5: return "jaw"                      # lower beak
    if mn[2] < -1.7 or (mn[1] > 1.4 and mx[1] > 2.9 and mn[2] < -1): return "head"
    if mn[1] > 0.6 and mn[2] < -0.5 and mx[2] < 0.5: return "head"
    if mn[1] > -0.2: return "seg2"                                     # upper body + dorsal fin
    if mn[1] > -1.2 and mx[1] < 0.8: return "seg1"
    if mx[1] < -0.5 and mn[1] > -2.9 and (mx[0] - mn[0]) < 1.6 and mn[0] > -1.5:
        return min(PEELS, key=lambda n: (PEELS[n][0] - cx) ** 2 + (PEELS[n][1] - cz) ** 2)
    return "body"
LEGS = {}; CUTS = {}
def peel(g, f, n, a):
    sx, sf = DIR[n]; g.rotate(n, f, -a * sf, "pitch"); g.rotate(n, f, a * sx, "roll")
def walk_sig(g, f, t):
    hop = max(0.0, S(P2 * t)); land = max(0.0, S(P2 * t + 2.3)) ** 3
    g.rotate("body", f, -9 * S(P2 * t), "pitch")                       # nose down taking off ... nose up landing
    for i, b in enumerate(("seg1", "seg2", "head")):                   # vertical body wave, travelling up the dolphin
        g.rotate(b, f, 5 * S(P2 * (t - 0.1 * (i + 1))), "pitch")
    g.rotate("jaw", f, 18 * max(0.0, S(P2 * (t - 0.15))) ** 2, "pitch")  # squeak at the top of the leap
    for n in DIR: peel(g, f, n, 1.5 + 4 * land - 2 * hop)
def walk_post(rw, a):
    sys.modules["walks_mod"].add_root_height(rw, a, 24, lambda t: 1.0 * max(0.0, math.sin(2 * math.pi * t)) ** 1.2)
WALK = dict(N=24, phases={}, sig=walk_sig, post=walk_post,
            kw=dict(amp=0, fold=(0, 0), stance=0.6, roll=0, sway=3, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
IKEYS = [(0, {}), (12, {}), (20, dict(head={"pitch": -8}, seg2={"pitch": -4})), (44, dict(head={"pitch": -8}, seg2={"pitch": -4})),
         (52, {}), (60, dict(body={"roll": 8})), (68, dict(body={"roll": -8})), (76, dict(body={"roll": 8})), (84, dict(body={"roll": -6})),
         (92, {}), (102, dict(seg1={"pitch": 6}, seg2={"pitch": 8}, head={"pitch": 16}, jaw={"pitch": 26})),       # EEE squeal
         (116, dict(seg1={"pitch": 6}, seg2={"pitch": 8}, head={"pitch": 16}, jaw={"pitch": 26})), (128, {}), (144, {})]
def idle_fx(g, f, t):
    if 20 <= f <= 44:                                                    # click-click chatter + nods
        c = max(0.0, math.sin(2 * math.pi * f / 4.0)); g.rotate("jaw", f, 14 * c, "pitch"); g.rotate("head", f, 3 * c, "pitch")
    if 102 <= f <= 116: g.rotate("head", f, 4 * math.sin(2 * math.pi * f / 3.0), "roll")   # trembling squeal
    for k, n in enumerate(DIR): peel(g, f, n, 1.2 * S(P2 * f / 48 + k * 0.3))
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.0, period=48)
