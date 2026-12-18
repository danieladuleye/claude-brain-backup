# Brrbrrpatapim = the FOREST APE-TRUNK: a mossy green block body that is also the head (wood-tan face, long droopy NOSE,
# heavy brows), long ape arms with big tan hands, short mossy legs with HUGE flat tan feet. Jungle spirit, stompy.
# Walk = heavy big-foot stomp: feet lift high and slap down flat, body rolls over each foot, long arms swing ape-like,
#        nose wobbles late. Idle = "pata-pim" stomps (left, right), scratches its head with a big hand, nose-wiggle sniff,
#        looks around the forest.
BONES = {"root": ((0, -3.67, 0.3), (0, -2.67, 0.3), None), "body": ((0, -0.4, 0.3), (0, 3.5, 0.3), "root"),
         "nose": ((0, 1.5, -1.0), (0, -1.1, -1.95), "body"),
         "arm_R": ((1.6, 2.1, -0.2), (2.6, 0.3, -0.3), "body"), "farm_R": ((2.6, 0.3, -0.3), (3.2, -1.9, -0.6), "arm_R"),
         "arm_L": ((-1.6, 2.1, -0.2), (-2.6, 0.3, -0.3), "body"), "farm_L": ((-2.6, 0.3, -0.3), (-3.2, -1.9, -0.6), "arm_L"),
         "leg_R": ((1.1, -0.3, 0.95), (1.1, -3.67, 0.95), "body"), "leg_L": ((-1.1, -0.3, 0.95), (-1.1, -3.67, 0.95), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if abs(cx) < 0.8 and mn[2] < -1.85: return "nose"
    if abs(cx) > 1.5 and mn[1] > 0.0 and (mx[1] > 2.0 or mn[1] > 0.3): return "arm_" + s     # upper arm + shoulder pieces
    if abs(cx) > 1.7: return "farm_" + s                                                       # forearm, elbow piece, hand
    if mx[1] < 0.3 and abs(cx) > 0.3 and mx[0] - mn[0] < 3.2: return "leg_" + s
    return "body"
LEGS = {"leg_L": ("shin_L", "front"), "leg_R": ("shin_R", "front")}
CUTS = {"fleg": -2.2, "bleg": -2.2}
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.35)
    w = S(P2 * (t - 0.06))
    g.rotate("arm_R", f, 16 * w, "pitch"); g.rotate("arm_L", f, -16 * w, "pitch")
    g.rotate("farm_R", f, 10 + 8 * S(P2 * (t - 0.15)), "pitch"); g.rotate("farm_L", f, 10 - 8 * S(P2 * (t - 0.15)), "pitch")
    g.rotate("arm_R", f, 6, "roll"); g.rotate("arm_L", f, -6, "roll")
    g.rotate("nose", f, 7 * S(P2 * 2 * (t - 0.12)), "pitch"); g.rotate("nose", f, 5 * S(P2 * (t - 0.12)), "roll")
WALK = dict(N=28, phases=PH, sig=walk_sig,
            kw=dict(amp=18, fold=(0, 50), stance=0.55, roll=6, sway=4, pitch=1.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
STOMP_R = dict(leg_R={"pitch": 38}, shin_R={"pitch": -55}, body={"roll": -6}, arm_L={"roll": -14}, arm_R={"roll": 10})
STOMP_L = dict(leg_L={"pitch": 38}, shin_L={"pitch": -55}, body={"roll": 6}, arm_R={"roll": 14}, arm_L={"roll": -10})
SCRATCH = dict(arm_R={"roll": -120, "pitch": 10}, farm_R={"roll": -70}, body={"roll": 5}, nose={"roll": -6})
IKEYS = [(0, {}), (8, {}), (18, STOMP_R), (22, {}), (32, STOMP_L), (36, {}), (46, STOMP_R), (50, {}),
         (64, SCRATCH), (86, SCRATCH), (96, {}),
         (110, dict(body={"yaw": 18}, nose={"yaw": 6})), (120, dict(body={"yaw": -16}, nose={"yaw": -6})), (130, {}), (144, {})]
def idle_fx(g, f, t):
    if 66 <= f <= 86: g.rotate("farm_R", f, 12 * math.sin(2 * math.pi * f / 5), "pitch")   # scratch scratch
    if 98 <= f <= 108: g.rotate("nose", f, 9 * math.sin(2 * math.pi * f / 3.5), "roll")    # sniff wiggle
    for a in (22, 36, 50):                                                                    # slap: body jolt on impact
        if a <= f <= a + 3: g.rotate("body", f, -2.5 * (1 - (f - a) / 3), "pitch")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.0, period=48)
