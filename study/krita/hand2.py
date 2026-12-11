# open hand v2 (back of hand, thumb left) -- fixes from comparing hand_study1 with the construction sheet:
#  * fingers sit SIDE BY SIDE with no gaps: base width = knuckle spacing, webs are tight U's just below the knuckle line
#  * index outer edge and pinky outer edge run continuously into the palm sides (one silhouette, not parts)
#  * thumb root is broad and starts low near the wrist, angled out ~40 degrees, its inner edge meets the index side high up
#  * pinky-side palm edge is a gentle curve, not a bulge
#  * line weight: thicker on the shadow (right/under) side and at overlaps, thin and broken on the lit side, tapered ends
#  * a few short knuckle wrinkles + tendon hints, no palm lines (back of hand)
import json, math
def cr(pts, n=6):   # catmull-rom through the points
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append([0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)])
    out.append(list(pts[-1])); return out
strokes = []
def ink(pts, w, p0=0.6, p1=1.0, ts=0.25, te=0.35, col='#1c1a20', n=6):
    c = cr(pts, n); m = len(c) - 1 or 1
    strokes.append({'points': [[x, y, p0 + (p1 - p0) * math.sin(math.pi * i / m) ** 0.7] for i, (x, y) in enumerate(c)],
                    'width': w, 'color': col, 'taper_start': ts, 'taper_end': te})
def light(pts, w=2.0, col='#55505c'): ink(pts, w, 0.4, 0.9, 0.4, 0.4, col)

# finger frames: base centre on the knuckle line, direction, length, width (sum of widths = knuckle span)
F = {'i': ((246, 360), -99, 150, 40), 'm': ((286, 352), -91, 172, 41), 'r': ((326, 358), -82, 158, 39), 'p': ((362, 378), -68, 122, 33)}
def edges(k):
    (bx, by), a, L, w = F[k]; a = math.radians(a); d = (math.cos(a), math.sin(a)); n = (-d[1], d[0])
    def at(u, side, wf):
        cx, cy = bx + d[0] * L * u, by + d[1] * L * u; ww = w / 2 * wf
        return (cx + n[0] * side * ww, cy + n[1] * side * ww)
    prof = [(0.0, 1.0), (0.22, 1.02), (0.44, 0.93), (0.6, 0.95), (0.75, 0.86), (0.9, 0.84)]   # pinch at joints, swell at pads
    left = [at(u, -1, f) for u, f in prof]; right = [at(u, 1, f) for u, f in prof]
    tx, ty = bx + d[0] * L, by + d[1] * L; r = w / 2 * 0.84
    tip = [(tx + n[0] * r * math.cos(t) * -1 + d[0] * r * 0.9 * math.sin(t), ty + n[1] * r * math.cos(t) * -1 + d[1] * r * 0.9 * math.sin(t)) for t in (0.35, 0.8, 1.2, 1.57, 1.95, 2.35, 2.8)]
    return left, tip, right, (bx, by), d, n, w, L

E = {k: edges(k) for k in 'imrp'}
# each finger: left edge up (lighter), tip, right edge down (heavier); webs tie neighbours together below the knuckle line
for k in 'imrp':
    left, tip, right, b, d, n, w, L = E[k]
    ink((left if k == 'i' else left[1:]) + tip[:3], 3.0, 0.45, 0.8, 0.3 if k != 'i' else 0.0, 0.1)
    ink(tip[2:] + right[::-1][:-1], 3.6, 0.8, 1.0, 0.05, 0.3)
for a, b in (('i', 'm'), ('m', 'r'), ('r', 'p')):
    pa = E[a][2][1]; pb = E[b][0][1]
    ink([pa, ((pa[0] + pb[0]) / 2, max(pa[1], pb[1]) + 9), pb], 3.4, 0.7, 1.0, 0.2, 0.2)
# index outer edge flows down the palm into the thumb web
ia = E['i'][0][0]
ink([ia, (224, 392), (218, 430)], 3.2, 0.8, 0.9, 0.0, 0.5)
# thumb: broad root low by the wrist, two segments, nail hint
ink([(236, 600), (214, 556), (188, 506), (160, 464), (136, 428), (122, 400)], 3.4, 0.7, 1.0, 0.3, 0.05)   # outer edge
ink([(122, 400), (112, 380), (120, 364), (138, 364), (150, 380)], 3.2, 0.8, 0.9, 0.05, 0.05)                          # tip
ink([(150, 380), (168, 404), (186, 428), (204, 442), (218, 432)], 3.0, 0.5, 0.85, 0.05, 0.4)             # inner edge into web
light([(186, 470), (176, 462)]); light([(132, 398), (140, 388), (148, 396)], 1.6)                        # joint crease, nail
light([(214, 552), (232, 520), (240, 492)], 1.8)                                                          # thenar muscle line
# pinky-side palm edge: gentle convex curve down to the wrist
pb_ = E['p'][2][1]
ink([pb_, (384, 420), (392, 470), (388, 530), (372, 590)], 3.8, 0.7, 1.0, 0.1, 0.3)
# wrist
ink([(236, 600), (238, 650), (236, 700)], 3.2, 0.7, 0.9, 0.2, 0.4)
ink([(372, 590), (370, 650), (374, 700)], 3.6, 0.8, 1.0, 0.2, 0.4)
light([(300, 610), (318, 616)], 1.6)
# back-of-hand details: knuckle wrinkles (short arcs) on the middle joints, tendon hints fanning to the knuckles
for k in 'imrp':
    left, tip, right, (bx, by), d, n, w, L = E[k]
    for u, s in ((0.44, 0.32), (0.75, 0.25)):
        cx, cy = bx + d[0] * L * u, by + d[1] * L * u
        light([(cx - n[0] * w * s, cy - n[1] * w * s), (cx + d[0] * 3, cy + d[1] * 3), (cx + n[0] * w * s, cy + n[1] * w * s)], 1.6)
    light([(bx - 6 * d[0], by + 18), (bx + d[0] * 2, by + 4)], 1.8)                                  # knuckle bump
    light([(300 + (bx - 300) * 0.35, 520), (bx, by + 30)], 1.3, '#8a8492')                           # tendon
json.dump({'operations': [{'tool': 'document_new', 'args': {'width': 600, 'height': 720, 'background': '#f6f3ec', 'name': 'Hand2'}},
                          {'tool': 'create_layer', 'args': {'name': 'Line'}},
                          {'tool': 'ink_stroke', 'args': {'layer': 'Line', 'strokes': strokes, 'smoothing': 2}},
                          {'tool': 'canvas_snapshot', 'args': {}}]}, open(r'C:\Users\Eriol\KritaMCP\hand2_ops.json', 'w'))
print(len(strokes))
