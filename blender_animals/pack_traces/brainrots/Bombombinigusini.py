# Bombombinigusini = the GOOSE BOMBER (Bombardiro's rival): grey jet/bomber body, cockpit, wings with 4 engines + props,
# tail fin + tail engines, a white GOOSE head as the nose (orange beak, upper + lower), orange webbed feet dangling below.
# Flier. Walk = cruising flight, slight weave, webbed feet PADDLE the air alternately, beak honks.
# Idle = hover, look around, ANGRY GOOSE HONK (neck thrust forward, beak wide, feet kick), then a full LOOP-THE-LOOP.
BONES = {"root": ((0, -1.82, 0), (0, -0.82, 0), None), "body": ((0, -0.4, 2.0), (0, -0.4, -1.0), "root"),
         "head": ((0, -0.2, -1.0), (0, -0.2, -4.6), "body"), "jaw": ((0, -0.15, -3.2), (0, -0.4, -4.65), "head"),
         "foot_R": ((0.7, -1.1, 0.9), (0.7, -1.8, 0.9), "body"), "foot_L": ((-0.7, -1.1, 0.9), (-0.7, -1.8, 0.9), "body")}
PROPS = {"prop_R1": (1.54, -0.62), "prop_L1": (-1.54, -0.62), "prop_R2": (2.65, -0.52), "prop_L2": (-2.65, -0.52)}
TPROPS = {"tprop_R": (1.15, -0.35), "tprop_L": (-1.15, -0.35)}
for n, (x, y) in PROPS.items(): BONES[n] = ((x, y, -0.8), (x, y, -1.4), "body")
for n, (x, y) in TPROPS.items(): BONES[n] = ((x, y, 3.1), (x, y, 3.6), "body")
def OWNER(mn, mx):
    cx, cz = (mn[0] + mx[0]) / 2, (mn[2] + mx[2]) / 2; w = max(mx[0] - mn[0], mx[2] - mn[2])
    if w < 1.0 and -1.15 < cz < -0.5 and abs(cx) > 1.0: return min(PROPS, key=lambda n: abs(PROPS[n][0] - cx))
    if w < 0.8 and 3.0 < cz < 3.4 and abs(cx) > 0.7: return "tprop_R" if cx > 0 else "tprop_L"
    if mn[1] < -1.3 and abs(cx) < 1.4: return "foot_R" if cx > 0 else "foot_L"
    if mn[2] < -3.2 and mx[1] < -0.1: return "jaw"
    if mx[2] < -1.1 and abs(cx) < 1.1: return "head"
    return "body"
LEGS = {}; CUTS = {}
def spin(g, f, N, turns):
    for n in list(PROPS) + list(TPROPS): g.rotate(n, f, (360.0 * turns * f / N) % 360.0 * (1 if n.endswith(("R1", "R2", "_R")) else -1), "roll")
def walk_sig(g, f, t):
    spin(g, f, 48, 16)
    g.rotate("body", f, 7 * S(P2 * 2 * t), "roll"); g.rotate("body", f, 4 * S(P2 * 2 * t - 0.5), "yaw"); g.rotate("body", f, 2 * S(P2 * t), "pitch")
    g.rotate("foot_R", f, 25 * S(P2 * 3 * t), "pitch"); g.rotate("foot_L", f, -25 * S(P2 * 3 * t), "pitch")   # paddling
    g.rotate("head", f, 4 * S(P2 * 2 * t - 0.4), "yaw")
    g.rotate("jaw", f, 22 * max(0.0, S(P2 * t - 1.0)) ** 4, "pitch")                                         # honk
WALK = dict(N=48, phases={}, sig=walk_sig, hover=lambda t: 2.4 + 0.3 * math.sin(2 * math.pi * 2 * t),
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=0, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
HONK = dict(head={"pitch": -6}, jaw={"pitch": 34}, body={"pitch": -4}, foot_R={"pitch": 30}, foot_L={"pitch": -30})
IKEYS = [(0, {}), (12, {}), (22, dict(head={"yaw": -24})), (34, dict(head={"yaw": -24})), (42, dict(head={"yaw": 18})), (50, dict(head={"yaw": 18})),
         (56, {}), (62, HONK), (66, dict(head={"pitch": -2}, jaw={"pitch": 8})), (70, HONK), (80, HONK), (88, {}), (144, {})]
def idle_fx(g, f, t):
    spin(g, f, 144, 48)
    if 62 <= f <= 80: g.move("head", f, (0, 0, 0)); g.rotate("head", f, 3 * math.sin(2 * math.pi * f / 3), "roll")   # furious shake
    g.rotate("foot_R", f, 8 * S(P2 * f / 36), "pitch"); g.rotate("foot_L", f, -8 * S(P2 * f / 36), "pitch")
    u = (f - 98) / 34.0                                                  # LOOP-THE-LOOP
    if 0 <= u <= 1: g.rotate("body", f, 360 * (u * u * (3 - 2 * u)), "pitch")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.0, period=48,
            hover=lambda t: 2.4 + 0.3 * math.sin(2 * math.pi * 3 * t) + (2.2 * math.sin(math.pi * (t * 144 - 98) / 34) if 98 <= t * 144 <= 132 else 0))
