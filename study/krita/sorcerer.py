# "Collapse" - original sorcerer power-up. 6 shots, 210 frames @24.
# study (Bones MHA final-season clip + an energy-blast test): extreme eye close-up before the big move, hand close-up while
# the orb forms, white-out flash on the collision, then CUT WIDE for the destruction; debris = big pale blocks with hard
# dark shadow faces, radial burst lines, chromatic flashes. Debris here is voxel cubes (3 shaded faces) that tumble.
import math, random, sys, json
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
from fight3 import render_pil, krita_ops
W, H, N = 960, 540, 210
INK = '#15111a'
SKIN, SKIN_S, SKIN_H = '#efc6a6', '#c98f74', '#fbe0c8'
HAIR, HAIR_S, HAIR_H = '#25232d', '#141219', '#4a4758'
COAT, COAT_S, COAT_H = '#262634', '#15151e', '#40405a'
SCARF, SCARF_S = '#c8262f', '#86141d'
GOLD, GOLD_H = '#f2b632', '#fff1a8'
TEAL, TEAL_H = '#36e0d0', '#d6fffa'

def poly(pts, c): return ('poly', [tuple(p) for p in pts], c)
def line(pts, w, c, ts=0.0, te=0.0, op=1.0): return ('line', [tuple(p) for p in pts], w, c, ts, te, op)
def shape(pts, fill, ow=2.6, oc=INK):
    return [poly(pts, fill), line(list(pts) + [pts[0]], ow, oc)]
def circ(cx, cy, r, n=20, sq=1.0, rot=0.0):
    return [(cx + math.cos(rot + i / n * 6.2832) * r, cy + math.sin(rot + i / n * 6.2832) * r * sq) for i in range(n)]
def lerp(a, b, u): return a + (b - a) * u
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def eout(u): u = max(0, min(1, u)); return 1 - (1 - u) ** 3
def back(u, s=1.7): u = max(0, min(1, u)) - 1; return u * u * ((s + 1) * u + s) + 1
def ribbon(center, widths):
    L, R = [], []
    for i, (x, y) in enumerate(center):
        a, b = center[max(0, i - 1)], center[min(len(center) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; n = math.hypot(dx, dy) or 1; nx, ny = -dy / n, dx / n; w = widths[i] / 2
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    return L + R[::-1]

def cube(cx, cy, s, rot, top, left, right, ow=1.6):
    # iso cube; rot spins the iso basis so tumbling cubes look 3D enough
    ax = (math.cos(rot) * s, math.sin(rot) * s * 0.5); bx = (math.cos(rot + 2.1) * s, math.sin(rot + 2.1) * s * 0.5)
    up = (0, -s)
    c = (cx, cy)
    def P(*v): return (c[0] + sum(t[0] for t in v), c[1] + sum(t[1] for t in v))
    o = P(); A = P(ax); B = P(bx); AB = P(ax, bx)
    T = [P(up), P(ax, up), P(ax, bx, up), P(bx, up)]
    f1 = [o, A, P(ax, up), P(up)]; f2 = [o, B, P(bx, up), P(up)]
    out = []
    out += shape(f1, left, ow); out += shape(f2, right, ow); out += shape(T, top, ow)
    return out

# ---------------------------------------------------------------- character, medium shot
def face(cx, cy, sc, t, glow, eye_open, look=0.0):
    out = []; S = lambda x, y: (cx + x * sc, cy + y * sc)
    rnd = random.Random(3)
    wind = math.sin(t * 0.35)
    # back hair mass
    back = [S(-62, -10), S(-70, -55), S(-50, -92), S(-10, -108), S(35, -104), S(66, -78), S(74, -30), S(70, 10), S(52, -18), S(-50, -18)]
    out += shape(back, HAIR)
    # neck
    out += shape([S(-20, 40), S(20, 40), S(24, 92), S(-24, 92)], SKIN)
    out.append(poly([S(-20, 40), S(20, 40), S(22, 62), S(-21, 70)], SKIN_S))
    # face: anime jaw
    jaw = [(-50, -42), (-51, -18), (-49, 4), (-44, 22), (-36, 36), (-24, 49), (-11, 58), (0, 61)]
    fpts = [S(x, y) for x, y in jaw] + [S(-x, y) for x, y in jaw[::-1][1:]]
    out += shape(fpts, SKIN, 3)
    out.append(poly([S(28, -36), S(-x, y) for x, y in []] if False else [S(26, -38), S(51, -18), S(49, 4), S(44, 22), S(36, 36), S(24, 49), S(11, 58), S(18, 34), S(30, 6)], SKIN_S + 'b0'))   # cel shadow side
    out.append(line([S(-34, 30), S(-24, 40)], 1.6 * sc, SKIN_S, 0.3, 0.3))   # cheek line
    # ears
    for sx in (-1, 1):
        out += shape([S(sx * 50, -12), S(sx * 60, -18), S(sx * 61, 6), S(sx * 50, 16)], SKIN if sx < 0 else SKIN_S, 2.2)
    # eyes
    for sx in (-1, 1):
        ex, ey = S(sx * 22 + look * 4, 2)
        w, h = 17 * sc, 13 * sc * eye_open
        if eye_open > 0.08:
            white = [(ex - w, ey + 1 * sc), (ex - w * 0.5, ey - h), (ex + w * 0.6, ey - h * 0.95), (ex + w, ey - h * 0.2), (ex + w * 0.6, ey + h * 0.55), (ex - w * 0.6, ey + h * 0.6)]
            out.append(poly(white, '#fbf6ee'))
            ir = 9.5 * sc; ix, iy = ex + look * 3 * sc, ey - h * 0.15
            gl = glow
            out.append(poly(circ(ix, iy, ir, 18, 1.15 * min(1, eye_open * 1.2)), '#9c6312' if gl < 0.5 else '#e89a1c'))
            out.append(poly(circ(ix, iy + ir * 0.25, ir * 0.78, 18, 1.1 * min(1, eye_open * 1.2)), GOLD if gl < 0.5 else GOLD_H))
            out.append(poly(circ(ix, iy, ir * 0.38, 12, 1.3 * min(1, eye_open)), '#3a1e05' if gl < 0.6 else '#ffffff'))
            out.append(poly(circ(ix - ir * 0.4, iy - ir * 0.45, ir * 0.22, 8), '#ffffff'))
            out.append(poly(circ(ix + ir * 0.35, iy + ir * 0.4, ir * 0.12, 8), '#ffffff'))
        # upper lid (thick, tapered) and lower lid
        lid = [(ex - w * 1.05, ey + 2 * sc), (ex - w * 0.5, ey - h - 1 * sc), (ex + w * 0.6, ey - h - 1.5 * sc), (ex + w * 1.08, ey - h * 0.15)]
        if sx > 0: lid = [(2 * ex - x, y) for x, y in lid][::-1]
        out.append(line(lid, 5 * sc, INK, 0.15, 0.25))
        if eye_open > 0.08:
            out.append(line([(ex - w * 0.5, ey + h * 0.62), (ex + w * 0.55, ey + h * 0.58)], 1.6 * sc, INK, 0.3, 0.3))
        # brow
        b = [S(sx * 8, -22 - 2 * glow), S(sx * 22, -26 - 4 * glow), S(sx * 38, -22 - 2 * glow)]
        out.append(line(b, 4 * sc, INK, 0.1, 0.5))
    # nose / mouth
    out.append(line([S(4, 18), S(7, 28), S(2, 30)], 2 * sc, SKIN_S))
    out.append(line([S(-10, 43), S(0, 44 + glow * 1.5), S(11, 42)], 2.2 * sc, INK, 0.3, 0.3))
    # bangs: big spiky locks, tips sway with wind
    # crown: spikes radiating from the skull, swept back-right, tips trail in the wind
    hcx, hcy = 0, -34
    crown = []
    n = 11
    for i in range(n + 1):
        a = math.radians(196 + i * (152 / n))
        base_r = 58; tip_r = 92 + (14 if i % 3 == 1 else 0) + (8 * math.sin(i * 1.7))
        sw = (math.sin(t * 0.45 + i * 0.8) * 4 + wind * 6) * (0.4 + i / n)
        crown.append(S(hcx + math.cos(a) * base_r, hcy + math.sin(a) * base_r))
        am = a + 0.12
        crown.append(S(hcx + math.cos(am) * tip_r + 10 + sw, hcy + math.sin(am) * tip_r - 4))
    crown.append(S(60, -20)); crown.append(S(-58, -20))
    out += shape(crown, HAIR, 3)
    out.append(poly([S(-34, -84), S(-8, -96), S(22, -92), S(40, -80), S(8, -82), S(-20, -76)], HAIR_H))   # rim shine
    # bangs: 5 swept locks, curved, tapering to points, each with a core shadow
    for i, (x0, w0, L, bend) in enumerate([(-44, 22, 54, -6), (-22, 24, 64, 2), (2, 24, 70, 8), (24, 22, 58, 12), (44, 18, 46, 14)]):
        sw = math.sin(t * 0.5 + i * 1.3) * 3 + wind * 4
        cen = [S(x0 + bend * (k / 6) ** 2 + sw * (k / 6) ** 2, -52 + L * k / 6) for k in range(7)]
        wid = [w0 * sc * (1 - k / 6) ** 0.8 + 0.5 for k in range(7)]
        out += shape(ribbon(cen, wid), HAIR, 2.4)
        out.append(poly(ribbon(cen[1:5], [w * 0.35 for w in wid[1:5]]), HAIR_S))
    # undercut sides
    for sx in (-1, 1):
        out += shape([S(sx * 50, -46), S(sx * 58, -36), S(sx * 54, -4), S(sx * 49, -10)], HAIR_H, 2.0)
    if glow > 0.05:   # glowing eyes bleed light
        for sx in (-1, 1):
            ex, ey = S(sx * 22, 0)
            for k in range(2):
                L = (70 + 60 * k) * glow * sc
                out.append(line([(ex, ey), (ex + sx * L, ey - 6 * sc - 4 * k * sc)], (6 - 3 * k) * sc * glow, GOLD_H, 0.0, 0.9, 0.85))
            out.append(poly(circ(ex, ey, 22 * sc * glow, 14), '#ffe9a040'))
    return out

def torso(cx, cy, sc, t, wind_amt=1.0):
    out = []; S = lambda x, y: (cx + x * sc, cy + y * sc)
    # coat shoulders + body
    body = [S(-150, 140), S(-110, 96), S(-40, 80), S(40, 80), S(110, 96), S(150, 140), S(170, 330), S(-170, 330)]
    out += shape(body, COAT, 3)
    out.append(poly([S(40, 80), S(110, 96), S(150, 140), S(170, 330), S(60, 330), S(70, 160)], COAT_S))
    out.append(poly([S(-110, 96), S(-40, 80), S(-60, 92), S(-130, 130)], COAT_H))
    for x0, x1, y0 in ((-90, -110, 170), (-40, -60, 200), (90, 120, 190), (30, 40, 230)):   # coat folds
        out.append(line([S(x0, y0), S(lerp(x0, x1, 0.5) + math.sin(t * 0.2 + x0) * 3, y0 + 60), S(x1, 330)], 2.4 * sc, INK, 0.5, 0.2))
    out.append(line([S(0, 140), S(4, 330)], 2.6 * sc, INK, 0.1, 0.0))   # coat opening
    # high collar
    out += shape([S(-46, 70), S(-58, 110), S(-10, 140), S(0, 104)], COAT_H, 2.6)
    out += shape([S(46, 70), S(58, 110), S(10, 140), S(0, 104)], COAT, 2.6)
    # scarf wrap
    out += shape([S(-50, 72), S(50, 72), S(56, 104), S(0, 116), S(-56, 104)], SCARF, 3)
    out.append(poly([S(10, 76), S(50, 72), S(56, 104), S(0, 116)], SCARF_S))
    # scarf tail blowing to screen-right
    cen = []
    for i in range(16):
        s = i / 15; x = 40 + s * 330; y = 100 - s * 60 + math.sin(s * 5.5 - t * 0.55) * (8 + 46 * s) * wind_amt
        cen.append(S(x, y))
    rib = ribbon(cen, [(30 - 8 * i / 15) * sc for i in range(16)])
    out += shape(rib, SCARF, 2.6)
    out.append(poly(ribbon(cen[3:], [(14 - 5 * i / 12) * sc for i in range(13)]), SCARF_S))
    return out

def arm(sx, sy, hx, hy, sc, t, side):
    out = []
    ex = lerp(sx, hx, 0.5) + side * 30 * sc; ey = lerp(sy, hy, 0.5) + 40 * sc
    cen = [(sx, sy), (ex, ey), (hx, hy)]
    out += shape(ribbon(cen, [64 * sc, 50 * sc, 40 * sc]), COAT, 3)
    out.append(poly(ribbon(cen[1:], [26 * sc, 18 * sc]), COAT_S))
    out += shape(circ(hx, hy + 4 * sc, 22 * sc, 12, 0.9), COAT_H, 2.6)    # cuff
    return out

def hand(hx, hy, sc, spread, side):
    out = []
    palm = circ(hx, hy - 14 * sc, 17 * sc, 14, 1.1)
    out += shape(palm, SKIN, 2.4)
    for i in range(4):
        a = -math.pi / 2 + (i - 1.5) * (0.22 + 0.2 * spread)
        L = (30 - abs(i - 1.5) * 3) * sc
        bx, by = hx + math.cos(a) * 12 * sc, hy - 20 * sc + math.sin(a) * 12 * sc
        tx, ty = bx + math.cos(a) * L, by + math.sin(a) * L
        out.append(line([(bx, by), (tx, ty)], 10 * sc, INK)); out.append(line([(bx, by), (tx, ty)], 6.8 * sc, SKIN))
    a = -math.pi / 2 - side * (1.1 + 0.3 * spread)
    bx, by = hx + side * -10 * sc, hy - 8 * sc
    out.append(line([(bx, by), (bx + math.cos(a) * 24 * sc, by + math.sin(a) * 24 * sc)], 11 * sc, INK))
    out.append(line([(bx, by), (bx + math.cos(a) * 24 * sc, by + math.sin(a) * 24 * sc)], 7.6 * sc, SKIN))
    return out

# ---------------------------------------------------------------- orbs + fx
def pull_orb(x, y, r, t, power):
    out = []; rnd = random.Random(int(t))
    for k in range(14):          # particles spiralling IN
        a0 = k * 0.45 + t * 0.15; d = r * (3.2 - ((t * 0.12 + k * 0.37) % 1) * 2.2)
        pts = [(x + math.cos(a0 + j * 0.18) * (d - j * 6), y + math.sin(a0 + j * 0.18) * (d - j * 6)) for j in range(5)]
        out.append(line(pts, 3 + power * 2, GOLD_H if k % 2 else GOLD, 0.6, 0.0, 0.9))
    out.append(poly(circ(x, y, r * 1.55, 26), '#f2b63250'))
    out.append(poly(circ(x, y, r * 1.18, 26, 1.0, t * 0.2), GOLD))
    out.append(poly(circ(x, y, r, 26), '#0c0910'))
    out.append(line(circ(x, y, r * 0.98, 26) + [circ(x, y, r * 0.98, 26)[0]], 3, GOLD_H, op=0.9))
    out.append(poly(circ(x - r * 0.3, y - r * 0.35, r * 0.16, 8), '#fff6d080'))
    return out

def push_orb(x, y, r, t, power):
    out = []
    for k in range(3):           # rings rippling OUT
        u = ((t * 0.09 + k / 3) % 1); rr = r * (1.1 + u * 2.4)
        ring = circ(x, y, rr, 30); out.append(line(ring + [ring[0]], 5 * (1 - u) + 1, TEAL_H, op=1 - u))
    out.append(poly(circ(x, y, r * 1.5, 26), '#36e0d050'))
    out.append(poly(circ(x, y, r * 1.12, 26), TEAL))
    out.append(poly(circ(x, y, r * 0.85, 26), TEAL_H))
    out.append(poly(circ(x, y, r * 0.5, 20), '#ffffff'))
    rnd = random.Random(int(t) * 5)
    for k in range(6):
        a = rnd.uniform(0, 6.28); out.append(line([(x + math.cos(a) * r * 0.9, y + math.sin(a) * r * 0.9), (x + math.cos(a) * r * (1.3 + power), y + math.sin(a) * r * (1.3 + power))], 3, '#ffffff', 0, 0.9))
    return out

def speed_radial(cx, cy, n, r0, r1, col, seed, w=4):
    rnd = random.Random(seed); out = []
    for i in range(n):
        a = rnd.uniform(0, 6.2832); a0 = r0 * rnd.uniform(0.8, 1.3)
        out.append(line([(cx + math.cos(a) * r1, cy + math.sin(a) * r1), (cx + math.cos(a) * a0, cy + math.sin(a) * a0)], w * rnd.uniform(0.5, 1.5), col, 0.0, 0.95))
    return out

def night_bg(top='#070914', bot='#2a2246', stars=True, seed=1):
    out = []
    cols = [top, '#0d1022', '#151634', '#1e1b3e', bot]
    for i, c in enumerate(cols):
        out.append(poly([(0, i * H / 5 - 2), (W, i * H / 5 - 2), (W, (i + 1) * H / 5 + 2), (0, (i + 1) * H / 5 + 2)], c))
    if stars:
        rnd = random.Random(seed)
        for i in range(40):
            x, y = rnd.uniform(0, W), rnd.uniform(0, H * 0.55); r = rnd.uniform(0.8, 2.2)
            out.append(poly(circ(x, y, r, 6), '#cfd6ff'))
    return out

# ---------------------------------------------------------------- city: buildings as voxel grids
def city_cubes(seed=4):
    rnd = random.Random(seed); cubes = []
    for bx, bw, bh in ((430, 4, 6), (560, 5, 10), (730, 4, 13), (870, 5, 8)):
        for gx in range(bw):
            for gy in range(bh):
                if gy == bh - 1 and rnd.random() < 0.4: continue
                cubes.append(dict(x=bx + gx * 30, y=430 - gy * 30, gx=gx, gy=gy, b=bx, r=rnd.random()))
    return cubes
CUBES = city_cubes()

def beam_front(f): return 150 + (f - 128) * 95 if f >= 128 else -1e9
BEAM_Y = 330

def city(f, shake):
    out = []
    for c in CUBES:
        x, y = c['x'], c['y']
        fx = beam_front(f)
        hit = fx >= x
        band = abs(y - 15 - BEAM_Y) < 70
        if hit:
            tf = 128 + (x - 150) / 95                 # frame the beam reached it
            dt = f - tf - (0 if band else 2 + abs(y - BEAM_Y) / 40)
            if dt > 0:
                rnd = random.Random(int(x * 7 + y))
                if band:
                    vx, vy = rnd.uniform(14, 30), rnd.uniform(-12, 6) + (y - BEAM_Y) * 0.15
                else:
                    vx, vy = rnd.uniform(2, 8), rnd.uniform(-4, 0)
                x = x + vx * dt; y = y + vy * dt + 0.9 * dt * dt
                rot = c['r'] * 6 + dt * rnd.uniform(-0.4, 0.4)
                if y > 600 or x > 1100: continue
                s = 15 * (1 - min(0.6, dt / 60))
                out += cube(x, y, s, rot, '#d9d3e6', '#8f88a8', '#4b4566', 1.2)
                continue
        out += cube(x + 15, y, 15, 0.0, '#3c3758', '#2b2742', '#1c1a2e', 1.0)
    return out

# ---------------------------------------------------------------- full-body small figure (wide shots)
def tiny(cx, gy, sc, t, glow, arm_up=0.0):
    out = []; S = lambda x, y: (cx + x * sc, gy + y * sc)
    cen = []
    for i in range(10):
        s = i / 9; cen.append(S(8 + s * 70, -150 + math.sin(s * 5 - t * 0.6) * 10 * s - s * 6))
    out += shape(ribbon(cen, [9 * sc * (1 - 0.5 * i / 9) for i in range(10)]), SCARF, 1.6)
    flare = math.sin(t * 0.5) * 6
    coat = [S(-16, -150), S(16, -150), S(22, -70), S(34 + flare, -18), S(4, -26), S(-4, -26), S(-30 + flare * 0.5, -18), S(-22, -70)]
    out += shape([S(-9, -30), S(-3, -30), S(-6, 0), S(-14, 0)], '#18171f', 1.4)
    out += shape([S(4, -30), S(10, -30), S(14, 0), S(6, 0)], '#18171f', 1.4)
    out += shape(coat, COAT, 1.8)
    out += shape([S(-12, -156), S(12, -156), S(10, -144), S(-10, -144)], SCARF, 1.4)
    out += shape(circ(*S(0, -172), 13 * sc, 14, 1.15), SKIN, 1.8)
    out += shape([S(-15, -172), S(-12, -190), S(0, -196), S(14, -190), S(16, -170), S(8, -180), S(-6, -178)], HAIR, 1.6)
    ha = S(30 + 20 * arm_up, -120 - 40 * arm_up)
    out.append(line([S(12, -140), ha], 9 * sc, INK)); out.append(line([S(12, -140), ha], 6 * sc, COAT))
    if glow:
        for sx in (-1, 1):
            ex, ey = S(sx * 5, -172)
            out.append(line([(ex, ey), (ex + sx * 30 * glow * sc, ey - 3)], 3 * sc, GOLD_H, 0, 0.9))
    return out

# ---------------------------------------------------------------- shots
def cam(prims, s=1.0, ox=0.0, oy=0.0, cx=W / 2, cy=H / 2):
    out = []
    for p in prims:
        pts = [((x - cx) * s + cx + ox, (y - cy) * s + cy + oy) for x, y in p[1]]
        out.append((p[0], pts) + p[2:] if p[0] == 'poly' else ('line', pts, p[2] * s) + p[3:])
    return out

def shake(f, amp):
    r = random.Random(f * 13); return r.uniform(-amp, amp), r.uniform(-amp, amp)

def floating_debris(f, n, area, seed, sc=1.0, pull=None):
    rnd = random.Random(seed); out = []
    for i in range(n):
        x0, y0 = rnd.uniform(area[0], area[2]), rnd.uniform(area[1], area[3]); sp = rnd.uniform(0.4, 1.4)
        x, y = x0 + math.sin(f * 0.05 + i) * 6, y0 - ((f * sp * 1.2) % (area[3] - area[1] + 60))
        if y < area[1] - 40: y += area[3] - area[1] + 60
        if pull:
            px, py, k = pull; x = lerp(x, px, k * rnd.uniform(0.3, 1)); y = lerp(y, py, k * rnd.uniform(0.3, 1))
        out += cube(x, y, rnd.uniform(3, 8) * sc, f * 0.05 * sp + i, '#bdb6d6', '#6f6890', '#3d3858', 1.0)
    return out

def shot1(f):   # 0-40 wide establishing, slow push in
    u = f / 40; out = night_bg()
    out.append(poly(circ(760, 120, 46, 30), '#e8e6ff')); out.append(poly(circ(746, 112, 40, 30), '#0b0d1c'))   # crescent
    out += city(0, 0)
    out.append(poly([(0, 430), (W, 430), (W, H), (0, H)], '#100e1a'))
    out.append(line([(0, 431), (W, 431)], 2, '#3d3858'))
    out += floating_debris(f, 18, (200, 260, 460, 440), 2)
    out += tiny(330, 430, 1.25, f, 0.0)
    out.append(poly(circ(330, 433, 44, 16, 0.18), '#00000080'))
    return cam(out, 1.0 + 0.12 * ease(u), 0, 0, 330, 360)

def shot2(f):   # 40-64 extreme close-up eyes
    t = f - 40; out = [poly([(0, 0), (W, 0), (W, H), (0, H)], '#0b0a12')]
    eo = 0.05 if t < 6 else min(1, (t - 6) / 3)
    glow = 0 if t < 11 else min(1, (t - 11) / 5)
    sc = 4.6 + 0.12 * t * 0.1
    out += face(W / 2, 300, sc, f, glow, eo)
    if glow > 0.3:
        out += speed_radial(W / 2, 300, 30, 300, 700, '#ffe9a0', f, 3)
    if t in (11, 12): out.append(poly([(0, 0), (W, 0), (W, H), (0, H)], '#fff3c090'))
    return out

def shot3(f):   # 64-118 medium: both orbs charge
    t = f - 64; out = night_bg('#06070f', '#1b1830')
    power = min(1, max(0, (t - 28) / 24))
    out += floating_debris(f, 26, (0, 120, W, 540), 7, 1.6, (480, 300, 0.25 * power))
    a1 = back(t / 9)              # left hand rises (overshoot)
    a2 = back((t - 16) / 9)
    clap = ease((t - 46) / 6)
    sx, sy = shake(f, 1 + power * 6)
    lh = (lerp(180, 300, a1), lerp(620, 330, a1)); rh = (lerp(780, 660, a2), lerp(620, 330, a2))
    if clap > 0: lh = (lerp(lh[0], 455, clap), lerp(lh[1], 300, clap)); rh = (lerp(rh[0], 505, clap), lerp(rh[1], 300, clap))
    cx, cy = 480, 190
    out += torso(cx, cy, 0.95, f, 1 + power)
    out += face(cx, cy, 0.95, f, 0.6 + 0.4 * power, 1.0, 0)
    if t >= 2: out += arm(330, 330, lh[0], lh[1], 0.95, f, -1) + hand(lh[0], lh[1] - 4, 0.95, 1, -1)
    if t >= 18: out += arm(630, 330, rh[0], rh[1], 0.95, f, 1) + hand(rh[0], rh[1] - 4, 0.95, 1, 1)
    r1 = 34 * eout((t - 6) / 10) * (1 + 0.3 * power); r2 = 34 * eout((t - 22) / 10) * (1 + 0.3 * power)
    if r1 > 1 and t >= 6: out += pull_orb(lh[0], lh[1] - 70, r1, f, power)
    if r2 > 1 and t >= 22: out += push_orb(rh[0], rh[1] - 70, r2, f, power)
    if power > 0: out += speed_radial(480, 300, int(10 + 30 * power), 380, 800, '#ffffff', f, 2 + 2 * power)
    if clap > 0:   # smear arcs as hands swing in
        for h0, c in ((lh, GOLD), (rh, TEAL)):
            out.append(line([(h0[0] + (h0[0] - 480) * 0.6, h0[1] - 40), (h0[0], h0[1] - 70)], 26 * clap, c, 0.9, 0.0, 0.7))
    z = 1.0 + 0.1 * ease(t / 54) + 0.08 * clap
    return cam(out, z, sx, sy, 480, 300)

def impact(f):  # 118-124: collision impact frames
    k = f - 118; dark = k in (0, 2, 5)
    bg, fg = ('#08060c', '#fff8e6') if dark else ('#fff8e6', '#08060c')
    out = [poly([(0, 0), (W, 0), (W, H), (0, H)], bg)]
    rnd = random.Random(f)
    for i in range(34):
        a = rnd.uniform(0, 6.28); da = rnd.uniform(0.02, 0.08)
        out.append(poly([(480, 260), (480 + math.cos(a - da) * 900, 260 + math.sin(a - da) * 900), (480 + math.cos(a + da) * 900, 260 + math.sin(a + da) * 900)],
                        fg if k != 3 else (GOLD if i % 2 else TEAL)))
    sil = torso(480, 190, 1.05, f, 2) + face(480, 190, 1.05, f, 1, 1)
    sil = [(p[0], p[1], fg) if p[0] == 'poly' else ('line', p[1], p[2], bg) + p[4:] for p in sil]
    out += sil
    out.append(poly(circ(480, 230, 60 + 30 * k), fg if k != 3 else '#ffffff'))
    out.append(poly(circ(480, 230, 30 + 22 * k), bg if k != 3 else GOLD_H))
    sx, sy = shake(f, 14)
    return cam(out, 1.15 + 0.06 * k, sx, sy)

def shot5(f):   # 124-168 wide: beam + voxel collapse
    t = f - 124; out = night_bg('#0a0a18', '#3b2d50', True, 9)
    flash = max(0, 1 - t / 8)
    out += city(f, 0)
    out.append(poly([(0, 430), (W, 430), (W, H), (0, H)], '#100e1a'))
    fx = min(W + 200, beam_front(f + 0))
    if t >= 3:
        wob = math.sin(f * 1.3) * 4
        for wv, c in ((70, '#36e0d060'), (52, GOLD), (34, GOLD_H), (16, '#ffffff')):
            w = wv + wob * (wv / 70)
            out.append(poly([(150, BEAM_Y - w * 0.5), (fx, BEAM_Y - w * 0.5 - 6), (fx + 30, BEAM_Y), (fx, BEAM_Y + w * 0.5 + 6), (150, BEAM_Y + w * 0.5)], c))
        out += speed_radial(fx, BEAM_Y, 14, 30, 160, '#ffffff', f, 3)
        rnd = random.Random(f)
        for i in range(10):    # sparks peeling off the beam
            x = rnd.uniform(160, fx); y = BEAM_Y + rnd.choice((-1, 1)) * rnd.uniform(30, 60)
            out.append(line([(x, y), (x - rnd.uniform(30, 80), y + (y - BEAM_Y) * 0.3)], 3, GOLD_H, 0.0, 0.9))
    out += tiny(120, 430, 1.0, f, 1.0, 1.0)
    out.append(poly([(0, 431), (W, 431), (W, 436), (0, 436)], '#3d3858'))
    trench = min(W, fx)
    if t >= 4: out.append(poly([(150, 430), (trench, 430), (trench, 440), (150, 446)], '#ffb04a'))
    if flash > 0: out.append(poly([(0, 0), (W, 0), (W, H), (0, H)], '#fff4d8' + format(int(200 * flash), '02x')))
    sx, sy = shake(f, 10 * max(0.25, 1 - t / 40))
    return cam(out, 1.0 + 0.04 * ease(t / 44), sx, sy, 300, 330)

def shot6(f):   # 168-210 aftermath, medium; cubes rain, glow fades, scarf settles
    t = f - 168; out = night_bg('#06070f', '#24183a')
    rnd = random.Random(11)
    for i in range(22):
        x0 = rnd.uniform(0, W); sp = rnd.uniform(5, 10); y = -40 + ((t * sp + rnd.uniform(0, 600)) % 640)
        out += cube(x0, y, rnd.uniform(5, 12), t * 0.1 + i, '#d9d3e6', '#8f88a8', '#4b4566', 1.2)
    glow = max(0, 1 - t / 30)
    wind = max(0.3, 1.6 - t / 25)
    out += torso(480, 190, 0.95, f, wind)
    out += face(480, 190, 0.95, f, glow, 1.0 if not (24 <= t <= 26) else 0.15, look=-1 * ease((t - 8) / 10))
    out.append(poly([(0, 470), (W, 470), (W, H), (0, H)], '#ffb04a30'))
    return cam(out, 1.08 - 0.06 * ease(t / 42), 0, 0)

def frame(f):
    if f < 40: return shot1(f)
    if f < 64: return shot2(f)
    if f < 118: return shot3(f)
    if f < 124: return impact(f)
    if f < 168: return shot5(f)
    return shot6(f)

def clip(prims):   # drop prims entirely outside the canvas (Krita refuses them)
    out = []
    for p in prims:
        xs = [x for x, y in p[1]]; ys = [y for x, y in p[1]]
        if max(xs) < -5 or min(xs) > W + 5 or max(ys) < -5 or min(ys) > H + 5: continue
        out.append(p)
    return out

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'preview':
        from PIL import Image, ImageDraw
        fr = [int(a) for a in sys.argv[3].split(',')]
        tiles = [render_pil(clip(frame(f))).resize((480, 270)) for f in fr]
        cols = 4; rows = (len(tiles) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * 480, rows * 270))
        for i, tl in enumerate(tiles):
            sheet.paste(tl, ((i % cols) * 480, (i // cols) * 270)); ImageDraw.Draw(sheet).text(((i % cols) * 480 + 4, (i // cols) * 270 + 2), str(fr[i]), fill='yellow')
        sheet.save(sys.argv[2])
    elif mode == 'krita':
        ops = [{'tool': 'document_new', 'args': {'width': W, 'height': H, 'background': '#000000', 'name': 'Collapse'}},
               {'tool': 'animation_set', 'args': {'fps': 24, 'start': 0, 'end': N - 1}},
               {'tool': 'create_layer', 'args': {'name': 'Scene'}}]
        for f in range(N):
            ops += [{'tool': 'animation_set', 'args': {'frame': f}}, {'tool': 'animation_set', 'args': {'frame': f}},
                    {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Scene'}}] + krita_ops(f, clip(frame(f)))
        n = 0
        for i in range(0, len(ops), 190):
            json.dump({'operations': ops[i:i + 190]}, open(rf'C:\Users\Eriol\KritaMCP\sc_ops_{n}.json', 'w')); n += 1
        print(len(ops), 'ops', n, 'chunks')
