# stickman fight: RED (faces right) vs BLUE (faces left). original choreography.
# craft (from the fight refs + earlier lessons): anticipation before every big move, 2-3 frame hit-stop on contact,
# block/duck before every counter, ballistic arcs in the air, afterimage trails on fast moves, spark bursts,
# ring shockwave + inverted impact frame on the finisher, camera shake. knees bend forward, elbows bend the human way.
import json, math, sys, random
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
import stickman2 as S

W, H, G, FPS, N = 800, 480, 430, 24, 132
CH = S.CH
def P(*a): return dict(zip(CH, a))
def GD(x, hy=320, t=12): return P(x, hy, t, -8, 0, 0, 0, 0, 58, 112, 70, 96)

RED = dict(color=('#b8322a', '#e58a80'), facing=1, K=[
    (0, GD(200)), (6, GD(200, 324)), (12, GD(202, 318)),
    (15, P(194, 328, 2, -4, 0, 0, 0, 0, 40, 110, 60, 100)),                 # anticipation: sink back
    (19, P(318, 324, 30, -12, 30, 40, 0, 0, -40, 30, 66, 100)),             # dash in, rear arm trailing
    (21, P(334, 320, 26, -14, 0, 0, 0, 0, 92, 4, 60, 108)),                 # cross -> blocked
    (23, P(334, 320, 26, -14, 0, 0, 0, 0, 92, 4, 60, 108)),                 # hit-stop
    (26, P(326, 322, 10, -8, 0, 0, 0, 0, 58, 112, 70, 96)),
    (29, P(322, 358, 34, -22, 0, 0, 0, 0, 50, 120, 62, 110)),               # ducks under the kick
    (33, P(342, 298, -8, -6, 0, 0, 0, 0, 150, 34, 40, 100)),                # uppercut: drives up through the legs
    (36, P(342, 298, -8, -6, 0, 0, 0, 0, 150, 34, 40, 100)),                # hit-stop
    (39, P(348, 350, 22, -12, 0, 0, 0, 0, -50, 20, -60, 20)),               # loads to jump, arms back
    (43, P(380, 228, -6, -6, 80, 110, 40, 60, 160, 20, 140, 20)),           # leaps after him
    (46, P(408, 196, -18, 4, 150, 0, 70, 90, 120, 30, 60, 60)),             # axe kick raised
    (48, P(420, 206, 6, 12, 40, 0, 60, 80, 70, 40, 100, 40)),               # axe kick down -> contact
    (50, P(420, 206, 6, 12, 40, 0, 60, 80, 70, 40, 100, 40)),               # hit-stop
    (54, P(296, 364, 34, -10, 0, 0, 0, 0, 22, 12, -70, 20)),                # lands: crouch, hand to the floor
    (62, P(296, 360, 30, -12, 0, 0, 0, 0, 24, 12, -66, 20)),
    (70, GD(360)), (78, GD(360, 324)), (84, GD(358, 318)),
    (88, P(350, 334, -26, 10, 0, 0, 0, 0, 40, 110, 60, 100)),               # leans back: his punch misses
    (91, P(366, 318, -34, -4, 96, 0, 0, 0, 30, 40, 120, 40)),               # side kick to the chest
    (94, P(366, 318, -34, -4, 96, 0, 0, 0, 30, 40, 120, 40)),               # hit-stop
    (98, P(364, 320, -12, -6, 60, 92, 0, 0, 40, 90, 80, 80)),               # retract
    (104, GD(366)), (114, P(366, 312, 2, 0, 0, 4, 0, 4, 10, 18, -4, 14)), (124, P(366, 310, 0, 2, 0, 4, 0, 4, 8, 14, -6, 12)),
    (131, P(366, 310, 0, 2, 0, 4, 0, 4, 8, 14, -6, 12))],
    FEET={'n': [(0, 172, 0), (14, 172, 0), (19, 300, 0), (38, 300, 0), (39, 300, 1), (53, 268, 1), (54, 268, 0), (64, 268, 0), (70, 332, 0), (84, 332, 0),
                (88, 326, 0), (89, 326, 1), (97, 326, 1), (100, 338, 0), (131, 350, 0)],
          'f': [(0, 234, 0), (14, 234, 0), (18, 358, 0), (38, 358, 0), (39, 358, 1), (53, 328, 1), (54, 328, 0), (64, 328, 0), (70, 394, 0), (131, 394, 0)]})

BLUE = dict(color=('#27489c', '#8ea3d8'), facing=-1, K=[
    (0, GD(600)), (6, GD(600, 316)), (12, GD(598, 322)),
    (15, P(606, 328, 2, -4, 0, 0, 0, 0, 40, 110, 60, 100)),
    (19, P(478, 324, 28, -10, 0, 0, 30, 40, 60, 110, -40, 30)),
    (21, P(470, 322, 14, -16, 0, 0, 0, 0, 72, 126, 78, 124)),               # block: forearms up
    (24, P(484, 324, 6, -10, 0, 0, 0, 0, 70, 120, 76, 118)),                # pushed back by the hit
    (27, P(486, 320, -14, 0, 0, 0, 30, 70, 30, 80, 40, 60)),                # chambers the kick
    (29, P(486, 316, -28, 4, 0, 0, 104, 8, 10, 60, -20, 40)),               # high kick (he ducks it)
    (31, P(484, 320, -12, 0, 0, 0, 40, 80, 40, 90, 50, 80)),
    (33, P(470, 300, -30, -40, 10, 20, 20, 30, 120, 40, 150, 30)),          # uppercut lands: head snaps back
    (36, P(470, 300, -30, -40, 10, 20, 20, 30, 120, 40, 150, 30)),          # hit-stop
    (41, P(460, 236, -96, -20, 50, 60, 30, 40, 160, 30, 120, 50)),          # launched, tumbling
    (47, P(452, 226, -150, -10, 70, 80, 50, 60, 170, 20, 130, 40)),
    (48, P(452, 232, -158, -10, 70, 80, 50, 60, 170, 20, 130, 40)),         # axe kick contact
    (50, P(452, 232, -158, -10, 70, 80, 50, 60, 170, 20, 130, 40)),         # hit-stop
    (52, P(548, 404, -268, 6, 10, 30, 20, 26, 176, 20, 186, 20)),           # slammed into the floor
    (55, P(550, 388, -262, -8, 40, 70, 30, 60, 160, 40, 170, 40)),          # bounce
    (58, P(552, 414, -270, 2, 4, 30, 8, 26, 178, 16, 186, 20)),
    (64, P(552, 414, -270, 2, 4, 30, 8, 26, 178, 16, 186, 20)),
    (68, P(574, 392, -300, 20, 120, 130, 110, 120, 100, 60, 90, 60)),       # rolls back over
    (73, P(582, 352, 26, -10, 0, 0, 0, 0, 50, 110, 60, 100)),               # to a crouch
    (79, GD(586)), (84, GD(588, 326)),
    (88, P(430, 324, 26, -12, 0, 0, 0, 0, 92, 4, 60, 108)),                 # punch... misses
    (91, P(446, 316, -36, -34, 0, 0, 0, 0, 120, 40, 140, 30)),              # kicked in the chest
    (94, P(446, 316, -36, -34, 0, 0, 0, 0, 120, 40, 140, 30)),              # hit-stop
    (98, P(580, 290, -58, -30, 40, 50, 20, 30, 150, 20, 160, 20)),          # blasted away
    (103, P(760, 278, -92, -20, 60, 60, 40, 50, 160, 20, 170, 20)),
    (108, P(980, 300, -130, -20, 60, 60, 40, 50, 160, 20, 170, 20)),
    (131, P(1200, 300, -130, -20, 60, 60, 40, 50, 160, 20, 170, 20))],
    FEET={'n': [(0, 628, 0), (14, 628, 0), (19, 506, 0), (26, 512, 0), (32, 512, 0), (33, 512, 1), (72, 612, 1), (73, 612, 0),
                (86, 616, 0), (88, 470, 0), (90, 470, 0), (91, 470, 1), (131, 470, 1)],
          'f': [(0, 566, 0), (14, 566, 0), (18, 440, 0), (24, 450, 0), (25, 450, 1), (31, 450, 1), (32, 450, 0), (32, 450, 0),
                (33, 450, 1), (72, 552, 1), (73, 552, 0), (86, 554, 0), (88, 412, 0), (90, 412, 0), (91, 412, 1), (131, 412, 1)]})

# keep Blue's rotation continuous after he gets up off the floor (-270 -> -334 is the short way up, not +360 round)
BLUE['K'] = [(f, dict(p, t=p['t'] - 360) if f >= 73 else p) for f, p in BLUE['K']]

def sample(K, f):
    fs = [k[0] for k in K]
    for i in range(len(K) - 1):
        if fs[i] <= f <= fs[i + 1]:
            u = (f - fs[i]) / max(1, fs[i + 1] - fs[i])
            a, b, c, e = K[max(0, i - 1)][1], K[i][1], K[i + 1][1], K[min(len(K) - 1, i + 2)][1]
            # held keys (hit-stop) must not wobble: if b == c, freeze
            if b == c: return dict(b)
            return {ch: S.catmull(a[ch], b[ch], c[ch], e[ch], u) for ch in CH}
    return dict(K[-1][1])

def foot(F, f):
    for (f0, x0, a0), (f1, x1, a1) in zip(F, F[1:]):
        if f0 <= f <= f1:
            u = (f - f0) / max(1, f1 - f0); air = a0 and a1 or ((a0 or a1) and 0 < u < 1)
            moving = x1 != x0 and not air
            return x0 + (x1 - x0) * (u * u * (3 - 2 * u)), G - (22 * math.sin(math.pi * u) if moving else 0), air
    return F[-1][1], G, bool(F[-1][2])

def pose(Fi, f):
    s = sample(Fi['K'], f); hx, hy, t, sg = s['hx'], s['hy'], s['t'], Fi['facing']
    ux, uy = S.d(180 - t); sx, sy = hx + ux * S.TORSO, hy + uy * S.TORSO
    nx, ny = sx + ux * S.NECK, sy + uy * S.NECK
    hdx, hdy = S.d(180 - t - s['head']); head = (nx + hdx * S.HEAD, ny + hdy * S.HEAD)
    def leg(hip, knee, side):
        fx, fy, air = foot(Fi['FEET'][side], f)
        if not air:
            lx = hx + (fx - hx) * sg            # solve in his local (facing +x) space
            k, p = S.ik(hx, hy, lx, fy); return k, p
        g1 = hip - t; k = (hx + S.d(g1)[0] * S.TH, hy + S.d(g1)[1] * S.TH)
        g2 = g1 - max(0.0, knee); return k, (k[0] + S.d(g2)[0] * S.SH, k[1] + S.d(g2)[1] * S.SH)
    def arm(sh, el):
        g1 = sh - t; e = (sx + S.d(g1)[0] * S.UA, sy + S.d(g1)[1] * S.UA)
        g2 = g1 + max(4.0, el); return e, (e[0] + S.d(g2)[0] * S.FA, e[1] + S.d(g2)[1] * S.FA)
    p = dict(hip=(hx, hy), sh=(sx, sy), neck=(nx, ny), head=head, leg_n=leg(s['nh'], s['nk'], 'n'),
             leg_f=leg(s['fh'], s['fk'], 'f'), arm_n=arm(s['ns'], s['ne']), arm_f=arm(s['fs'], s['fe']))
    if sg < 0:   # mirror around his hip for the left-facing fighter
        mx = lambda q: (2 * hx - q[0], q[1])
        p = {k: (tuple(mx(v) for v in val) if isinstance(val[0], tuple) else mx(val)) for k, val in p.items()}
    return p

def fig(p, near, far, op=1.0, w=7):
    out = []
    for key, col in (('leg_f', far), ('arm_f', far)):
        a, b = p[key]; base = p['hip'] if key.startswith('leg') else p['sh']
        out.append({'type': 'polyline', 'points': [list(base), list(a), list(b)], 'color': col, 'stroke_width': w, 'opacity': op})
    out.append({'type': 'polyline', 'points': [list(p['hip']), list(p['sh']), list(p['neck'])], 'color': near, 'stroke_width': w + 1, 'opacity': op})
    out.append({'type': 'ellipse', 'cx': p['head'][0], 'cy': p['head'][1], 'rx': S.HEAD, 'ry': S.HEAD, 'fill': '#f4efe6' if op == 1 else near, 'stroke': near, 'stroke_width': 6, 'opacity': op})
    for key in ('leg_n', 'arm_n'):
        a, b = p[key]; base = p['hip'] if key.startswith('leg') else p['sh']
        out.append({'type': 'polyline', 'points': [list(base), list(a), list(b)], 'color': near, 'stroke_width': w, 'opacity': op})
    return out

def spark(x, y, r, seed):
    rnd = random.Random(seed); pts = []
    for i in range(16):
        a = 2 * math.pi * i / 16 + rnd.uniform(-0.1, 0.1); rr = r * (1.0 if i % 2 == 0 else 0.38) * rnd.uniform(0.8, 1.2)
        pts.append([x + math.cos(a) * rr, y + math.sin(a) * rr])
    return [{'type': 'polygon', 'points': pts, 'fill': '#fff6c8'},
            {'type': 'ellipse', 'cx': x, 'cy': y, 'rx': r * 0.28, 'ry': r * 0.28, 'fill': '#ffffff'}]

HITS = [(21, 392, 222, 34, 'small'), (33, 468, 182, 60, 'big'), (48, 452, 236, 70, 'big'), (91, 452, 250, 90, 'final')]
TRAILS = {'RED': [(16, 20), (40, 47), (89, 92)], 'BLUE': [(16, 20), (95, 106)]}

def shake(f):
    amp = 0
    for hf, _, _, _, kind in HITS:
        k = {'small': 4, 'big': 10, 'final': 18}[kind]
        if hf <= f <= hf + 8: amp = max(amp, k * (1 - (f - hf) / 8) ** 2)
    if 52 <= f <= 58: amp = max(amp, 12 * (1 - (f - 52) / 6) ** 2)
    return amp * math.sin(f * 2.7), amp * math.cos(f * 3.3)

def frame_shapes(f):
    dx, dy = shake(f); out = []
    final_flash = f in (91, 92)
    if final_flash: out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': '#14121a'})
    out.append({'type': 'line', 'x1': 0, 'y1': G + 1, 'x2': W, 'y2': G + 1, 'color': '#5a4a3a' if not final_flash else '#f4efe6', 'stroke_width': 3})
    for name, Fi in (('BLUE', BLUE), ('RED', RED)):
        near, far = Fi['color']
        if final_flash: near, far = '#f4efe6', '#9a96a8'
        for a, b in TRAILS[name]:          # afterimages: last 3 poses, fading
            if a <= f <= b:
                for k, op in ((3, 0.12), (2, 0.2), (1, 0.32)):
                    out += fig(pose(Fi, f - k), far, far, op, 5)
        p = pose(Fi, f)
        hx = p['hip'][0]
        if -40 < hx < W + 40 and not final_flash:
            out.append({'type': 'ellipse', 'cx': hx, 'cy': G + 3, 'rx': max(14, 56 - max(0, 312 - p['hip'][1]) * 0.25), 'ry': 6, 'fill': '#00000030'})
        out += fig(p, near, far)
    for hf, x, y, r, kind in HITS:          # sparks on contact, held through the hit-stop
        if hf <= f <= hf + (3 if kind != 'small' else 2):
            out += spark(x, y, r * (1 + 0.15 * (f - hf)), hf * 31 + f)
        if kind in ('big', 'final') and hf <= f <= hf + 9:   # ring shockwave
            u = (f - hf) / 9; rr = r * 0.6 + r * 2.6 * u
            out.append({'type': 'ellipse', 'cx': x, 'cy': y, 'rx': rr, 'ry': rr * (0.55 if kind == 'final' else 1),
                        'stroke': '#fff3c4' if not final_flash else '#ffffff', 'stroke_width': max(2, int(12 * (1 - u))), 'opacity': 1 - 0.7 * u})
    if 52 <= f <= 64:                       # dust where Blue is slammed, and where Red lands
        u = (f - 52) / 12
        for k, sx in enumerate((-1, 1)):
            for j in range(3):
                cx = 548 + sx * (30 + 70 * u + j * 18); r = (16 - j * 3) * (1 - u)
                if r > 2: out.append({'type': 'ellipse', 'cx': cx, 'cy': G - 6 - j * 6 - 10 * u, 'rx': r, 'ry': r * 0.8, 'fill': '#b9ad9c'})
    for s in out:
        if 'points' in s: s['points'] = [[x + dx, y + dy] for x, y in s['points']]
        if 'cx' in s: s['cx'] += dx; s['cy'] += dy
        if 'x1' in s: s['x1'] += dx; s['x2'] += dx; s['y1'] += dy; s['y2'] += dy
    return out

if __name__ == '__main__':
    ops = [{'tool': 'document_new', 'args': {'width': W, 'height': H, 'background': '#f4efe6', 'name': 'StickFight'}},
           {'tool': 'animation_set', 'args': {'fps': FPS, 'start': 0, 'end': N - 1}},
           {'tool': 'create_layer', 'args': {'name': 'Scene'}}]
    for f in range(N):
        ops += [{'tool': 'animation_set', 'args': {'frame': f}}, {'tool': 'animation_set', 'args': {'frame': f}},
                {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Scene'}},
                {'tool': 'draw_shapes', 'args': {'layer': 'Scene', 'shapes': frame_shapes(f)}}]
    for i in range(0, len(ops), 196):
        json.dump({'operations': ops[i:i + 196]}, open(rf'C:\Users\Eriol\KritaMCP\fight_ops_{i // 196}.json', 'w'))
    print(N, 'frames', len(ops), 'ops', (len(ops) + 195) // 196, 'chunks')
