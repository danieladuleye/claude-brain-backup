import os
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_jp_building\textures"
os.makedirs(OUT_DIR, exist_ok=True)

FONT_BOLD = r"C:\Windows\Fonts\YuGothB.ttc"
FONT_MED = r"C:\Windows\Fonts\YuGothM.ttc"
FONT_MSG = r"C:\Windows\Fonts\msgothic.ttc"


def get_font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.load_default()


def add_painterly_noise(img, strength=10, seed=42):
    rng = random.Random(seed)
    px = img.load()
    w, h = img.size
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b = px[x, y][:3]
            d = rng.randint(-strength, strength)
            nr = max(0, min(255, r + d))
            ng = max(0, min(255, g + d))
            nb = max(0, min(255, b + d))
            for dy in range(2):
                for dx in range(2):
                    if x + dx < w and y + dy < h:
                        if img.mode == "RGBA":
                            px[x + dx, y + dy] = (nr, ng, nb, px[x + dx, y + dy][3])
                        else:
                            px[x + dx, y + dy] = (nr, ng, nb)
    return img


def draw_centered_text(draw, box, text, font, fill, stroke_width=0, stroke_fill=None):
    x0, y0, x1, y1 = box
    bbox = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    tx = x0 + (x1 - x0 - tw) / 2 - bbox[0]
    ty = y0 + (y1 - y0 - th) / 2 - bbox[1]
    draw.text((tx, ty), text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)


def make_sign_tsubame_horiz():
    w, h = 1024, 320
    img = Image.new("RGB", (w, h), (156, 36, 32))
    draw = ImageDraw.Draw(img)
    # Subtle gradient darker at top/bottom
    for y in range(h):
        t = abs(y / h - 0.5) * 2
        c = (int(164 - 26 * t), int(38 - 10 * t), int(34 - 10 * t))
        draw.line([(0, y), (w, y)], fill=c)
    # Decorative cream inner frame
    draw.rectangle([16, 16, w - 16, h - 16], outline=(235, 215, 175), width=6)
    draw.rectangle([28, 28, w - 28, h - 28], outline=(115, 22, 20), width=4)
    # Corner squares
    for cx in [44, w - 44]:
        for cy in [44, h - 44]:
            draw.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], fill=(235, 215, 175))
    font = get_font(FONT_BOLD, 195)
    draw_centered_text(draw, (60, 20, w - 60, h - 20), "つばめ", font, (250, 244, 230), stroke_width=4, stroke_fill=(90, 18, 16))
    add_painterly_noise(img, 7, 1)
    img.save(os.path.join(OUT_DIR, "sign_tsubame_horiz.png"))


def make_sign_ramen_side():
    w, h = 1024, 256
    img = Image.new("RGB", (w, h), (154, 34, 30))
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = abs(y / h - 0.5) * 2
        draw.line([(0, y), (w, y)], fill=(int(162 - 22 * t), int(36 - 8 * t), int(32 - 8 * t)))
    draw.rectangle([14, 14, w - 14, h - 14], outline=(232, 208, 162), width=5)
    font = get_font(FONT_BOLD, 92)
    draw_centered_text(draw, (28, 20, w - 28, h - 20), "中華そば・餃子・炒飯", font, (248, 236, 205), stroke_width=2, stroke_fill=(85, 16, 14))
    add_painterly_noise(img, 7, 2)
    img.save(os.path.join(OUT_DIR, "sign_ramen_side.png"))


def make_noren_tsubame():
    w, h = 1024, 460
    img = Image.new("RGB", (w, h), (238, 226, 198))
    draw = ImageDraw.Draw(img)
    # Subtle woven cloth vertical/horizontal lines
    for y in range(0, h, 4):
        shade = 236 - int(18 * (y / h)) + (4 if (y // 4) % 2 == 0 else -3)
        draw.line([(0, y), (w, y)], fill=(shade, shade - 12, shade - 36))
    # Top crimson rod hem
    draw.rectangle([0, 0, w, 36], fill=(142, 34, 30))
    # Bottom subtle crimson trim stripe
    draw.rectangle([0, h - 22, w, h], fill=(158, 42, 36))
    # 3 panel slit shadows
    for sx in [w // 3, (2 * w) // 3]:
        draw.rectangle([sx - 6, 36, sx + 6, h], fill=(65, 52, 42))
        draw.rectangle([sx - 2, 36, sx + 2, h], fill=(32, 24, 18))
    # Large bold calligraphy across the 3 panels
    chars = ["つ", "ば", "め"]
    font = get_font(FONT_BOLD, 240)
    for i, ch in enumerate(chars):
        x0 = i * (w // 3) + 18
        x1 = (i + 1) * (w // 3) - 18
        draw_centered_text(draw, (x0, 56, x1, h - 38), ch, font, (28, 22, 20), stroke_width=3, stroke_fill=(28, 22, 20))
    add_painterly_noise(img, 8, 3)
    img.save(os.path.join(OUT_DIR, "noren_tsubame.png"))


def make_sign_tsubame_vert():
    w, h = 420, 1280
    img = Image.new("RGB", (w, h), (242, 236, 218))
    draw = ImageDraw.Draw(img)
    # Subtle weathered ivory gradient
    for y in range(h):
        t = y / h
        draw.line([(0, y), (w, y)], fill=(int(244 - 16 * t), int(238 - 18 * t), int(220 - 20 * t)))
    # Outer crimson frame
    draw.rectangle([0, 0, w - 1, h - 1], outline=(145, 32, 28), width=20)
    draw.rectangle([26, 26, w - 27, h - 27], outline=(185, 52, 42), width=4)
    # Top header text
    font_top = get_font(FONT_BOLD, 62)
    draw_centered_text(draw, (36, 48, w - 36, 150), "中華そば", font_top, (165, 36, 30))
    draw.line([(56, 164), (w - 56, 164)], fill=(165, 36, 30), width=5)
    # Vertical main characters
    font_main = get_font(FONT_BOLD, 250)
    chars = ["つ", "ば", "め"]
    ys = [195, 490, 790]
    for ch, y0 in zip(chars, ys):
        draw_centered_text(draw, (36, y0, w - 36, y0 + 270), ch, font_main, (24, 20, 18), stroke_width=4, stroke_fill=(24, 20, 18))
    # Red hanko seal stamp at bottom right
    draw.rectangle([w - 122, h - 132, w - 52, h - 62], fill=(178, 38, 32))
    font_seal = get_font(FONT_BOLD, 40)
    draw_centered_text(draw, (w - 122, h - 132, w - 52, h - 62), "味", font_seal, (245, 236, 218))
    add_painterly_noise(img, 7, 4)
    img.save(os.path.join(OUT_DIR, "sign_tsubame_vert.png"))


def make_sign_open_vert():
    w, h = 256, 768
    img = Image.new("RGB", (w, h), (242, 182, 86))
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = abs(y / h - 0.5) * 2
        draw.line([(0, y), (w, y)], fill=(int(250 - 30 * t), int(196 - 35 * t), int(102 - 28 * t)))
    draw.rectangle([10, 10, w - 10, h - 10], outline=(112, 46, 22), width=14)
    font = get_font(FONT_BOLD, 150)
    for i, ch in enumerate(["営", "業", "中"]):
        draw_centered_text(draw, (24, 48 + i * 225, w - 24, 48 + (i + 1) * 225), ch, font, (42, 18, 12), stroke_width=2, stroke_fill=(42, 18, 12))
    add_painterly_noise(img, 6, 5)
    img.save(os.path.join(OUT_DIR, "sign_open_vert.png"))


def make_menu_aframe():
    w, h = 440, 720
    img = Image.new("RGB", (w, h), (240, 232, 214))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w, 120], fill=(158, 36, 32))
    draw.rectangle([12, 12, w - 12, h - 12], outline=(95, 32, 26), width=8)
    f_hdr = get_font(FONT_BOLD, 56)
    draw_centered_text(draw, (16, 16, w - 16, 114), "おしながき", f_hdr, (248, 240, 222))
    f_item = get_font(FONT_BOLD, 48)
    items = [
        ("中華そば", "750"),
        ("みそ麺", "820"),
        ("焼ぎょうざ", "450"),
        ("五目炒飯", "700"),
        ("ランチ定食", "920"),
    ]
    y = 158
    for name, price in items:
        draw.text((34, y), name, font=f_item, fill=(38, 28, 24))
        draw.text((295, y), price, font=f_item, fill=(168, 38, 30))
        draw.line([(32, y + 76), (w - 32, y + 76)], fill=(195, 182, 160), width=3)
        y += 102
    add_painterly_noise(img, 6, 6)
    img.save(os.path.join(OUT_DIR, "menu_aframe.png"))


def make_sign_nikko_camera():
    w, h = 1024, 240
    img = Image.new("RGB", (w, h), (235, 226, 202))
    draw = ImageDraw.Draw(img)
    draw.rectangle([10, 10, w - 10, h - 10], outline=(42, 54, 68), width=10)
    font = get_font(FONT_BOLD, 116)
    draw_centered_text(draw, (30, 16, w - 30, h - 16), "ニッコーカメラ", font, (32, 42, 54), stroke_width=2, stroke_fill=(32, 42, 54))
    add_painterly_noise(img, 8, 7)
    img.save(os.path.join(OUT_DIR, "sign_nikko_camera.png"))


def make_sign_35film():
    w, h = 420, 560
    img = Image.new("RGB", (w, h), (242, 198, 36))
    draw = ImageDraw.Draw(img)
    # Iconic Kodachrome/Fuji retro yellow + black stripes at top/bottom
    draw.rectangle([0, 0, w, 64], fill=(28, 28, 30))
    draw.rectangle([0, h - 56, w, h], fill=(28, 28, 30))
    for i in range(0, w, 42):
        draw.polygon([(i, 0), (i + 20, 0), (i + 5, 64), (i - 15, 64)], fill=(242, 198, 36))
    f_big = get_font(FONT_BOLD, 215)
    draw_centered_text(draw, (16, 75, w - 16, 330), "35", f_big, (205, 34, 26), stroke_width=4, stroke_fill=(28, 24, 20))
    f_sub = get_font(FONT_BOLD, 104)
    draw_centered_text(draw, (16, 335, w - 16, 480), "FILM", f_sub, (24, 24, 26), stroke_width=2, stroke_fill=(24, 24, 26))
    add_painterly_noise(img, 6, 8)
    img.save(os.path.join(OUT_DIR, "sign_35film.png"))


def make_sign_24h():
    w, h = 380, 420
    img = Image.new("RGB", (w, h), (235, 242, 244))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, w, 105], fill=(32, 118, 128))
    draw.rectangle([0, h - 92, w, h], fill=(32, 118, 128))
    draw.rectangle([8, 8, w - 8, h - 8], outline=(24, 72, 82), width=8)
    f_s = get_font(FONT_BOLD, 56)
    f_big = get_font(FONT_BOLD, 175)
    draw_centered_text(draw, (12, 10, w - 12, 98), "年中無休", f_s, (245, 248, 250))
    draw_centered_text(draw, (12, 105, w - 12, h - 92), "24", f_big, (215, 42, 34), stroke_width=3, stroke_fill=(130, 22, 18))
    draw_centered_text(draw, (12, h - 88, w - 12, h - 8), "時間営業", f_s, (245, 248, 250))
    add_painterly_noise(img, 6, 9)
    img.save(os.path.join(OUT_DIR, "sign_24h.png"))


def make_ac_front():
    w, h = 512, 384
    img = Image.new("RGB", (w, h), (218, 216, 206))
    draw = ImageDraw.Draw(img)
    # Subtle bevel border
    draw.rectangle([6, 6, w - 6, h - 6], outline=(165, 162, 152), width=6)
    draw.rectangle([14, 14, w - 14, h - 14], outline=(235, 233, 224), width=3)
    # Left fan grille circle
    cx, cy, r = 178, 194, 134
    draw.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=(155, 154, 146))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(42, 46, 50))
    # Fan blades silhouette inside
    for a in range(3):
        ang = math.radians(a * 120 + 25)
        bx = cx + int(math.cos(ang) * 72)
        by = cy + int(math.sin(ang) * 72)
        draw.ellipse([bx - 42, by - 42, bx + 42, by + 42], fill=(64, 68, 72))
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(95, 98, 100))
    # Concentric grille rings & radial bars
    for rr in [48, 78, 108, 132]:
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(192, 190, 182), width=4)
    for a in range(8):
        ang = math.radians(a * 45)
        draw.line([(cx, cy), (cx + int(math.cos(ang) * r), cy + int(math.sin(ang) * r))], fill=(182, 180, 172), width=3)
    # Right side control panel & badge
    draw.rectangle([344, 48, 476, 336], fill=(208, 206, 196), outline=(168, 166, 156), width=3)
    draw.rectangle([366, 74, 454, 104], fill=(42, 78, 112))
    # Vent slots
    for vy in range(150, 300, 18):
        draw.rectangle([364, vy, 456, vy + 7], fill=(115, 115, 110))
    add_painterly_noise(img, 6, 10)
    img.save(os.path.join(OUT_DIR, "ac_front.png"))


def make_shutter_corrugated():
    w, h = 512, 512
    img = Image.new("RGB", (w, h), (176, 178, 176))
    draw = ImageDraw.Draw(img)
    slat_h = 22
    for y in range(0, h, slat_h):
        # Bottom-to-top grime factor
        grime = max(0.0, (y - h * 0.55) / (h * 0.45)) * 28
        for dy in range(slat_h):
            yy = y + dy
            if yy >= h:
                break
            t = dy / slat_h
            # Slat highlight -> mid -> crisp shadow crease
            if t < 0.18:
                v = 204
            elif t < 0.72:
                v = int(186 - 24 * t)
            elif t < 0.88:
                v = 118
            else:
                v = 82
            v = int(max(40, v - grime))
            draw.line([(0, yy), (w, yy)], fill=(v, v + 2, v + 3))
    # Vertical side guide shadow
    draw.rectangle([0, 0, 18, h], fill=(95, 98, 100))
    draw.rectangle([w - 18, 0, w, h], fill=(95, 98, 100))
    # Lock handle near bottom center
    draw.rectangle([w // 2 - 42, h - 78, w // 2 + 42, h - 46], fill=(72, 74, 76), outline=(45, 46, 48), width=3)
    add_painterly_noise(img, 5, 11)
    img.save(os.path.join(OUT_DIR, "shutter_corrugated.png"))


def make_stucco(filename, base_rgb, streak_rgb, seed):
    w, h = 512, 512
    img = Image.new("RGB", (w, h), base_rgb)
    draw = ImageDraw.Draw(img)
    rng = random.Random(seed)
    # Seamless tileable soft painterly plaster dabs (wrap around edges!)
    for _ in range(320):
        rx = rng.randint(0, w - 1)
        ry = rng.randint(0, h - 1)
        rw = rng.randint(14, 46)
        rh = rng.randint(14, 46)
        delta = rng.randint(-9, 8)
        col = tuple(max(0, min(255, c + delta)) for c in base_rgb)
        for ox in (-w, 0, w):
            for oy in (-h, 0, h):
                if -rw < rx + ox < w + rw and -rh < ry + oy < h + rh:
                    draw.ellipse([rx + ox - rw, ry + oy - rh, rx + ox + rw, ry + oy + rh], fill=col)
    # Subtle fine vertical weathering wisps (tileable)
    for _ in range(45):
        sx = rng.randint(0, w - 1)
        sy = rng.randint(0, h - 1)
        sh = rng.randint(25, 85)
        sw = rng.randint(2, 5)
        for oy in (-h, 0, h):
            draw.rectangle([sx, sy + oy, sx + sw, sy + oy + sh], fill=streak_rgb)
    img = img.filter(ImageFilter.GaussianBlur(radius=3))
    add_painterly_noise(img, 4, seed)
    img.save(os.path.join(OUT_DIR, filename))


def make_window_glass(filename, warm=True):
    w, h = 512, 512
    img = Image.new("RGB", (w, h), (60, 70, 80))
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        if warm:
            # Top cool sky reflection -> warm golden sunset/amber interior glow below!
            r = int(88 + 152 * (t ** 0.85))
            g = int(102 + 88 * (t ** 0.9) - 25 * (t ** 2))
            b = int(124 - 45 * t)
        else:
            # Crisp anime sky blue reflection + soft warm lower room tint
            r = int(86 + 75 * (t ** 1.3))
            g = int(124 + 48 * (t ** 1.2))
            b = int(162 - 22 * t)
        draw.line([(0, y), (w, y)], fill=(max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b))))
    # Diagonal crisp anime glass highlight streaks
    overlay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.polygon([(60, 0), (150, 0), (0, 260), (0, 140)], fill=(255, 250, 235, 58))
    od.polygon([(200, 0), (245, 0), (35, 360), (0, 360)], fill=(255, 250, 235, 38))
    # Subtle curtain / interior silhouette near sides
    od.rectangle([0, 0, 68, h], fill=(32, 24, 22, 72))
    od.rectangle([w - 68, 0, w, h], fill=(32, 24, 22, 72))
    # Subtle interior warm ceiling glow
    if warm:
        od.ellipse([130, 180, 380, 440], fill=(255, 198, 105, 85))
    overlay = overlay.filter(ImageFilter.GaussianBlur(radius=6))
    img = Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB")
    img.save(os.path.join(OUT_DIR, filename))


def make_bg_building_windows():
    w, h = 512, 512
    img = Image.new("RGB", (w, h), (96, 126, 148))
    draw = ImageDraw.Draw(img)
    cols, rows = 6, 8
    cw, rh = w // cols, h // rows
    rng = random.Random(99)
    for r in range(rows):
        for c in range(cols):
            x0, y0 = c * cw + 8, r * rh + 10
            x1, y1 = (c + 1) * cw - 8, (r + 1) * rh - 10
            tone = rng.choice([(46, 74, 96), (56, 86, 110), (74, 104, 124), (112, 134, 146)])
            draw.rectangle([x0, y0, x1, y1], fill=tone, outline=(62, 86, 104), width=2)
            # Subtle sky reflection stripe
            draw.line([(x0 + 4, y0 + 6), (x1 - 4, y0 + 6)], fill=(138, 168, 188), width=3)
    add_painterly_noise(img, 4, 15)
    img.save(os.path.join(OUT_DIR, "bg_building_windows.png"))


if __name__ == "__main__":
    make_sign_tsubame_horiz()
    make_sign_ramen_side()
    make_noren_tsubame()
    make_sign_tsubame_vert()
    make_sign_open_vert()
    make_menu_aframe()
    make_sign_nikko_camera()
    make_sign_35film()
    make_sign_24h()
    make_ac_front()
    make_shutter_corrugated()
    make_stucco("stucco_cream.png", (218, 210, 188), (186, 178, 156), 21)
    make_stucco("stucco_sage.png", (104, 138, 124), (78, 108, 96), 22)
    make_stucco("stucco_slate.png", (58, 78, 96), (42, 58, 74), 23)
    make_window_glass("window_warm_sky.png", warm=True)
    make_window_glass("window_cool_sky.png", warm=False)
    make_bg_building_windows()
    print("Generated all textures in:", OUT_DIR)
