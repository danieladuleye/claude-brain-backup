"""Praize3d M8 study, episode 1 body (roof, A-pillar, hood, fender crest, fender side, arch band, rear fender panel).
Pure-python mesh data in millimetres (car frame: +X = right half we build, nose at -Y, Z up, ground 0,
Y 0 = mid wheelbase). Vertex positions come from his edit-mode frames (dot recovery in three calibrated views,
see NOTES.md) and the blueprint. Study only: never shipped.
build() -> dict(panels={name: (verts, faces)})  ; each panel is its own single-sided sheet, half model."""
import math

def lerp(a, b, t): return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))

def polyline_sample(pts, n):
    """resample a 3D polyline at n points evenly by arc length"""
    d = [0.0]
    for i in range(1, len(pts)): d.append(d[-1] + math.dist(pts[i - 1], pts[i]))
    out = []
    for k in range(n):
        s = d[-1] * k / (n - 1); j = 1
        while j < len(d) - 1 and d[j] < s: j += 1
        t = 0 if d[j] == d[j - 1] else (s - d[j - 1]) / (d[j] - d[j - 1])
        out.append(lerp(pts[j - 1], pts[j], t))
    return out

class Sheet:
    def __init__(self): self.v, self.f, self.key, self.sharp = [], [], {}, []
    def mark(self, ids):
        """mark the chain of vertex indices as sharp edges (his Edge > Mark Sharp on character lines)"""
        for a, b in zip(ids, ids[1:]):
            if a != b: self.sharp.append((a, b))
    def add(self, p, key=None):
        if key is not None and key in self.key: return self.key[key]
        self.v.append(tuple(float(c) for c in p)); i = len(self.v) - 1
        if key is not None: self.key[key] = i
        return i
    def grid(self, rows, tag):
        """rows: list of lists of points; quads between consecutive rows (equal length) -> indices grid"""
        ids = [[self.add(p, (tag, r, c)) for c, p in enumerate(row)] for r, row in enumerate(rows)]
        for r in range(len(rows) - 1):
            a, b = ids[r], ids[r + 1]
            for c in range(len(a) - 1): self.f.append((a[c], a[c + 1], b[c + 1], b[c]))
        return ids
    def strip(self, A, B):
        """quads between two index chains of equal length"""
        for c in range(len(A) - 1): self.f.append((A[c], A[c + 1], B[c + 1], B[c]))

# ---------------------------------------------------------------- measured chains (mm) -------------
HUB = (-1513.5, 343.0)          # front wheel centre (Y, Z) from blueprint/his guide cylinder
ARCH_R = 385.0                  # his arch chain sits on a 385 mm circle round the hub
TYRE_R = 353.0

# Roof (8:10 top view + 24:54 side + 26:34 front). Columns: centre, channel edge, bubble, mid, rail band (3).
ROOF_X = [0, 159, 222, 390, 545, 590, 625]
ROOF_ROWS = [  # (Y at centre, Y shift at rail cols..., Z per column)
    # front edge (windshield header) curves back in plan toward the rail
    dict(Y=[-200, -199, -198, -185, -160, -144, -95], Z=[1319, 1317, 1316, 1313, 1305, 1300, 1290]),
    dict(Y=[66, 66, 66, 72, 92, 105, 110], Z=[1396, 1386, 1399, 1392, 1363, 1345, 1322]),
    dict(Y=[438, 438, 438, 438, 442, 442, 443], Z=[1405, 1395, 1412, 1402, 1376, 1371, 1345]),
    dict(Y=[790, 790, 790, 790, 786, 780, 781], Z=[1402, 1392, 1409, 1398, 1387, 1368, 1323]),
    dict(Y=[1156, 1156, 1156, 1150, 1130, 1117, 1108], Z=[1381, 1371, 1388, 1376, 1341, 1323, 1283]),
    # rear edge (backlight top)
    dict(Y=[1439, 1439, 1438, 1424, 1383, 1369, 1359], Z=[1309, 1309, 1310, 1305, 1285, 1266, 1225]),
]
# A-pillar strip: continues the 3 rail columns down to the cowl corner (rows top -> bottom)
APILLAR = [
    [(625, -95, 1290), (655, -70, 1285), (668, -60, 1270)],  # placeholder top row (replaced by roof front rail)
    [(634, -274, 1242), (670, -257, 1237), (694, -246, 1214)],
    [(721, -596, 1074), (756, -580, 1074), (780, -569, 1051)],
    [(745, -739, 1018), (794, -722, 1003), (817, -710, 1003)],
    [(739, -873, 984), (800, -840, 960), (849, -795, 902)],
]

# Hood boundary chains
HOOD_CENTRE = [(0, -1030, 983), (0, -1200, 975), (0, -1497, 935), (0, -1785, 917), (0, -2064, 866),
               (0, -2188, 822), (0, -2304, 764), (0, -2372, 712)]
COWL = [(0, -1030, 983), (215, -1019, 980), (426, -982, 981), (518, -965, 983), (620, -930, 983),
        (690, -900, 984), (739, -873, 984)]
SHUT = [(739, -873, 984), (809, -1180, 936), (800, -1508, 903), (787, -1807, 895), (766, -1970, 845),
        (738, -2096, 790), (607, -2222, 735), (458, -2339, 680)]
NOSE = [(0, -2372, 712), (227, -2364, 707), (315, -2355, 708), (393, -2345, 706), (458, -2339, 680)]
# column fractions across the hood (centre -> shut line): mid, crease pair (two close loops), mid-outer
HOOD_F = [0.0, 0.26, 0.52, 0.585, 0.75, 0.88, 1.0]
HOOD_DROP = [0.0, 0.01, 0.03, 0.10, 0.35, 0.62, 1.0]   # how far each column falls toward the shut-line height

# Fender crest (outer top edge of the fender, just outboard of the shut line)
CREST = [(849, -795, 902), (848, -959, 902), (858, -1180, 890), (858, -1508, 902), (845, -1807, 870),
         (818, -1918, 826), (790, -2021, 790), (700, -2170, 745), (560, -2300, 700), (470, -2345, 676)]
# Shoulder line (lower fender line from the headlight corner back to the door)
SHOULDER = [(907, -822, 844), (925, -967, 849), (940, -1176, 841), (948, -1507, 860), (940, -1699, 795),
            (905, -1851, 760), (850, -2021, 759), (800, -2096, 759), (700, -2221, 721), (560, -2337, 671)]

def arch_point(a_deg, gap=0.0, x=None):
    """point on the arch circle; angle measured from +Z (top) toward the nose (positive = toward -Y)"""
    a = math.radians(a_deg); r = ARCH_R + gap
    y = HUB[0] - r * math.sin(a); z = HUB[1] + r * math.cos(a)
    if x is None:  # flare: widest over the top, tucked in toward the sill (front view 950 -> 889)
        x = 889 + (950 - 889) * max(0.0, min(1.0, (z - 140) / (715 - 140)))
    return (x, y, z)

def lip_x(z): return 889 + (950 - 889) * max(0.0, min(1.0, (z - 140) / (715 - 140)))

def arch_front_chain():
    """arch lip ahead of the wheel, bottom -> top: a vertical flange line, then up the arch to 62 and 40 degrees.
    Shared exactly by the bumper's rear edge and the arch band (fixed seam)."""
    return [(lip_x(z), -1898.0, z) for z in (179.0, 270.0, 331.0)] + [arch_point(81.5), arch_point(62), arch_point(40)]

def bumper_top():
    """the bumper's top edge on the side, outer headlight corner -> arch lip at 40 deg (his 54:56 side view);
    shared by the fender's front panel and the bumper"""
    return [(925.0, -2150.0, 625.0), (945.0, -2080.0, 645.0), (945.0, -2015.0, 652.0), (945.0, -1940.0, 662.0),
            arch_point(40)]

def build(ep=1):
    P = {}
    # ---------------- roof + A-pillar (one sheet: the A-pillar is extruded from the roof's front rail corner)
    roof = Sheet()
    rows = []
    for row in ROOF_ROWS:
        rows.append([(ROOF_X[c], row['Y'][c], row['Z'][c]) for c in range(7)])
    roof_ids = roof.grid(rows, 'roof')
    # A-pillar: 3 columns (rail cols 4,5,6) going down from the header row to the cowl corner
    top = [roof_ids[0][4], roof_ids[0][5], roof_ids[0][6]]
    prev = top
    for r in range(1, len(APILLAR)):
        cur = [roof.add(p, ('ap', r, c)) for c, p in enumerate(APILLAR[r])]
        roof.f.append((prev[0], prev[1], cur[1], cur[0])); roof.f.append((prev[1], prev[2], cur[2], cur[1]))
        prev = cur
    P['roof'] = roof
    # ---------------- hood (centre panel, crease pair, outer strip) as one quad sheet, 7 cols x 8 rows
    # In the video the hood, roof and fender are still ONE mesh at this point; we keep the hood and roof
    # as separate sheets like the finished car (car_18 rule: one sheet per panel).
    hood = Sheet()
    n_rows = len(HOOD_CENTRE)
    shut = polyline_sample(SHUT, n_rows)
    cowl_y = {round(p[0]): p for p in COWL}
    rows = []
    for r in range(n_rows):
        c0 = HOOD_CENTRE[r]; c6 = shut[r]
        if r == 0: rows.append(COWL); continue
        if r == n_rows - 1:
            rows.append(polyline_sample(NOSE, 7)); continue
        row = []
        for f, d in zip(HOOD_F, HOOD_DROP):
            x = c0[0] + (c6[0] - c0[0]) * f
            y = c0[1] + (c6[1] - c0[1]) * f ** 1.6     # rows bow forward toward the shut line
            z = c0[2] + (c6[2] - c0[2]) * d
            row.append((x, y, z))
        rows.append(row)
    hood_ids = hood.grid(rows, 'hood')
    P['hood'] = hood
    # ---------------- front fender: crest strip, shoulder strip, side grid over the arch, rear panel
    # Structured version of his 20:16-30:40 work: crest strip and shoulder strip from the shut line, a fan of
    # columns from the shoulder line down to the arch lip (his "fan of quads radiating from the arch"), and the
    # rear panel from the arch back to the door shut line.
    fen = Sheet()
    shut_hood = [hood.v[hood_ids[r][6]] for r in range(n_rows)]     # the hood's own outer edge = the seam
    def sh_at(y):  # shoulder line point at a given Y (linear between measured points)
        pts = SHOULDER
        for i in range(len(pts) - 1):
            a, b = pts[i], pts[i + 1]
            if (a[1] - y) * (b[1] - y) <= 0:
                t = (y - a[1]) / (b[1] - a[1]); return lerp(a, b, t)
        return pts[0] if y > pts[0][1] else pts[-1]
    side_angs = [40, 22, 8, -8, -25, -45, -62]                         # front -> rear over the wheel
    side_tops = [-1800, -1680, -1567, -1460, -1345, -1235, -1140]
    front_ys = [-1870, -1935, -1985, -2021]                            # fender front panel, ahead of the arch
    sh_ys = [-822, -967] + side_tops[::-1] + front_ys + [-2096, -2221, -2337]   # door -> headlight
    sh = [sh_at(y) for y in sh_ys]
    # arc-length fraction of each shoulder point -> sample shut (on the hood edge) and crest at the same fractions
    d = [0.0]
    for i in range(1, len(sh)): d.append(d[-1] + math.dist(sh[i - 1], sh[i]))
    def at_frac(pts, t):
        dd = [0.0]
        for i in range(1, len(pts)): dd.append(dd[-1] + math.dist(pts[i - 1], pts[i]))
        s_ = dd[-1] * t; j = 1
        while j < len(dd) - 1 and dd[j] < s_: j += 1
        u = 0 if dd[j] == dd[j - 1] else (s_ - dd[j - 1]) / (dd[j] - dd[j - 1])
        return lerp(pts[j - 1], pts[j], u)
    fr = [x / d[-1] for x in d]
    A = [fen.add(at_frac(shut_hood, t), ('shut', i)) for i, t in enumerate(fr)]
    B = [fen.add(at_frac(CREST, t), ('crest', i)) for i, t in enumerate(fr)]
    C = [fen.add(p, ('shoulder', i)) for i, p in enumerate(sh)]
    fen.strip(A, B); fen.strip(B, C)
    # side grid: shoulder (top) -> mid row -> arch lip (bottom); columns front->rear map to C indices
    ci = {k: 2 + (len(side_tops) - 1 - k) for k in range(len(side_tops))}   # side column k -> shoulder index
    L = [fen.add(arch_point(a), ('lip', k)) for k, a in enumerate(side_angs)]
    M = []
    for k in range(len(side_angs)):
        top = C[ci[k]]; lo = fen.v[L[k]]; tp = fen.v[top]
        m = lerp(lo, tp, 0.45); m = (max(m[0], 945.0), m[1], m[2])           # mid row bulges out over the wheel
        M.append(fen.add(m, ('mid', k)))
    for k in range(len(side_angs) - 1):
        fen.f.append((C[ci[k + 1]], C[ci[k]], M[k], M[k + 1]))
        fen.f.append((M[k + 1], M[k], L[k], L[k + 1]))
    # front panel: shoulder line ahead of the arch down to the bumper's top edge (fixed seam with the bumper, no gap);
    # its first edge (shoulder at -2021 to the bumper's outer top corner) is the headlight hole's outer side
    k0 = ci[0]
    topc = [C[k0 + i] for i in range(len(front_ys) + 1)]
    bt = bumper_top()                                   # [outer corner, ..., arch lip at 40 deg]
    botc = [L[0]] + [fen.add(p, ('btop', i)) for i, p in enumerate(bt[:-1][::-1])]
    fen.strip(topc, botc)
    fen.f.append((C[k0], M[0], L[0]))                   # close the corner between the side grid and the front panel
    # episode 2 sharp lines on the hood and fender (0:29-1:02): hood crease pair, fender crest, shoulder line
    if ep >= 2:
        roof.mark([roof_ids[r][1] for r in range(len(roof_ids))]); roof.mark([roof_ids[r][2] for r in range(len(roof_ids))])
        roof.mark([roof_ids[r][4] for r in range(len(roof_ids))]); roof.mark([roof_ids[r][6] for r in range(len(roof_ids))])
        hood.mark([hood_ids[r][2] for r in range(n_rows)]); hood.mark([hood_ids[r][3] for r in range(n_rows)])
        fen.mark(B); fen.mark(C)
        roof.ids = roof_ids                      # the C-pillar extension (m8_ep2.extend_roof) continues these columns
        import m8_ep2
        m8_ep2.fender_rear(fen, C, M, L, ci, side_angs)
        P['fender'] = fen
    # rear panel (episode 1): 3 columns (arch side, middle, door line) x 5 rows, bottom at Z 251 like his
    if ep < 2:
        door = [(907, -822, 844), (935, -845, 730), (945, -870, 600), (935, -895, 420), (915, -928, 251)]
        last = len(side_angs) - 1
        arch_rear = [fen.v[C[ci[last]]], fen.v[M[last]], fen.v[L[last]], arch_point(-80), (905, -1124, 251)]
        col0 = [C[ci[last]], M[last], L[last], fen.add(arch_rear[3], ('lip', 8)), fen.add(arch_rear[4], ('lip', 9))]
        col2 = [fen.add(p, ('door', i)) for i, p in enumerate(door)]
        col2[0] = C[0]
        col1 = [C[1]] + [fen.add(lerp(fen.v[col0[i]], fen.v[col2[i]], 0.5)[:1] and
                         (max(fen.v[col0[i]][0], fen.v[col2[i]][0]) + 5,) + lerp(fen.v[col0[i]], fen.v[col2[i]], 0.5)[1:],
                         ('pmid', i)) for i in range(1, 5)]
        fen.strip(col0, col1); fen.strip(col1, col2)
    P['fender'] = fen
    # ---------------- arch band: one-quad flange round the wheel opening (27:48), down to the sill (28:18)
    band = Sheet()
    # in front of the wheel the band hangs from the bumper's rear edge (37:25: the band runs down to the bumper bottom)
    front = arch_front_chain()[:-1]                     # bottom -> 62 deg (the 40 deg point is L[0])
    if ep >= 2:   # episode 2 frame strip behind the wheel adds a lip vertex at -92 deg (shared with the fender)
        lip_pts = front + [fen.v[i] for i in L] + [arch_point(-80), arch_point(-92), (905, -1124, 251), (889, -1123, 141)]
        angs_all = [None, None, None, 81.5, 62] + side_angs + [-80, -92, None, None]
    else:
        lip_pts = front + [fen.v[i] for i in L] + [arch_point(-80), (905, -1124, 251), (889, -1123, 141)]
        angs_all = [None, None, None, 81.5, 62] + side_angs + [-80, None, None]
    inner = [band.add(p, ('in', i)) for i, p in enumerate(lip_pts)]
    outer = []
    for i, p in enumerate(lip_pts):
        a = angs_all[i]
        if a is not None: q = arch_point(a, gap=-35, x=p[0] - 60)
        elif i < 3: q = (p[0] - 60, p[1] + 35, p[2])      # vertical flange ahead of the wheel: turns toward it (+Y)
        else: q = (p[0] - 60, p[1] - 35, p[2])            # vertical flange behind the wheel
        outer.append(band.add(q, ('out', i)))
    band.strip(inner, outer)
    P['arch_band'] = band
    return P

if __name__ == '__main__':
    P = build()
    for k, s in P.items(): print(k, len(s.v), 'verts', len(s.f), 'faces')
