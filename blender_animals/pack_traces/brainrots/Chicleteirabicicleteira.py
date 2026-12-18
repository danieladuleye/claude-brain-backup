# Chicleteirabicicleteira = a GUMBALL MACHINE rider: glass globe head full of coloured gumballs with a red cap and a
# goofy face (big eyes, brows, grin), red machine body with the coin slot, long red arms, red legs standing astride a
# black BICYCLE (spoked wheels, fork, handlebar, seat, pedals).
# Walk = PEDALLING: hands on the bars, knees pump while both soles stay on the turning pedals (2-bone IK),
#        wheels spin, the globe head rattles and lags, slight lean into each down-stroke.
# Idle = hands on bars, looks around, RATTLES the gumballs (fast head shake), then a WHEELIE: front wheel up, pedals
#        crank round, front wheel spins in the air, comes down with a bounce.
BONES = {"root": ((0, -3.93, 0), (0, -2.93, 0), None), "bike": ((0, -3.93, 2.26), (0, -2.9, 2.26), "root"),
         "wheel_F": ((0, -2.71, -2.26), (0, -1.7, -2.26), "bike"), "wheel_B": ((0, -2.71, 2.26), (0, -1.7, 2.26), "bike"),
         "crank": ((0, -2.45, 0.48), (0, -1.45, 0.48), "bike"),
         "body": ((0, -0.9, 0), (0, 1.1, 0), "bike"), "head": ((0, 1.1, 0), (0, 3.9, 0), "body"),
         "arm_R": ((1.0, 0.9, 0), (2.1, -1.6, 0), "body"), "arm_L": ((-1.0, 0.9, 0), (-2.1, -1.6, 0), "body"),
         "leg_R": ((0.56, -0.9, 0.1), (0.56, -3.49, 0.1), "body"), "leg_L": ((-0.56, -0.9, 0.1), (-0.56, -3.49, 0.1), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; s = "R" if c[0] > 0 else "L"
    if mn[1] > 1.05: return "head"
    if abs(c[0]) > 1.2 and mn[1] > -2.0: return "arm_" + s
    if mn[1] < -3.0 and 0.4 < abs(c[0]) < 1.0: return "leg_" + s
    if abs(c[0]) < 0.15 and abs(c[2]) > 1.5 and mn[1] < -2.0: return "wheel_F" if c[2] < 0 else "wheel_B"
    if mn[1] > -2.9 and mx[1] < -2.0 and 0.1 < c[2] < 0.9 and abs(c[0]) > 0.3: return "crank"
    if mn[1] > -1.0 and mn[2] > -1.2: return "body"
    return "bike"
LEGS = {}; CUTS = {}
def POST_RIG(ob, rig):
    # rigid ankles: the foot BLOCK rides its own bone (no bend band), kept level by pedal_legs
    for sx, sd in ((1, "R"), (-1, "L")):
        rigid_part(ob, rig, "shin_" + sd, "foot_" + sd, (sx * 0.56, -3.25, 0.1), (sx * 0.56, -3.25, -0.5), lambda c: c.y < -3.22)
        # pedal bar on its own bone so it stays level like a real pedal (it used to tilt with the crank arm into the sole)
        yb = -2.45 + (0.163 if sd == "R" else -0.163)
        rigid_part(ob, rig, "crank", "pedal_" + sd, (sx * 0.8, yb, 0.48), (sx * 0.8, yb + 0.4, 0.48), lambda c, sx=sx: c.x * sx > 0.42, whole_islands=False)

KNEES = {"leg_R": ("shin_R", -2.1), "leg_L": ("shin_L", -2.1)}
CR = dict(C=(-2.45, 0.48), r=0.163, hips={"R": (-0.9, 0.1), "L": (-0.9, 0.1)}, Lt=1.2, Ls=1.15, foot_up=0.495, foot_dz=0.13)
GRIP = dict(arm_R={"pitch": 46, "roll": 21}, arm_L={"pitch": 46, "roll": -21})
def grip(g, f):
    for b, kv in GRIP.items():
        for a, v in kv.items(): g.rotate(b, f, v, a)
def walk_sig(g, f, t):
    grip(g, f); g.rotate("crank", f, -360 * t, "pitch"); pedal_legs(g, f, -360 * t, **CR)
    g.rotate("wheel_F", f, -720 * t, "pitch"); g.rotate("wheel_B", f, -720 * t, "pitch")
    g.rotate("head", f, 4 * S(P2 * 2 * (t - 0.1)), "pitch"); g.rotate("head", f, 3 * S(P2 * (t - 0.1)), "roll")
    g.rotate("bike", f, 1.5 * S(P2 * 2 * t), "roll")
WALK = dict(N=16, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=0, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
WHEELIE = dict(bike={"pitch": 20}, head={"pitch": 8})
IKEYS = [(0, {}), (10, {}), (20, dict(head={"yaw": 30})), (30, dict(head={"yaw": 30})), (38, dict(head={"yaw": -28})), (48, dict(head={"yaw": -28})),
         (54, {}), (70, {}), (78, WHEELIE), (104, WHEELIE), (110, dict(bike={"pitch": -2}, head={"pitch": -6})), (116, {}), (144, {})]
def idle_fx(g, f, t):
    grip(g, f)
    if 56 <= f <= 68: g.rotate("head", f, 8 * math.sin(2 * math.pi * f / 3) * math.sin(math.pi * (f - 56) / 12), "roll")   # gumball rattle
    u = (f - 74) / 36.0
    ca = -720 * max(0.0, min(1.0, u)); g.rotate("crank", f, ca, "pitch"); pedal_legs(g, f, ca, **CR)
    if 0 <= u <= 1:
        g.rotate("wheel_B", f, -1080 * u, "pitch"); g.rotate("wheel_F", f, -540 * u * (1 - 0.4 * u), "pitch")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.6, period=48)
