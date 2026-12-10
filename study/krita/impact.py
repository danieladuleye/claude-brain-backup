# impact-frame showcase: fist clash + counter KO. shorter stickmen (ref fights use small bodies -> more fluid, more room).
# impact frame language: freeze the poses, swap the whole frame to high contrast (black bg + white silhouettes / inverted /
# colour-split), radial speed lines + jagged cracks from the contact point, then a shockwave ring and back to normal.
import json, math, sys, random
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
import stickman2 as S
S.TH, S.SH, S.TORSO, S.NECK, S.HEAD, S.UA, S.FA = 46, 44, 60, 7, 19, 34, 32      # shorter limbs, bigger head ratio
import stickfight as F

W, H, G, FPS, N = 800, 480, 430, 24, 100
F.G = G
HIP = G - (S.TH + S.SH) + 2
def P(*a): return dict(zip(S.CH, a))
def GD(x, hy=HIP + 6, t=12): return P(x, hy, t, -8, 0, 0, 0, 0, 56, 112, 70, 96)
def CHARGE(x): return P(x, HIP + 30, 30, -16, 0, 0, 0, 0, -64, 60, -54, 60)
def DASH(x): return P(x, HIP + 14, 40, -14, 30, 50, 0, 0, -70, 70, 64, 100)
def PUNCH(x): return P(x, HIP + 10, 30, -12, 0, 0, 0, 0, 92, 4, 50, 110)

RED = dict(color=('#b8322a', '#e58a80'), facing=1, K=[
    (0, GD(180)), (5, GD(180, HIP + 10)), (10, CHARGE(178)), (14, CHARGE(176)),
    (18, DASH(344)), (21, PUNCH(366)), (27, PUNCH(366)),                      # clash + impact frames (held)
    (31, dict(PUNCH(330), t=0, ns=70, ne=60)), (38, dict(GD(262), t=-6)), (42, GD(256)),   # slides back, recoils
    (48, GD(256, HIP + 10)), (52, GD(258)),
    (55, P(270, HIP + 32, 38, -22, 0, 0, 0, 0, 50, 120, 62, 110)),            # slips under his punch
    (58, P(300, HIP + 8, 26, -14, 0, 0, 0, 0, 94, 2, 54, 112)),               # counter to the face
    (64, P(300, HIP + 8, 26, -14, 0, 0, 0, 0, 94, 2, 54, 112)),               # impact frames (held)
    (68, P(308, HIP + 6, 34, -10, 0, 0, 0, 0, 100, 4, 40, 110)),              # follow-through
    (76, GD(300)), (88, P(300, HIP - 2, 2, 0, 0, 4, 0, 4, 10, 18, -4, 14)), (99, P(300, HIP - 2, 0, 2, 0, 4, 0, 4, 8, 14, -6, 12))],
    FEET={'n': [(0, 152, 0), (14, 152, 0), (18, 318, 0), (27, 340, 0), (38, 236, 2), (52, 236, 0), (55, 244, 0), (58, 276, 0), (99, 276, 0)],
          'f': [(0, 212, 0), (14, 212, 0), (18, 380, 0), (27, 392, 0), (38, 288, 2), (52, 288, 0), (55, 300, 0), (58, 336, 0), (99, 336, 0)]})

BLUE = dict(color=('#27489c', '#8ea3d8'), facing=-1, K=[
    (0, GD(620)), (5, GD(620, HIP + 10)), (10, CHARGE(622)), (14, CHARGE(624)),
    (18, DASH(456)), (21, PUNCH(434)), (27, PUNCH(434)),
    (31, dict(PUNCH(470), t=0, ns=70, ne=60)), (38, dict(GD(540), t=-6)), (42, GD(546)),
    (46, CHARGE(548)), (50, DASH(420)), (54, PUNCH(352)),                    # charges... and misses
    (58, P(350, HIP + 2, -30, -46, 0, 0, 0, 0, 120, 40, 140, 30)),          # face takes the counter: head snaps
    (64, P(350, HIP + 2, -30, -46, 0, 0, 0, 0, 120, 40, 140, 30)),
    (68, P(470, HIP - 30, -60, -30, 40, 50, 20, 30, 150, 20, 160, 20)),     # launched
    (73, P(650, HIP - 50, -96, -20, 60, 60, 40, 50, 160, 20, 170, 20)),
    (78, P(860, HIP - 40, -130, -20, 60, 60, 40, 50, 160, 20, 170, 20)), (99, P(1100, HIP - 40, -130, -20, 60, 60, 40, 50, 160, 20, 170, 20))],
    FEET={'n': [(0, 648, 0), (14, 648, 0), (18, 482, 0), (27, 460, 0), (38, 564, 2), (46, 568, 0), (50, 446, 0), (54, 380, 0), (57, 380, 0), (58, 380, 1), (99, 380, 1)],
          'f': [(0, 588, 0), (14, 588, 0), (18, 420, 0), (27, 408, 0), (38, 512, 2), (46, 512, 0), (50, 392, 0), (54, 326, 0), (57, 326, 0), (58, 326, 1), (99, 326, 1)]})

def foot(Fe, f):
    """like stickfight.foot, plus mode 2 = SLIDE: the foot drags along the floor (no lift)"""
    for (f0, x0, a0), (f1, x1, a1) in zip(Fe, Fe[1:]):
        if f0 <= f <= f1:
            u = (f - f0) / max(1, f1 - f0)
            if a1 == 2:   # slide: fast then decelerating, stays on the floor
                e = 1 - (1 - u) ** 3; return x0 + (x1 - x0) * e, G, False
            air = (a0 == 1 and a1 == 1) or ((a0 == 1 or a1 == 1) and 0 < u < 1)
            moving = x1 != x0 and not air
            return x0 + (x1 - x0) * (u * u * (3 - 2 * u)), G - (16 * math.sin(math.pi * u) if moving else 0), air
    return Fe[-1][1], G, Fe[-1][2] == 1
F.foot = foot

CLASH = (400, HIP - 52)          # where the fists meet
FACE = (338, HIP - 70)           # where the counter lands on Blue's face
IMPACT_A = range(22, 28)         # clash impact frames
IMPACT_B = range(59, 65)         # KO impact frames

def radial(cx, cy, n, r0, r1, col, seed, w=0.035):
    rnd = random.Random(seed); out = []
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi); ww = w * rnd.uniform(0.5, 1.6); r = r1 * rnd.uniform(0.7, 1.3)
        out.append({'type': 'polygon', 'points': [[cx + math.cos(a - ww) * r0, cy + math.sin(a - ww) * r0],
                    [cx + math.cos(a) * r, cy + math.sin(a) * r], [cx + math.cos(a + ww) * r0, cy + math.sin(a + ww) * r0]], 'fill': col})
    return out

def crack(cx, cy, n, length, col, seed, w=4):
    rnd = random.Random(seed); out = []
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.3, 0.3); pts = [[cx, cy]]; x, y = cx, cy
        for k in range(5):
            a += rnd.uniform(-0.5, 0.5); step = length / 5 * rnd.uniform(0.6, 1.4)
            x += math.cos(a) * step; y += math.sin(a) * step; pts.append([x, y])
        out.append({'type': 'polyline', 'points': pts, 'color': col, 'stroke_width': w})
    return out

def shake(f):
    amp = 0
    for s0, k in ((28, 22), (65, 26), (21, 6), (58, 8)):
        if s0 <= f <= s0 + 10: amp = max(amp, k * (1 - (f - s0) / 10) ** 2)
    return amp * math.sin(f * 2.9), amp * math.cos(f * 3.7)

def figs(f, near_r=None, far_r=None, near_b=None, far_b=None, w=7, solid=False):
    out = []
    for Fi, nr, fr in ((BLUE, near_b, far_b), (RED, near_r, far_r)):
        p = F.pose(Fi, f); hx = p['hip'][0]
        if hx < -60 or hx > W + 60: continue
        n0, f0 = Fi['color']
        figure = F.fig(p, nr or n0, fr or f0, 1.0, w)
        if solid:   # impact frames: heads are solid too, everything reads as one silhouette
            for s in figure:
                if s['type'] == 'ellipse': s['fill'] = s['stroke']
        out += figure
    return out

def impact_frame(f, i, center, big):
    """i = index inside the impact run. the run reads: black/white -> inverted -> colour split -> black + ring"""
    cx, cy = center; out = []
    if i == 0:     # black frame, white silhouettes, white radial lines
        out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': '#0c0a10'})
        out += radial(cx, cy, 70 if big else 46, 40, 700, '#f4efe6', f)
        out += figs(f, '#ffffff', '#ffffff', '#ffffff', '#ffffff', 9, True)
    elif i == 1:   # inverted: white frame, black silhouettes, black cracks
        out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': '#fbf7ee'})
        out += crack(cx, cy, 14, 380, '#0c0a10', f, 5)
        out += figs(f, '#0c0a10', '#0c0a10', '#0c0a10', '#0c0a10', 9, True)
    elif i == 2:   # colour split down the contact point: red side / blue side, silhouettes swapped
        out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': cx, 'height': H, 'fill': '#b8322a'})
        out.append({'type': 'rect', 'x': cx, 'y': 0, 'width': W - cx, 'height': H, 'fill': '#27489c'})
        out += radial(cx, cy, 40, 60, 700, '#0c0a10', f + 7, 0.02)
        out += figs(f, '#0c0a10', '#0c0a10', '#f4efe6', '#f4efe6', 9, True)
    elif i == 3:   # black again, everything white, a hard white burst at the contact
        out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': '#0c0a10'})
        out += crack(cx, cy, 18, 520, '#f4efe6', f + 3, 3)
        out += figs(f, '#ffffff', '#ffffff', '#ffffff', '#ffffff', 9, True)
        out += F.spark(cx, cy, 120 if big else 80, f)
    else:          # last two: back to colour, a giant ring tearing out, figures still frozen
        out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': '#fff3d6'})
        out += radial(cx, cy, 30, 80, 700, '#e8b24a', f + 11, 0.02)
        rr = (160 if i == 4 else 260) * (1.3 if big else 1)
        out.append({'type': 'ellipse', 'cx': cx, 'cy': cy, 'rx': rr, 'ry': rr * 0.8, 'stroke': '#0c0a10', 'stroke_width': 14 if i == 4 else 8})
        out += figs(f)
    return out

def normal_frame(f):
    out = [{'type': 'line', 'x1': 0, 'y1': G + 1, 'x2': W, 'y2': G + 1, 'color': '#5a4a3a', 'stroke_width': 3}]
    if f >= 28:   # ground cracks left by the clash
        out += crack(400, G + 1, 7, 70 + min(1, (f - 28) / 6) * 50, '#5a4a3a', 99, 3)
    if 6 <= f <= 16:   # power-up flicker: jagged energy lines around both fighters
        for Fi, col, seed in ((RED, '#e58a80', 1), (BLUE, '#8ea3d8', 2)):
            hx = F.pose(Fi, f)['hip'][0]
            out += crack(hx, HIP - 30, 6, 60, col, seed * 100 + f, 2)
    if 28 <= f <= 40:   # dust dragged up by the sliding feet + shockwave ring
        u = (f - 28) / 12
        for Fi in (RED, BLUE):
            hx = F.pose(Fi, f)['hip'][0]
            for j in range(3):
                r = (14 - j * 3) * (1 - u) + 2
                out.append({'type': 'ellipse', 'cx': hx + (j - 1) * 18, 'cy': G - 6 - j * 5, 'rx': r, 'ry': r * 0.7, 'fill': '#b9ad9c'})
        rr = 60 + 420 * u
        out.append({'type': 'ellipse', 'cx': CLASH[0], 'cy': CLASH[1], 'rx': rr, 'ry': rr * 0.55, 'stroke': '#e8b24a', 'stroke_width': max(2, int(10 * (1 - u))), 'opacity': 1 - 0.8 * u})
    for Fi, trail in ((RED, [(15, 21)]), (BLUE, [(15, 21), (47, 54), (66, 80)])):
        for a, b in trail:
            if a <= f <= b:
                for k, op in ((3, 0.12), (2, 0.2), (1, 0.32)):
                    out += F.fig(F.pose(Fi, f - k), Fi['color'][1], Fi['color'][1], op, 5)
    for Fi in (BLUE, RED):
        p = F.pose(Fi, f); hx = p['hip'][0]
        if -60 < hx < W + 60:
            out.append({'type': 'ellipse', 'cx': hx, 'cy': G + 3, 'rx': max(12, 44 - max(0, HIP - p['hip'][1]) * 0.25), 'ry': 5, 'fill': '#00000030'})
    out += figs(f)
    if f in (21, 58):   # contact spark on the frame before the impact run
        out += F.spark(*(CLASH if f == 21 else FACE), 50, f)
    return out

def frame_shapes(f):
    dx, dy = shake(f)
    if f in IMPACT_A: out = impact_frame(f, f - IMPACT_A[0], CLASH, False)
    elif f in IMPACT_B: out = impact_frame(f, f - IMPACT_B[0], FACE, True)
    else: out = normal_frame(f)
    for s in out:
        if s['type'] == 'rect': continue
        if 'points' in s: s['points'] = [[x + dx, y + dy] for x, y in s['points']]
        if 'cx' in s: s['cx'] += dx; s['cy'] += dy
        if 'x1' in s: s['x1'] += dx; s['x2'] += dx; s['y1'] += dy; s['y2'] += dy
    return out

if __name__ == '__main__':
    ops = [{'tool': 'document_new', 'args': {'width': W, 'height': H, 'background': '#f4efe6', 'name': 'ImpactFrames'}},
           {'tool': 'animation_set', 'args': {'fps': FPS, 'start': 0, 'end': N - 1}},
           {'tool': 'create_layer', 'args': {'name': 'Scene'}}]
    for f in range(N):
        ops += [{'tool': 'animation_set', 'args': {'frame': f}}, {'tool': 'animation_set', 'args': {'frame': f}},
                {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Scene'}},
                {'tool': 'draw_shapes', 'args': {'layer': 'Scene', 'shapes': frame_shapes(f)}}]
    for i in range(0, len(ops), 196):
        json.dump({'operations': ops[i:i + 196]}, open(rf'C:\Users\Eriol\KritaMCP\impact_ops_{i // 196}.json', 'w'))
    print(N, 'frames', len(ops), 'ops', (len(ops) + 195) // 196, 'chunks')
