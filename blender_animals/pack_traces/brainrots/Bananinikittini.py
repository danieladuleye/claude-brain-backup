# Bananinikittini = the crying BANANA CAT: a sad cat face peeking out of a banana costume, furry brown arms with fists,
# bent furry legs with pale feet. Always on the edge of tears.
# Walk = slumped sad trudge: small steps, body hangs forward, arms dangle and swing late, sniffle bobs.
# Idle = sobs (shoulders shudder), wipes an eye with a fist, looks up hopeful, sags again with a big sigh.
BONES = {"root": ((0, -3.19, 0.3), (0, -2.19, 0.3), None), "body": ((0, -1.2, 0.3), (0, 2.9, 0.3), "root"),
         "arm_R": ((0.75, 0.3, 0.52), (1.5, -1.7, 0.6), "body"), "arm_L": ((-0.75, 0.3, 0.52), (-1.5, -1.7, 0.6), "body"),
         "leg_R": ((0.7, -1.1, 0.3), (0.7, -3.19, 0.3), "body"), "leg_L": ((-0.7, -1.1, 0.3), (-0.7, -3.19, 0.3), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2
    if abs(cx) > 1.1 and mx[1] < -1.5 and mn[1] > -2.4: return "arm_R" if cx > 0 else "arm_L"     # fists
    if mx[0] - mn[0] > 1.5 and mn[1] > -1.8 and abs(cx) > 0.5: return "arm_R" if cx > 0 else "arm_L"
    if mn[1] < -2.8 and abs(cx) > 0.3: return "leg_R" if cx > 0 else "leg_L"
    return "body"
LEGS = {"leg_L": ("shin_L", "front"), "leg_R": ("shin_R", "front")}
CUTS = {"fleg": -2.2, "bleg": -2.2}
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.58, 0.18)
    g.rotate("body", f, -7, "pitch")                                    # slumped
    g.rotate("arm_R", f, -10 * S(P2 * (t - 0.12)), "pitch"); g.rotate("arm_L", f, 10 * S(P2 * (t - 0.12)), "pitch")
    g.rotate("arm_R", f, 4, "roll"); g.rotate("arm_L", f, -4, "roll")
    if 0.40 <= t < 0.48: g.rotate("body", f, 3, "pitch")                # sniffle
WALK = dict(N=28, phases=PH, sig=walk_sig,
            kw=dict(amp=14, fold=(0, 45), stance=0.58, roll=4, sway=3, pitch=1.2, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
SAG = dict(body={"pitch": -10}, arm_R={"roll": 3}, arm_L={"roll": -3})
WIPE = dict(body={"pitch": -8, "roll": 4}, arm_R={"pitch": 95, "roll": -38})
IKEYS = [(0, {}), (14, SAG), (58, SAG), (70, WIPE), (90, WIPE), (100, {}),
         (110, dict(body={"pitch": 9}, arm_R={"pitch": 8}, arm_L={"pitch": 8})), (122, dict(body={"pitch": 9})),   # hopeful look up
         (134, dict(body={"pitch": -12}, arm_R={"roll": 5}, arm_L={"roll": -5})), (144, {})]
def idle_fx(g, f, t):
    if 18 <= f <= 58:                                                    # sobbing shudders
        s_ = max(0.0, math.sin(2 * math.pi * f / 6.0)) * min(1, (f - 18) / 6, (58 - f) / 6)
        g.rotate("body", f, -3 * s_, "pitch"); g.move("arm_R", f, (0, 0, 0.05 * s_)); g.move("arm_L", f, (0, 0, 0.05 * s_))
    if 72 <= f <= 90: g.rotate("arm_R", f, 8 * math.sin(2 * math.pi * f / 6.0), "yaw")      # rub rub
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=1.0, period=48)
