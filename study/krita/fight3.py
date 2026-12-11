# full stick-fight sequence, built from the Alan Becker study:
#  - no empty gaps: every beat is an attack, a defence or a reaction; the loser always tries something
#  - bold even-width limbs + ring heads (AvA look), flat colour, ground shadows
#  - VFX are FILLED layered shapes (white core / yellow / orange rim), they break into shards and dissipate
#  - camera does the work: zoom punches on hits, follows the launch, shake on slams, hit-stop holds
#  - slow anticipation, 1-2 frame strikes, smears on the fast frames, impact-frame runs on the two big hits
import math, random, json, sys
W, H, G, N = 960, 540, 440, 172
TORSO, NECK, HEADR, UA, FA, TH, SH = 46, 5, 13, 29, 29, 35, 35
LW = 8
RED_C, RED_L = '#d8312a', '#f29a8f'
BLU_C, BLU_L = '#2c4fc4', '#93a9ee'
INK = '#15121a'

def P(t, h, a1, e1, a2, e2, l1, k1, l2, k2, **kw):
    d = dict(t=t, h=h, aF=a1, eF=e1, aB=a2, eB=e2, lF=l1, kF=k1, lB=l2, kB=k2, x=0, y=0, r=0)
    d.update(kw); return d
STANCE = P(8, 0, 40, 90, 20, 110, 22, 15, -22, 10)
BREATH = P(11, 5, 44, 94, 23, 112, 24, 24, -20, 20)
ANTIC = P(-8, -6, 10, 120, -10, 120, 40, 60, -15, 50)
RUN1 = P(28, 6, -40, 80, 70, 90, 70, 90, -35, 20)
RUN2 = P(28, 6, 70, 90, -40, 80, -35, 20, 70, 90)
JAB = P(18, 4, 92, -2, 30, 110, 40, 10, -38, 5)
JAB2 = P(20, 4, 30, 110, 92, -2, 38, 10, -40, 5)
PARRY = P(0, -4, 75, 85, 30, 110, 25, 15, -25, 10)
DUCK = P(48, 14, 50, 100, 20, 110, 80, 130, -8, 105)
UPWIND = P(38, 4, 5, 150, 30, 100, 72, 120, -5, 90)
UPPER = P(-12, -12, 150, 8, -40, 70, 12, 0, -25, 5)
HOOKWIND = P(-4, -4, -50, 100, 50, 80, 30, 15, -30, 10)
HOOK = P(32, 10, 115, 55, 40, 100, 48, 20, -38, 10)
HITUP = P(-38, -38, 165, 20, -70, -20, 22, 35, -12, 45)
TUCK = P(30, 12, 60, 120, 40, 120, 115, 155, 100, 150)
AXEUP = P(-25, -10, -30, 40, 60, 60, 175, 0, -15, 40)
AXE = P(28, 12, -55, 40, 40, 80, 42, 0, -30, 55)
FALL = P(12, 4, 125, 20, 75, 30, 32, 45, -20, 60)
LAND = P(42, 14, 62, 60, 22, 80, 78, 132, -15, 112)
LIE = P(0, -12, 150, 10, 130, 20, 10, 10, -5, 15)
JACK = P(70, 30, 120, 30, 100, 30, 80, 20, 70, 30)
KNEEL = P(35, 12, 45, 30, 25, 40, 75, 95, -5, 120)
POWER = P(-6, -16, 62, 128, -32, 142, 30, 15, -32, 10)
BLOCK = P(4, 10, 72, 100, 56, 112, 26, 22, -30, 16)
KNEE = P(-10, -6, 30, 110, -24, 110, 102, 100, -8, 0)
FOLD = P(72, 32, 42, 20, 30, 30, 22, 42, -14, 32)
RHWIND = P(-12, 0, 62, 90, -32, 60, 52, 82, -10, 0)
RHOUSE = P(-40, -12, -32, 40, 80, 40, 100, 0, -8, 0)
FOLLOW = P(-22, -6, -22, 50, 70, 60, 132, 22, -6, 0)
KOFLY = P(-20, -32, 150, 10, 200, 10, -60, 20, -80, 30)
RELAX = P(4, 2, 10, 22, -10, 26, 13, 6, -12, 6)
EXHALE = P(12, 14, 8, 15, -12, 20, 12, 6, -12, 6)

def K(f, pose, ease='io', **o):
    d = dict(pose); d.update(o); return (f, d, ease)

RED = dict(c=RED_C, l=RED_L, facing=1, keys=[
    K(0, STANCE, x=330), K(8, BREATH, x=330), K(14, STANCE, x=332),
    K(17, ANTIC, x=326), K(20, RUN1, 'out', x=372), K(23, RUN2, 'lin', x=414), K(26, RUN1, 'lin', x=452),
    K(28, JAB, 'out', x=470), K(31, JAB, x=472), K(33, STANCE, x=470),
    K(35, DUCK, 'out', x=478), K(38, UPWIND, x=490),
    K(41, UPPER, 'out', x=516, y=12), K(44, UPPER, 'hold', x=516, y=12),
    K(47, LAND, x=505), K(50, TUCK, 'out', x=515, y=150),
    K(53, TUCK, x=528, y=250, r=150), K(56, TUCK, 'lin', x=536, y=300, r=330), K(58, AXEUP, 'out', x=540, y=305, r=360),
    K(60, AXE, 'out', x=546, y=290, r=360), K(65, AXE, 'hold', x=546, y=290, r=360),
    K(68, FALL, 'in', x=530, y=180, r=360), K(73, LAND, 'in', x=522, y=0, r=360), K(79, STANCE, x=520, r=360),
    K(86, BREATH, x=520, r=360), K(96, STANCE, x=520, r=360),
    K(99, BLOCK, 'out', x=506, r=360), K(101, BLOCK, 'out', x=494, r=360), K(103, BLOCK, 'out', x=482, r=360),
    K(105, DUCK, 'out', x=480, r=360), K(107, DUCK, x=486, r=360),
    K(109, KNEE, 'out', x=540, y=6, r=360), K(112, KNEE, 'hold', x=540, y=6, r=360),
    K(114, RHWIND, x=532, r=360), K(117, RHOUSE, 'out', x=540, y=4, r=360), K(123, RHOUSE, 'hold', x=540, y=4, r=360),
    K(127, FOLLOW, 'out', x=552, y=10, r=360), K(132, LAND, 'in', x=562, r=360), K(140, STANCE, x=562, r=360),
    K(150, RELAX, x=562, r=360), K(158, EXHALE, x=562, r=360), K(171, RELAX, x=562, r=360)],
    smear=[(19, 21, 'legs'), (27, 28, 'aF'), (39, 41, 'aF'), (57, 60, 'lF'), (108, 109, 'lF'), (115, 117, 'lF'), (124, 127, 'lF')])

BLUE = dict(c=BLU_C, l=BLU_L, facing=-1, keys=[
    K(0, STANCE, x=630), K(9, BREATH, x=630), K(14, STANCE, x=628),
    K(17, ANTIC, x=634), K(20, RUN1, 'out', x=598), K(23, RUN2, 'lin', x=578), K(26, RUN1, 'lin', x=566),
    K(28, PARRY, 'out', x=565), K(31, PARRY, x=566), K(33, HOOKWIND, x=562),
    K(36, HOOK, 'out', x=548), K(38, HOOK, x=542), K(41, HITUP, 'out', x=545, y=10), K(44, HITUP, 'hold', x=545, y=10),
    K(47, HITUP, 'out', x=568, y=150, r=-40), K(52, HITUP, x=584, y=228, r=-75), K(56, HITUP, x=588, y=240, r=-62),
    K(60, JACK, 'out', x=592, y=205, r=-20), K(65, JACK, 'hold', x=592, y=205, r=-20),
    K(66, JACK, 'in', x=598, y=110, r=-40), K(68, LIE, 'in', x=605, y=0, r=-90),
    K(76, LIE, x=605, r=-90), K(78, LIE, x=605, r=-84), K(84, LIE, x=605, r=-90),
    K(88, KNEEL, 'out', x=608), K(92, POWER, x=615), K(95, STANCE, x=640), K(97, ANTIC, x=644),
    K(99, JAB, 'out', x=612), K(101, JAB2, 'out', x=606), K(103, JAB, 'out', x=596),
    K(105, HOOKWIND, x=600), K(107, HOOK, 'out', x=588),
    K(109, FOLD, 'out', x=596, y=14), K(112, FOLD, 'hold', x=596, y=14), K(115, FOLD, x=594, y=6),
    K(117, FOLD, 'out', x=596, y=10), K(123, FOLD, 'hold', x=596, y=10),
    K(125, KOFLY, 'out', x=700, y=70, r=-40), K(129, KOFLY, 'lin', x=860, y=110, r=-130), K(135, KOFLY, 'lin', x=1120, y=140, r=-230), K(171, KOFLY, x=1500, y=150, r=-400)],
    smear=[(19, 21, 'legs'), (34, 36, 'aF'), (98, 99, 'aF'), (100, 101, 'aB'), (102, 103, 'aF'), (106, 107, 'aF')])

CAM = [(0, 480, 320, 1.25), (16, 482, 330, 1.3), (27, 520, 360, 1.55), (40, 525, 365, 1.6), (41, 525, 350, 1.85),
       (44, 525, 345, 1.75), (49, 545, 260, 1.3), (58, 565, 205, 1.55), (60, 565, 200, 1.8), (65, 565, 200, 1.8),
       (67, 575, 320, 1.4), (74, 570, 345, 1.45), (86, 568, 350, 1.5), (98, 555, 360, 1.6), (108, 562, 360, 1.7),
       (117, 568, 355, 1.95), (123, 568, 355, 1.95), (127, 660, 320, 1.2), (136, 620, 330, 1.25), (150, 562, 350, 1.55), (171, 562, 355, 1.7)]

# contact events: frame -> (attacker, limb, size, impact_run)
HITS = [(28, 'R', 'aF', 0.55, 0), (36, 'B', 'aF', 0.35, 0), (41, 'R', 'aF', 1.0, 0), (60, 'R', 'lF', 1.25, 5),
        (99, 'B', 'aF', 0.5, 0), (101, 'B', 'aB', 0.5, 0), (103, 'B', 'aF', 0.6, 0), (109, 'R', 'lF', 0.95, 0), (117, 'R', 'lF', 1.4, 6)]
SHAKE = {41: 6, 42: 4, 43: 2, 60: 8, 68: 16, 69: 12, 70: 8, 71: 5, 72: 3, 109: 5, 110: 3, 117: 9, 124: 12, 125: 8, 126: 5, 127: 3}

def ease(u, k):
    if k == 'lin': return u
    if k == 'out': return 1 - (1 - u) ** 3
    if k == 'in': return u ** 2.2
    if k == 'hold': return 0.0
    return u * u * (3 - 2 * u)

ANG = ('t', 'h', 'aF', 'eF', 'aB', 'eB', 'lF', 'kF', 'lB', 'kB', 'x', 'y', 'r')
def pose_at(Fg, f):
    ks = Fg['keys']
    if f <= ks[0][0]: return dict(ks[0][1])
    for (f0, a, _), (f1, b, e) in zip(ks, ks[1:]):
        if f0 <= f <= f1:
            u = ease((f - f0) / (f1 - f0), e)
            return {k: a[k] + (b[k] - a[k]) * u for k in ANG}
    return dict(ks[-1][1])

def V(a, L, fc): r = math.radians(a); return (math.sin(r) * L * fc, math.cos(r) * L)

def joints(p, fc, hip=(0.0, 0.0)):
    R = p['r']; x, y = hip; J = {'hip': (x, y)}
    dx, dy = V(180 - p['t'] - R, TORSO, fc); J['sh'] = (x + dx, y + dy)
    dx, dy = V(180 - p['t'] - p['h'] - R, NECK + HEADR, fc); J['head'] = (J['sh'][0] + dx, J['sh'][1] + dy)
    for s in 'FB':
        a = p['a' + s] - R; e1 = V(a, UA, fc); el = (J['sh'][0] + e1[0], J['sh'][1] + e1[1])
        e2 = V(a + p['e' + s], FA, fc); J['el' + s] = el; J['ha' + s] = (el[0] + e2[0], el[1] + e2[1])
        l = p['l' + s] - R; k1 = V(l, TH, fc); kn = (x + k1[0], y + k1[1])
        k2 = V(l - p['k' + s], SH, fc); J['kn' + s] = kn; J['ft' + s] = (kn[0] + k2[0], kn[1] + k2[1])
    return J

def body(Fg, f):
    p = pose_at(Fg, f); fc = Fg['facing']
    J0 = joints(p, fc)
    low = max(v[1] for k, v in J0.items() if k != 'head')
    low = max(low, J0['head'][1] + HEADR)
    hy = G - low - LW / 2 - p['y']
    return joints(p, fc, (p['x'], hy)), p

# ---------------- primitives (world space), then camera ----------------
def poly(pts, c): return ('poly', pts, c)
def line(pts, w, c, ts=0.0, te=0.0, op=1.0): return ('line', pts, w, c, ts, te, op)
def circ(cx, cy, r, n=14, sq=1.0, rot=0.0): return [(cx + math.cos(rot + i / n * 6.2832) * r, cy + math.sin(rot + i / n * 6.2832) * r * sq) for i in range(n)]
def star(cx, cy, r0, r1, n, rnd, rot=0.0):
    pts = []
    for i in range(n * 2):
        a = rot + i / (n * 2) * 6.2832; rr = (r1 if i % 2 == 0 else r0) * rnd.uniform(0.7, 1.25)
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return pts

def draw_fig(J, col, op=1.0, w=LW):
    out = []
    out.append(line([J['hip'], J['knB'], J['ftB']], w, col, op=op))
    out.append(line([J['sh'], J['elB'], J['haB']], w * 0.95, col, op=op))
    out.append(line([J['hip'], J['sh']], w * 1.15, col, op=op))
    out.append(line([J['hip'], J['knF'], J['ftF']], w, col, op=op))
    out.append(line([J['sh'], J['elF'], J['haF']], w, col, op=op))
    hx, hy = J['head']; ring = circ(hx, hy, HEADR, 18); ring.append(ring[0])
    out.append(line(ring, w * 0.75, col, op=op))
    return out

def end_of(J, limb): return {'aF': J['haF'], 'aB': J['haB'], 'lF': J['ftF'], 'lB': J['ftB']}[limb]

def smear(Fg, f, limb):
    if limb == 'legs': return smear(Fg, f, 'lF') + smear(Fg, f, 'lB')
    a_path, b_path = [], []
    mid = {'aF': 'elF', 'aB': 'elB', 'lF': 'knF', 'lB': 'knB'}[limb]
    for i in range(7):
        J, _ = body(Fg, f - 1.6 + i * 1.6 / 6)
        a_path.append(end_of(J, limb)); b_path.append(J[mid])
    return [poly(a_path + b_path[::-1], Fg['l'] + 'b0'), line(a_path, 5, Fg['l'], 0.9, 0.0, 0.8)]

def spark(cx, cy, age, s, seed):
    rnd = random.Random(seed); out = []
    if age < 0 or age > 7: return out
    if age <= 1:
        g = 1 + age * 0.45
        out.append(poly(star(cx, cy, 16 * s * g, 62 * s * g, 9, rnd), '#ff7a1a'))
        out.append(poly(star(cx, cy, 12 * s * g, 46 * s * g, 9, rnd, 0.2), '#ffd23a'))
        out.append(poly(circ(cx, cy, 15 * s * (1.2 - age * 0.4)), '#fffbe8'))
    for i in range(10 if s > 0.8 else 6):     # streaks + shards
        a = rnd.uniform(0, 6.2832); sp = rnd.uniform(14, 26) * s; L = rnd.uniform(30, 70) * s
        d0 = 20 * s + sp * age; d1 = d0 + L * max(0.1, 1 - age / 6)
        if age >= 1:
            out.append(line([(cx + math.cos(a) * d0, cy + math.sin(a) * d0), (cx + math.cos(a) * d1, cy + math.sin(a) * d1)],
                            7 * s * (1 - age / 8), '#ffd23a' if i % 2 else '#fff3c0', 0.0, 0.9))
        if age >= 2 and i % 2 == 0:
            r = 9 * s * (1 - age / 8); px, py = cx + math.cos(a) * d1, cy + math.sin(a) * d1 + 2 * age * age
            out.append(poly([(px, py - r), (px + r * 0.6, py), (px, py + r * 0.7), (px - r * 0.8, py)], '#ff9a2a'))
    if 1 <= age <= 5:
        rr = (40 + age * 22) * s; ring = circ(cx, cy, rr, 24); ring.append(ring[0])
        out.append(line(ring, 6 * s * (1 - age / 6), '#fff6d8', op=0.9))
    return out

def dust(cx, cy, age, s, seed, life=16, drift=0.0):
    rnd = random.Random(seed); out = []
    if age < 0 or age > life: return out
    u = age / life
    for i in range(9):
        a = rnd.uniform(3.3, 6.1); d = (6 + 46 * u ** 0.5) * s * rnd.uniform(0.5, 1.2)
        px = cx + math.cos(a) * d * 1.6 + drift * age; py = cy + math.sin(a) * d * 0.55 - 10 * u * s
        r = 17 * s * rnd.uniform(0.7, 1.3) * (1 - u) ** 0.5 * (0.7 + 1.2 * u)
        if r < 1.5: continue
        out.append(poly(circ(px, py + r * 0.25, r * 1.05, 14), '#7a5b4c' + format(int(200 * (1 - u) + 40), '02x')))
        out.append(poly(circ(px - r * 0.15, py - r * 0.1, r * 0.85, 14), '#c7a68a' + format(int(220 * (1 - u) + 30), '02x')))
    return out

def shock(cx, cy, age, s, life=10, sq=0.22):
    if age < 0 or age > life: return []
    u = age / life; r = (30 + 260 * u ** 0.55) * s; ring = circ(cx, cy, r, 32, sq); ring.append(ring[0])
    return [line(ring, 12 * s * (1 - u) + 1, '#fff1cf', op=0.85 * (1 - u) + 0.15)]

def debris(cx, cy, age, s, seed, n=10):
    rnd = random.Random(seed); out = []
    for i in range(n):
        vx = rnd.uniform(-9, 9) * s; vy = rnd.uniform(-16, -6) * s; t = age
        px, py = cx + vx * t, cy + vy * t + 1.1 * t * t
        if py > G + 4 or age < 0: continue
        r = rnd.uniform(4, 9) * s; rot = t * rnd.uniform(-0.5, 0.5)
        pts = [(px + math.cos(rot + k * 1.7) * r * (1 if k % 2 else 0.7), py + math.sin(rot + k * 1.7) * r) for k in range(4)]
        out.append(poly(pts, '#5c4a3a')); out.append(poly([(x * 0.85 + px * 0.15, y * 0.85 + py * 0.15) for x, y in pts], '#9c8264'))
    return out

def aura(J, f, col, s=1.0):
    rnd = random.Random(f * 17); out = []
    cx = (J['hip'][0] + J['sh'][0]) / 2; base = max(J['ftF'][1], J['ftB'][1])
    for layer, (c, sc) in enumerate(((col, 1.0), ('#d8e6ff', 0.62))):
        pts = []
        for i in range(13):
            u = i / 12; x = cx + (u - 0.5) * 92 * sc * s
            top = base - (40 + 120 * math.sin(math.pi * u) ** 1.4) * sc * s - rnd.uniform(0, 34) * sc
            pts.append((x + rnd.uniform(-6, 6), top))
        pts = [(cx + 50 * sc * s, base)] + pts[::-1] + [(cx - 50 * sc * s, base)]
        out.append(poly(pts, c + ('58' if layer == 0 else '70')))
    return out

def speedlines(f, dirx, n=14, col='#ffffff'):
    rnd = random.Random(f); out = []
    for i in range(n):
        y = rnd.uniform(40, H - 60); x = rnd.uniform(-100, W); L = rnd.uniform(120, 320)
        out.append(('sline', [(x, y), (x + L * dirx, y)], rnd.uniform(2, 5), col, 0.0, 0.9, 0.75))
    return out

def cam_at(f):
    for (f0, *a), (f1, *b) in zip(CAM, CAM[1:]):
        if f0 <= f <= f1:
            u = (f - f0) / (f1 - f0); u = u * u * (3 - 2 * u)
            return [a[i] + (b[i] - a[i]) * u for i in range(3)]
    return CAM[-1][1:]

def background(f, cx, cy, z):
    out = []
    bands = ['#2b2748', '#4b3463', '#7a3d6b', '#b24f63', '#e07a58', '#f4a65e']
    for i, c in enumerate(bands):
        out.append(('spoly', [(0, i * 60 - 10), (W, i * 60 - 10), (W, H if i == 5 else i * 60 + 70), (0, H if i == 5 else i * 60 + 70)], c))
    sx = W / 2 + (720 - cx) * z * 0.15; sy = H / 2 + (230 - cy) * z * 0.15
    out.append(('spoly', circ(sx, sy, 58 * (0.8 + z * 0.2), 30), '#ffd59a'))
    out.append(('spoly', circ(sx, sy, 44 * (0.8 + z * 0.2), 30), '#fff0cc'))
    for par, col, hgt, seed in ((0.18, '#5a3560', 110, 3), (0.32, '#3a2448', 70, 7)):
        rnd = random.Random(seed); pts = [(-50, H)]
        for i in range(0, 1400, 70):
            wx = i - 200; pts.append((W / 2 + (wx - cx) * z * par + 0, H / 2 + (G - 20 - cy) * z * par - hgt * rnd.uniform(0.4, 1.0)))
        pts.append((W + 50, H)); out.append(('spoly', pts, col))
    return out

def to_screen(prims, cx, cy, z, sh):
    out = []
    for p in prims:
        if p[0] in ('spoly', 'sline'):
            out.append(('poly',) + p[1:] if p[0] == 'spoly' else ('line',) + p[1:]); continue
        tf = [((x - cx) * z + W / 2 + sh[0], (y - cy) * z + H / 2 + sh[1]) for x, y in p[1]]
        if p[0] == 'poly': out.append(('poly', tf, p[2]))
        else: out.append(('line', tf, p[2] * z, p[3], p[4], p[5], p[6]))
    return out

HIT_POINT = {}
VICT = {41: 'head', 60: 'sh', 109: 'hip', 117: 'sh'}
def contact(f, who, limb):
    Fg = RED if who == 'R' else BLUE; J, _ = body(Fg, f); a = end_of(J, limb)
    if f in VICT:
        Jv, _ = body(BLUE if who == 'R' else RED, f); b = Jv[VICT[f]]; return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    return a

def frame(f):
    cx, cy, z = cam_at(f)
    s = SHAKE.get(f, 0); rnd = random.Random(f * 3)
    sh = (rnd.uniform(-s, s), rnd.uniform(-s, s))
    JR, _ = body(RED, f); JB, _ = body(BLUE, f)
    # impact-frame runs replace the frame
    for (hf, who, limb, size, run) in HITS:
        if run and hf < f <= hf + run:
            k = f - hf - 1; px, py = contact(hf, who, limb)
            dark = k in (0, 1, 4) if run == 5 else k in (0, 1, 4, 5)
            bg, fg = ('#0d0b12', '#fbf6ea') if dark else ('#fbf6ea', '#0d0b12')
            prims = [('poly', [(0, 0), (W, 0), (W, H), (0, H)], bg)]
            r2 = random.Random(f * 7)
            wedges = []
            for i in range(26 if k != 3 else 40):
                a = r2.uniform(0, 6.2832); da = r2.uniform(0.02, 0.07); L = r2.uniform(500, 900)
                wedges.append(poly([(px, py), (px + math.cos(a - da) * L, py + math.sin(a - da) * L), (px + math.cos(a + da) * L, py + math.sin(a + da) * L)],
                                   fg if k != 2 else '#e0452c'))
            if k == 3:    # white flash frame: black spikes drive inward
                wedges = [poly([(px + math.cos(a) * 1200, py + math.sin(a) * 1200), (px + math.cos(a - 0.05) * 200 * r2.uniform(0.6, 1.4), py + math.sin(a - 0.05) * 200),
                                (px + math.cos(a + 0.05) * 1200, py + math.sin(a + 0.05) * 1200)], fg) for a in [r2.uniform(0, 6.28) for _ in range(46)]]
            figs = draw_fig(JR, fg) + draw_fig(JB, fg)
            core = [poly(circ(px, py, 36 + 14 * k), fg if k != 2 else '#ffe14a'), poly(circ(px, py, 20 + 8 * k), bg)]
            zz = z * (0.95 + 0.04 * k)
            prims += to_screen(wedges + core + figs, cx, cy, zz, (r2.uniform(-10, 10), r2.uniform(-10, 10)))
            return prims
    world = []
    # ground
    world.append(poly([(-2000, G), (3000, G), (3000, G + 900), (-2000, G + 900)], '#3b2a2c'))
    world.append(poly([(-2000, G), (3000, G), (3000, G + 14), (-2000, G + 14)], '#5e4038'))
    if f >= 68:   # crater
        world.append(poly(circ(605, G + 6, 70, 24, 0.22), '#24181c'))
        rr = random.Random(9); rim = []
        for i in range(13):
            u = i / 12; rim.append((540 + 130 * u, G + 2 - math.sin(math.pi * u) * 4 - rr.uniform(4, 14) * math.sin(math.pi * u)))
        world.append(poly(rim + [(670, G + 4), (540, G + 4)], '#6e4c3e'))
    for J, c in ((JR, '#1e1418'), (JB, '#1e1418')):   # contact shadows
        hx = J['hip'][0]; hgt = G - max(J['ftF'][1], J['ftB'][1])
        r = max(10, 34 - hgt * 0.08)
        world.append(poly(circ(hx, G + 5, r, 16, 0.22), c + '90'))
    # behind-figure fx
    if 86 <= f <= 100:
        world += aura(JB, f, '#4f7cff', 0.7 + 0.3 * min(1, (f - 86) / 4) * (1 - max(0, f - 96) / 4))
    if 20 <= f <= 27:
        for Fg in (RED, BLUE):
            for k, op in ((3, 0.25), (1.5, 0.45)):
                J, _ = body(Fg, f - k); world += draw_fig(J, Fg['l'], op)
    if 124 <= f <= 140:
        for k, op in ((4, 0.2), (2, 0.4)):
            J, _ = body(BLUE, f - k); world += draw_fig(J, BLU_L, op)
        hx, hy = JB['hip']
        world.append(poly([(hx, hy - 30), (hx - 340, hy - 8), (hx - 340, hy + 8), (hx, hy + 30)], '#fff1cf60'))
    for Fg in (RED, BLUE):
        for a, b, limb in Fg['smear']:
            if a <= f <= b: world += smear(Fg, f, limb)
    world += draw_fig(JB, BLU_C) + draw_fig(JR, RED_C)
    # front fx
    for (hf, who, limb, size, run) in HITS:
        age = f - hf - (run if run else 0)
        if f <= hf + run and f > hf: continue
        px, py = contact(hf, who, limb)
        if f == hf: age = 0
        world += spark(px, py, age, size, hf)
        if size >= 0.9: world += shock(px, py, age - 1, size * 0.28, 6, 1.0)
    for (bf, x0) in ((99, 506), (101, 494), (103, 482)):
        world += dust(x0 - 20, G, f - bf, 0.7, bf, 12, -1.2)
    for (df, x0, s) in ((20, 340, 0.7), (20, 618, 0.7), (35, 478, 0.6), (47, 505, 0.9), (73, 522, 1.1), (132, 562, 0.8), (109, 540, 0.5)):
        world += dust(x0, G, f - df, s, df * 13 + x0)
    if f >= 68:
        world += shock(605, G, f - 68, 0.9, 12) + dust(605, G, f - 68, 2.0, 68, 26) + debris(605, G - 4, f - 68, 1.5, 68, 16)
    if f >= 88:
        world += debris(608, G - 4, f - 88, 0.8, 88, 8)
    if f >= 92 and f <= 104:
        world += shock(615, G, f - 92, 0.8, 10)
    prims = background(f, cx, cy, z)
    if 18 <= f <= 27: prims += speedlines(f, -1)
    if 124 <= f <= 131: prims += speedlines(f, -1, 22, '#fff4dc')
    prims = to_screen(prims, cx, cy, z, sh)
    prims += to_screen(world, cx, cy, z, sh)
    return prims

# ---------------- preview (PIL) ----------------
def render_pil(prims, scale=2):
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (W * scale, H * scale), '#000000')
    def rgba(c, op=1.0):
        c = c.lstrip('#'); a = int(c[6:8], 16) if len(c) == 8 else 255
        return (int(c[0:2], 16), int(c[2:4], 16), int(c[4:6], 16), int(a * op))
    for p in prims:
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        if p[0] == 'poly':
            d.polygon([(x * scale, y * scale) for x, y in p[1]], fill=rgba(p[2]))
        else:
            _, pts, w, c, ts, te, op = p; col = rgba(c, op); n = len(pts) - 1
            segs = []; tot = sum(math.dist(pts[i], pts[i + 1]) for i in range(n)) or 1; acc = 0
            for i in range(n):
                L = math.dist(pts[i], pts[i + 1]); u = (acc + L / 2) / tot; acc += L
                k = 1.0
                if ts and u < ts: k = u / ts
                if te and u > 1 - te: k = min(k, (1 - u) / te)
                ww = max(1, w * max(0.08, k) * scale)
                d.line([(pts[i][0] * scale, pts[i][1] * scale), (pts[i + 1][0] * scale, pts[i + 1][1] * scale)], fill=col, width=int(ww))
                r = ww / 2
                if not ts and not te:
                    for q in (pts[i], pts[i + 1]): d.ellipse([q[0] * scale - r, q[1] * scale - r, q[0] * scale + r, q[1] * scale + r], fill=col)
        im = Image.alpha_composite(im, lay)
    return im.resize((W, H), Image.LANCZOS)

def krita_ops(f, prims):
    ops = []; cur = None
    def flush():
        if not cur: return
        if cur[0] == 'poly': ops.append({'tool': 'draw_shapes', 'args': {'layer': 'Scene', 'shapes': cur[1]}})
        else: ops.append({'tool': 'ink_stroke', 'args': {'layer': 'Scene', 'strokes': cur[1], 'smoothing': 1}})
    for p in prims:
        kind = 'poly' if p[0] == 'poly' else 'line'
        if p[0] == 'poly': item = {'type': 'polygon', 'points': [[round(x, 1), round(y, 1)] for x, y in p[1]], 'fill': p[2]}
        else:
            _, pts, w, c, ts, te, op = p
            item = {'points': [[round(x, 1), round(y, 1)] for x, y in pts], 'width': round(w, 2), 'color': c, 'opacity': op,
                    'taper_start': ts, 'taper_end': te, 'min_width': 0 if (ts or te) else round(w * 0.98, 2)}
        if cur and cur[0] == kind: cur[1].append(item)
        else:
            flush(); cur = [kind, [item]]
    flush(); return ops

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    if mode == 'preview':
        from PIL import Image
        out = sys.argv[2]; fr = [int(a) for a in sys.argv[3].split(',')] if len(sys.argv) > 3 else list(range(0, N, 4))
        tiles = [render_pil(frame(f)).resize((320, 180)) for f in fr]
        cols = 6; rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * 320, rows * 180))
        from PIL import ImageDraw
        for i, t in enumerate(tiles):
            sheet.paste(t, ((i % cols) * 320, (i // cols) * 180)); ImageDraw.Draw(sheet).text(((i % cols) * 320 + 4, (i // cols) * 180 + 2), str(fr[i]), fill='yellow')
        sheet.save(out)
    elif mode == 'gif':
        frames = [render_pil(frame(f), 1).convert('RGB').resize((480, 270)) for f in range(N)]
        frames[0].save(sys.argv[2], save_all=True, append_images=frames[1:], duration=42, loop=0)
    else:
        ops = [{'tool': 'document_new', 'args': {'width': W, 'height': H, 'background': '#000000', 'name': 'StickFight3'}},
               {'tool': 'animation_set', 'args': {'fps': 24, 'start': 0, 'end': N - 1}},
               {'tool': 'create_layer', 'args': {'name': 'Scene'}}]
        for f in range(N):
            ops += [{'tool': 'animation_set', 'args': {'frame': f}}, {'tool': 'animation_set', 'args': {'frame': f}},
                    {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Scene'}}] + krita_ops(f, frame(f))
        n = 0
        for i in range(0, len(ops), 190):
            json.dump({'operations': ops[i:i + 190]}, open(rf'C:\Users\Eriol\KritaMCP\f3_ops_{n}.json', 'w')); n += 1
        print(len(ops), 'ops', n, 'chunks')
