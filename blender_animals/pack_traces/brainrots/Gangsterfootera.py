# Gangsterfootera = the GANGSTER FOOT: a giant bare FOOT (big toes out front) wearing black track pants with white
# stripes around the ankle, a gold CHAIN with a pendant, black shades and a grey flat-brim CAP on top of the ankle.
# No legs - it IS the leg.
# Walk = HEEL-TOE ROLL with swagger: the whole foot rocks back on the heel, rolls forward onto the toes (toes bend
#        flat), the ankle "head" bobs and leans back cool.
# Idle = gangster head-NOD to the beat, impatient TOE TAP, then a big toes-up "KICK" back on the heel and a STOMP.
BONES = {"root": ((0, -2.45, 0.6), (0, -1.45, 0.6), None), "foot": ((0, -2.45, 0.6), (0, -0.8, 0.6), "root"),
         "toes": ((0, -2.0, -1.3), (0, -2.0, -3.1), "foot"), "body": ((0, -0.8, 1.2), (0, 2.4, 1.2), "foot")}
def OWNER(mn, mx):
    if mn[1] > -0.8: return "body"
    if mn[2] < -2.5 or (mn[2] < -1.2 and mx[2] < -1.2): return "toes"
    return "foot"
LEGS = {}; CUTS = {}
def walk_sig(g, f, t):
    a = -14 * S(P2 * t)                                                  # + = back on heel, - = forward onto toes
    g.rotate("foot", f, a, "pitch")
    g.rotate("toes", f, max(0.0, -a) * 1.0, "pitch")                     # toes stay flat when rolled forward
    g.rotate("body", f, 5 - 4 * S(P2 * 2 * t - 0.5), "pitch"); g.rotate("body", f, 6 * S(P2 * t), "yaw")
    g.rotate("body", f, 3 * S(P2 * t), "roll")
WALK = dict(N=20, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=2, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
KICK = dict(foot={"pitch": 22}, toes={"pitch": -14}, body={"pitch": -6})
IKEYS = [(0, {}), (40, {}), (76, {}), (86, KICK), (96, KICK), (100, dict(foot={"pitch": -4}, toes={"pitch": 4}, body={"pitch": 6})), (108, {}), (144, {})]
def idle_fx(g, f, t):
    if f <= 40:                                                          # head nod to the beat
        h = max(0.0, math.sin(2 * math.pi * f / 10)) ** 2; g.rotate("body", f, -8 * h, "pitch")
    if 46 <= f <= 72:                                                    # toe tap
        v = ((f - 46) % 6.5) / 6.5; g.rotate("toes", f, -14 * math.sin(math.pi * v), "pitch")
    if 112 <= f <= 140:
        h = max(0.0, math.sin(2 * math.pi * (f - 112) / 10)) ** 2; g.rotate("body", f, -6 * h, "pitch"); g.rotate("body", f, 4 * h, "roll")
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.6, period=36)
