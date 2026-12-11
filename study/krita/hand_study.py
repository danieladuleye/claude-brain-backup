# open-hand study using the tutorial sheets' METHOD (blue construction -> clean contour):
#  1. palm = slightly tapered box, about as tall as the middle finger is long
#  2. knuckles sit on an ARC (middle highest), fingertips on a second, flatter arc
#  3. each finger = 3 segments shrinking ~ 1 : 0.7 : 0.55, joint lines curve across like rings
#  4. thumb comes from low on the palm (the wrist corner), 2 visible segments, fat base pad
#  5. contour: edges pinch slightly at joints, pads bulge, tips rounded; few interior lines
import json, math
ops = []
def S(pts, size=3.0, col='#1e1b22', op=0.95, layer='Line'):
    ops.append({'tool': 'brush_stroke', 'args': {'layer': layer, 'preset': 'c) Pencil-2', 'points': [[round(x, 1), round(y, 1)] for x, y in pts],
                                                  'size': size, 'color': col, 'opacity': op, 'smooth': True}})
def B(pts, size=2.2): S(pts, size, '#3a5bd9', 0.75, 'Construct')
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def norm(v): l = math.hypot(*v) or 1; return (v[0] / l, v[1] / l)

# skeleton: knuckle arc and finger directions
knuck = {'i': (238, 372), 'm': (290, 360), 'r': (340, 368), 'p': (384, 392)}
ang = {'i': -100, 'm': -91, 'r': -82, 'p': -70}
length = {'i': 172, 'm': 192, 'r': 178, 'p': 136}
width = {'i': 36, 'm': 37, 'r': 34, 'p': 29}
fingers = {}
for k in 'imrp':
    a = math.radians(ang[k]); d = (math.cos(a), math.sin(a)); L = length[k]
    j = [knuck[k]]; acc = 0
    for f in (0.44, 0.31, 0.25):
        acc += f; j.append((knuck[k][0] + d[0] * L * acc, knuck[k][1] + d[1] * L * acc))
    fingers[k] = (j, d)
wrist_l, wrist_r = (232, 600), (360, 600)

# ---- construction (blue)
B([(206, 380), (242, 352), (290, 340), (342, 348), (402, 380)])          # knuckle arc
B([(206, 380), (220, 560), (232, 600)]); B([(402, 380), (380, 560), (360, 600)])   # palm box sides
B([(232, 600), (360, 600)])
for k in 'imrp':
    j, d = fingers[k]; B(j, 1.6)
    n = (-d[1], d[0])
    for p in j[1:]:
        w = width[k] * 0.55
        B([(p[0] - n[0] * w, p[1] - n[1] * w), (p[0] + d[0] * 4, p[1] + d[1] * 4), (p[0] + n[0] * w, p[1] + n[1] * w)], 1.4)
thumb = [(240, 540), (190, 478), (150, 432), (122, 396)]
B(thumb, 1.6)
B([(200, 470), (178, 498), (236, 560)], 1.4)

# ---- contour (pencil)
def finger_outline(k):
    j, d = fingers[k]; n = (-d[1], d[0]); w0 = width[k] / 2
    left, right = [], []
    for i, p in enumerate(j):
        u = i / 3; w = w0 * (1 - 0.22 * u)
        pinch = 0.92 if i in (1, 2) else 1.0
        left.append((p[0] + n[0] * w * pinch, p[1] + n[1] * w * pinch)); right.append((p[0] - n[0] * w * pinch, p[1] - n[1] * w * pinch))
        if i < 3:   # pad bulge midway along each segment
            q = ((p[0] + j[i + 1][0]) / 2, (p[1] + j[i + 1][1]) / 2); wb = w * 1.06
            left.append((q[0] + n[0] * wb, q[1] + n[1] * wb)); right.append((q[0] - n[0] * wb * 1.03, q[1] - n[1] * wb * 1.03))
    tip = j[-1]; wt = w0 * 0.78
    cap = [(tip[0] + n[0] * wt * math.cos(t) + d[0] * wt * 1.1 * math.sin(t), tip[1] + n[1] * wt * math.cos(t) + d[1] * wt * 1.1 * math.sin(t))
           for t in [i * math.pi / 8 for i in range(9)]]
    return left, cap, right
outs = {k: finger_outline(k) for k in 'imrp'}
for k in 'imrp':
    l, cap, r = outs[k]
    S(l[1:] + cap + r[::-1][:-1], 3.0)
    j, d = fingers[k]; n = (-d[1], d[0]); w = width[k] * 0.42
    for p in j[1:3]:   # joint creases: little curved rings across the palm side
        S([(p[0] - n[0] * w, p[1] - n[1] * w), (p[0] + d[0] * 3, p[1] + d[1] * 3), (p[0] + n[0] * w, p[1] + n[1] * w)], 1.8, '#3b3640', 0.8)
# webbing between fingers (short U curves joining neighbours' bases)
for a, b in (('i', 'm'), ('m', 'r'), ('r', 'p')):
    pa = outs[a][2][1]; pb = outs[b][0][1]
    mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2 + 10)
    S([pa, mid, pb], 2.8)
# palm edges: pinky side bulges (hypothenar), index side runs into the thumb web
pk = outs['p'][2][1]
S([pk, (404, 440), (402, 500), (386, 560), (362, 604)], 3.0)
ix = outs['i'][0][1]
S([ix, (214, 410), (206, 440)], 3.0)                       # index side down to the web
# thumb: fat pad from the wrist corner, two segments, rounded tip, nail hint
tn = []
for i, p in enumerate(thumb):
    tn.append(p)
def offset(path, w, side):
    out = []
    for i, p in enumerate(path):
        a, b = path[max(0, i - 1)], path[min(len(path) - 1, i + 1)]
        d = norm(sub(b, a)); n = (-d[1] * side, d[0] * side); ww = w[i]
        out.append((p[0] + n[0] * ww, p[1] + n[1] * ww))
    return out
tw = [30, 24, 20, 16]
tl = offset(thumb, tw, 1); tr = offset(thumb, tw, -1)
d = norm(sub(thumb[-1], thumb[-2])); n = (-d[1], d[0]); tip = thumb[-1]
cap = [(tip[0] + n[0] * 16 * math.cos(t) + d[0] * 18 * math.sin(t), tip[1] + n[1] * 16 * math.cos(t) + d[1] * 18 * math.sin(t)) for t in [i * math.pi / 8 for i in range(9)]]
S([(206, 440)] + tl[1:] + cap + tr[::-1][:-1] + [(246, 570), (232, 604)], 3.2)
S([(190, 478), (176, 470)], 1.8, '#3b3640', 0.8)          # thumb joint crease
# palm lines (just three, light)
S([(214, 452), (262, 436), (318, 430), (366, 440)], 1.8, '#4a4450', 0.75)
S([(220, 476), (262, 478), (300, 500), (330, 540)], 1.6, '#4a4450', 0.7)
S([(250, 560), (286, 520), (318, 470)], 1.5, '#4a4450', 0.6)
# wrist
S([(232, 604), (230, 680)], 3.0); S([(362, 604), (366, 680)], 3.0)
S([(250, 620), (300, 626), (346, 618)], 1.5, '#4a4450', 0.6)

json.dump({'operations': [{'tool': 'document_new', 'args': {'width': 600, 'height': 720, 'background': '#f4f1ea', 'name': 'HandStudy'}},
                          {'tool': 'create_layer', 'args': {'name': 'Construct'}}, {'tool': 'create_layer', 'args': {'name': 'Line'}}]
          + ops + [{'tool': 'canvas_snapshot', 'args': {}}]}, open(r'C:\Users\Eriol\KritaMCP\hand_ops.json', 'w'))
print(len(ops))
