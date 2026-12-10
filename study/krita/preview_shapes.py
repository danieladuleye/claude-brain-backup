# render draw_shapes lists with OpenCV for quick review: preview_shapes.py module out.jpg start end step
import sys, importlib, cv2, numpy as np
sys.path.insert(0, r"C:\Users\Eriol\KritaMCP")
M = importlib.import_module(sys.argv[1]); out = sys.argv[2]; a, b, st = map(int, sys.argv[3:6])

def col(h):
    h = h.lstrip('#'); r, g, b_ = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16); return (b_, g, r)

def draw(img, s):
    lay = img.copy(); op = s.get('opacity', 1.0); t = s['type']
    if t == 'rect':
        cv2.rectangle(lay, (int(s['x']), int(s['y'])), (int(s['x'] + s['width']), int(s['y'] + s['height'])), col(s['fill']), -1)
    elif t == 'polygon':
        cv2.fillPoly(lay, [np.array(s['points'], np.int32)], col(s['fill']), cv2.LINE_AA)
    elif t == 'polyline':
        cv2.polylines(lay, [np.array(s['points'], np.int32)], False, col(s['color']), int(s['stroke_width']), cv2.LINE_AA)
    elif t == 'line':
        cv2.line(lay, (int(s['x1']), int(s['y1'])), (int(s['x2']), int(s['y2'])), col(s['color']), int(s['stroke_width']), cv2.LINE_AA)
    elif t == 'ellipse':
        c = (int(s['cx']), int(s['cy'])); ax = (max(1, int(s['rx'])), max(1, int(s['ry'])))
        if 'fill' in s and len(s['fill']) == 7: cv2.ellipse(lay, c, ax, 0, 0, 360, col(s['fill']), -1, cv2.LINE_AA)
        elif 'fill' in s: op = op * int(s['fill'][7:9], 16) / 255; cv2.ellipse(lay, c, ax, 0, 0, 360, col(s['fill'][:7]), -1, cv2.LINE_AA)
        if 'stroke' in s: cv2.ellipse(lay, c, ax, 0, 0, 360, col(s['stroke']), int(s.get('stroke_width', 2)), cv2.LINE_AA)
    cv2.addWeighted(lay, op, img, 1 - op, 0, img)

tiles = []
for f in range(a, b + 1, st):
    img = np.full((M.H, M.W, 3), col('#f4efe6'), np.uint8)
    for s in M.frame_shapes(f): draw(img, s)
    cv2.putText(img, str(f), (8, 30), 0, 1.0, (0, 0, 200), 2)
    tiles.append(cv2.resize(img, (300, 180)))
cols = 6
while len(tiles) % cols: tiles.append(np.zeros_like(tiles[0]))
cv2.imwrite(out, np.vstack([np.hstack(tiles[i:i + cols]) for i in range(0, len(tiles), cols)]))
