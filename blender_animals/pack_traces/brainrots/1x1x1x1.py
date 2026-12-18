# 1x1x1x1 = the cursed R6 noob: black blocky R6 body with an open skeleton rib cage, glowing-eyed grin, green crown,
# green-glitch sword held forward in the right hand. Blocky R6 limbs (no knees) -> classic stiff R6 swing, but menacing.
# Walk = slow heavy R6 stride, hunched, sword arm held still and forward, free arm swings, head GLITCH-twitches each cycle.
# Idle = creepy head tilt, glitch snaps, raises the sword to the sky, slashes down, recovers.
Z = 1.49
BONES = {"root": ((0, -3.16, Z), (0, -2.16, Z), None), "body": ((0, -1.1, Z), (0, 1.2, Z), "root"),
         "head": ((0, 1.2, Z), (0, 2.3, Z), "body"),
         "arm_R": ((1.48, 0.95, Z), (1.48, -1.07, Z), "body"), "arm_L": ((-1.48, 0.95, Z), (-1.48, -1.07, Z), "body"),
         "leg_R": ((0.48, -1.09, Z), (0.48, -3.16, Z), "body"), "leg_L": ((-0.48, -1.09, Z), (-0.48, -3.16, Z), "body")}
def OWNER(mn, mx):
    if mn[1] > 1.15: return "head"
    if mn[0] > 1.0: return "arm_R"                     # arm + the whole sword
    if mx[0] < -1.0: return "arm_L"
    if mn[1] < -2.0: return "leg_R" if (mn[0] + mx[0]) > 0 else "leg_L"
    return "body"
LEGS = {}; CUTS = {}
# CLASSIC R6 (Daniel 2026-12-17: he's the old Roblox hacker myth and an R6 rig -> animate him like R6):
# the old procedural Animate: shoulders/hips = amplitude * sin(freq*t), straight limbs, no body bob/roll;
# holding a tool = right arm straight forward (toolnone, 90 deg) so the sword stands UP; classic Slash = arm drops to 0 fast
# and snaps back; Lunge = arms + legs thrown forward with a hop.
TOOL = 90
def walk_sig(g, f, t):
    w = S(P2 * t)
    g.rotate("leg_R", f, 42 * w, "pitch"); g.rotate("leg_L", f, -42 * w, "pitch")
    g.rotate("arm_L", f, 42 * w, "pitch")                         # left arm with the right leg
    g.rotate("arm_R", f, TOOL, "pitch")                            # toolnone: arm out, sword up
    if 0.60 <= t < 0.66: g.rotate("head", f, 30, "yaw"); g.rotate("head", f, -12, "roll")   # hacker glitch twitch
WALK = dict(N=20, phases={}, sig=walk_sig,
            kw=dict(amp=0, fold=(0, 0), stance=0.5, roll=0, sway=0, pitch=0, neck=(0, 0), head=(0, 0), tail=(0, 0, 0.2), ears=0))
IKEYS = [(0, {}), (144, {})]
def slash(f, a):                       # classic Slash: 90 -> 0 in 3 frames, back in 5
    u = f - a
    if 0 <= u <= 3: return TOOL * (1 - u / 3)
    if 3 < u <= 8: return TOOL * (u - 3) / 5
    return None
def idle_fx(g, f, t):
    sway = 6 * S(P2 * f / 72)                                       # classic idle: tiny arm/leg sway
    arm = TOOL; legR = legL = 0; armL = sway
    for a in (40, 52): 
        s_ = slash(f, a)
        if s_ is not None: arm = s_
    u = (f - 84) / 14.0                                             # LUNGE f84..98
    if 0 <= u <= 1:
        e = math.sin(math.pi * u); arm = TOOL + 0 * e; armL = 57 * e; legR = 70 * e; legL = 40 * e
    g.rotate("arm_R", f, arm + sway * 0.3, "pitch"); g.rotate("arm_L", f, armL, "pitch")
    g.rotate("leg_R", f, legR, "pitch"); g.rotate("leg_L", f, legL, "pitch")
    for a, b, yaw, roll in ((20, 21, 35, -10), (66, 68, -28, 12), (118, 119, 22, 0), (124, 125, -40, 0)):
        if a <= f <= b: g.rotate("head", f, yaw, "yaw"); g.rotate("head", f, roll, "roll")
def idle_lift(t):
    u = (t * 144 - 84) / 14.0
    return 0.9 * math.sin(math.pi * u) if 0 <= u <= 1 else 0.0
IDLE = dict(N=144, keys=IKEYS, extra=idle_fx, lift=idle_lift, breathe=0.3, period=72)
