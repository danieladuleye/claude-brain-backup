# one pencil keyframe, loose line-only style (studied, not traced, from the energy-blast test):
# double/triple searching lines, construction kept light, final lines darker. Original character.
import json, math, random
R = random.Random(5)
def jit(pts, a): return [[x + R.uniform(-a, a), y + R.uniform(-a, a)] for x, y in pts]
def arc(cx, cy, rx, ry, a0, a1, n=10): return [[cx + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * rx, cy + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * ry] for i in range(n + 1)]
ops = []
DX = -150
def S(pts, size=3.0, col='#2a2630', op=0.9, passes=2, j=1.4, preset='c) Pencil-2'):
    pts = [[x + DX, y] for x, y in pts]
    for k in range(passes):
        ops.append({'tool': 'brush_stroke', 'args': {'layer': 'Sketch', 'preset': preset, 'points': jit(pts, j * (k + 1)), 'size': size, 'color': col, 'opacity': op * (1 if k == 0 else 0.55)}})
# light construction
S(arc(470, 190, 62, 74, 0, 360, 24), 2, '#8a8494', 0.5, 1, 1)
S([[470, 112], [474, 270]], 1.6, '#8a8494', 0.5, 1, 0.5)
S([[412, 188], [530, 192]], 1.6, '#8a8494', 0.5, 1, 0.5)
# face outline: cheek to chin to jaw
S([[410, 170], [413, 210], [424, 238], [446, 258], [470, 266], [494, 256], [514, 236], [526, 208], [530, 172]], 3.4)
S([[530, 180], [540, 176], [542, 198], [530, 206]], 2.6)                          # ear
# eyes: heavy upper lid, iris, lower lash
for ex, fl in ((446, -1), (500, 1)):
    S([[ex - 20 * -fl if False else ex - 20, 196 + (4 if fl < 0 else 0)], [ex - 8, 186], [ex + 8, 185], [ex + 20, 191 + (4 if fl > 0 else 0)]], 4.2, '#1b1820', 1, 2, 0.8)
    S(arc(ex, 199, 8, 10, 200, 520, 12), 2.4, '#1b1820', 0.95, 1, 0.5)
    S(arc(ex, 199, 3.5, 4.5, 0, 360, 8), 3, '#1b1820', 1, 1, 0.3)
    S([[ex - 13, 210], [ex + 12, 210]], 1.8, '#2a2630', 0.8, 1, 0.6)
    S([[ex - 20, 172 - (2 if fl > 0 else 0)], [ex, 166], [ex + 20, 170]], 3.2, '#1b1820', 0.95, 2, 0.8)   # brows, slight frown
S([[474, 214], [478, 228], [472, 231]], 2.2, '#3a3440', 0.8, 1, 0.5)               # nose
S([[460, 246], [472, 247], [484, 244]], 2.4, '#2a2630', 0.9, 1, 0.5)               # mouth
# hair: messy spikes swept right, loose overlapping strokes
for i in range(12):
    a = 200 + i * 13; r0, r1 = 70, 104 + R.uniform(-8, 14)
    bx, by = 472 + math.cos(math.radians(a)) * r0, 180 + math.sin(math.radians(a)) * r0 * 1.05
    tx, ty = 482 + math.cos(math.radians(a + 8)) * r1 + 14, 176 + math.sin(math.radians(a + 8)) * r1
    nx, ny = 472 + math.cos(math.radians(a + 13)) * r0, 180 + math.sin(math.radians(a + 13)) * r0 * 1.05
    S([[bx, by], [tx, ty], [nx, ny]], 3.4, '#1b1820', 0.95, 2, 1.2)
for x0, L, b in ((420, 66, -8), (444, 78, -2), (470, 84, 6), (496, 72, 12), (520, 58, 16)):   # bangs
    S([[x0 - 10, 128], [x0 + b * 0.4, 128 + L * 0.5], [x0 + b, 128 + L]], 3.2, '#1b1820', 0.95, 2, 1)
    S([[x0 + 10, 126], [x0 + b * 0.6 + 4, 128 + L * 0.55], [x0 + b, 128 + L]], 2.6, '#1b1820', 0.85, 1, 1)
# neck, collar, scarf, shoulders
S([[450, 258], [446, 300]], 3.2); S([[494, 256], [498, 298]], 3.2)
S([[420, 300], [470, 292], [530, 300], [536, 326], [470, 336], [410, 326], [420, 300]], 3.6)     # scarf wrap
S([[530, 312], [600, 290], [680, 300], [760, 272], [800, 282]], 3.2); S([[536, 326], [610, 316], [690, 322], [770, 298], [800, 282]], 3.2)   # tail
S([[410, 326], [330, 350], [270, 400], [248, 540]], 3.8); S([[536, 326], [620, 352], [680, 410], [700, 540]], 3.8)   # coat shoulders
S([[440, 336], [462, 420], [470, 540]], 3); S([[504, 336], [484, 420], [476, 540]], 3)          # lapels
S([[300, 420], [320, 540]], 2.2, '#3a3440', 0.7, 1); S([[640, 430], [622, 540]], 2.2, '#3a3440', 0.7, 1)   # folds
# foreshortened open hand pushed at the camera (study: hand drawn ~2x head size, palm as a tilted plane,
# fingers as tapering tubes with knuckle bumps, thumb crossing in front, very few interior lines)
DX = 0
def finger(bx, by, tx, ty, w0, w1, bend):
    L = math.hypot(tx - bx, ty - by); ux, uy = (tx - bx) / L, (ty - by) / L; nx, ny = -uy, ux
    left, right = [], []
    for i in range(7):
        u = i / 6; w = w0 + (w1 - w0) * u; b = math.sin(u * math.pi) * bend
        cx, cy = bx + (tx - bx) * u + nx * b, by + (ty - by) * u + ny * b
        knuck = 2.5 if i in (2, 4) else 0
        left.append([cx + nx * (w / 2 + knuck), cy + ny * (w / 2 + knuck)]); right.append([cx - nx * (w / 2 + knuck * 0.4), cy - ny * (w / 2 + knuck * 0.4)])
    tip = [[tx + ux * w1 * 0.45 + nx * w1 * 0.5 * math.cos(a), ty + uy * w1 * 0.45 + ny * w1 * 0.5 * math.cos(a) + 0] for a in [k * math.pi / 6 for k in range(7)]]
    tip = [[tx + nx * (w1 / 2) * math.cos(a) + ux * (w1 / 2) * math.sin(a), ty + ny * (w1 / 2) * math.cos(a) + uy * (w1 / 2) * math.sin(a)] for a in [k * math.pi / 6 for k in range(7)]]
    S(left + tip + right[::-1], 3.4, '#1b1820', 0.95, 2, 0.9)
    for u in (0.36, 0.66):   # joint creases
        cx, cy = bx + (tx - bx) * u, by + (ty - by) * u
        S([[cx - nx * w0 * 0.3, cy - ny * w0 * 0.3], [cx + nx * w0 * 0.25, cy + ny * w0 * 0.25]], 1.8, '#3a3440', 0.7, 1, 0.4)
# sleeve coming from the near shoulder, big because it is close to camera
S([[470, 540], [560, 470], [600, 452]], 4.2); S([[760, 540], [720, 488], [700, 470]], 4.2)
S([[590, 470], [650, 444], [712, 466], [700, 492], [640, 500], [596, 492], [590, 470]], 3.6)   # cuff
# palm plane
S([[606, 456], [584, 380], [588, 318]], 3.6); S([[700, 462], [726, 392], [736, 330]], 3.6)
S([[600, 410], [642, 388], [690, 400]], 1.8, '#3a3440', 0.7, 1, 0.5)                          # palm crease
S([[640, 440], [652, 404]], 1.6, '#3a3440', 0.6, 1, 0.4)
finger(600, 318, 556, 158, 36, 25, -6)     # index
finger(640, 304, 630, 110, 38, 26, -3)     # middle
finger(680, 308, 702, 128, 36, 25, 4)      # ring
finger(718, 326, 778, 196, 30, 21, 8)      # pinky
finger(596, 432, 508, 352, 40, 28, 10)     # thumb, crossing out to the side
json.dump({'operations': [{'tool': 'document_new', 'args': {'width': 960, 'height': 540, 'background': '#c9c9c4', 'name': 'Sketch2'}},
                          {'tool': 'create_layer', 'args': {'name': 'Sketch'}}] + ops + [{'tool': 'canvas_snapshot', 'args': {}}]},
          open(r'C:\Users\Eriol\KritaMCP\sketch2_ops.json', 'w'))
print(len(ops))