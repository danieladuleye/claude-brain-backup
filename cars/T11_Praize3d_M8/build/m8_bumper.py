"""Praize3d M8 study, episode 1 front bumper: a SEPARATE object (he made it with Shift+D on the hood's front-lip edge, then P).
Positions come from his finished bumper at 54:56-54:57 (front view frame 3297.5 and side view frame 3296.5, both
calibrated to the blueprint, see NOTES.md). Front-facing verts are read in front view (X, Z) and get their depth Y from
the nose plan curve (top view) plus the side profile; side-panel verts are read in side view (Y, Z) and get X from the
front view. Structure follows his cage: cheek under the headlight, grille lip, blade, a one-quad ring round the corner
intake hole, the side panel that wraps back to the arch flange, the shelf and the splitter. Holes stay open: headlight,
kidney grille, corner intake and centre intake are separate parts later (car_18 rule).
Study only: never shipped."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m8_body import Sheet, lerp, bumper_top, arch_front_chain

def interp(table, x):
    ks = sorted(table)
    if x <= ks[0]: return table[ks[0]]
    if x >= ks[-1]: return table[ks[-1]]
    for a, b in zip(ks, ks[1:]):
        if a <= x <= b: t = (x - a) / (b - a); return table[a] + (table[b] - table[a]) * t

Y_FRONT = -2490.0                         # bumper face at the centre line, most forward height (top view + side view)
PLAN = {0: 0, 200: 5, 300: 15, 400: 35, 500: 62, 600: 95, 700: 140, 800: 200, 850: 250, 900: 330, 930: 420}  # setback by X
PROFILE = {175: 22, 195: 18, 230: 14, 300: 8, 400: 4, 470: 0, 520: 6, 580: 20, 620: 34, 680: 60}          # setback by Z

def face(x, z, inset=0.0):
    """front-facing point from front-view (X, Z); inset pushes it back (recessed parts such as the blade)"""
    return (x, Y_FRONT + interp(PLAN, x) + interp(PROFILE, z) + inset, z)

SIDE_X = {179: 905, 260: 925, 350: 938, 470: 945, 600: 946, 690: 944}  # side-panel X by height (front view)
def side(y, z, dx=0.0):
    return (interp(SIDE_X, z) + dx, y, z)

HOOD_NOSE_CORNER = (458.0, -2339.0, 680.0)   # hood vertex the bumper starts from (fixed seam)

def build():
    b = Sheet(); add = b.add
    def quad(p, q, r, s): b.f.append((p, q, r, s))
    def strip(A, B):
        for i in range(len(A) - 1): quad(A[i], A[i + 1], B[i + 1], B[i])
    # ---- cheek: headlight underside (H) -> mid (M) -> intake top bar (T), grille corner to the outer corner
    H = [HOOD_NOSE_CORNER, face(537, 606), face(591, 594), face(683, 584), face(787, 607), face(850, 625), bumper_top()[0]]
    T = [face(430, 499), face(528, 509), face(600, 513), face(690, 520), face(770, 524), face(830, 512), face(868, 480)]
    M = []
    for i in range(7):
        p = lerp(H[i], T[i], 0.5); M.append((p[0], p[1] - 12, p[2]))   # cheek bulges forward a little
    Hi = [add(p, ('H', i)) for i, p in enumerate(H)]
    Mi = [add(p, ('M', i)) for i, p in enumerate(M)]
    Ti = [add(p, ('T', i)) for i, p in enumerate(T)]
    strip(Hi, Mi); strip(Mi, Ti)
    # ---- grille lip: thin strip under the kidney, centre line to the grille's lower outer corner (wire chain 36:10)
    G0 = [face(0, 488), face(216, 490), face(357, 500)]
    G1 = [face(0, 471), face(216, 473), face(363, 481)]
    g0 = [add(p, ('G0', i)) for i, p in enumerate(G0)] + [Ti[0]]
    g1 = [add(p, ('G1', i)) for i, p in enumerate(G1)]
    # blade top-inner corner joins the lip's outer end
    BIN = [face(375, 470, 8), face(383, 439, 22), face(423, 364, 30), face(462, 289, 30), face(458, 258, 22)]
    BMI = [face(425, 476, 6), face(440, 440, 26), face(472, 362, 34), face(515, 286, 34), face(500, 255, 26)]
    BOU = [face(474, 482, 4), face(500, 444, 22), face(520, 363, 30), face(567, 282, 30), face(545, 258, 22)]
    bi = [add(p, ('BIN', i)) for i, p in enumerate(BIN)]
    bm = [add(p, ('BMI', i)) for i, p in enumerate(BMI)]
    bo = [add(p, ('BOU', i)) for i, p in enumerate(BOU)]
    g1.append(bi[0])
    strip(g0, g1)
    # blade top joins the cheek's first two T verts
    b.f.append((bi[0], bm[0], Ti[0])); b.f.append((bm[0], bo[0], Ti[1], Ti[0]))
    strip(bi, bm); strip(bm, bo)
    # ---- corner intake ring: top bar (under T), outer edge, bottom bar; one quad wide round the hole
    RT = [bo[1], face(560, 470, 10), face(650, 478, 10), face(740, 484, 10), face(812, 480, 10)]  # hole top edge
    RTi = [RT[0]] + [add(p, ('RT', i)) for i, p in enumerate(RT[1:], 1)]
    # top ring strip between T (cheek bottom) and RT: T1..T5 over RT0..RT4
    for i in range(4): quad(Ti[i + 1], Ti[i + 2], RTi[i + 1], RTi[i])
    b.f.append((bo[0], Ti[1], RTi[0]))
    # outer edge of the hole (going down) and the ring's outer edge (side panel front edge)
    RO = [RTi[4], add(face(845, 400, 10), ('RO', 1)), add(face(850, 331, 10), ('RO', 2)), add(face(842, 285, 10), ('RO', 3))]
    RX = [Ti[6], add(face(880, 400), ('RX', 1)), add(face(885, 331), ('RX', 2)), add(face(880, 270), ('RX', 3))]
    b.f.append((Ti[5], Ti[6], RO[0]))
    strip(RX, RO)
    # corner where the cheek's outer column meets the side panel's front edge (was an open 4-sided hole)
    quad(Hi[6], Mi[6], Ti[6], RX[1])
    # bottom bar: hole bottom edge (upper) and the bar's lower edge, blade foot -> outer corner
    BB0 = [bo[3], add(face(585, 262, 12), ('BB0', 1)), add(face(698, 262, 12), ('BB0', 2)), add(face(800, 262, 12), ('BB0', 3)), RO[3]]
    BB1 = [bo[4], add(face(585, 236), ('BB1', 1)), add(face(722, 236), ('BB1', 2)), add(face(822, 236), ('BB1', 3)), RX[3]]
    strip(BB1, BB0)
    # ---- shelf + splitter under the centre intake (two rows of faces, centre line -> blade foot), splitter sticks out
    S0 = [face(0, 231), face(215, 231), face(396, 233)]
    S1 = [face(0, 218), face(215, 218), face(402, 218)]
    S2 = [face(0, 192, -28), face(215, 192, -28), face(409, 193, -30)]
    s0 = [add(p, ('S0', i)) for i, p in enumerate(S0)] + [bi[4]]
    s1 = [add(p, ('S1', i)) for i, p in enumerate(S1)] + [bm[4]]
    s2 = [add(p, ('S2', i)) for i, p in enumerate(S2)]
    strip(s1, s0)
    # splitter row runs on under the intake bar to the outer foot
    tip = add(face(470, 193, -40), ('S2', 3))   # the splitter wedge sticks forward most at the blade foot (54:14)
    # one splitter vert under each vert above it: s1 ends at the blade's middle foot (bm4), then the blade's outer foot
    # (bo4) and the bar bottom BB1. (Was one vert short: every quad past the blade foot was skewed by one step and the
    # outer corner had a triangle hole, the "splitter corner" Daniel circled on 2026-12-15.)
    s2 += [tip, add(face(540, 196, -30), ('S2', 'b')), add(face(600, 205, -10), ('S2', 4)),
           add(face(722, 205, -6), ('S2', 5)), add(face(800, 190, -6), ('S2', 6))]
    s1b = s1 + [bo[4], BB1[1], BB1[2], BB1[3]]
    assert len(s2) == len(s1b), (len(s2), len(s1b))
    strip(s2, s1b)
    # ---- side panel: wraps from the intake's outer frame back to the arch flange (side view grid, 4 cols x 4 rows)
    # columns front -> rear; rows top -> bottom. Front column is the ring's outer edge RX (front view) at its own Y.
    # top row = the shared bumper top edge (fender front panel sits on it); rear column = the shared arch lip
    # ahead of the wheel (the arch band hangs from it), so bumper, fender and band meet with no gap and no overlap
    cols_y = [None, -2080, -2015, -1958, None]
    rows_z = [None, 400, 331, 270, 179]
    bt = bumper_top(); fr = arch_front_chain()          # fr: z 179, 270, 331, 400(81.5 deg), 62 deg, 40 deg
    top = [Hi[6]] + [add(p, ('SP', 0, c)) for c, p in enumerate(bt[1:], 1)]
    rear = {1: fr[3], 2: fr[2], 3: fr[1], 4: fr[0]}
    grid = [top]
    for r in range(1, 5):
        row = [RX[r] if r < 4 else add(face(865, 179), ('SPf', r))]
        for c in range(1, 5):
            p = rear[r] if c == 4 else side(cols_y[c], rows_z[r])
            row.append(add(p, ('SP', r, c)))
        grid.append(row)
    for r in range(4):
        if r == 0:   # last column holds the extra arch vertex at 62 deg
            for c in range(3): quad(grid[0][c], grid[0][c + 1], grid[1][c + 1], grid[1][c])
            e = add(fr[4], ('SP', 'a62'))
            quad(grid[0][3], grid[0][4], e, grid[1][3]); b.f.append((grid[1][3], e, grid[1][4]))
        else:
            strip(grid[r], grid[r + 1])
    # bar's outer foot joins the side panel's front-bottom corner and the splitter end
    b.f.append((RX[3], BB1[3], grid[4][0])); b.f.append((BB1[3], s2[-1], grid[4][0]))
    return {'bumper': b}

if __name__ == '__main__':
    P = build()
    for k, s in P.items(): print(k, len(s.v), 'verts', len(s.f), 'faces', sum(len(f) - 2 for f in s.f), 'tris')
