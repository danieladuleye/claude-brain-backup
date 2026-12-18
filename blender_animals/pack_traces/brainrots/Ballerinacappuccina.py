# Ballerinacappuccina = a ballerina with a CAPPUCCINO CUP for a head (cup + handle + face), pink dress, arms hanging with
# hands, thin legs under the skirt, pink pointe shoes. Elegant and a bit vain.
# Walk = ballet bourree: quick tiptoe steps, high knees, arms held out in second position and flowing, cup tilts coquettishly.
# Idle = first position -> arms rise overhead -> full PIROUETTE on one leg (other leg in passe) -> curtsy -> little cup sip-tilt.
X0 = -0.32
BONES = {"root": ((X0, -3.08, 0), (X0, -2.08, 0), None), "body": ((X0, -1.3, 0), (X0, 0.5, 0), "root"),
         "head": ((X0, 0.65, 0), (X0, 2.5, 0), "body"),
         "arm_R": ((0.71, 0.45, -0.11), (0.71, -1.4, -0.11), "body"), "arm_L": ((-1.35, 0.45, -0.11), (-1.35, -1.4, -0.11), "body"),
         "leg_R": ((0.03, -1.25, 0), (0.03, -3.0, 0), "body"), "leg_L": ((-0.67, -1.25, 0), (-0.67, -3.0, 0), "body")}
def OWNER(mn, mx):
    cx = (mn[0] + mx[0]) / 2
    if mn[1] > 0.55: return "head"
    if mn[0] > 0.3 and mx[1] < 0.7 and mn[1] > -1.5: return "arm_R"
    if mx[0] < -0.95 and mx[1] < 0.7: return "arm_L"
    if mx[1] < -1.2: return "leg_R" if cx > X0 else "leg_L"
    return "body"
LEGS = {"leg_L": ("shin_L", "front"), "leg_R": ("shin_R", "front")}
CUTS = {"fleg": -2.05, "bleg": -2.05}
def POST_RIG(ob, rig):                       # elbows: same narrow-ring joint as the knees
    add_joint(ob, rig, "arm_R", "farm_R", -0.35); add_joint(ob, rig, "arm_L", "farm_L", -0.35)
PH = {"leg_L": 0.0, "leg_R": 0.5}
def walk_sig(g, f, t):
    lift_legs(g, f, t, PH, 0.5, 0.18)
    for s_, a_, fa in ((-1, "arm_R", "farm_R"), (1, "arm_L", "farm_L")):          # second position, breathing with the steps
        g.rotate(a_, f, s_ * (62 + 6 * S(P2 * 2 * t + (0 if s_ > 0 else 1))), "roll"); g.rotate(a_, f, 8, "pitch")
        g.rotate(fa, f, s_ * (-18 - 6 * S(P2 * 2 * (t - 0.1))), "roll")
    g.rotate("head", f, 7 * S(P2 * t), "roll"); g.rotate("head", f, 4 * S(P2 * (t + 0.25)), "yaw")
    g.rotate("body", f, 3, "pitch")
WALK = dict(N=20, phases=PH, sig=walk_sig,
            kw=dict(amp=16, fold=(0, 45), stance=0.5, roll=2, sway=3, pitch=0.5, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
def arms(r_out, fr=0.0, pr=0.0):
    return {"arm_R": {"roll": -r_out, "pitch": pr}, "arm_L": {"roll": r_out, "pitch": pr}, "farm_R": {"roll": -fr}, "farm_L": {"roll": fr}}
IKEYS = [(0, {}), (14, {}),
         (30, dict(arms(135, 30, 12))),                                                         # arms rise to fifth (overhead)
         (40, dict(arms(135, 30, 12), leg_L={"pitch": 50}, shin_L={"pitch": -95})),             # passe
         (72, dict(arms(135, 30, 12), leg_L={"pitch": 50}, shin_L={"pitch": -95})),             # (spin happens in idle_fx)
         (86, dict(arms(70, 20), head={"roll": -6})),
         (98, dict(arms(40, 15, -20), body={"pitch": -12}, head={"pitch": -10, "roll": 8}, leg_L={"pitch": -20})),   # curtsy
         (110, dict(arms(40, 15, -20), body={"pitch": -12}, head={"pitch": -10, "roll": 8}, leg_L={"pitch": -20})),
         (120, {}), (128, dict(head={"roll": 14, "pitch": 6}, arm_R={"pitch": 40, "roll": 10}, farm_R={"pitch": 50})),  # sip-tilt
         (136, dict(head={"roll": 14, "pitch": 6}, arm_R={"pitch": 40, "roll": 10}, farm_R={"pitch": 50})), (144, {})]
def idle_fx(g, f, t):
    u = (f - 42) / 28.0
    if 0 <= u <= 1: g.rotate("body", f, 360 * (u * u * (3 - 2 * u)), "yaw")        # the pirouette
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, breathe=0.8, period=48)
