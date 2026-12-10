# idle + jump authored as R6 Motor6D poses (same space as KeyframeSequence Poses)
# conventions measured from Daniel's walk/run:
#   Torso: X+ lean forward, Z = yaw, pos z- = down
#   Right limbs: Z+ swings forward, pos x+ forward, pos y+ up   | Left limbs: Z- forward, pos x- forward
#   Head: X+ nods down, Z = turn
import math

def S(t, period, phase=0.0):
    return math.sin(2 * math.pi * (t / period - phase))

BASE = {  # relaxed stance: weight on the right leg, chest turned a touch, arms hanging slightly forward and out
    'Torso':     (4, 0, 5, 0, 0, -0.08),
    'Head':      (3, 0, -5, 0, 0, 0),
    'Right Leg': (0, 2, 1, 0, 0.02, 0),
    'Left Leg':  (-5, -10, -7, -0.06, 0.06, 0),
    'Right Arm': (-6, -8, 5, 0, 0, 0),
    'Left Arm':  (-6, 8, -7, 0, 0, 0),
}

def idle_pose(t, L=4.0):
    br = S(t, L / 2)                 # two breaths per loop
    arm = S(t, L / 2, 0.08)          # arms trail the chest
    hd = S(t, L / 2, 0.12)           # head trails more
    sway = S(t, L)                   # one slow weight drift per loop
    p = dict(BASE)
    p['Torso'] = (4 - 1.5 * br, 0, 5 + 2 * sway, 0, 0, -0.08 + 0.05 * br)
    p['Head'] = (3 + 2 * hd, 0, -5 - 2.5 * sway, 0, 0, 0)
    p['Right Leg'] = (0, 2, 1 + 1.5 * br, 0, 0.02 - 0.05 * br, 0)       # legs take up the chest bob so feet stay put
    p['Left Leg'] = (-5, -10, -7 - 1.5 * br, -0.06, 0.06 - 0.05 * br, 0)
    p['Right Arm'] = (-6 - 2 * arm, -8, 5 + 4 * arm, 0, 0, 0)
    p['Left Arm'] = (-6 - 2 * arm, 8, -7 - 4 * arm, 0, 0, 0)
    return p

def KP(torso, head, rl, ll, ra, la):
    return {'Torso': torso, 'Head': head, 'Right Leg': rl, 'Left Leg': ll, 'Right Arm': ra, 'Left Arm': la}

JUMP_KEYS = [
    (0.00, idle_pose(0)),
    (0.10, KP((18, 0, 3, 0, 0, -0.45), (-10, 0, -3, 0, 0, 0),           # crouch: chest dips, legs fold up into hips
             (0, 2, 22, 0.15, 0.45, 0), (0, -2, -18, -0.12, 0.42, 0),
             (-8, 0, -45, 0, 0, 0), (-8, 0, 45, 0, 0, 0))),
    (0.22, KP((-6, 0, 0, 0, 0, 0.25), (-6, 0, 0, 0, 0, 0),               # launch: body stretches, arms throw up
             (0, 0, -12, 0, -0.05, 0), (0, 0, 14, 0, -0.05, 0),
             (-10, 0, 150, 0, 0.1, 0), (-10, 0, -150, 0, 0.1, 0))),
    (0.45, KP((8, 0, 0, 0, 0, 0.1), (2, 0, 0, 0, 0, 0),                  # air: right knee tucks, arms out for balance
             (0, 0, 48, 0.25, 0.6, 0), (0, 0, -22, -0.1, 0.3, 0),
             (-35, 0, 105, 0, 0.05, 0), (-35, 0, -100, 0, 0.05, 0))),
    (0.65, KP((4, 0, 0, 0, 0, 0.05), (4, 0, 0, 0, 0, 0),                 # legs reach for the floor
             (0, 0, 14, 0.05, 0.1, 0), (0, 0, -4, 0, 0.05, 0),
             (-30, 0, 75, 0, 0, 0), (-30, 0, -70, 0, 0, 0))),
    (0.75, KP((16, 0, -2, 0, 0, -0.42), (-8, 0, 2, 0, 0, 0),             # land: absorb, arms come forward
             (0, 2, 20, 0.12, 0.42, 0), (0, -2, -16, -0.1, 0.4, 0),
             (-12, 0, 38, 0, 0, 0), (-12, 0, -34, 0, 0, 0))),
    (0.88, KP((1, 0, 4, 0, 0, 0.02), (4, 0, -4, 0, 0, 0),                # small overshoot past standing
             (0, 2, 0, 0, 0.0, 0), (-4, -8, -6, -0.05, 0.03, 0),
             (-6, -6, -4, 0, 0, 0), (-6, 6, 2, 0, 0, 0))),
    (1.00, idle_pose(0)),
]
