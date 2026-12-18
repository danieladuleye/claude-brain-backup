# Cappuccinoassassino = the NINJA COFFEE CUP: black/white takeaway cup with a lid, a steel ninja HEADBAND with a plate,
# angry slit eyes, thin black arms each gripping a KATANA (blades point forward), short legs in black sneakers.
# Lore: the silent coffee assassin - fast, sneaky, slashes.
# Walk = NINJA RUN: body leans forward, arms swept far back so both katanas trail behind, quick light steps.
# Idle = ninja guard stance, suspicious look left/right, CROSS-SLASH (both blades raised, X-slash down),
#        a katana twirl, then a BACKFLIP and lands back in guard.
BONES = {"root": ((0, -3.49, 0.5), (0, -2.49, 0.5), None), "body": ((0, -1.25, 0.9), (0, 3.2, 0.9), "root"),
         "arm_R": ((2.05, 1.0, 1.05), (2.4, -1.5, 1.0), "body"), "hand_R": ((2.4, -1.5, 0.95), (2.4, -1.5, -0.5), "arm_R"),
         "arm_L": ((-2.05, 1.0, 1.05), (-2.4, -1.5, 1.0), "body"), "hand_L": ((-2.4, -1.5, 0.95), (-2.4, -1.5, -0.5), "arm_L"),
         "leg_R": ((0.88, -1.3, 1.0), (0.88, -3.49, 1.0), "body"), "leg_L": ((-0.88, -1.3, 1.0), (-0.88, -3.49, 1.0), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2; s = "R" if cx > 0 else "L"
    if abs(cx) > 1.9 and (mn[2] < -1.0 or mx[1] < -1.1): return "hand_" + s           # katana, hilt, guard, fist
    if abs(cx) > 1.4 and mx[1] > 1.0 and mx[0] - mn[0] < 1.5: return "arm_" + s
    if mx[1] < -1.2 and 0.3 < abs(cx) < 1.5: return "leg_" + s
    return "body"
LEGS = {}; CUTS = {}
PH = {"leg_L": 0.0, "leg_R": 0.5}
LEAN = 12
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.5, 0.3)
    g.rotate("body", f, -LEAN, "pitch"); g.rotate("leg_R", f, LEAN, "pitch"); g.rotate("leg_L", f, LEAN, "pitch")
    for s, k in (("R", 1), ("L", -1)):                                  # arms swept back, blades trailing
        g.rotate("arm_" + s, f, -55 + 4 * S(P2 * 2 * t), "pitch"); g.rotate("arm_" + s, f, k * 8, "roll")
        g.rotate("hand_" + s, f, -60, "pitch")
WALK = dict(N=16, phases=PH, sig=walk_sig,
            kw=dict(amp=34, fold=(0, 0), stance=0.5, roll=2, sway=1.5, pitch=1.0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
GUARD = dict(body={"pitch": -5}, leg_R={"pitch": -10, "roll": 6}, leg_L={"pitch": 16, "roll": -6},
             arm_R={"pitch": 30, "roll": -10}, arm_L={"pitch": 14, "roll": 10}, hand_R={"pitch": 20}, hand_L={"pitch": -10})
def mix(*ds):
    out = {}
    for d in ds:
        for b, kv in d.items():
            for a, v in kv.items(): out.setdefault(b, {})[a] = out.get(b, {}).get(a, 0) + v
    return out
RAISE = mix(GUARD, dict(arm_R={"pitch": 110, "roll": 10}, arm_L={"pitch": 126, "roll": -20}, body={"pitch": 8}))
SLASH = mix(GUARD, dict(arm_R={"pitch": 10, "yaw": 35}, arm_L={"pitch": 26, "yaw": -35}, body={"pitch": -12}, hand_R={"pitch": -20}, hand_L={"pitch": 10}))
IKEYS = [(0, GUARD), (10, GUARD), (18, mix(GUARD, dict(body={"yaw": 25}))), (28, mix(GUARD, dict(body={"yaw": 25}))),
         (36, mix(GUARD, dict(body={"yaw": -25}))), (46, mix(GUARD, dict(body={"yaw": -25}))), (52, GUARD),
         (60, RAISE), (66, RAISE), (69, SLASH), (80, SLASH), (88, GUARD), (144, GUARD)]
def idle_fx(g, f, t):
    if 90 <= f <= 104: g.rotate("hand_R", f, 360 * ((f - 90) / 14.0), "pitch")              # katana twirl
    u = (f - 112) / 16.0                                                                       # BACKFLIP
    if 0 <= u <= 1:
        e = u * u * (3 - 2 * u); g.rotate("body", f, 360 * e, "pitch")
        tuck = math.sin(math.pi * u); g.rotate("leg_R", f, 50 * tuck, "pitch"); g.rotate("leg_L", f, 50 * tuck, "pitch")
def idle_lift(t):
    f = t * 144
    if 108 <= f < 112: return -0.25 * math.sin(math.pi * (f - 108) / 4)                    # crouch before the jump
    u = (f - 112) / 16.0
    return 1.6 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=0.8, period=36)
