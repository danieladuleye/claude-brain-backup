# scene: an explosion goes off to his right and blasts the stickman backwards.
# FX rules from the 2D-FX study: tiny bright anticipation point -> 1-2 high-contrast impact frames -> big flat fireball
# (3 tones, hard edges) -> shockwave ring -> debris chunks -> smoke that breaks into chunks and drifts off (no fades).
# camera shake on the hit, decaying. the stickman: flinch -> whipped back -> tumbling flight with limbs trailing toward
# the blast -> hits the floor, bounces, slides -> lies dazed and lifts his head.
import json, math, sys, random
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
import stickman2 as S

W, H, G, FPS = 800, 480, 430, 24
BX, BY = 560, 420           # blast origin (on the floor, to his right)
P = S.P

K = [
    (0,  P(330, 310, 0, 0, 0, 4, 0, 4, 8, 14, -6, 12)),
    (9,  P(331, 311, 2, 4, 0, 4, 0, 4, 10, 16, -4, 14)),
    (12, P(326, 318, -8, -12, 0, 0, 0, 0, 60, 120, 56, 116)),          # sees the spark: flinch, arms come up
    (14, P(322, 318, -10, -14, 0, 0, 0, 0, 70, 130, 66, 126)),
    (16, P(300, 296, -42, -30, 22, 18, 30, 24, 105, 40, 112, 44)),     # HIT: whipped back, arms + legs trail toward the blast
    (20, P(256, 240, -88, -24, 52, 40, 60, 46, 118, 30, 126, 34)),     # airborne, rotating backwards
    (25, P(206, 212, -150, -18, 76, 60, 84, 70, 130, 50, 140, 40)),    # top of the arc, tumbling
    (30, P(166, 238, -215, -10, 66, 80, 74, 64, 150, 70, 120, 40)),
    (34, P(140, 300, -262, 6, 40, 50, 52, 40, 168, 30, 100, 30)),
    (37, P(126, 410, -275, 10, 30, 40, 40, 30, 180, 20, 90, 30)),      # slams into the floor on his back
    (40, P(112, 384, -282, -6, 40, 80, 34, 70, 150, 40, 170, 40)),     # bounce: legs flop up
    (44, P(98, 416, -270, 4, 4, 46, 8, 40, 175, 25, 190, 26)),         # second contact (limbs lie ALONG the floor, never through it)
    (52, P(80, 418, -270, 0, 2, 30, 6, 26, 178, 16, 186, 20)),         # slide to a stop
    (64, P(78, 418, -270, 0, 2, 30, 6, 26, 178, 16, 186, 20)),         # lying still
    (72, P(80, 416, -258, 26, 10, 44, 12, 40, 170, 30, 184, 30)),      # dazed: lifts his head
    (80, P(80, 416, -262, 18, 10, 44, 12, 40, 172, 28, 184, 28)),
    (88, P(80, 418, -268, 8, 4, 34, 8, 30, 176, 20, 186, 22)),         # flops back down
    (96, P(80, 418, -270, 2, 2, 30, 6, 26, 178, 16, 186, 20)),
]
FEET = {'n': [(0, 342, 0), (14, 342, 0), (15, 342, 1), (96, 342, 1)],
        'f': [(0, 318, 0), (14, 318, 0), (15, 318, 1), (96, 318, 1)]}
# keep him fully on screen once he lands: shift the end of the arc right
K = [(f, dict(p, hx=p['hx'] + (70 if f >= 34 else 30 if f >= 30 else 0))) for f, p in K]
S.K, S.FEET = K, FEET

def pose(f):
    """S.pose but airborne purely from the FEET flags (stickman2 had flip-specific frame ranges hardcoded)"""
    s = S.sample(f); hx, hy, t = s['hx'], s['hy'], s['t']
    ux, uy = S.d(180 - t); sx, sy = hx + ux * S.TORSO, hy + uy * S.TORSO
    nx, ny = sx + ux * S.NECK, sy + uy * S.NECK
    hdx, hdy = S.d(180 - t - s['head']); head = (nx + hdx * S.HEAD, ny + hdy * S.HEAD)
    def leg(hip, knee, side):
        fx, fy, air = S.foot(side, f)
        if not air and f < 15: return S.ik(hx, hy, fx, fy)
        g1 = hip - t; k = (hx + S.d(g1)[0] * S.TH, hy + S.d(g1)[1] * S.TH)
        g2 = g1 - max(0.0, knee); return k, (k[0] + S.d(g2)[0] * S.SH, k[1] + S.d(g2)[1] * S.SH)
    def arm(sh, el):
        g1 = sh - t; e = (sx + S.d(g1)[0] * S.UA, sy + S.d(g1)[1] * S.UA)
        g2 = g1 + max(4.0, el); return e, (e[0] + S.d(g2)[0] * S.FA, e[1] + S.d(g2)[1] * S.FA)
    return dict(hip=(hx, hy), sh=(sx, sy), neck=(nx, ny), head=head,
                leg_n=leg(s['nh'], s['nk'], 'n'), leg_f=leg(s['fh'], s['fk'], 'f'),
                arm_n=arm(s['ns'], s['ne']), arm_f=arm(s['fs'], s['fe']))

def shake(f):
    if 14 <= f <= 26:
        a = 14 * (1 - (f - 14) / 12) ** 2
        return a * math.sin(f * 2.3), a * math.cos(f * 3.1)
    return 0.0, 0.0

def blob(cx, cy, r, n, seed, wobble=0.25):
    rnd = random.Random(seed); pts = []
    for i in range(n):
        a = 2 * math.pi * i / n; rr = r * (1 + wobble * (rnd.random() - 0.5) * 2)
        pts.append([cx + math.cos(a) * rr, cy + math.sin(a) * rr * 0.85])
    return pts

def fx(f):
    out = []
    if f == 12 or f == 13:      # anticipation: a tiny bright point that swells
        r = 6 if f == 12 else 14
        out.append({'type': 'ellipse', 'cx': BX, 'cy': BY - 8, 'rx': r, 'ry': r, 'fill': '#fff6c8'})
    if f == 14:                 # impact frame: whole screen flashes, inverted
        out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': '#16121e'})
        out.append({'type': 'polygon', 'points': blob(BX, BY - 70, 150, 14, 3, 0.45), 'fill': '#fff8e8'})
    if f == 15:
        out.append({'type': 'rect', 'x': 0, 'y': 0, 'width': W, 'height': H, 'fill': '#fff3d0'})
    if 20 <= f <= 92:           # smoke: grey blobs rise, split and shrink away in chunks
        u = (f - 20) / 72
        for k in range(6):
            ang = -math.pi / 2 + (k - 2.5) * 0.45
            dist = 40 + 160 * (1 - (1 - u) ** 2)
            cx = BX + math.cos(ang) * dist * 0.9; cy = BY - 90 + math.sin(ang) * dist * 0.7 - 60 * u
            r = (52 - k * 3) * (1 - u) ** 0.8
            if r > 4:
                out.append({'type': 'polygon', 'points': blob(cx, cy, r, 10, k * 13 + f // 3, 0.28), 'fill': '#5a5560' if k % 2 else '#78727d'})
    if 15 <= f <= 30:           # fireball: grows fast then breaks apart, 3 flat tones
        u = (f - 15) / 15; r = 60 + 110 * (1 - (1 - u) ** 3); cy = BY - 40 - 70 * u
        if f <= 24:
            out.append({'type': 'polygon', 'points': blob(BX, cy, r, 16, f, 0.22), 'fill': '#e8452c'})
            out.append({'type': 'polygon', 'points': blob(BX + 6, cy + 8, r * 0.72, 14, f + 50, 0.22), 'fill': '#ff9a2e'})
            out.append({'type': 'polygon', 'points': blob(BX + 10, cy + 14, r * 0.42, 12, f + 99, 0.25), 'fill': '#fff0a0'})
        else:                   # breaking up into separate chunks
            for k, (dx, dy) in enumerate(((-70, -30), (40, -60), (80, 10), (-20, 30))):
                out.append({'type': 'polygon', 'points': blob(BX + dx * (1 + u), cy + dy * (1 + u), r * 0.35 * (1.6 - u), 9, f * 7 + k, 0.3), 'fill': '#e8452c'})
                out.append({'type': 'polygon', 'points': blob(BX + dx * (1 + u) + 5, cy + dy * (1 + u) + 6, r * 0.2 * (1.6 - u), 8, f * 11 + k, 0.3), 'fill': '#ff9a2e'})
    if 15 <= f <= 22:           # shockwave ring along the floor
        u = (f - 15) / 7; rx = 40 + 380 * u
        out.append({'type': 'ellipse', 'cx': BX, 'cy': BY + 6, 'rx': rx, 'ry': rx * 0.12, 'stroke': '#fff6d8', 'stroke_width': max(2, int(10 * (1 - u))), 'opacity': 1 - u * 0.8})
    if 15 <= f <= 40:           # debris: hard little chunks on ballistic arcs
        rnd = random.Random(7)
        for k in range(10):
            vx = rnd.uniform(-9, 9); vy = rnd.uniform(-15, -7); t = f - 15
            x = BX + vx * t; y = BY - 20 + vy * t + 0.55 * t * t
            if y < G:
                s = rnd.uniform(5, 10)
                out.append({'type': 'polygon', 'points': [[x, y - s], [x + s, y], [x, y + s * 0.7], [x - s * 0.8, y]], 'fill': '#3b3530'})
    return out

def stick_shapes(p, dx, dy, f):
    out = []
    for sh in S.shapes(p):
        sh = json.loads(json.dumps(sh))
        if 'points' in sh: sh['points'] = [[x + dx, y + dy] for x, y in sh['points']]
        if 'cx' in sh: sh['cx'] += dx; sh['cy'] += dy
        out.append(sh)
    if 16 <= f <= 24:           # speed lines behind him while he's thrown
        hx, hy = p['hip']
        for k, oy in enumerate((-60, -20, 25)):
            out.append({'type': 'line', 'x1': hx + 40 + dx, 'y1': hy + oy + dy, 'x2': hx + 130 + dx, 'y2': hy + oy + 6 + dy, 'color': '#1d1d24', 'stroke_width': 3, 'opacity': 0.55})
    if f == 14:                 # on the impact frame he's a pale silhouette against the dark flash
        for sh in out:
            if sh.get('color') in ('#1d1d24', '#8a8a96'): sh['color'] = '#fff8e8'
            if sh.get('stroke') == '#1d1d24': sh['stroke'] = '#fff8e8'; sh['fill'] = '#16121e'
    return out

def frame_shapes(f):
    dx, dy = shake(f)
    ground = [{'type': 'line', 'x1': 0, 'y1': G + 1 + dy, 'x2': W, 'y2': G + 1 + dy, 'color': '#5a4a3a', 'stroke_width': 3}]
    if f >= 15:   # scorch mark where the blast went off
        ground.append({'type': 'ellipse', 'cx': BX + dx, 'cy': G + 3 + dy, 'rx': 70, 'ry': 9, 'fill': '#2a2222', 'opacity': 0.55})
    fxs = fx(f)
    bg = [s for s in fxs if s['type'] == 'rect']; rest = [s for s in fxs if s['type'] != 'rect']
    for s in rest:
        if 'points' in s: s['points'] = [[x + dx, y + dy] for x, y in s['points']]
        if 'cx' in s: s['cx'] += dx; s['cy'] += dy
        if 'x1' in s: s['x1'] += dx; s['x2'] += dx; s['y1'] += dy; s['y2'] += dy
    return bg + ground + rest + stick_shapes(pose(f), dx, dy, f)

if __name__ == '__main__':
    N = K[-1][0] + 1
    ops = [{'tool': 'document_new', 'args': {'width': W, 'height': H, 'background': '#f4efe6', 'name': 'StickmanBlast'}},
           {'tool': 'animation_set', 'args': {'fps': FPS, 'start': 0, 'end': N - 1}},
           {'tool': 'create_layer', 'args': {'name': 'Scene'}}]
    for f in range(N):
        ops += [{'tool': 'animation_set', 'args': {'frame': f}}, {'tool': 'animation_set', 'args': {'frame': f}},   # twice: Krita lags on the first switch
                {'tool': 'keyframe', 'args': {'frame': f, 'kind': 'blank', 'layer': 'Scene'}},
                {'tool': 'draw_shapes', 'args': {'layer': 'Scene', 'shapes': frame_shapes(f)}}]
    for i in range(0, len(ops), 198):
        json.dump({'operations': ops[i:i + 198]}, open(rf'C:\Users\Eriol\KritaMCP\blast_ops_{i // 198}.json', 'w'))
    print(N, 'frames', len(ops), 'ops', (len(ops) + 197) // 198, 'chunks')
