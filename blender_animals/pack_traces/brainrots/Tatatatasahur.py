# Tatatatasahur = a walking KETTLE. Body = kettle pot with the face on it; lid (rim+knob) on top; spout plank on its right (+X);
# curly handle on its left (-X) ending in a fist = its arm; two stubby legs with big toed feet.
# Personality: a busy little kettle. Walk = waddle (pot rolls over each foot), lid clacks on every footfall, spout bobs like a
# nose, handle-arm swings with the stride. Idle = simmer -> starts to BOIL (shudder, lid rattles and hops) -> pours itself
# (tips toward the spout, lifts the handle) -> settles back, lid clinks shut.
BONES = {
    "root":  ((0, -3.13, 0), (0, -2.13, 0), None),
    "body":  ((-0.25, -1.6, 0), (-0.25, 1.0, 0), "root"),
    "lid":   ((-0.25, 2.25, 0), (-0.25, 3.1, 0), "body"),
    "spout": ((0.95, -0.7, -0.27), (2.6, 1.7, -0.27), "body"),
    "arm_L": ((-1.45, 1.35, -0.27), (-2.5, -0.6, -0.27), "body"),
    "leg_L": ((-0.85, -1.45, 0.05), (-0.85, -3.0, 0.05), "body"),
    "leg_R": ((0.35, -1.45, 0.05), (0.35, -3.0, 0.05), "body"),
}
def OWNER(mn, mx):
    if mn[1] > 2.15: return "lid"
    if mn[0] > 0.4 and mx[0] > 2.0: return "spout"
    if mx[0] < -1.3: return "arm_L"
    if mx[1] < -1.4: return "leg_L" if (mn[0] + mx[0]) / 2 < -0.25 else "leg_R"
    return "body"
LEGS = {"leg_L": ("shin_L", "front"), "leg_R": ("shin_R", "front")}
CUTS = {"fleg": -1.8, "bleg": -1.8}

def walk_sig(g, f, t):
    lift_legs(g, f, t, {"leg_L": 0.0, "leg_R": 0.5}, 0.58, 0.45, tuck=8)      # stubby legs: feet clearly leave the floor
    tap = max(0.0, S(P2 * 2 * t + 0.4)) ** 6            # sharp clack right after each footfall (2 per cycle)
    g.rotate("lid", f, 7 * tap, "pitch"); g.rotate("lid", f, 4 * S(P2 * 2 * t), "roll")
    g.move("lid", f, (0, 0, 0.07 * tap))
    g.rotate("spout", f, 6 * S(P2 * 2 * (t - 0.12)), "pitch")                 # nose bobs a beat after the step
    g.rotate("arm_L", f, 22 * S(P2 * (t - 0.5 - 0.06)), "pitch")              # handle swings with the opposite leg
    g.rotate("arm_L", f, 6 + 4 * S(P2 * 2 * t), "roll")
WALK = dict(N=26, phases={"leg_L": 0.0, "leg_R": 0.5}, sig=walk_sig,
            kw=dict(amp=34, fold=(0, 50), stance=0.58, roll=8, sway=6, pitch=1.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))

N_I = 144
IKEYS = [
    (0,   {}),
    (20,  {}),
    (34,  {"body": {"roll": -3}}),                                  # starts to simmer: leans onto the handle side
    (60,  {"body": {"roll": -3}}),
    (74,  {"body": {"roll": 16, "pitch": -4}, "arm_L": {"roll": 28, "pitch": -10}, "spout": {"pitch": -8}}),   # POUR: tips toward spout, lifts handle
    (96,  {"body": {"roll": 16, "pitch": -4}, "arm_L": {"roll": 28, "pitch": -10}, "spout": {"pitch": -8}}),
    (112, {"body": {"roll": -2}, "arm_L": {"roll": -4}}),           # rocks back past centre
    (124, {}),
    (144, {}),
]
def idle_fx(g, f, t):
    boil = max(0.0, math.sin(math.pi * (f - 34) / 30)) if 34 <= f <= 64 else 0.0    # boiling window
    g.rotate("lid", f, boil * 9 * S(f * 2.3), "roll"); g.rotate("lid", f, boil * 7 * S(f * 1.9 + 1), "pitch")
    g.move("lid", f, (0, 0, boil * 0.12 * abs(S(f * 1.7))))
    g.rotate("body", f, boil * 2.5 * S(f * 2.9), "yaw")                                   # pot shudders
    clink = max(0.0, math.sin(math.pi * (f - 108) / 6)) if 108 <= f <= 114 else 0.0     # lid clinks shut after the pour
    g.rotate("lid", f, 6 * clink, "pitch")
    g.rotate("arm_L", f, 3 * S(P2 * f / 48), "pitch")
IDLE = dict(N=N_I, keys=IKEYS, extra=idle_fx, breathe=1.0, period=48)
