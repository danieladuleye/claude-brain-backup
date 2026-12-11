# double-fist pose, drawn from scratch using the sent sketch only as a POSE reference (measured landmarks:
# head small and far, far fist just under the chin, near fist huge in the lower left -> strong forced perspective).
# construction per fist: a box (front knuckle face toward camera), 4 finger rolls curling under, thumb clamped across.
import json, math, random
R = random.Random(8); SC = 2.0
ops = []
def J(pts, a): return [[x * SC + R.uniform(-a, a), y * SC + R.uniform(-a, a)] for x, y in pts]
def S(pts, size=3.2, col='#24212a', op=0.92, passes=2, j=1.2):
    for k in range(passes):
        ops.append({'tool': 'brush_stroke', 'args': {'layer': 'Lines', 'preset': 'c) Pencil-2', 'points': J(pts, j * (k + 1)), 'size': size,
                                                      'color': col, 'opacity': op * (1 if k == 0 else 0.5)}})
def arc(cx, cy, rx, ry, a0, a1, n=12, rot=0):
    c, s = math.cos(rot), math.sin(rot)
    return [[cx + (math.cos(math.radians(a0 + (a1 - a0) * i / n)) * rx) * c - (math.sin(math.radians(a0 + (a1 - a0) * i / n)) * ry) * s,
             cy + (math.cos(math.radians(a0 + (a1 - a0) * i / n)) * rx) * s + (math.sin(math.radians(a0 + (a1 - a0) * i / n)) * ry) * c] for i in range(n + 1)]
L = '#8d8896'
# --- construction (light): head ball + cross, ribcage box, shoulder line
S(arc(232, 192, 52, 62, 0, 360, 24), 1.8, L, 0.55, 1)
S([[232, 132], [231, 250]], 1.4, L, 0.5, 1); S([[186, 200], [280, 196]], 1.4, L, 0.5, 1)
# --- head final: skull, jaw tucked, ear
S([[184, 196], [182, 160], [200, 136], [232, 128], [266, 138], [282, 166], [282, 204]], 2.8)
S([[184, 200], [192, 232], [212, 250], [234, 256]], 2.6, '#24212a', 0.85)
S([[176, 196], [170, 212], [184, 222]], 2.2, '#24212a', 0.8, 1)
# --- traps/shoulders: wide, hunched toward camera
S([[60, 350], [96, 300], [150, 262], [196, 246]], 3.2)
S([[272, 244], [318, 262], [372, 300], [410, 352], [428, 410]], 3.2)
S([[410, 352], [440, 420], [428, 470], [380, 500]], 3.0)            # far upper arm going back
S([[60, 350], [40, 400]], 3.0)
# --- torso: chest planes peeking under the fists
S([[220, 520], [262, 470], [330, 440], [380, 470], [390, 540]], 2.6, '#24212a', 0.8)
S([[180, 560], [210, 580], [300, 586], [360, 570]], 2.4, '#24212a', 0.7)

def fist(cx, cy, s, tilt, thumb_side):
    """box fist: front face of 4 finger rolls (index biggest -> pinky smallest), knuckle ridge on top, thumb across"""
    c, sn = math.cos(tilt), math.sin(tilt)
    def P(x, y): return [cx + (x * c - y * sn) * s, cy + (x * sn + y * c) * s]
    # back of hand / top plane going away
    S([P(-52, -30), P(-30, -58), P(34, -62), P(58, -36)], 3.4)
    S([P(-30, -58), P(-36, -90)], 3.0); S([P(34, -62), P(30, -96)], 3.0)           # wrist into forearm
    # knuckle ridge: 4 bumps
    for i in range(4):
        x0 = -52 + i * 27.5
        S(arc(*P(x0 + 13.5, -30), 14 * s, 8 * s, 180, 360, 8, tilt), 3.0)
    # finger rolls: each a rounded block, middle row knuckle crease, tips tucked under
    for i in range(4):
        x0 = -52 + i * 27.5; h = 1 - i * 0.06
        S([P(x0, -30), P(x0 - 2, 2 * h), P(x0 + 4, 18 * h), P(x0 + 24, 20 * h), P(x0 + 28, 2 * h), P(x0 + 27.5, -30)], 3.2)
        S([P(x0 + 4, -6), P(x0 + 22, -8)], 1.8, '#3b3742', 0.75, 1)
    # thumb: thick wedge pressing across index + middle
    if thumb_side < 0:
        S([P(-70, -10), P(-58, 24), P(-30, 36), P(8, 30), P(16, 16), P(-12, 8), P(-48, -4)], 3.6, '#1b1820', 1)
        S([P(4, 18), P(10, 26)], 2, '#1b1820', 0.9, 1)
    else:
        S([P(70, -10), P(58, 24), P(30, 36), P(-8, 30), P(-16, 16), P(12, 8), P(48, -4)], 3.6, '#1b1820', 1)
    # heel of palm under the curled fingers
    S([P(-56, 20), P(-40, 46), P(10, 54), P(52, 40), P(60, 18)], 2.6, '#24212a', 0.85)

fist(242, 322, 1.25, -0.08, -1)      # far fist, under the chin
fist(118, 470, 2.05, 0.10, 1)        # near fist, huge
# forearm of the near fist dropping out of frame, sleeve edge
S([[30, 560], [10, 640]], 3.4); S([[228, 560], [250, 640]], 3.4)
json.dump({'operations': [{'tool': 'document_new', 'args': {'width': 918, 'height': 1336, 'background': '#e4ded4', 'name': 'Fists'}},
                          {'tool': 'create_layer', 'args': {'name': 'Lines'}}] + ops + [{'tool': 'canvas_snapshot', 'args': {}}]},
          open(r'C:\Users\Eriol\KritaMCP\fists_ops.json', 'w'))
print(len(ops))
