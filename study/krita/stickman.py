# stickman standing jump -> krita batch ops. run: python stickman.py out.json
import json, math, sys

G = 430            # ground line
TH, SH = 62, 60    # thigh, shin
TORSO, NECK, HEAD = 88, 10, 21
UA, FA = 48, 46    # upper arm, forearm

# key poses: frame: hip(x,y), lean(deg, + = forward), head(deg), feet (near, far) or None,
#   arms: (shoulder, elbow) near/far, degrees from hanging-down, + = forward
K = [
    (0,  (200, 316), 0,   0,  (214, G), (190, G), (8, 12), (-6, 10)),
    (5,  (198, 322), 6,   -2, (214, G), (190, G), (-10, 18), (-22, 16)),
    (9,  (192, 362), 28,  -14,(214, G), (190, G), (-70, 14), (-80, 12)),      # crouch, arms back
    (12, (222, 306), 14,  -8, (212, G), (196, G - 2), (120, -6), (105, -4)),  # push: body extends, arms whip
    (14, (252, 276), 10,  -4, (234, 404), (224, 398), (165, -10), (150, -8)),
    (20, (330, 206), 18,  6,  (348, 268), (326, 276), (125, 35), (110, 40)),  # apex: knees tucked up
    (26, (404, 248), 6,   4,  (418, 352), (398, 356), (95, 20), (80, 22)),    # legs reach for the floor
    (30, (446, 338), 22,  -6, (462, G), (438, G), (60, 40), (48, 42)),        # contact
    (33, (442, 372), 34,  -14,(462, G), (438, G), (40, 60), (30, 62)),        # absorb
    (40, (448, 308), -4,  4,  (462, G), (438, G), (-6, 14), (-14, 14)),       # overshoot
    (46, (450, 316), 0,   0,  (462, G), (438, G), (6, 12), (-6, 10)),
    (54, (450, 316), 0,   0,  (462, G), (438, G), (6, 12), (-6, 10)),
]

def flat(k):
    f, hip, lean, head, fn, ff, an, af = k
    return [hip[0], hip[1], lean, head, fn[0], fn[1], ff[0], ff[1], an[0], an[1], af[0], af[1]]

def catmull(p0, p1, p2, p3, u):
    return 0.5 * (2 * p1 + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3)

def at(frame):
    fs = [k[0] for k in K]; vs = [flat(k) for k in K]
    for i in range(len(K) - 1):
        if fs[i] <= frame <= fs[i + 1]:
            u = (frame - fs[i]) / (fs[i + 1] - fs[i])
            a = vs[max(0, i - 1)]; b = vs[i]; c = vs[i + 1]; d = vs[min(len(K) - 1, i + 2)]
            return [catmull(a[j], b[j], c[j], d[j], u) for j in range(len(b))]
    return vs[-1]

def ik(hx, hy, fx, fy):
    """two-bone IK. of the two possible knees, always take the one in FRONT of the leg (he faces +x):
    human knees bend forward, never backward"""
    dx, dy = fx - hx, fy - hy; L = math.hypot(dx, dy); dist = min(L, TH + SH - 0.5)
    base = math.atan2(dy, dx)
    a = math.acos(max(-1, min(1, (TH * TH + dist * dist - SH * SH) / (2 * TH * dist))))
    best = None
    for ang in (base + a, base - a):
        kx, ky = hx + TH * math.cos(ang), hy + TH * math.sin(ang)
        fwd = kx - (hx + fx) / 2
        if best is None or fwd > best[0]: best = (fwd, (kx, ky))
    fx2, fy2 = (hx + dx / L * dist, hy + dy / L * dist) if L > dist else (fx, fy)
    return best[1], (fx2, fy2)

def limb_dir(deg):  # 0 = straight down, + = toward +x (forward)
    r = math.radians(deg); return math.sin(r), math.cos(r)

def pose(frame):
    hx, hy, lean, head, fnx, fny, ffx, ffy, ans, ane, afs, afe = at(frame)
    lx, ly = math.sin(math.radians(lean)), -math.cos(math.radians(lean))
    sx, sy = hx + lx * TORSO, hy + ly * TORSO
    nx, ny = sx + lx * NECK, sy + ly * NECK
    ha = math.radians(lean + head)
    hcx, hcy = nx + math.sin(ha) * HEAD, ny - math.cos(ha) * HEAD
    def arm(s, e):
        e = max(4.0, e)   # elbows only bend one way: forearm toward the front, elbow points back
        dx, dy = limb_dir(s + lean); ex, ey = sx + dx * UA, sy + dy * UA
        dx2, dy2 = limb_dir(s + e + lean); return (ex, ey), (ex + dx2 * FA, ey + dy2 * FA)
    return dict(hip=(hx, hy), sh=(sx, sy), neck=(nx, ny), head=(hcx, hcy),
                leg_n=ik(hx, hy, fnx, fny), leg_f=ik(hx, hy, ffx, ffy),
                arm_n=arm(ans, ane), arm_f=arm(afs, afe))

def shapes(p):
    near, far, w = '#1d1d24', '#8a8a96', 7
    out = []
    height = max(0, 316 - p['hip'][1])
    sw = 70 - height * 0.18
    out.append({'type': 'ellipse', 'cx': p['hip'][0], 'cy': G + 3, 'rx': max(20, sw), 'ry': 6, 'fill': '#00000030'})
    for key, col in (('leg_f', far), ('arm_f', far)):
        (a, b) = p[key]; base = p['hip'] if key.startswith('leg') else p['sh']
        out.append({'type': 'polyline', 'points': [list(base), list(a), list(b)], 'color': col, 'stroke_width': w})
    out.append({'type': 'polyline', 'points': [list(p['hip']), list(p['sh']), list(p['neck'])], 'color': near, 'stroke_width': w + 1})
    out.append({'type': 'ellipse', 'cx': p['head'][0], 'cy': p['head'][1], 'rx': HEAD, 'ry': HEAD, 'fill': '#f4efe6', 'stroke': near, 'stroke_width': 6})
    for key in ('leg_n', 'arm_n'):
        (a, b) = p[key]; base = p['hip'] if key.startswith('leg') else p['sh']
        out.append({'type': 'polyline', 'points': [list(base), list(a), list(b)], 'color': near, 'stroke_width': w})
    return out

if __name__ == '__main__':
    N = 55
    ops = [{'tool': 'document_new', 'args': {'width': 700, 'height': 480, 'background': '#f4efe6', 'name': 'StickmanJump'}},
           {'tool': 'animation_set', 'args': {'fps': 24, 'start': 0, 'end': N - 1}},
           {'tool': 'create_layer', 'args': {'name': 'Ground'}},
           {'tool': 'draw_shapes', 'args': {'layer': 'Ground', 'shapes': [{'type': 'line', 'x1': 0, 'y1': G + 1, 'x2': 700, 'y2': G + 1, 'color': '#5a4a3a', 'stroke_width': 3}]}},
           {'tool': 'create_layer', 'args': {'name': 'Stick'}}]
    for f in range(N):
        ops += [{'tool': 'animation_set', 'args': {'frame': f}},
                {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Stick'}},
                {'tool': 'draw_shapes', 'args': {'layer': 'Stick', 'shapes': shapes(pose(f))}}]
    json.dump({'operations': ops}, open(sys.argv[1], 'w'))
    print(len(ops))
