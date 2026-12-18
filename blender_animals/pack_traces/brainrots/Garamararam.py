# Garamararam = the GRUMPY SALT SHAKER: a tall grey shaker body with a dark lid full of pour holes on top, a stern stone
# face (heavy brows/glasses, long nose, deep frown) and short bare legs with toes. Permanently annoyed.
# Walk = grumpy STIFF STOMP: short heavy steps, body barely bends, rocks side to side like a pillar being walked.
# Idle = grumbles (body sighs), taps foot impatiently, then leans forward and SHAKES itself out (salt-shaker shake:
#        tips 24 deg, feet planted, and rattles), rights itself, glares around.
BONES = {"root": ((0, -2.6, -0.2), (0, -1.6, -0.2), None), "body": ((0, -1.45, 0), (0, 2.6, 0), "root"),
         "leg_R": ((0.49, -1.45, -0.15), (0.49, -2.6, -0.15), "body"), "leg_L": ((-0.49, -1.45, -0.15), (-0.49, -2.6, -0.15), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if mx[1] < -1.0: return "leg_" + s
    return "body"
LEGS = {}; CUTS = {}
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.6, 0.22)
    g.rotate("body", f, -5 * S(P2 * t), "roll"); g.rotate("body", f, 3 * S(P2 * t), "yaw")
WALK = dict(N=24, phases=PH, sig=walk_sig,
            kw=dict(amp=26, fold=(0, 0), stance=0.6, roll=0, sway=2, pitch=0.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
SHAKE = dict(body={"pitch": -24}, leg_R={"pitch": 24}, leg_L={"pitch": 24})
IKEYS = [(0, {}), (14, dict(body={"pitch": -3})), (24, {}), (56, {}), (66, SHAKE), (94, SHAKE), (106, {}),
         (114, dict(body={"yaw": 22})), (124, dict(body={"yaw": -22})), (134, {}), (144, {})]
def idle_fx(g, f, t):
    if 28 <= f <= 52:                                                # impatient foot tap
        v = ((f - 28) % 6) / 6.0; g.rotate("leg_R", f, 9 * math.sin(math.pi * v), "pitch")
    if 68 <= f <= 92:                                                # shake shake shake
        k = math.sin(math.pi * (f - 68) / 24)
        g.rotate("body", f, 9 * k * math.sin(2 * math.pi * f / 3), "pitch"); g.rotate("body", f, 4 * k * math.sin(2 * math.pi * f / 4.5), "roll")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.6, period=48)
