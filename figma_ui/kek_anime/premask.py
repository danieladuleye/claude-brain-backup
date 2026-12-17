# Cut header textures to the blade shape (Figma masks were unreliable through the bridge).
# Writes full-canvas 1920x979 RGBA layers to figma-mcp/assets/kek_anime_assets/masked/.
import json, re, sys, os
from PIL import Image, ImageDraw
W, H, SS = 1920, 979, 4
HERE = os.path.dirname(os.path.abspath(__file__))
A = r"C:\Users\Eriol\figma-mcp\assets\kek_anime_assets"
OUT = os.path.join(A, "masked"); os.makedirs(OUT, exist_ok=True)
SH = {s["name"]: s for s in json.load(open(os.path.join(HERE, "study", "shapes.json")))}

def path_to_polys(d, steps=24):
    toks = re.findall(r"[MCLQZmclqz]|-?\d*\.?\d+(?:e-?\d+)?", d)
    polys, cur, i, cmd, p0 = [], [], 0, None, (0, 0)
    nums = lambda n: [float(t) for t in toks[i:i + n]]
    while i < len(toks):
        t = toks[i]
        if t.isalpha(): cmd = t; i += 1
        if cmd in "Zz":
            if cur: polys.append(cur); cur = []
            continue
        if cmd == "M":
            if cur: polys.append(cur)
            x, y = nums(2); i += 2; cur = [(x, y)]; p0 = (x, y); cmd = "L"
        elif cmd == "L":
            x, y = nums(2); i += 2; cur.append((x, y))
        elif cmd == "Q":
            x1, y1, x, y = nums(4); i += 4; sx, sy = cur[-1]
            for k in range(1, steps + 1):
                u = k / steps; cur.append(((1-u)**2*sx + 2*(1-u)*u*x1 + u*u*x, (1-u)**2*sy + 2*(1-u)*u*y1 + u*u*y))
        elif cmd == "C":
            x1, y1, x2, y2, x, y = nums(6); i += 6; sx, sy = cur[-1]
            for k in range(1, steps + 1):
                u = k / steps; a, b, c, e = (1-u)**3, 3*(1-u)**2*u, 3*(1-u)*u*u, u**3
                cur.append((a*sx + b*x1 + c*x2 + e*x, a*sy + b*y1 + c*y2 + e*y))
        else: i += 1
    if cur: polys.append(cur)
    return polys

def mask_of(d):
    m = Image.new("L", (W * SS, H * SS), 0); dr = ImageDraw.Draw(m)
    for p in path_to_polys(d):
        if len(p) > 2: dr.polygon([(x * SS, y * SS) for x, y in p], fill=255)
    return m.resize((W, H), Image.LANCZOS)

blade = mask_of(SH["Header_Blade"]["svg"])
blade.save(os.path.join(OUT, "blade_mask.png"))
LAYERS = json.loads(sys.argv[1])   # [[name, file, x, y, w, h], ...]
for name, f, x, y, w, h in LAYERS:
    tex = Image.open(os.path.join(A, f)).convert("RGBA").resize((w, h), Image.LANCZOS)
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0)); canvas.alpha_composite(tex, (max(0, x), max(0, y)), (max(0, -x), max(0, -y)))
    r, g, b, a = canvas.split()
    a = Image.fromarray(__import__("numpy").minimum(__import__("numpy").array(a), __import__("numpy").array(blade)))
    Image.merge("RGBA", (r, g, b, a)).save(os.path.join(OUT, name + ".png"))
print("ok")
