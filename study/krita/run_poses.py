# my key poses for the walk -> run -> skid stickman; prints mouse strokes (screen coords) per frame
# so I can draw each frame by hand in Krita. short limbs for fluid motion.
import math, json, sys
SX, SY, K = 362, 122, 1.055          # canvas -> screen
G = 380
TOR, NECK, HR, TH, SH, UA, FA = 34, 4, 11, 21, 21, 16, 15
def P(t, aA, eA, aB, eB, lA, kA, lB, kB, lift=0): return dict(t=t, aA=aA, eA=eA, aB=aB, eB=eB, lA=lA, kA=kA, lB=lB, kB=kB, lift=lift)
walk = [P(4, -25, 20, 25, 30, 25, 5, -20, 15), P(5, -15, 20, 15, 25, 15, 15, -15, 40), P(4, 0, 20, 0, 20, 0, 5, 15, 60, 1), P(3, 15, 25, -15, 20, -15, 5, 30, 30, 2)]
walk = walk + [P(p['t'], p['aB'], p['eB'], p['aA'], p['eA'], p['lB'], p['kB'], p['lA'], p['kA'], p['lift']) for p in walk]
run = [P(20, -45, 95, 50, 85, 35, 20, -35, 75), P(22, -20, 90, 30, 90, 0, 30, 45, 100, 3), P(22, 25, 90, -40, 95, -40, 60, 70, 90, 14), P(20, 45, 85, -50, 95, -30, 100, 45, 20, 6)]
run = run + [P(p['t'], p['aB'], p['eB'], p['aA'], p['eA'], p['lB'], p['kB'], p['lA'], p['kA'], p['lift']) for p in run]
skid = [P(-10, 80, 30, -30, 40, 45, 0, -10, 60), P(-22, 100, 20, -45, 40, 55, 0, -15, 75), P(-24, 105, 20, -50, 40, 58, 0, -18, 80),
        P(-20, 95, 25, -40, 40, 55, 0, -15, 75), P(-14, 70, 30, -25, 35, 45, 5, -12, 60)]
settle = [P(-6, 30, 30, -10, 25, 30, 10, -10, 35), P(2, 10, 20, -5, 15, 18, 6, -8, 12), P(4, 5, 15, -4, 12, 12, 4, -10, 6)]
poses = walk + run + skid + settle
xs = [100 + 13 * i for i in range(8)]
x = xs[-1]
for i in range(8): x += 30; xs.append(x)
for d in (20, 14, 9, 4, 1): x += d; xs.append(x)
for d in (0, 0, 0): xs.append(x)
def V(a, L): r = math.radians(a); return (math.sin(r) * L, math.cos(r) * L)
def joints(p, hx):
    def chain(o, a1, l1, a2, l2):
        d1 = V(a1, l1); m = (o[0] + d1[0], o[1] + d1[1]); d2 = V(a2, l2); return [o, m, (m[0] + d2[0], m[1] + d2[1])]
    hip0 = (0, 0)
    LA = chain(hip0, p['lA'], TH, p['lA'] - p['kA'], SH); LB = chain(hip0, p['lB'], TH, p['lB'] - p['kB'], SH)
    low = max(LA[2][1], LB[2][1])
    hy = G - low - 2.5 - p['lift']
    hip = (hx, hy)
    LA = chain(hip, p['lA'], TH, p['lA'] - p['kA'], SH); LB = chain(hip, p['lB'], TH, p['lB'] - p['kB'], SH)
    sd = V(180 - p['t'], TOR); sh = (hx + sd[0], hy + sd[1])
    hd = V(180 - p['t'], NECK + HR); head = (sh[0] + hd[0], sh[1] + hd[1])
    AA = chain(sh, p['aA'], UA, p['aA'] + p['eA'], FA); AB = chain(sh, p['aB'], UA, p['aB'] + p['eB'], FA)
    return dict(hip=hip, sh=sh, head=head, LA=LA, LB=LB, AA=AA, AB=AB)
def scr(pt): return [round(SX + pt[0] * K), round(SY + pt[1] * K)]
def stroke(pts, label):
    a = [{'action': 'mouse_move', 'coordinate': scr(pts[0])}, {'action': 'left_mouse_down', 'action_summary': 'Draws ' + label}]
    for q in pts[1:]: a.append({'action': 'mouse_move', 'coordinate': scr(q)})
    a.append({'action': 'left_mouse_up', 'action_summary': 'Ends ' + label}); return a
def bez(a, m, b, n=4):   # soft bend through the joint so limbs aren't rulers
    out = []
    for i in range(n + 1):
        u = i / n; out.append(((1 - u) ** 2 * a[0] + 2 * u * (1 - u) * m[0] + u * u * b[0], (1 - u) ** 2 * a[1] + 2 * u * (1 - u) * m[1] + u * u * b[1]))
    return out
f = int(sys.argv[1]); J = joints(poses[f], xs[f])
acts = []
acts += stroke(J['AB'], 'back arm') + stroke(J['LB'], 'back leg')
acts += stroke([J['hip'], ((J['hip'][0] + J['sh'][0]) / 2 + 1, (J['hip'][1] + J['sh'][1]) / 2), J['sh']], 'torso')
hx, hy = J['head']; acts += stroke([(hx + math.cos(a) * HR, hy + math.sin(a) * HR) for a in [i / 12 * 2 * math.pi for i in range(13)]], 'head')
acts += stroke(J['LA'], 'front leg') + stroke(J['AA'], 'front arm')
if 16 <= f <= 20:     # skid dust + scrape marks behind the sliding heel
    heel = J['LA'][2]; k = f - 15
    for j in range(3):
        acts += stroke([(heel[0] - 6 - j * 9, G - 3 - j * 4), (heel[0] - 18 - j * 12 - k * 4, G - 6 - j * 6 - k)], 'dust')
    acts += stroke([(heel[0] - 4, G + 1), (heel[0] - 30 - k * 6, G + 1)], 'scrape')
print(json.dumps(acts, separators=(',', ':')))
