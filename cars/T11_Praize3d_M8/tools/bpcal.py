"""Blueprint calibration for the Praize3d M8 study.
Master = full_12.5.png (whole sheet). Zoomed viewport frames are registered to it (scale+shift after an
orientation op), then any frame pixel maps to millimetres in a view (side: Y,Z; top: X,Y; front: X,Z).
Car frame: X right (half we build is +X), Y forward = -Y (nose at -Y), Z up, ground Z=0, Y=0 mid-wheelbase."""
import json, os, sys
import numpy as np, cv2

HERE = os.path.dirname(os.path.abspath(__file__))
CAL = os.path.join(HERE, 'bp_cal.json')

def prep(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY).astype(np.float32)
    bg = cv2.GaussianBlur(g, (0, 0), 6)
    return cv2.GaussianBlur(np.clip(bg - g, 0, None), (0, 0), 1.0)

def orient(a, op):
    if op in ('', 'none', None): return a
    if op == 'cw': return cv2.rotate(a, cv2.ROTATE_90_CLOCKWISE)
    if op == 'ccw': return cv2.rotate(a, cv2.ROTATE_90_COUNTERCLOCKWISE)
    if op == 'flip': return a[:, ::-1].copy()
    if op == 'cwflip': return cv2.rotate(a, cv2.ROTATE_90_CLOCKWISE)[:, ::-1].copy()
    if op == 'ccwflip': return cv2.rotate(a, cv2.ROTATE_90_COUNTERCLOCKWISE)[:, ::-1].copy()
    raise ValueError(op)

def orient_pt(x, y, w, h, op):
    """point (x,y) in a w*h box -> coords after orient()."""
    if op in ('', 'none', None): return x, y
    if op == 'cw': return h - 1 - y, x
    if op == 'ccw': return y, w - 1 - x
    if op == 'flip': return w - 1 - x, y
    if op == 'cwflip': X, Y = h - 1 - y, x; return h - 1 - X, Y
    if op == 'ccwflip': X, Y = y, w - 1 - x; return h - 1 - X, Y
    raise ValueError(op)

def unorient_pt(u, v, w, h, op):
    # brute inverse via solving the linear map on 3 points
    p0 = np.array(orient_pt(0, 0, w, h, op), float); px = np.array(orient_pt(1, 0, w, h, op), float) - p0
    py = np.array(orient_pt(0, 1, w, h, op), float) - p0
    A = np.stack([px, py], 1); x, y = np.linalg.solve(A, np.array([u, v], float) - p0)
    return x, y

def register(master_path, mbox, frame_path, fbox, smin, smax, op='none'):
    M = cv2.imread(master_path); F = cv2.imread(frame_path)
    mx0, my0, mx1, my1 = mbox; fx0, fy0, fx1, fy1 = fbox
    m = prep(M[my0:my1, mx0:mx1]); f = prep(orient(F[fy0:fy1, fx0:fx1], op))
    def score(s):
        w, h = int(round(f.shape[1] / s)), int(round(f.shape[0] / s))
        if w >= m.shape[1] or h >= m.shape[0] or w < 20 or h < 20: return -1, None
        r = cv2.matchTemplate(m, cv2.resize(f, (w, h), interpolation=cv2.INTER_AREA), cv2.TM_CCOEFF_NORMED)
        _, mv, _, ml = cv2.minMaxLoc(r); return mv, ml
    best = (-1, None, None)
    for s in np.arange(smin, smax, 0.02):
        v, l = score(s)
        if v > best[0]: best = (v, s, l)
    for s in np.arange(best[1] - 0.03, best[1] + 0.03, 0.002):
        v, l = score(s)
        if v > best[0]: best = (v, s, l)
    v, s, (lx, ly) = best
    return dict(score=round(float(v), 4), s=float(s), op=op, lx=int(lx), ly=int(ly), fbox=list(fbox), mbox=list(mbox))

def frame_to_master(r, x, y):
    fx0, fy0, fx1, fy1 = r['fbox']; w, h = fx1 - fx0, fy1 - fy0
    u, v = orient_pt(x - fx0, y - fy0, w, h, r['op'])
    return u / r['s'] + r['lx'] + r['mbox'][0], v / r['s'] + r['ly'] + r['mbox'][1]

def master_to_frame(r, mx, my):
    fx0, fy0, fx1, fy1 = r['fbox']; w, h = fx1 - fx0, fy1 - fy0
    u = (mx - r['mbox'][0] - r['lx']) * r['s']; v = (my - r['mbox'][1] - r['ly']) * r['s']
    x, y = unorient_pt(u, v, w, h, r['op']); return x + fx0, y + fy0

# master px <-> mm per view. Each view: mm_a = (mx - ox)*k*sa ; mm_b = (my - oy)*k*sb
def load():
    return json.load(open(CAL)) if os.path.exists(CAL) else {'views': {}, 'frames': {}}

def save(c): json.dump(c, open(CAL, 'w'), indent=1)

def master_to_mm(c, view, mx, my):
    v = c['views'][view]
    if v.get('swap'): mx, my = my, mx  # view drawn rotated on the sheet
    return (mx - v['ox']) * v['k'] * v['sa'], (my - v['oy']) * v['k'] * v['sb']

def mm_to_master(c, view, a, b):
    v = c['views'][view]
    mx, my = a / (v['k'] * v['sa']) + v['ox'], b / (v['k'] * v['sb']) + v['oy']
    if v.get('swap'): mx, my = my, mx
    return mx, my

def frame_to_mm(c, fname, view, x, y):
    d = c.get('direct', {}).get(fname)
    if d and d['view'] == view: return (x - d['x0']) * d['ka'], (y - d['y0']) * d['kb']
    return master_to_mm(c, view, *frame_to_master(c['frames'][fname], x, y))

def mm_to_frame(c, fname, view, a, b):
    d = c.get('direct', {}).get(fname)
    if d and d['view'] == view: return a / d['ka'] + d['x0'], b / d['kb'] + d['y0']
    return master_to_frame(c['frames'][fname], *mm_to_master(c, view, a, b))
