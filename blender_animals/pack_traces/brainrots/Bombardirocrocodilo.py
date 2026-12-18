# Bombardirocrocodilo = the BOMBER CROCODILE: a grey WW2-style bomber plane (fuselage, cockpit glass, big wings, tail fin,
# tail planes, 4 wing engines + 2 tail engines with propellers) with a green CROCODILE head as its nose (toothy jaw).
# A flier: it never walks. Walk = cruising flight: hovers at altitude, gentle banking S-turns, nose bobs, all propellers
# spinning, jaw chomps. Idle = holds a hover, looks left/right, opens the jaw wide ("BOMBARDIRO!"), then a full BARREL ROLL.
BONES = {"root": ((0, -1.77, 0), (0, -0.77, 0), None), "body": ((0, -0.6, 2.0), (0, -0.6, -1.2), "root"),
         "head": ((0, -0.9, -1.2), (0, -0.9, -5.0), "body"), "jaw": ((0, -1.0, -2.95), (0, -1.3, -4.95), "head")}
PROPS = {"prop_R1": (1.745, -1.06), "prop_L1": (-1.745, -1.06), "prop_R2": (3.02, -0.95), "prop_L2": (-3.02, -0.95)}
TPROPS = {"tprop_R": (1.32, -0.75), "tprop_L": (-1.32, -0.75)}
for n, (x, y) in PROPS.items(): BONES[n] = ((x, y, -1.2), (x, y, -1.8), "body")
for n, (x, y) in TPROPS.items(): BONES[n] = ((x, y, 3.3), (x, y, 3.8), "body")
def OWNER(mn, mx):
    cx, cz = (mn[0] + mx[0]) / 2, (mn[2] + mx[2]) / 2; w = max(mx[0] - mn[0], mx[2] - mn[2])
    if w < 1.2 and -1.7 < cz < -1.0 and abs(cx) > 1.1:                  # propeller blades + hub + spinner plate
        return min(PROPS, key=lambda n: abs(PROPS[n][0] - cx))
    if w < 0.8 and 3.2 < cz < 3.7 and abs(cx) > 0.9: return "tprop_R" if cx > 0 else "tprop_L"
    if mx[1] < -0.9 and mn[2] < -2.9: return "jaw"                       # lower jaw
    if mx[2] < -1.0 and abs(cx) < 1.0: return "head"                     # snout, head blocks, eyes, tooth
    return "body"
LEGS = {}; CUTS = {}
def spin(g, f, N, turns):
    for n in list(PROPS) + list(TPROPS): g.rotate(n, f, (360.0 * turns * f / N) % 360.0 * (1 if n.endswith(("R1", "R2", "_R")) else -1), "roll")
def walk_sig(g, f, t):
    spin(g, f, 48, 16)
    g.rotate("body", f, 12 * S(P2 * t), "roll"); g.rotate("body", f, 6 * S(P2 * t - 0.6), "yaw"); g.rotate("body", f, 3 * S(P2 * 2 * t), "pitch")
    g.rotate("head", f, -4 * S(P2 * t - 0.3), "yaw")
    g.rotate("jaw", f, 16 * max(0.0, S(P2 * 2 * t)) ** 3, "pitch")
WALK = dict(N=48, phases={}, sig=walk_sig, hover=lambda t: 2.6 + 0.35 * math.sin(2 * math.pi * 2 * t),
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=0, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
IKEYS = [(0, {}), (14, {}), (24, dict(head={"yaw": 22}, body={"roll": -6})), (36, dict(head={"yaw": 22}, body={"roll": -6})),
         (46, dict(head={"yaw": -20}, body={"roll": 6})), (58, dict(head={"yaw": -20}, body={"roll": 6})), (66, {}),
         (72, dict(head={"pitch": 8}, jaw={"pitch": 38})), (86, dict(head={"pitch": 8}, jaw={"pitch": 38})), (92, {}), (144, {})]
def idle_fx(g, f, t):
    spin(g, f, 144, 48)
    u = (f - 100) / 30.0                                                 # BARREL ROLL
    if 0 <= u <= 1: g.rotate("body", f, 360 * (u * u * (3 - 2 * u)), "roll")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.0, period=48, hover=lambda t: 2.6 + 0.3 * math.sin(2 * math.pi * 3 * t))
