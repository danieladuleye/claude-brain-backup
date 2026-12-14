import os
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_gas_station\textures"
os.makedirs(OUT_DIR, exist_ok=True)

FONT_BOLD = r"C:\Windows\Fonts\GOTHICB.TTF"
FONT_FALLBACK = r"C:\Windows\Fonts\YuGothB.ttc"


def get_font(size):
    for p in (FONT_BOLD, FONT_FALLBACK):
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def draw_centered(draw, box, text, font, fill, stroke_width=0, stroke_fill=None):
    x0, y0, x1, y1 = box
    bb = draw.textbbox((0, 0), text, font=font, stroke_width=stroke_width)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx = x0 + (x1 - x0 - tw) / 2 - bb[0]
    ty = y0 + (y1 - y0 - th) / 2 - bb[1]
    draw.text((tx, ty), text, font=font, fill=fill, stroke_width=stroke_width, stroke_fill=stroke_fill)


def add_grain(img, strength=5, seed=1):
    rng = random.Random(seed)
    px = img.load()
    w, h = img.size
    for y in range(0, h, 2):
        for x in range(0, w, 2):
            r, g, b = px[x, y][:3]
            d = rng.randint(-strength, strength)
            nr, ng, nb = max(0, min(255, r + d)), max(0, min(255, g + d)), max(0, min(255, b + d))
            for dy in range(2):
                for dx in range(2):
                    if x + dx < w and y + dy < h:
                        px[x + dx, y + dy] = (nr, ng, nb)
    return img


def make_sign_mart():
    w, h = 1024, 280
    img = Image.new("RGB", (w, h), (26, 76, 94))
    draw = ImageDraw.Draw(img)
    # Racing stripes top & bottom
    draw.rectangle([0, 0, w, 28], fill=(218, 56, 42))
    draw.rectangle([0, h - 28, w, h], fill=(242, 174, 46))
    draw.rectangle([22, 42, w - 22, h - 42], outline=(244, 238, 222), width=6)
    # Retro 5-point vector polygon star emblem on left (zero font glyph dependency!)
    cx, cy = 150, h // 2
    draw.ellipse([cx - 66, cy - 66, cx + 66, cy + 66], fill=(218, 56, 42), outline=(248, 240, 220), width=6)
    star_pts = []
    for i in range(10):
        ang = math.radians(-90 + i * 36)
        r = 46 if i % 2 == 0 else 20
        star_pts.append((cx + math.cos(ang) * r, cy + math.sin(ang) * r))
    draw.polygon(star_pts, fill=(252, 232, 150), outline=(140, 32, 22))
    draw_centered(draw, (226, 44, w - 36, h - 44), "STAR MART", get_font(128), (252, 248, 238), stroke_width=3, stroke_fill=(14, 40, 50))
    add_grain(img, 5, 1)
    img.save(os.path.join(OUT_DIR, "sign_mart_fascia.png"))


def make_sign_fuel():
    w, h = 1024, 240
    img = Image.new("RGB", (w, h), (242, 236, 222))
    draw = ImageDraw.Draw(img)
    # Bold teal + coral + amber canopy stripes
    draw.rectangle([0, 0, w, 46], fill=(218, 56, 42))
    draw.rectangle([0, 46, w, 68], fill=(244, 176, 46))
    draw.rectangle([0, h - 40, w, h], fill=(24, 74, 92))
    draw_centered(draw, (80, 68, w - 80, h - 42), "STAR FUEL", get_font(104), (24, 74, 92), stroke_width=2, stroke_fill=(24, 74, 92))
    add_grain(img, 4, 2)
    img.save(os.path.join(OUT_DIR, "sign_fuel_canopy.png"))


def make_sign_pylon():
    w, h = 512, 1024
    img = Image.new("RGB", (w, h), (24, 34, 44))
    draw = ImageDraw.Draw(img)
    # Outer cream bezel
    draw.rectangle([0, 0, w - 1, h - 1], outline=(238, 232, 218), width=18)
    # Top coral-red brand header
    draw.rectangle([18, 18, w - 18, 250], fill=(216, 54, 40))
    draw.rectangle([18, 250, w - 18, 274], fill=(244, 176, 46))
    draw_centered(draw, (24, 28, w - 24, 150), "GAS", get_font(112), (252, 248, 238), stroke_width=3, stroke_fill=(110, 22, 18))
    draw_centered(draw, (24, 155, w - 24, 242), "STAR FUEL", get_font(52), (255, 224, 140))

    # 3 glowing LED fuel price rows
    rows = [
        ("REG", "3.49", (72, 245, 130)),
        ("PLUS", "3.79", (255, 218, 72)),
        ("SUPER", "4.09", (255, 108, 72)),
    ]
    y = 310
    for label, price, led_col in rows:
        draw.rounded_rectangle([36, y, w - 36, y + 165], radius=14, fill=(14, 18, 22), outline=(65, 78, 92), width=4)
        draw.text((56, y + 48), label, font=get_font(48), fill=(215, 222, 230))
        draw.text((228, y + 26), price, font=get_font(96), fill=led_col)
        y += 190

    # Bottom MART 24/7 strip
    draw.rectangle([18, h - 120, w - 18, h - 18], fill=(26, 82, 100))
    draw_centered(draw, (24, h - 116, w - 24, h - 22), "MART OPEN 24/7", get_font(44), (250, 246, 232))
    add_grain(img, 4, 3)
    img.save(os.path.join(OUT_DIR, "sign_pylon_prices.png"))


def make_pump_screen():
    w, h = 512, 512
    img = Image.new("RGB", (w, h), (30, 36, 42))
    draw = ImageDraw.Draw(img)
    # Upper green backlit LCD display
    draw.rounded_rectangle([28, 26, w - 28, 240], radius=14, fill=(18, 44, 36), outline=(120, 132, 140), width=6)
    draw.text((54, 48), "SALE $", font=get_font(34), fill=(130, 225, 175))
    draw.text((190, 36), "24.80", font=get_font(76), fill=(110, 255, 165))
    draw.line([(48, 132), (w - 48, 132)], fill=(45, 92, 74), width=3)
    draw.text((54, 152), "GALLONS", font=get_font(30), fill=(130, 225, 175))
    draw.text((220, 144), "7.105", font=get_font(66), fill=(150, 255, 195))

    # 3 Octane grade selector buttons (87, 89, 93)
    grades = [
        ("87", "3.49", (240, 192, 42)),
        ("89", "3.79", (236, 128, 38)),
        ("93", "4.09", (215, 52, 42)),
    ]
    bw = 136
    for i, (oct_num, pr, col) in enumerate(grades):
        x0 = 32 + i * 156
        draw.rounded_rectangle([x0, 275, x0 + bw, 476], radius=12, fill=col, outline=(240, 236, 224), width=5)
        draw_centered(draw, (x0, 286, x0 + bw, 390), oct_num, get_font(68), (22, 20, 18))
        draw.rectangle([x0 + 10, 405, x0 + bw - 10, 462], fill=(24, 28, 32))
        draw_centered(draw, (x0 + 10, 405, x0 + bw - 10, 462), pr, get_font(36), (248, 244, 228))
    add_grain(img, 4, 4)
    img.save(os.path.join(OUT_DIR, "pump_screen.png"))


def make_sign_ice():
    w, h = 512, 256
    img = Image.new("RGB", (w, h), (235, 242, 246))
    draw = ImageDraw.Draw(img)
    draw.rectangle([12, 12, w - 12, h - 12], outline=(38, 118, 178), width=10)
    draw_centered(draw, (20, 20, w - 20, h - 20), "ICE", get_font(156), (32, 114, 176), stroke_width=4, stroke_fill=(18, 66, 110))
    add_grain(img, 4, 5)
    img.save(os.path.join(OUT_DIR, "sign_ice.png"))


def make_sign_open():
    w, h = 512, 256
    img = Image.new("RGB", (w, h), (24, 18, 34))
    draw = ImageDraw.Draw(img)
    draw.rounded_rectangle([18, 18, w - 18, h - 18], radius=24, outline=(72, 220, 255), width=12)
    draw_centered(draw, (24, 24, w - 24, h - 24), "OPEN", get_font(132), (255, 84, 68), stroke_width=4, stroke_fill=(255, 195, 120))
    img.save(os.path.join(OUT_DIR, "sign_open_neon.png"))


def make_drinks_cooler():
    w, h = 512, 512
    img = Image.new("RGB", (w, h), (225, 236, 244))
    draw = ImageDraw.Draw(img)
    palette = [(218, 48, 42), (42, 138, 212), (56, 178, 86), (244, 168, 36), (168, 62, 182), (242, 232, 210)]
    rng = random.Random(77)
    for row in range(6):
        y0 = 18 + row * 82
        # Shelf bar
        draw.rectangle([0, y0 + 66, w, y0 + 76], fill=(95, 108, 118))
        # Colorful soda cans / bottles
        for col_i in range(14):
            x0 = 14 + col_i * 35
            c = palette[(row + col_i // 2) % len(palette)]
            bh = rng.choice([46, 54, 58])
            draw.rounded_rectangle([x0, y0 + 66 - bh, x0 + 26, y0 + 66], radius=5, fill=c, outline=(40, 44, 50), width=2)
    # Cooler door mullions
    for mx in [w // 3, (2 * w) // 3]:
        draw.rectangle([mx - 8, 0, mx + 8, h], fill=(42, 48, 56))
    draw.rectangle([0, 0, w - 1, h - 1], outline=(42, 48, 56), width=12)
    img.save(os.path.join(OUT_DIR, "drinks_cooler.png"))


def make_stucco_cream():
    w, h = 512, 512
    base = (228, 220, 200)
    img = Image.new("RGB", (w, h), base)
    draw = ImageDraw.Draw(img)
    rng = random.Random(31)
    for _ in range(280):
        rx, ry = rng.randint(0, w - 1), rng.randint(0, h - 1)
        rw, rh = rng.randint(16, 48), rng.randint(16, 48)
        d = rng.randint(-8, 7)
        col = tuple(max(0, min(255, c + d)) for c in base)
        for ox in (-w, 0, w):
            for oy in (-h, 0, h):
                if -rw < rx + ox < w + rw and -rh < ry + oy < h + rh:
                    draw.ellipse([rx + ox - rw, ry + oy - rh, rx + ox + rw, ry + oy + rh], fill=col)
    img = img.filter(ImageFilter.GaussianBlur(radius=3))
    add_grain(img, 4, 31)
    img.save(os.path.join(OUT_DIR, "stucco_cream.png"))


def make_ac_front():
    w, h = 512, 384
    img = Image.new("RGB", (w, h), (218, 216, 208))
    draw = ImageDraw.Draw(img)
    draw.rectangle([6, 6, w - 6, h - 6], outline=(160, 158, 150), width=6)
    cx, cy, r = 178, 194, 134
    draw.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], fill=(150, 148, 142))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(42, 46, 52))
    for a in range(3):
        ang = math.radians(a * 120 + 25)
        bx, by = cx + int(math.cos(ang) * 72), cy + int(math.sin(ang) * 72)
        draw.ellipse([bx - 42, by - 42, bx + 42, by + 42], fill=(64, 68, 74))
    draw.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(95, 98, 102))
    for rr in [48, 78, 108, 132]:
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=(192, 190, 182), width=4)
    for a in range(8):
        ang = math.radians(a * 45)
        draw.line([(cx, cy), (cx + int(math.cos(ang) * r), cy + int(math.sin(ang) * r))], fill=(182, 180, 172), width=3)
    draw.rectangle([344, 48, 476, 336], fill=(208, 206, 198), outline=(165, 163, 155), width=3)
    draw.rectangle([366, 74, 454, 104], fill=(28, 78, 98))
    for vy in range(150, 300, 18):
        draw.rectangle([364, vy, 456, vy + 7], fill=(115, 115, 112))
    add_grain(img, 5, 10)
    img.save(os.path.join(OUT_DIR, "ac_front.png"))


if __name__ == "__main__":
    make_sign_mart()
    make_sign_fuel()
    make_sign_pylon()
    make_pump_screen()
    make_sign_ice()
    make_sign_open()
    make_drinks_cooler()
    make_stucco_cream()
    make_ac_front()
    print("Generated all Gas Station textures in:", OUT_DIR)
