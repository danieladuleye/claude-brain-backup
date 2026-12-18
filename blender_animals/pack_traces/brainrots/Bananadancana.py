# Bananadancana = the DANCING BANANA: curved banana body, big goggle eyes, wide grin, thin black stick arms holding
# white cheer POM-POMS, black stick legs with white shoes. Lives to dance.
# Walk = bouncy dance-strut: hips sway, every step a little bounce, pom-poms pump alternately, banana tip bobs.
# Idle = the banana dance: side-to-side bends, alternating pom-pom pumps up/down, knee bounces on every beat,
#        then a big finish: both pom-poms up in a V with a hop.
BONES = {"root": ((0, -3.33, 0.27), (0, -2.33, 0.27), None), "body": ((0, -1.3, 0.27), (0, 3.0, 0.27), "root"),
         "arm_R": ((0.85, -0.26, 0.55), (2.9, -0.26, 0.55), "body"), "pom_R": ((2.6, -0.12, 0.55), (3.73, -0.12, 0.55), "arm_R"),
         "arm_L": ((-0.85, -0.26, 0.55), (-2.9, -0.26, 0.55), "body"), "pom_L": ((-2.6, -0.12, 0.55), (-3.73, -0.12, 0.55), "arm_L"),
         "leg_R": ((0.87, -1.19, 0.27), (0.87, -3.33, 0.27), "body"), "leg_L": ((-0.87, -1.19, 0.27), (-0.87, -3.33, 0.27), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2
    if abs(cx) > 2.5: return "pom_R" if cx > 0 else "pom_L"
    if mx[0] - mn[0] > 1.5 and abs(cx) > 1.0: return "arm_R" if cx > 0 else "arm_L"
    if mn[1] < -3.0: return "leg_R" if cx > 0 else "leg_L"
    return "body"
LEGS = {}; CUTS = {}
KNEES = {"leg_R": ("shin_R", -2.25), "leg_L": ("shin_L", -2.25)}
PH = {"leg_L": 0.0, "leg_R": 0.5}
DOWN = 55
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.22)
    pump = S(P2 * t)
    g.rotate("arm_R", f, DOWN - 25 * pump, "roll"); g.rotate("arm_L", f, -(DOWN + 25 * pump), "roll")
    g.rotate("pom_R", f, 15 * S(P2 * 4 * t), "pitch"); g.rotate("pom_L", f, -15 * S(P2 * 4 * t), "pitch")     # shake shake
    g.rotate("body", f, 8 * S(P2 * t), "roll"); g.rotate("body", f, 4 * S(P2 * 2 * t), "pitch")
WALK = dict(N=20, phases=PH, sig=walk_sig,
            kw=dict(amp=22, fold=(0, 55), stance=0.55, roll=0, sway=5, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
IKEYS = [(0, {}), (144, {})]
def env(f, a, b, r=8):
    if f < a or f > b: return 0.0
    return min(1.0, (f - a) / r, (b - f) / r)
def idle_fx(g, f, t):
    beat = f / 12.0                                               # one beat = 12 frames
    d = env(f, 18, 116)
    side = math.sin(math.pi * beat)                               # bend to one side per beat
    up_r = 0.5 + 0.5 * math.sin(math.pi * beat)                   # 1 = right pom up
    arm_r = DOWN * (1 - d) + d * (-40 + 100 * (1 - up_r)); arm_l = -(DOWN * (1 - d) + d * (-40 + 100 * up_r))
    fin = env(f, 118, 142, 5)
    arm_r = arm_r * (1 - fin) + fin * -70; arm_l = arm_l * (1 - fin) + fin * 70
    if fin == 0 and d == 0: arm_r, arm_l = DOWN, -DOWN
    g.rotate("arm_R", f, arm_r, "roll"); g.rotate("arm_L", f, arm_l, "roll")
    g.rotate("body", f, 16 * d * side, "roll")
    knee = abs(math.sin(math.pi * beat * 2)) * d
    for leg, sh in (("leg_R", "shin_R"), ("leg_L", "shin_L")):
        g.rotate(leg, f, 12 * knee, "pitch"); g.rotate(sh, f, -24 * knee, "pitch")
    shake = 18 * math.sin(2 * math.pi * f / 4.0) * max(d, fin, 0.25)
    g.rotate("pom_R", f, shake, "pitch"); g.rotate("pom_L", f, -shake, "pitch")
def idle_lift(t):
    u = (t * 144 - 124) / 12.0
    return 0.8 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=0.6, period=48)
