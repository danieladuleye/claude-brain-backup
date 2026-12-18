# Espressosignora = the ESPRESSO LADY: a white espresso cup as her head (dark coffee inside, side handle, long lashes,
# glam brows, big dark lips), tanned arms, an elegant black slip DRESS with a ragged hem, slim legs in black sneakers.
# Elegant Italian signora energy.
# Walk = CATWALK: crossing steps, hips sway and roll, arms swing gracefully with soft elbows, cup head steady and proud.
# Idle = hand-on-hip pose, the Italian "MA CHE VUOI" pinched-fingers gesture shaking, a diva head toss, foot tap.
X0 = -0.32
BONES = {"root": ((X0, -3.04, 0), (X0, -2.04, 0), None), "body": ((X0, -1.2, 0), (X0, 0.6, 0), "root"),
         "head": ((X0, 0.75, 0), (X0, 3.0, 0), "body"),
         "arm_R": ((0.7, 0.45, -0.1), (0.85, -1.4, -0.15), "body"), "arm_L": ((-1.33, 0.45, -0.1), (-1.5, -1.4, -0.15), "body"),
         "leg_R": ((0.03, -1.2, 0.0), (0.03, -3.04, 0.0), "body"), "leg_L": ((-0.66, -1.2, 0.0), (-0.66, -3.04, 0.0), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2 - X0; s = "R" if cx > 0 else "L"
    if mn[1] > 0.8: return "head"
    if abs(cx) > 0.6 and mx[1] < 0.65 and mx[0] - mn[0] < 0.8: return "arm_" + s
    if mx[1] < -1.2 and mx[0] - mn[0] < 0.7: return "leg_" + s
    return "body"
LEGS = {}; CUTS = {}
def POST_RIG(ob, rig):
    add_joint(ob, rig, "arm_R", "farm_R", -0.4); add_joint(ob, rig, "arm_L", "farm_L", -0.4)
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.28)
    g.rotate("leg_R", f, 4, "yaw"); g.rotate("leg_L", f, -4, "yaw")              # crossing catwalk line
    g.rotate("body", f, 6 * S(P2 * t), "roll"); g.rotate("body", f, 5 * S(P2 * t), "yaw")
    g.rotate("head", f, -6 * S(P2 * t), "roll")                                   # head stays level, proud
    w = S(P2 * (t - 0.05))
    g.rotate("arm_R", f, 18 * w, "pitch"); g.rotate("arm_L", f, -18 * w, "pitch")
    g.rotate("farm_R", f, 14 + 8 * w, "pitch"); g.rotate("farm_L", f, 14 - 8 * w, "pitch")
WALK = dict(N=24, phases=PH, sig=walk_sig,
            kw=dict(amp=22, fold=(0, 0), stance=0.55, roll=0, sway=3, pitch=1.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
HIP = dict(arm_L={"roll": -30, "pitch": -10}, farm_L={"roll": 70, "yaw": 20}, body={"roll": -4}, leg_R={"roll": -5})
GEST = dict(HIP, arm_R={"pitch": 35, "roll": -12}, farm_R={"pitch": 95}, head={"roll": 8, "pitch": 4})
TOSS = dict(HIP, head={"roll": -14, "pitch": 12, "yaw": 10}, arm_R={"pitch": 10})
IKEYS = [(0, {}), (12, HIP), (30, HIP), (40, GEST), (66, GEST), (74, HIP), (84, TOSS), (96, TOSS), (104, HIP), (134, HIP), (144, {})]
def idle_fx(g, f, t):
    if 42 <= f <= 66: g.rotate("farm_R", f, 9 * math.sin(2 * math.pi * f / 4), "pitch")          # ma che vuoi shake
    if 106 <= f <= 132:                                                                            # impatient foot tap
        v = ((f - 106) % 6.5) / 6.5; g.rotate("leg_R", f, 10 * math.sin(math.pi * v), "pitch")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.8, period=48)
