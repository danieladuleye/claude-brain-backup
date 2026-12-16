"""Praize3d M8 study, episode 2 parts (study only, never shipped).
Millimetres, same car frame as m8_body: +X = built half, nose at -Y, Y 0 = mid wheelbase, Z up.

Side positions (Y, Z) are his vertices, read from calibrated edit-mode frames:
  f_2549.5 (42:29, front door Plane.007), f_2566.5 (42:46, body side; hub-anchored calibration),
  f_2445.5 (40:45, whole side incl. the rear quarter tip). See NOTES.md "Episode 2 rebuild".
Widths (X) come from his top views (f_2627.5 dots, f_2650.5 / f_2623.5 plan outline) as a widest-line table
xmax(Y) plus a per-row section offset (his tumblehome: belt ~-100, shoulder crease ~-8, body 0, sill ~-28).

Parts:
  fender_rear()  - the fender behind the front wheel: shoulder ledge, framed gill hole, door-shut column, foot
  gill_vent      - black insert closing the gill hole from behind (walls + back), a separate part
  front_door     - 1 column x 8 rows + belt ledge, like his Plane.007 (16 tris per side)
  rear_door      - 3 columns x 8 rows + belt ledge; its rear edge wraps round the front of the rear arch
  extend_roof()  - the roof's rail band carried down the C-pillar to the decklid corner (5 rows)
  quarter        - rear quarter: trunk line, ledge, 2 upper rows, shoulder, arch-top row, C-pillar sail and
                   the body-colour band round the rear arch
  rear_arch_band - black flange turning into the rear wheel well (like the front arch band)
"""
import math
from m8_body import Sheet, lerp, arch_point, lip_x

RHUB = (1513.5, 343.0)            # rear wheel centre (Y, Z): wheelbase 3027
R_LIP, R_OUT, R_FLANGE = 405.0, 440.0, 370.0   # his rear arch: lip ~403, band outer ~436-446

def interp(table, v):
    if v <= table[0][0]: return table[0][1]
    for (k0, a), (k1, b) in zip(table, table[1:]):
        if v <= k1: return a + (b - a) * (v - k0) / (k1 - k0)
    return table[-1][1]

# widest line of the side in plan (his top views): doors ~935-948, haunch ~963, tapering to the quarter tip
XMAX = [(-900, 935), (-800, 937), (0, 946), (300, 948), (1000, 950), (1300, 952), (1400, 958), (1500, 963),
        (1850, 963), (1950, 952), (2050, 925), (2106, 902), (2150, 885), (2204, 862)]
def xmax(y): return interp(XMAX, y)

def rear_arch(a_deg, r):
    """(Y, Z) on a circle round the rear hub; angle from +Z, positive toward the nose (-Y)"""
    a = math.radians(a_deg)
    return (RHUB[0] - r * math.sin(a), RHUB[1] + r * math.cos(a))

def arch_angle(y, z):
    return math.degrees(math.atan2(RHUB[0] - y, z - RHUB[1]))

def P(x, yz): return (float(x), float(yz[0]), float(yz[1]))

# ------------------------------------------------------------------ doors ---------------------------------------
# rows: ledge (inner top of the window sill), belt, r2, r3, shoulder crease, r5, r6, lower crease, sill
FD_FRONT = [(-764, 927), (-783, 913), (-810, 855), (-834, 789), (-837, 703), (-833, 639), (-822, 492), (-812, 345),
            (-804, 257)]
FD_REAR = [(361, 974), (361, 964), (342, 918), (328, 866), (319, 782), (316, 713), (306, 543), (306, 390), (307, 279)]
OFF_FRONT = [-110, -85, -45, -5, -6, 0, 0, -6, -28]     # front edge: fuller above the crease (meets the fender ledge)
OFF_DOOR = [-125, -110, -84, -43, -8, 0, 0, -6, -28]    # from his top view at the B-pillar (838/864/905/940/948)
GAP = 0.0   # he split the doors off with P, so door edges sit exactly on the body's shut line (no gap, no void)
# the fender's door-shut column (m8_body / fender_rear) row for row: his door rows continue the fender rows
# (902 / 844 / 792 / 703 / 639 / 492 / 349 / 257), the door is cut out of the same surface
FENDER_SHUT = [(849, -795, 902), (907, -822, 844), (935, -848, 792), (930, -851, 703), (935, -847, 639),
               (936, -835, 492), (930, -825, 349), (918, -818, 257)]
RD_C2 = [(612, 972), (607, 962), (594, 928), (578, 880), (559, 797), (545, 725), (508, 553), (486, 400), (493, 282)]
RD_C3 = [(1163, 995), (1163, 985), (1130, 909), (1109, 862), (1088, 816), (1055, 746), (988, 593), (935, 465),
         (867, 288)]
SHUT_R = [(1407, 1037), (1400, 1000),(1352, 909), (1327, 862), (1303, 819), (1259, 748), (1199, 659), (1152, 586),
          (1099, 293)]   # rear shut line (quarter side); the rear door's edge sits GAP ahead of it
SHARP_ROWS = (1, 4, 7)   # belt, shoulder crease, lower crease

def door_col(pts, offs):
    ref = xmax(pts[4][0])
    return [P(ref + o, p) for p, o in zip(pts, offs)]

def front_door():
    s = Sheet()
    f = door_col(FD_FRONT, OFF_FRONT); r = door_col(FD_REAR, OFF_DOOR)
    f[1:] = [tuple(map(float, p)) for p in FENDER_SHUT]          # front edge = the fender's shut column
    ids = s.grid([[f[i], r[i]] for i in range(9)], 'fd')
    for row in SHARP_ROWS: s.mark(ids[row])
    return s

def shut_rear():
    """rear door's rear edge = the quarter's front edge (shared by rear_door and quarter)"""
    return door_col([(y - GAP, z) for y, z in SHUT_R], OFF_DOOR)

def rear_door():
    s = Sheet()
    c1 = door_col([(y + GAP, z) for y, z in FD_REAR], OFF_DOOR)
    c2 = door_col(RD_C2, OFF_DOOR); c3 = door_col(RD_C3, OFF_DOOR)
    c4 = shut_rear()
    ids = s.grid([[c1[i], c2[i], c3[i], c4[i]] for i in range(9)], 'rd')
    for row in SHARP_ROWS: s.mark(ids[row])
    return s

# ------------------------------------------------------------------ fender behind the front wheel ----------------
def fender_rear(fen, C, M, L, ci, side_angs):
    """His 2:11-11:29 work: the fender from the arch back to the door's front shut line, built as a frame round the
    gill. Rows follow the door's rows across the shut line (ledge 792/781, rim 703, 639, 492, foot ~350, sill 256)."""
    last = len(side_angs) - 1
    S0, S1, S2 = C[ci[last]], C[1], C[0]
    M6, L6 = M[last], L[last]
    a = fen.add
    T0 = a((945, -1142, 778), 'T0'); T1 = a((945, -1004, 792), 'T1'); T2 = a((945, -964, 792), 'T2')
    T3 = a((942, -921, 792), 'T3'); T4 = a((935, -848, 792), 'T4')
    B1 = a((927, -999, 779), 'B1'); B2 = a((926, -962, 776), 'B2'); B3 = a((925, -920, 781), 'B3')
    B4 = a((934.4, -848.4, 781), 'B4')   # on the door's shut edge T4-R3: the ledge's step dies out at the shut line
    D0 = a((942, -1098, 702), 'D0'); R1 = a((930, -980, 703), 'R1'); R2 = a((932, -921, 702), 'R2')
    R3 = a((930, -851, 703), 'R3')
    D1 = a((946, -1100, 651), 'D1'); P1 = a((933, -971, 639), 'P1'); P2 = a((936, -907, 639), 'P2')
    P3 = a((935, -847, 639), 'P3')
    D2 = a((950, -1024, 521), 'D2'); Q1 = a((936, -909, 491), 'Q1'); Q2 = a((938, -877, 493), 'Q2')
    Q3 = a((936, -835, 492), 'Q3')
    D3 = a((945, -959, 429), 'D3'); F1 = a((932, -912, 370), 'F1'); F2 = a((933, -871, 355), 'F2')
    F3 = a((930, -825, 349), 'F3')
    G1 = a((925, -952, 256), 'G1'); G2 = a((922, -901, 256), 'G2'); G3 = a((920, -862, 256), 'G3')
    G4 = a((918, -818, 257), 'G4')
    AP80 = a(arch_point(-80), ('lip', 8)); AP92 = a(arch_point(-92), ('lip', 9)); SC = a((905, -1124, 251), ('lip', 10))
    q = fen.f.append
    # shoulder line down to the ledge
    q((S0, S1, T1, T0)); q((S1, T2, T1)); q((S1, T3, T2)); q((S1, S2, T4, T3))
    # the ledge (1 quad deep, its lower row steps in); T0-T1-B1 closes its front end
    q((T0, T1, B1)); q((T1, T2, B2, B1)); q((T2, T3, B3, B2)); q((T3, T4, B4, B3))
    # front: from the side grid's last column (shoulder, mid, lip at -62 deg) to the gill's leading edge
    q((S0, T0, M6)); q((T0, B1, D0, M6)); q((M6, D0, D1, L6)); q((L6, D1, D2, AP80)); q((AP80, D2, D3, AP92))
    q((AP92, D3, G1, SC))
    # ledge -> gill rim
    q((B1, B2, R1, D0)); q((B2, B3, R2, R1)); q((B3, B4, R3, R2))
    # frame behind the slot, out to the door-shut column (the gill slot D0-D1-D2-D3 / R1-P1-Q1-F1 stays open)
    q((R1, R2, P2, P1)); q((R2, R3, P3, P2)); q((P1, P2, Q2, Q1)); q((P2, P3, Q3, Q2))
    q((Q1, Q2, F2, F1)); q((Q2, Q3, F3, F2))
    # foot under the slot and the sill row
    q((D3, F1, G2, G1)); q((F1, F2, G3, G2)); q((F2, F3, G4, G3))
    # sharp: ledge top, gill rim top, door-shut column is a boundary (hard anyway)
    fen.mark([T0, T1, T2, T3, T4]); fen.mark([D0, R1, R2, R3])
    fen.gill_loop = [fen.v[i] for i in (D0, R1, P1, Q1, F1, D3, D2, D1)]
    return fen

def gill_vent(loop, depth=45.0):
    """black insert behind the gill hole: walls from the hole's rim inward, then a back face (his inner strip that
    turns in to give the vent depth, 7:45-8:37 and 10:48-11:14)"""
    s = Sheet()
    rim = [s.add(p, ('rim', i)) for i, p in enumerate(loop)]
    cy = sum(p[1] for p in loop) / len(loop); cz = sum(p[2] for p in loop) / len(loop)
    back = [s.add((p[0] - depth, p[1] + (cy - p[1]) * 0.08, p[2] + (cz - p[2]) * 0.08), ('back', i))
            for i, p in enumerate(loop)]
    n = len(loop)
    for i in range(n): s.f.append((rim[i], rim[(i + 1) % n], back[(i + 1) % n], back[i]))
    # back face as quads across the slot: loop order D0 R1 P1 Q1 F1 D3 D2 D1
    D0, R1, P1, Q1, F1, D3, D2, D1 = back
    s.f += [(D0, R1, P1, D1), (D1, P1, Q1, D2), (D2, Q1, F1, D3)]
    return s

# ------------------------------------------------------------------ roof down the C-pillar -----------------------
RAIL_EXT = [  # (Y, Z) for rail columns 4, 5, 6, rows top -> bottom (his 32:20-36:16)
    [(1542, 1241), (1535, 1221), (1504, 1185)],
    [(1620, 1214), (1615, 1194), (1603, 1155)],
    [(1722, 1181), (1723, 1159), (1717, 1123)],
    [(1847, 1139), (1853, 1116), (1852, 1080)],
    [(1996, 1091), (1997, 1065), (1934, 1054)],
]
def rail_x(col, y):   # rail band widens a little as it runs down the C-pillar (plan)
    x0 = {4: 545, 5: 590, 6: 625}[col]; x1 = {4: 600, 5: 655, 6: 712}[col]
    t = max(0.0, min(1.0, (y - 1383) / (1996 - 1383)))
    return x0 + (x1 - x0) * t

def extend_roof(roof):
    prev = [roof.ids[-1][4], roof.ids[-1][5], roof.ids[-1][6]]
    c4, c6 = [prev[0]], [prev[2]]
    chain6 = [roof.v[prev[2]]]
    for r, row in enumerate(RAIL_EXT):
        cur = [roof.add(P(rail_x(4 + c, p[0]), p), ('cp', r, c)) for c, p in enumerate(row)]
        roof.f.append((prev[0], prev[1], cur[1], cur[0])); roof.f.append((prev[1], prev[2], cur[2], cur[1]))
        prev = cur; c4.append(cur[0]); c6.append(cur[2]); chain6.append(roof.v[cur[2]])
    roof.mark(c4); roof.mark(c6)
    return chain6, [roof.v[i] for i in prev]          # col-6 chain (sail top) and the last row (c4, c5, c6)

# ------------------------------------------------------------------ rear quarter + sail + rear arch -------------
Q0 = [(1407, 1039), (1476, 1011), (1562, 1015), (1698, 1018), (1843, 1019), (1945, 1018), (2009, 1017), (2054, 943)]
Q0B = [SHUT_R[1], (1470, 996), (1558, 997), (1700, 997), (1847, 999), (1951, 1000), (2014, 1001), (2054, 943)]
Q1 = [SHUT_R[2], (1451, 925), (1542, 926), (1695, 926), (1839, 926), (1991, 925), (2030, 934), (2054, 943)]
Q2 = [SHUT_R[4], (1387, 821), (1519, 824), (1681, 824), (1870, 830), (1990, 833), (2106, 836), (2204, 807)]
Q3 = [SHUT_R[5], rear_arch(18, R_OUT), rear_arch(0, R_OUT), rear_arch(-20, R_OUT), rear_arch(-42, R_OUT),
      (1980, 705), (2146, 746), (2204, 807)]
Q1B = [SHUT_R[3]] + [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(Q1[1:], Q2[1:])]
CORNER_X, TIP_X = 850.0, 862.0
OFF_Q = {'Q0': -112, 'Q0B': [-110, -98, -98, -98, -98, -98, -98, None],'Q1': [-84, -62, -50, -45, -45, -45, -40, None],
         'Q1B': [-43, -22, -18, -16, -16, -16, -14, None], 'Q2': [-8, 0, 0, 0, 0, 0, 0, None],
         'Q3': [-6, -8, -8, -8, -8, -25, -12, None]}

def qx(name, k, y):
    o = OFF_Q[name]; o = o[k] if isinstance(o, list) else o
    return xmax(y) + o

def quarter(sail_top):
    s = Sheet()
    rows = []
    for name, pts in (('Q0', Q0), ('Q0B', Q0B), ('Q1', Q1), ('Q1B', Q1B), ('Q2', Q2), ('Q3', Q3)):
        row = []
        for k, p in enumerate(pts):
            if k == 7: x = CORNER_X if name in ('Q0', 'Q0B', 'Q1') else (TIP_X if name in ('Q2', 'Q3') else None)
            else: x = None
            if x is None and name == 'Q1B' and k == 7: x = (CORNER_X + TIP_X) / 2 + 10
            if x is None: x = qx(name, k, p[0])
            row.append(P(x, p))
        rows.append(row)
    sh = shut_rear()
    # front column = the rear door's rear edge. Row 0 is the C-pillar foot: his door top rises to it (987 at Y 1128 ->
    # 1037 at Y 1407, f_2566.5), so the window sill runs into the C-pillar with no step
    for r in range(0, 6): rows[r][0] = sh[r]
    ids = s.grid(rows, 'q')
    s.mark(ids[0][:7]); s.mark(ids[4]); s.mark(ids[5][:5])       # trunk line, shoulder, arch top
    # body-colour band round the rear arch: outer = rear shut line below the shoulder, then the arch-top row.
    # His shut line runs straight from the lower crease to the sill; the mid point sits on that line.
    outer_p = [sh[8], lerp(sh[8], sh[7], 0.5), sh[7], sh[6]]
    outer = [s.add(p, ('bo', i)) for i, p in enumerate(outer_p)]
    outer += [ids[5][k] for k in range(5)]
    lip = []
    for i, vi in enumerate(outer):
        x, y, z = s.v[vi]
        ang = arch_angle(y, z)
        r_out = math.hypot(y - RHUB[0], z - RHUB[1])
        lip.append(s.add(P(x - 10, rear_arch(ang, min(R_LIP, r_out - 18))), ('bl', i)))   # keep an 18 mm band
    s.strip(outer, lip)
    s.mark(lip)
    s.rear_lip = [s.v[i] for i in lip]
    # C-pillar sail: one row of quads from the rail band's lower edge down to the trunk line, then the end fold.
    # His side window runs on past the C-pillar foot to a rear corner W (f_2566.5, 42:46): window edge foot -> W ->
    # rail, and two triangles foot-Q0[1]-W, W-Q0[1]-Q0[2] carry the rear shut line up into that corner. (Filling the
    # foot-to-rail quad instead left a solid block in the window, circled by Daniel on 2026-12-15.)
    top = [None] + [s.add(p, ('st', i)) for i, p in enumerate(sail_top[0]) if i > 0]   # rail col 6, rows r0..r4
    bot = ids[0][:6]
    W = s.add((820.0, 1484.0, 1059.0), 'win_corner')
    s.f.append((bot[0], bot[1], W)); s.f.append((W, bot[1], bot[2]))
    s.strip([W] + bot[2:], top[1:])
    c4, c5 = [s.add(p, ('se', i)) for i, p in enumerate(sail_top[1][:2])]
    s.f.append((top[5], bot[5], ids[0][6], c5)); s.f.append((c5, ids[0][6], ids[0][7], c4))
    return s

def rear_arch_band(lip_pts):
    s = Sheet()
    inner = [s.add(p, ('in', i)) for i, p in enumerate(lip_pts)]
    outer = []
    for i, (x, y, z) in enumerate(lip_pts):
        ang = arch_angle(y, z)
        outer.append(s.add(P(x - 60, rear_arch(ang, R_FLANGE)), ('out', i)))
    s.strip(inner, outer)
    return s

def build(roof, fen):
    out = {}
    out['front_door'] = front_door()
    out['rear_door'] = rear_door()
    sail = extend_roof(roof)
    out['quarter'] = quarter(sail)
    out['rear_arch_band'] = rear_arch_band(out['quarter'].rear_lip)
    out['gill_vent'] = gill_vent(fen.gill_loop)
    return out
