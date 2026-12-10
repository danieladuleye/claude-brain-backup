# hand-drawn impact sequence. everything is tapered INK strokes (pressure-varying, line boil every frame),
# no geometric primitives except flat background fills.
# study (CtO_XE2Nrho frame-by-frame + 2 tutorials): long tense hold before the hit -> impact run on ONES cycling
# 3-4 drawings (scratchy hatched B/W sketch, white flash with black edge spikes, starburst on black, inverted reuse),
# pattern 2 black / 2 white / 1 black, drawings rough and abstract, not clean. then shockwave/debris/dust, settle.
import json, math, sys, random
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
import impact as I
F, S = I.F, I.S
W, H, G, N = I.W, I.H, I.G, I.N
PAPER, INK, WHITE = '#f3ede2', '#15121a', '#fbf8f0'

def boil(pts, f, amt, seed):
    r = random.Random(f * 7919 + seed)
    return [[x + r.uniform(-amt, amt), y + r.uniform(-amt, amt)] for x, y in pts]

def curve(a, b, bend, n=6):
    # slightly bowed line from a to b (hand-drawn limbs are never ruler-straight)
    mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
    dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1
    cx, cy = mx - dy / L * bend, my + dx / L * bend
    out = []
    for i in range(n + 1):
        t = i / n
        out.append([(1 - t) ** 2 * a[0] + 2 * (1 - t) * t * cx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * cy + t * t * b[1]])
    return out

def with_pressure(pts, p0, p1):
    n = len(pts) - 1 or 1
    return [[x, y, p0 + (p1 - p0) * i / n] for i, (x, y) in enumerate(pts)]

def figure(p, col, f, seed, w=1.0, rough=0.0):
    """a body drawn as volumes: thick tapered strokes (hips/shoulders heavy, ankles/wrists thin), head as an inked loop"""
    st = []; b = 1.2 + rough
    def limb(base, mid, end, w0, w1):
        pts = curve(base, mid, 3, 4)[:-1] + curve(mid, end, -3, 4)
        st.append({'points': with_pressure(boil(pts, f, b, seed + len(st)), 1.0, 0.45), 'width': w0 * w, 'color': col, 'taper_start': 0.05, 'taper_end': 0.5})
    limb(p['hip'], p['leg_f'][0], p['leg_f'][1], 13, 6)
    limb(p['sh'], p['arm_f'][0], p['arm_f'][1], 10, 5)
    torso = curve(p['hip'], p['neck'], 4, 6)
    st.append({'points': with_pressure(boil(torso, f, b, seed + 50), 1.0, 0.7), 'width': 17 * w, 'color': col, 'taper_start': 0.1, 'taper_end': 0.3})
    hx, hy = p['head']; r = S.HEAD * 0.92
    loop = [[hx + math.cos(a) * r * (1 + 0.05 * math.sin(3 * a + f)), hy + math.sin(a) * r] for a in [i / 14 * 2 * math.pi for i in range(15)]]
    st.append({'points': with_pressure(boil(loop, f, b * 0.8, seed + 60), 0.8, 1.0), 'width': 7 * w, 'color': col, 'taper_start': 0.0, 'taper_end': 0.1})
    limb(p['hip'], p['leg_n'][0], p['leg_n'][1], 14, 6)
    limb(p['sh'], p['arm_n'][0], p['arm_n'][1], 11, 5)
    return st

def head_fill(p, col):
    hx, hy = p['head']; r = S.HEAD * 0.85
    return {'type': 'polygon', 'points': [[hx + math.cos(a) * r, hy + math.sin(a) * r] for a in [i / 12 * 2 * math.pi for i in range(12)]], 'fill': col}

def spikes(cx, cy, n, r0, r1, col, f, wmax, inward=False):
    rnd = random.Random(f * 31 + n); st = []
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); ra = r0 * rnd.uniform(0.6, 1.4); rb = r1 * rnd.uniform(0.7, 1.3)
        p0 = [cx + math.cos(a) * ra, cy + math.sin(a) * ra]; p1 = [cx + math.cos(a) * rb, cy + math.sin(a) * rb]
        a_, b_ = (p1, p0) if inward else (p0, p1)
        st.append({'points': [a_ + [1.0], [(a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2, 0.6], b_ + [0.1]], 'width': wmax * rnd.uniform(0.4, 1.2),
                   'color': col, 'taper_start': 0.0, 'taper_end': 0.9})
    return st

def hatch(cx, cy, rad, col, f, n=60, ang=0.8):
    rnd = random.Random(f * 13); st = []
    for i in range(n):
        x = cx + rnd.uniform(-rad, rad); y = cy + rnd.uniform(-rad * 0.6, rad * 0.6); L = rnd.uniform(15, 45)
        a = ang + rnd.uniform(-0.2, 0.2)
        st.append({'points': [[x, y, 0.9], [x + math.cos(a) * L, y + math.sin(a) * L, 0.2]], 'width': rnd.uniform(1.5, 3.5), 'color': col, 'taper_start': 0, 'taper_end': 0.8})
    return st

def scribble_cloud(cx, cy, r, col, f, seed):
    rnd = random.Random(seed * 101 + f // 2)   # dust boils on twos
    pts = []
    for i in range(22):
        a = i / 21 * 2 * math.pi * 1.6; rr = r * rnd.uniform(0.6, 1.1)
        pts.append([cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.6])
    return {'points': with_pressure(pts, 0.4, 0.9), 'width': 4, 'color': col, 'taper_start': 0.2, 'taper_end': 0.3}

def figs(f, cr=None, cb=None, rough=0.0, w=1.0):
    st, fills = [], []
    for Fi, seed, c in ((I.BLUE, 200, cb), (I.RED, 100, cr)):
        p = F.pose(Fi, f); hx = p['hip'][0]
        if hx < -60 or hx > W + 60: continue
        col = c or Fi['color'][0]
        fills.append(head_fill(p, PAPER if c is None else (INK if c == WHITE else WHITE)))
        st += figure(p, col, f, seed, w, rough)
    return fills, st

def frame(f):
    shapes, strokes = [], []
    A = list(I.IMPACT_A); B = list(I.IMPACT_B)
    if f in A or f in B:
        i = (A if f in A else B).index(f); cx, cy = I.CLASH if f in A else I.FACE; big = f in B
        # pattern from the study: 2 black, 2 white, 1 black, then a starburst frame
        kind = ['black_sketch', 'black_burst', 'white_inv', 'white_spikes', 'black_sketch2', 'star'][i]
        if kind.startswith('black') or kind == 'star':
            shapes.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': INK})
            if kind == 'black_sketch' or kind == 'black_sketch2':
                fl, st = figs(f - (0 if kind == 'black_sketch' else 1), WHITE, WHITE, rough=5 if big else 3.5, w=1.35)
                shapes += fl; strokes += st + hatch(cx, cy, 200 if big else 150, WHITE, f, 70)
                strokes += spikes(cx, cy, 26, 30, 520, WHITE, f, 9)
            elif kind == 'black_burst':
                strokes += spikes(cx, cy, 60 if big else 44, 20, 700, WHITE, f, 14)
                fl, st = figs(f, WHITE, WHITE, rough=2, w=1.3); shapes += fl; strokes += st
            else:   # star: lens-flare cross + small figures
                for a in (0, math.pi / 2, math.pi / 4, 3 * math.pi / 4):
                    L = 520 if a in (0, math.pi / 2) else 160
                    for sgn in (1, -1):
                        strokes.append({'points': [[cx, cy, 1.0], [cx + sgn * math.cos(a) * L, cy + sgn * math.sin(a) * L, 0.05]], 'width': 18 if L > 200 else 8, 'color': WHITE, 'taper_start': 0, 'taper_end': 0.95})
                strokes += spikes(cx, cy, 30, 10, 90, WHITE, f, 6)
        else:
            shapes.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': WHITE})
            if kind == 'white_inv':
                fl, st = figs(f, INK, INK, rough=4 if big else 3, w=1.4); shapes += fl; strokes += st
                strokes += hatch(cx, cy, 260 if big else 190, INK, f, 90, -0.7)
            else:   # white flash, black spikes driving IN from the edges
                strokes += spikes(cx, cy, 70, 760, 150 if big else 200, INK, f, 16, inward=True)
        return shapes, strokes
    # ---------------- normal frames ----------------
    dx, dy = I.shake(f)
    shapes.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': PAPER})
    ground = boil([[x, G + 2] for x in range(-10, W + 20, 60)], f // 2, 1.2, 9)
    strokes.append({'points': with_pressure(ground, 0.7, 0.7), 'width': 4, 'color': '#5a4a3a', 'taper_start': 0, 'taper_end': 0})
    if 6 <= f <= 16:   # power-up: scratchy aura flicks rising off both fighters, redrawn every frame
        for Fi in (I.RED, I.BLUE):
            p = F.pose(Fi, f); rnd = random.Random(f * 3 + Fi['facing'])
            for k in range(9):
                x = p['hip'][0] + rnd.uniform(-34, 34); y = p['hip'][1] + rnd.uniform(-10, 40); L = rnd.uniform(40, 90)
                strokes.append({'points': [[x, y, 0.2], [x + rnd.uniform(-8, 8), y - L * 0.5, 0.8], [x + rnd.uniform(-12, 12), y - L, 0.05]],
                                'width': 6, 'color': Fi['color'][1], 'taper_start': 0.3, 'taper_end': 0.8})
    if f >= 28:   # ground crack, drawn in ink
        rnd = random.Random(5)
        for k in range(7):
            a = math.pi + rnd.uniform(-1.4, 1.4) if k % 2 else rnd.uniform(-1.4, 1.4); pts = [[400, G + 2]]; x, y = 400, G + 2
            for j in range(4):
                x += math.cos(a) * 22 * min(1, (f - 27) / 5); y += abs(math.sin(a)) * 3 + 1; a += rnd.uniform(-0.4, 0.4); pts.append([x, y])
            strokes.append({'points': with_pressure(pts, 1, 0.1), 'width': 4, 'color': INK, 'taper_start': 0, 'taper_end': 0.8})
    if 28 <= f <= 42:  # shockwave as two hand-drawn tapered arcs + scribble dust + flying shards
        u = (f - 28) / 14; r = 60 + 400 * u
        for side in (-1, 1):
            arc = [[I.CLASH[0] + side * math.cos(t) * r, I.CLASH[1] - math.sin(t) * r * 0.55] for t in [k / 10 * math.pi / 2 for k in range(11)]]
            strokes.append({'points': with_pressure(arc, 0.2, 1.0), 'width': 10 * (1 - u) + 2, 'color': '#c98a2a', 'taper_start': 0.4, 'taper_end': 0.2})
        for Fi in (I.RED, I.BLUE):
            hx = F.pose(Fi, f)['hip'][0]
            strokes.append(scribble_cloud(hx, G - 12, 26 * (1 - u) + 8, '#9a8d7a', f, int(hx)))
    if 65 <= f <= 74:   # KO: shards fly off Blue
        rnd = random.Random(77)
        for k in range(8):
            vx, vy = rnd.uniform(4, 14), rnd.uniform(-10, -3); t = f - 64
            x, y = I.FACE[0] + vx * t, I.FACE[1] + vy * t + 0.6 * t * t
            strokes.append({'points': [[x, y, 1], [x - vx * 1.8, y - vy * 1.8, 0.1]], 'width': 6, 'color': INK, 'taper_start': 0, 'taper_end': 0.9})
    # smear frames: the fast frames get a translucent drag of the previous poses (hand-drawn multiples)
    for Fi, ranges in ((I.RED, [(16, 21), (55, 58)]), (I.BLUE, [(16, 21), (48, 54), (65, 78)])):
        if any(a <= f <= b for a, b in ranges):
            for k, op in ((2, 0.18), (1, 0.32)):
                for s_ in figure(F.pose(Fi, f - k), Fi['color'][1], f, 300 + k, 1.1, 1.5):
                    s_['opacity'] = op; strokes.append(s_)
    if f in (21, 58):   # contact flash the frame before the impact run
        strokes += spikes(*(I.CLASH if f == 21 else I.FACE), 18, 6, 90, '#e0a020', f, 8)
    fl, st = figs(f); shapes += fl; strokes += st
    for s_ in strokes:
        s_['points'] = [[q[0] + dx, q[1] + dy] + q[2:] for q in s_['points']]
    for s_ in shapes:
        if 'points' in s_: s_['points'] = [[x + dx, y + dy] for x, y in s_['points']]
    return shapes, strokes

if __name__ == '__main__':
    ops = [{'tool': 'document_new', 'args': {'width': W, 'height': H, 'background': PAPER, 'name': 'ImpactHandDrawn'}},
           {'tool': 'animation_set', 'args': {'fps': 24, 'start': 0, 'end': N - 1}},
           {'tool': 'create_layer', 'args': {'name': 'Scene'}}]
    for f in range(N):
        sh, st = frame(f)
        ops += [{'tool': 'animation_set', 'args': {'frame': f}}, {'tool': 'animation_set', 'args': {'frame': f}},
                {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Scene'}},
                {'tool': 'draw_shapes', 'args': {'layer': 'Scene', 'shapes': sh}},
                {'tool': 'ink_stroke', 'args': {'layer': 'Scene', 'strokes': st, 'smoothing': 3}}]
    for i in range(0, len(ops), 195):
        json.dump({'operations': ops[i:i + 195]}, open(rf'C:\Users\Eriol\KritaMCP\hd_ops_{i // 195}.json', 'w'))
    print(N, 'frames', len(ops), 'ops', (len(ops) + 194) // 195, 'chunks')
