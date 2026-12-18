# Avocadiniguffo = an AVOCADO OWL: green avocado-skin owl body+head (one fused piece), pale face disk, dark brow-tufts,
# grey beak, the red-brown chest patch is the avocado PIT, dark-green feathered wings, orange feet with claws.
# Walk = owl waddle (approved OW grammar): big roll over each planted foot, head stays level, wings flick out, tufts bob.
# Idle = owl head-snap round (hold, creepy), snap back, tufts twitch, wings fluff, the pit THUMPS like a heartbeat.
BONES = {"root": ((0, -3.57, 0), (0, -2.57, 0), None), "body": ((0, -2.6, 0.2), (0, 0.45, 0.2), "root"),
         "head": ((0, 0.45, 0.2), (0, 3.3, 0.2), "body"), "tufts": ((0, 2.49, -1.6), (0, 3.57, -1.6), "head"),
         "pit": ((0, -1.0, -1.38), (0, -1.0, -1.9), "body"),
         "wing_R": ((1.15, 0.15, -0.4), (1.9, -2.5, -0.4), "body"), "wing_L": ((-1.15, 0.15, -0.4), (-1.9, -2.5, -0.4), "body"),
         "leg_R": ((0.85, -2.1, -0.3), (0.85, -3.57, -0.3), "body"), "leg_L": ((-0.85, -2.1, -0.3), (-0.85, -3.57, -0.3), "body")}
def OWNER(mn, mx):
    if mn[1] > 2.4 and mn[2] < -1.4: return "tufts"
    if mn[1] > 0.4: return "head"                          # face disk, eyes, beak
    if mn[0] > 0.7 and mx[0] > 2: return "wing_R"
    if mx[0] < -0.7 and mn[0] < -2: return "wing_L"
    if mx[1] < -2.0: return "leg_R" if mn[0] + mx[0] > 0 else "leg_L"
    if mx[2] < -1.3 and mx[1] < 0.1: return "pit"
    return "body"
LEGS = {}; CUTS = {}
def POST_RIG(ob, rig): split_up(ob, "body", "head", 0.45)
PH = {"leg_L": 0.0, "leg_R": 0.5}
def swing(t, ph, amp, st=0.6):
    u = (t - ph) % 1
    if u < st: return amp * (1 - 2 * u / st)
    return -amp * math.cos(math.pi * (u - st) / (1 - st))
def walk_sig(g, f, t):
    for leg, ph in PH.items(): g.rotate(leg, f, swing(t, ph, 22), "pitch")
    lift_legs(g, f, t, PH, 0.6, 0.3, tuck=10)
    g.rotate("body", f, 9 * S(P2 * t), "roll")                     # waddle over each foot
    g.rotate("head", f, -8 * S(P2 * (t - 0.04)), "roll")          # head stays level in space
    g.rotate("wing_R", f, -(4 + 7 * max(0.0, -S(P2 * t))), "roll"); g.rotate("wing_L", f, 4 + 7 * max(0.0, S(P2 * t)), "roll")
    g.rotate("tufts", f, 5 * S(2 * P2 * (t - 0.2)), "pitch")
    g.move("pit", f, (0, 0, 0))
WALK = dict(N=22, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.6, roll=0, sway=4, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
IKEYS = [(0, {}), (16, {}),
         (22, dict(head={"yaw": 85})), (46, dict(head={"yaw": 88, "roll": -6})),          # snap round + hold, creepy tilt
         (50, dict(head={"yaw": 0})), (62, {}),
         (70, dict(wing_R={"roll": -22}, wing_L={"roll": 22}, body={"pitch": -3})),        # fluff
         (78, dict(wing_R={"roll": -4}, wing_L={"roll": 4})),
         (84, dict(wing_R={"roll": -20}, wing_L={"roll": 20})), (92, {}),
         (104, dict(head={"yaw": -60, "roll": 10})), (124, dict(head={"yaw": -62, "roll": 12})), (130, {}), (144, {})]
def idle_fx(g, f, t):
    g.rotate("tufts", f, (8 if f % 37 in (0, 1, 2) else 0) + 2 * S(P2 * f / 48), "pitch")      # twitch
    for b in (0, 10, 72, 82):                                       # pit heartbeat: lub-dub, twice
        u = (f - b - 28) / 4.0
        if 0 <= u <= 1: g.move("pit", f, (0, 0, 0)); g.rotate("pit", f, 0, "pitch")
    beat = sum(max(0.0, math.sin(math.pi * (f - s) / 4.0)) if 0 <= f - s <= 4 else 0 for s in (54, 60, 110, 116))
    if beat:
        g.move("pit", f, (0, -0.16 * beat, 0)); g.rotate("body", f, -1.5 * beat, "pitch")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.0, period=48)
