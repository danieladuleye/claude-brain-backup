# one pencil keyframe, loose line-only style (studied, not traced, from the energy-blast test):
# double/triple searching lines, construction kept light, final lines darker. Original character.
import json, math, random
R = random.Random(5)
def jit(pts, a): return [[x + R.uniform(-a, a), y + R.uniform(-a, a)] for x, y in pts]
def arc(cx, cy, rx, ry, a0, a1, n=10): return [[cx + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * rx, cy + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * ry] for i in range(n + 1)]
ops = []
def S(pts, size=3.0, col='#2a2630', op=0.9, passes=2, j=1.4, preset='c) Pencil-2'):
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
# raised right hand (screen-left), open palm with the orb forming
S([[300, 430], [250, 360], [222, 300]], 3.8); S([[340, 452], [284, 372], [262, 312]], 3.8)      # sleeve
S(arc(240, 286, 28, 32, 0, 360, 16), 3.2)                                           # palm
for i, (dx, L) in enumerate(((-26, 34), (-10, 44), (8, 46), (24, 38))):
    a = math.radians(-112 + i * 15)
    bx, by = 240 + dx * 0.6, 262
    S([[bx, by], [bx + math.cos(a) * L, by + math.sin(a) * L]], 3.4, '#1b1820', 0.95, 2, 0.8)
S([[214, 292], [190, 270], [178, 252]], 3.4)                                         # thumb
# orb above the palm: rough circle + speed scratches
S(arc(236, 190, 40, 40, 0, 370, 24), 4.6, '#1b1820', 1, 3, 1.8)
for i in range(10):
    a = math.radians(i * 36 + R.uniform(-10, 10))
    S([[236 + math.cos(a) * 52, 190 + math.sin(a) * 52], [236 + math.cos(a) * (80 + R.uniform(0, 30)), 190 + math.sin(a) * (80 + R.uniform(0, 30))]], 2.2, '#2a2630', 0.8, 1, 0.6)
json.dump({'operations': [{'tool': 'document_new', 'args': {'width': 960, 'height': 540, 'background': '#c9c9c4', 'name': 'Sketch1'}},
                          {'tool': 'create_layer', 'args': {'name': 'Sketch'}}] + ops + [{'tool': 'canvas_snapshot', 'args': {}}]},
          open(r'C:\Users\Eriol\KritaMCP\sketch1_ops.json', 'w'))
print(len(ops))
