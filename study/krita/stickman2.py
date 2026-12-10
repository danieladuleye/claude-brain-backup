# stickman: front flip -> back flip -> boxing combo. FK skeleton (so the whole body can spin) + knee IK for planted feet.
# angles in degrees, screen y points DOWN, he faces +x.
#   torso t: 0 upright, + leans/rotates forward (front flip goes 0 -> 360, back flip 360 -> 0)
#   limb angles are relative to the torso; 0 = hanging along the torso toward the feet, + = toward his front
#   knee >= 0 folds the shin BACK (knee points forward); elbow >= 0 folds the forearm FORWARD (elbow points back)
import json, math, sys

G = 430
TH, SH, TORSO, NECK, HEAD, UA, FA = 62, 60, 88, 10, 21, 48, 46
FPS = 24

def d(deg):  # unit vector for a global limb angle (0 = straight down, + toward +x)
    r = math.radians(deg); return math.sin(r), math.cos(r)

# --- key poses -------------------------------------------------------------------------------------------
# channel order: hx, hy, t, head, legN_hip, legN_knee, legF_hip, legF_knee, armN_sh, armN_el, armF_sh, armF_el
CH = ['hx', 'hy', 't', 'head', 'nh', 'nk', 'fh', 'fk', 'ns', 'ne', 'fs', 'fe']
def P(hx, hy, t, head, nh, nk, fh, fk, ns, ne, fs, fe):
    return dict(zip(CH, (hx, hy, t, head, nh, nk, fh, fk, ns, ne, fs, fe)))

STAND = lambda x, t=0: P(x, 310, t, 0, 0, 4, 0, 4, 8, 14, -6, 12)
GUARD = lambda x, t=12, hy=320: P(x, hy, t, -8, 0, 0, 0, 0, 58, 112, 70, 96)

K = [
    # ---- FRONT FLIP ----
    (0,   STAND(140)),
    (8,   P(140, 306, 4, -4, 0, 0, 0, 0, 168, 6, 165, 6)),            # rise onto toes, arms high
    (13,  P(146, 336, 16, -2, 0, 0, 0, 0, 150, 14, 146, 14)),         # quick dip
    (17,  P(160, 294, 18, -6, 0, 0, 0, 0, 178, 2, 176, 2)),           # drive up, reach
    (18,  P(166, 282, 30, 6, 18, 26, 14, 24, 150, 14, 146, 14)),      # knees start coming up right after takeoff
    (20,  P(176, 262, 64, 30, 52, 72, 48, 68, 70, 30, 66, 30)),       # arms throw forward-down, chin tucks, knees already coming up
    (22,  P(188, 248, 112, 34, 104, 128, 100, 124, 88, 70, 84, 70)),  # tucking
    (24,  P(198, 240, 165, 35, 118, 140, 112, 136, 96, 92, 92, 92)),  # tuck
    (28,  P(222, 236, 262, 32, 122, 142, 118, 140, 98, 94, 94, 94)),  # inverted
    (30,  P(234, 246, 305, 22, 96, 110, 92, 106, 90, 60, 86, 60)),    # still tucked, starting to open
    (32,  P(244, 262, 335, 12, 34, 32, 30, 30, 72, 24, 68, 24)),      # open, legs reach for the floor
    (35,  P(258, 334, 378, 4, 0, 0, 0, 0, 84, 22, 80, 22)),           # touchdown (legs from IK)
    (39,  P(262, 356, 392, -8, 0, 0, 0, 0, 62, 40, 58, 40)),          # absorb
    (47,  P(264, 314, 362, 0, 0, 0, 0, 0, 14, 16, 2, 14)),            # rise
    (54,  STAND(264, 360)),
    # ---- BACK FLIP ----
    (60,  STAND(264, 360)),
    (66,  P(256, 324, 395, -10, 0, 0, 0, 0, -72, 10, -78, 10)),       # wind-up: hips back, arms swing behind
    (71,  P(254, 352, 388, -14, 0, 0, 0, 0, -8, 22, -14, 22)),        # deep load, arms swinging down past knees
    (75,  P(260, 300, 354, -4, 0, 0, 0, 0, 186, 0, 184, 0)),          # drive: arms whip overhead, body extends UP
    (77,  P(261, 280, 344, -10, 4, 4, 2, 4, 190, 0, 188, 0)),         # leave the floor, slight arch
    (79,  P(261, 260, 326, -16, 34, 48, 30, 44, 178, 8, 174, 8)),     # knees already lifting (no plank)
    (81,  P(260, 244, 300, -22, 62, 84, 58, 80, 160, 20, 156, 20)),   # knees lift
    (85,  P(257, 226, 228, -24, 124, 142, 120, 140, 106, 92, 102, 92)),  # tuck, head back
    (89,  P(253, 230, 138, -20, 124, 142, 120, 140, 104, 92, 100, 92)),  # inverted
    (92,  P(250, 252, 80, -10, 104, 100, 100, 96, 80, 50, 76, 50)),   # coming round: knees in front
    (94,  P(248, 286, 46, -6, 62, 46, 58, 44, 70, 30, 66, 30)),       # legs swing down in FRONT, reaching for the floor
    (96,  P(247, 334, 20, -4, 0, 0, 0, 0, 84, 24, 80, 24)),           # touchdown
    (100, P(247, 356, 32, -10, 0, 0, 0, 0, 66, 34, 62, 34)),          # absorb
    (108, STAND(248, 0)),
    # ---- step into stance ----
    (116, GUARD(250)),
    # ---- BOXING (orthodox, facing right; far arm = lead, near arm = rear) ----
    (122, GUARD(250, 13, 318)),
    (125, dict(GUARD(256, 16), fs=88, fe=4, head=-10)),               # jab out (fast)
    (128, GUARD(250, 12)),                                             # snap back
    (133, dict(GUARD(268, 26, 322), ns=90, ne=4, fs=60, fe=112, head=-16)),  # cross: hip and shoulder drive, weight forward
    (138, GUARD(252, 12)),
    (142, dict(GUARD(248, 6, 324), fs=66, fe=96)),                     # load the hook
    (145, dict(GUARD(258, 24, 326), fs=96, fe=78, head=-14)),          # hook: bent lead arm swings round at head height
    (150, GUARD(252, 12)),
    (154, dict(GUARD(250, 22, 336), ns=28, ne=122, head=-14)),         # dip for the uppercut
    (158, dict(GUARD(256, 2, 312), ns=104, ne=82, head=-4)),           # uppercut: drive up, fist finishes at chin height, forearm vertical
    (163, GUARD(252, 12)),
    (167, dict(GUARD(258, 16), fs=88, fe=4)),                          # jab
    (169, GUARD(252, 12)),
    (172, dict(GUARD(268, 26, 322), ns=90, ne=4)),                     # cross
    (177, GUARD(252, 12)),
    (181, GUARD(252, 12, 324)),                                        # bounce on the balls of the feet
    (185, GUARD(252, 12, 317)),
    (189, GUARD(252, 12, 324)),
    (192, GUARD(252, 12, 320)),
]

# feet: per-foot keys (frame, x, airborne?) - planted feet are solved with knee IK, airborne use the FK angles
FEET = {
    'n': [(0, 150, 0), (18, 150, 0), (19, 150, 1), (34, 270, 1), (35, 270, 0), (76, 270, 0), (77, 270, 1), (95, 256, 1), (96, 256, 0),
          (108, 256, 0), (112, 222, 0), (192, 222, 0)],
    'f': [(0, 130, 0), (18, 130, 0), (19, 130, 1), (34, 250, 1), (35, 250, 0), (76, 250, 0), (77, 250, 1), (95, 238, 1), (96, 238, 0),
          (110, 238, 0), (116, 284, 0), (192, 284, 0)],
}

def catmull(p0, p1, p2, p3, u):
    return 0.5 * (2 * p1 + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)

def sample(frame):
    fs = [k[0] for k in K]
    for i in range(len(K) - 1):
        if fs[i] <= frame <= fs[i + 1]:
            u = (frame - fs[i]) / (fs[i + 1] - fs[i])
            a, b, c, e = K[max(0, i - 1)][1], K[i][1], K[i + 1][1], K[min(len(K) - 1, i + 2)][1]
            return {ch: catmull(a[ch], b[ch], c[ch], e[ch], u) for ch in CH}
    return dict(K[-1][1])

def foot(side, frame):
    ks = FEET[side]
    for (f0, x0, a0), (f1, x1, a1) in zip(ks, ks[1:]):
        if f0 <= frame <= f1:
            u = (frame - f0) / max(1, f1 - f0)
            air = a0 or a1
            moving = (x1 != x0) and not air
            lift = 18 * math.sin(math.pi * u) if moving else 0
            return x0 + (x1 - x0) * (u * u * (3 - 2 * u)), G - lift, bool(a0 and a1) or (air and 0 < u < 1)
    return ks[-1][1], G, False

def ik(hx, hy, fx, fy):  # knee in FRONT (he faces +x)
    dx, dy = fx - hx, fy - hy; L = math.hypot(dx, dy); dist = min(L, TH + SH - 0.5)
    base = math.atan2(dy, dx); a = math.acos(max(-1, min(1, (TH * TH + dist * dist - SH * SH) / (2 * TH * dist))))
    best = None
    for ang in (base + a, base - a):
        kx, ky = hx + TH * math.cos(ang), hy + TH * math.sin(ang)
        if best is None or kx > best[0]: best = (kx, ky)
    return best, (hx + dx / L * dist, hy + dy / L * dist) if L > dist else (fx, fy)

def pose(frame):
    s = sample(frame); hx, hy, t = s['hx'], s['hy'], s['t']
    ux, uy = d(180 - t)                             # torso up-axis: t>0 tips the shoulders forward (+x)
    sx, sy = hx + ux * TORSO, hy + uy * TORSO
    nx, ny = sx + ux * NECK, sy + uy * NECK
    hdx, hdy = d(180 - t - s['head'])               # + head = chin tucks forward
    head = (nx + hdx * HEAD, ny + hdy * HEAD)
    def leg(hip, knee, side):
        fxp, fyp, air = foot(side, frame)
        if not air and frame not in range(19, 35) and frame not in range(77, 96):
            return ik(hx, hy, fxp, fyp)
        g1 = hip - t; k = (hx + d(g1)[0] * TH, hy + d(g1)[1] * TH)
        g2 = g1 - max(0.0, knee); return k, (k[0] + d(g2)[0] * SH, k[1] + d(g2)[1] * SH)
    def arm(sh, el):
        g1 = sh - t; e = (sx + d(g1)[0] * UA, sy + d(g1)[1] * UA)
        g2 = g1 + max(4.0, el); return e, (e[0] + d(g2)[0] * FA, e[1] + d(g2)[1] * FA)
    return dict(hip=(hx, hy), sh=(sx, sy), neck=(nx, ny), head=head,
                leg_n=leg(s['nh'], s['nk'], 'n'), leg_f=leg(s['fh'], s['fk'], 'f'),
                arm_n=arm(s['ns'], s['ne']), arm_f=arm(s['fs'], s['fe']))

def shapes(p):
    near, far, w = '#1d1d24', '#8a8a96', 7
    height = max(0, 312 - p['hip'][1])
    out = [{'type': 'ellipse', 'cx': p['hip'][0], 'cy': G + 3, 'rx': max(18, 62 - height * 0.25), 'ry': 6, 'fill': '#00000030'}]
    for key, col in (('leg_f', far), ('arm_f', far)):
        a, b = p[key]; base = p['hip'] if key.startswith('leg') else p['sh']
        out.append({'type': 'polyline', 'points': [list(base), list(a), list(b)], 'color': col, 'stroke_width': w})
    out.append({'type': 'polyline', 'points': [list(p['hip']), list(p['sh']), list(p['neck'])], 'color': near, 'stroke_width': w + 1})
    out.append({'type': 'ellipse', 'cx': p['head'][0], 'cy': p['head'][1], 'rx': HEAD, 'ry': HEAD, 'fill': '#f4efe6', 'stroke': near, 'stroke_width': 6})
    for key in ('leg_n', 'arm_n'):
        a, b = p[key]; base = p['hip'] if key.startswith('leg') else p['sh']
        out.append({'type': 'polyline', 'points': [list(base), list(a), list(b)], 'color': near, 'stroke_width': w})
    return out

if __name__ == '__main__':
    N = K[-1][0] + 1
    ops = [{'tool': 'document_new', 'args': {'width': 560, 'height': 480, 'background': '#f4efe6', 'name': 'StickmanFlips'}},
           {'tool': 'animation_set', 'args': {'fps': FPS, 'start': 0, 'end': N - 1}},
           {'tool': 'create_layer', 'args': {'name': 'Ground'}},
           {'tool': 'draw_shapes', 'args': {'layer': 'Ground', 'shapes': [{'type': 'line', 'x1': 0, 'y1': G + 1, 'x2': 560, 'y2': G + 1, 'color': '#5a4a3a', 'stroke_width': 3}]}},
           {'tool': 'create_layer', 'args': {'name': 'Stick'}}]
    for f in range(N):
        ops += [{'tool': 'animation_set', 'args': {'frame': f}},
                {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Stick'}},
                {'tool': 'draw_shapes', 'args': {'layer': 'Stick', 'shapes': shapes(pose(f))}}]
    json.dump({'operations': ops}, open(sys.argv[1], 'w'))
    print(N, 'frames', len(ops), 'ops')
