# Chicleteirinabicicleteirina = the GIRL gumball rider (Chicleteira's partner): pink gumball-machine globe head full of
# pink/white gumballs, a big pink HAIR BOW on top, lashes + blush + grin, pink body with the coin slot, pink arms and legs,
# riding a pink BICYCLE (spoked wheels, fork, handlebar, seat, pedals).
# Walk = "WHEEE" NO-HANDS RIDE: pedals turning with both soles on the pedals (2-bone IK), arms spread out like wings
#        tilting with a happy lean, the bow bounces.
# Idle = hands on the bars, DING-DING (thumb flicks the bell twice), WAVES hello with the left hand, bow wiggle,
#        then a little BUNNY HOP with the whole bike.
BONES = {"root": ((0, -3.72, 0), (0, -2.72, 0), None), "bike": ((0, -3.72, 1.935), (0, -2.7, 1.935), "root"),
         "wheel_F": ((0, -2.67, -1.935), (0, -1.7, -1.935), "bike"), "wheel_B": ((0, -2.67, 1.935), (0, -1.7, 1.935), "bike"),
         "crank": ((0, -2.45, 0.41), (0, -1.45, 0.41), "bike"),
         "body": ((0, -1.1, 0), (0, 0.75, 0), "bike"), "head": ((0, 0.75, 0), (0, 3.0, 0), "body"),
         "bow": ((0, 2.75, -0.8), (0, 3.7, -0.8), "head"),
         "arm_R": ((0.85, 0.45, 0), (1.8, -1.7, 0), "body"), "arm_L": ((-0.85, 0.45, 0), (-1.8, -1.7, 0), "body"),
         "leg_R": ((0.47, -1.1, 0.09), (0.47, -3.34, 0.09), "body"), "leg_L": ((-0.47, -1.1, 0.09), (-0.47, -3.34, 0.09), "body")}
def OWNER(mn, mx):
    c = [(a + b) / 2 for a, b in zip(mn, mx)]; s = "R" if c[0] > 0 else "L"
    if mn[1] > 2.65: return "bow"
    if mn[1] > 0.74: return "head"
    if abs(c[0]) > 1.1 and mn[1] > -2.1: return "arm_" + s
    if mn[1] < -3.0 and 0.3 < abs(c[0]) < 1.0: return "leg_" + s
    if abs(c[0]) < 0.15 and abs(c[2]) > 1.3 and mn[1] < -2.0 and mx[1] < -1.6: return "wheel_F" if c[2] < 0 else "wheel_B"
    if mn[1] > -2.9 and mx[1] < -2.0 and 0.1 < c[2] < 0.9 and abs(c[0]) > 0.3: return "crank"
    if mn[1] > -1.2 and mn[2] > -1.0: return "body"
    return "bike"
LEGS = {}; CUTS = {}
def POST_RIG(ob, rig):
    # rigid ankles: the foot BLOCK rides its own bone (no bend band), kept level by pedal_legs
    for sx, sd in ((1, "R"), (-1, "L")):
        rigid_part(ob, rig, "shin_" + sd, "foot_" + sd, (sx * 0.47, -3.14, 0.1), (sx * 0.47, -3.14, -0.5), lambda c: c.y < -3.12)
        # pedal bar on its own bone so it stays level like a real pedal (it used to tilt with the crank arm into the sole)
        yb = -2.45 + (0.333 if sd == "R" else -0.333)
        rigid_part(ob, rig, "crank", "pedal_" + sd, (sx * 0.8, yb, 0.41), (sx * 0.8, yb + 0.4, 0.41), lambda c, sx=sx, yb=yb: c.x * sx > 0.4 and abs(c.y - yb) < 0.06, whole_islands=False)

KNEES = {"leg_R": ("shin_R", -2.2), "leg_L": ("shin_L", -2.2)}
CR = dict(C=(-2.45, 0.41), r=0.333, hips={"R": (-1.1, 0.09), "L": (-1.1, 0.09)}, Lt=1.1, Ls=0.94, foot_up=0.229, foot_dz=0.13)
GRIP = dict(arm_R={"pitch": 50, "roll": 14}, arm_L={"pitch": 50, "roll": -14})
def pose(g, f, d, k=1.0):
    for b, kv in d.items():
        for a, v in kv.items(): g.rotate(b, f, v * k, a)
def walk_sig(g, f, t):
    g.rotate("crank", f, -360 * t, "pitch"); pedal_legs(g, f, -360 * t, **CR)
    g.rotate("wheel_F", f, -720 * t, "pitch"); g.rotate("wheel_B", f, -720 * t, "pitch")
    tilt = 10 * S(P2 * t)                                               # arms out like wings, tilting
    g.rotate("arm_R", f, -78 + tilt, "roll"); g.rotate("arm_L", f, 78 + tilt, "roll")
    g.rotate("arm_R", f, 8, "pitch"); g.rotate("arm_L", f, 8, "pitch")
    g.rotate("bike", f, -2.5 * S(P2 * t), "roll"); g.rotate("head", f, 6 * S(P2 * t - 0.4), "roll")
    g.rotate("bow", f, 9 * S(P2 * 2 * (t - 0.12)), "pitch")
WALK = dict(N=20, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=0, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
WAVEUP = dict(arm_L={"pitch": -50, "roll": 160}, head={"roll": 8, "yaw": -10})
IKEYS = [(0, {}), (36, {}), (44, WAVEUP), (68, WAVEUP), (76, {}), (144, {})]
def idle_fx(g, f, t):
    pedal_legs(g, f, 0, **CR)
    k = 0.0 if 40 <= f <= 72 else 1.0
    if 36 <= f < 40: k = 1 - (f - 36) / 4.0
    if 72 < f <= 76: k = (f - 72) / 4.0
    g.rotate("arm_R", f, GRIP["arm_R"]["pitch"], "pitch"); g.rotate("arm_R", f, GRIP["arm_R"]["roll"], "roll")
    g.rotate("arm_L", f, GRIP["arm_L"]["pitch"] * k, "pitch"); g.rotate("arm_L", f, GRIP["arm_L"]["roll"] * k, "roll")
    for a in (14, 22):                                                  # ding-ding
        if a <= f <= a + 4: g.rotate("arm_R", f, -10 * math.sin(math.pi * (f - a) / 4), "pitch")
    if 46 <= f <= 68: g.rotate("arm_L", f, 22 * math.sin(2 * math.pi * (f - 46) / 7), "yaw")   # wave
    if 78 <= f <= 94: g.rotate("bow", f, 14 * math.sin(2 * math.pi * (f - 78) / 5.3) * math.sin(math.pi * (f - 78) / 16), "roll")
    u = (f - 104) / 14.0                                                # bunny hop: nose up, then level in the air
    if 0 <= u <= 1: g.rotate("bike", f, 7 * math.sin(math.pi * min(1, 2 * u)), "pitch"); g.rotate("head", f, -5 * math.sin(math.pi * u), "pitch")
def idle_lift(t):
    u = (t * 144 - 104) / 14.0
    return 0.8 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=0.6, period=48)
