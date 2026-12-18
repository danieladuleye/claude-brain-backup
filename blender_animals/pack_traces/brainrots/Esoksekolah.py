# Esoksekolah ("tomorrow, school") = the SCREAMING SCHOOLHOUSE: a brown brick school building with a pitched roof and a
# little BELL TOWER (green cap, gold bell), a huge face on the front wall (eyes, blush, toothy open mouth) with a long
# pink TONGUE flopping out, stiff arms straight out to the sides, two short legs at the back.
# Walk = stiff house WADDLE: arms out like a scarecrow, body rocks side to side, tongue flops with a lag, bell swings.
# Idle = the SCHOOL BELL rings (bell swings hard, whole house shakes), then "AAAH" tongue-out SCREAM (jaw drops,
#        tongue whips), arm flail, back to a tired slump.
BONES = {"root": ((0, -4.62, 1.2), (0, -3.62, 1.2), None), "body": ((0, -2.1, 1.0), (0, 2.8, 1.0), "root"),
         "bell": ((0, 3.88, 0.68), (0, 3.17, 0.68), "body"),
         "jaw": ((0, -0.8, 0.3), (0, -2.4, -0.6), "body"), "tongue": ((0, -1.9, -0.5), (0, -2.6, -2.4), "jaw"),
         "arm_R": ((1.95, -1.68, 0.86), (5.3, -1.68, 0.86), "body"), "arm_L": ((-1.95, -1.68, 0.86), (-5.3, -1.68, 0.86), "body"),
         "leg_R": ((1.3, -2.1, 1.8), (1.3, -4.62, 1.8), "body"), "leg_L": ((-1.3, -2.1, 1.8), (-1.3, -4.62, 1.8), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if mn[1] > 3.1 and mx[1] < 3.9 and abs(cx) < 0.4: return "bell"
    if abs(cx) > 1.8 and mx[1] < -0.9: return "arm_" + s
    if mx[1] < -1.9 and abs(cx) > 0.4 and mn[2] > 0.1: return "leg_" + s
    if mn[2] < -2.0: return "tongue"
    if mx[1] < -0.6 and mn[2] < -0.7 and mx[2] < 0.5 and mx[0] - mn[0] > 3.0: return "jaw"
    return "body"
LEGS = {}; CUTS = {}
def POST_RIG(ob, rig):
    add_joint(ob, rig, "tongue", "tongue2", -2.75)
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.55, 0.3)
    g.rotate("body", f, -7 * S(P2 * t), "roll")
    g.rotate("arm_R", f, 6 * S(P2 * t), "roll"); g.rotate("arm_L", f, 6 * S(P2 * t), "roll")
    g.rotate("tongue", f, 12 * S(P2 * t - 0.8), "yaw"); g.rotate("tongue2", f, 16 * S(P2 * t - 1.4), "yaw")
    g.rotate("tongue", f, 6 * S(P2 * 2 * t - 0.8), "pitch")
    g.rotate("bell", f, 18 * S(P2 * t - 0.6), "roll")
WALK = dict(N=24, phases=PH, sig=walk_sig,
            kw=dict(amp=24, fold=(0, 0), stance=0.55, roll=0, sway=3, pitch=1.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
SCREAM = dict(jaw={"pitch": -14}, body={"pitch": 5}, arm_R={"roll": -30}, arm_L={"roll": 30}, tongue={"pitch": -10})
SLUMP = dict(body={"pitch": -5, "roll": 3}, arm_R={"roll": 50}, arm_L={"roll": -50}, tongue={"pitch": 12})
IKEYS = [(0, {}), (40, {}), (48, SCREAM), (76, SCREAM), (86, {}), (100, SLUMP), (130, SLUMP), (144, {})]
def idle_fx(g, f, t):
    u = (f - 6) / 30.0                                                 # DING DING: bell swings, house shudders
    if 0 <= u <= 1:
        e = math.sin(math.pi * u); g.rotate("bell", f, 40 * e * math.sin(2 * math.pi * 4 * u), "roll")
        g.rotate("body", f, 2.5 * e * math.sin(2 * math.pi * 8 * u), "roll")
    if 48 <= f <= 76:                                                  # scream: tongue whips, arms flail
        g.rotate("tongue", f, 14 * math.sin(2 * math.pi * f / 5), "yaw"); g.rotate("tongue2", f, 20 * math.sin(2 * math.pi * f / 5 - 1), "yaw")
        g.rotate("arm_R", f, 14 * math.sin(2 * math.pi * f / 4), "roll"); g.rotate("arm_L", f, -14 * math.sin(2 * math.pi * f / 4 + 1), "roll")
    g.rotate("tongue2", f, 5 * S(P2 * f / 36), "pitch")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.8, period=48)
