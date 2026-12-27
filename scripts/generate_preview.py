"""Generate 1200x630 social-preview image for the tax-benefit-map site.

Output: ../preview.png
"""
import json
import re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from bidi.algorithm import get_display

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "preview.png"
DATA_JS = ROOT / "data.js"


def load_settlements():
    """Parse data.js: extract [name, rate, ceil, lat, lng] tuples."""
    text = DATA_JS.read_text(encoding="utf-8")
    arr_start = text.index("[", text.index("const D"))
    arr_text = text[arr_start:]
    arr_text = arr_text.rstrip().rstrip(";")
    return json.loads(arr_text)

W, H = 1200, 630

BG = (245, 244, 239)
ACCENT = (4, 52, 44)
ACCENT_BG = (225, 245, 238)
TEXT = (26, 26, 26)
TEXT_SECONDARY = (102, 102, 102)
TEXT_TERTIARY = (153, 153, 153)

RATE_COLORS = {
    7:  (250, 199, 117),
    10: (239, 159, 39),
    12: (186, 117, 23),
    14: (216, 90, 48),
    16: (226, 75, 74),
    18: (163, 45, 45),
    20: (80, 19, 19),
}

FONT_REG = r"C:\Windows\Fonts\arial.ttf"
FONT_BOLD = r"C:\Windows\Fonts\arialbd.ttf"


def load_font(path, size):
    return ImageFont.truetype(path, size)


def rtl(text: str) -> str:
    return get_display(text)


def draw_text_rtl(draw, xy, text, font, fill, anchor="ra"):
    draw.text(xy, rtl(text), font=font, fill=fill, anchor=anchor)


def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Top accent bar
    draw.rectangle([0, 0, W, 8], fill=ACCENT)

    # --- LEFT: real settlement coords mapped to the canvas so the dots form Israel's shape ---
    all_settlements = load_settlements()
    total = len(all_settlements)
    # Settlements without a known location have null coordinates.
    settlements = [row for row in all_settlements if row[3] is not None]
    lats = [row[3] for row in settlements]
    lngs = [row[4] for row in settlements]
    lat_min, lat_max = min(lats), max(lats)
    lng_min, lng_max = min(lngs), max(lngs)

    box_x0, box_y0, box_x1, box_y1 = 40, 110, 500, 580
    box_w = box_x1 - box_x0
    box_h = box_y1 - box_y0
    geo_w = lng_max - lng_min
    geo_h = lat_max - lat_min
    aspect_geo = geo_h / geo_w
    aspect_box = box_h / box_w
    if aspect_geo > aspect_box:
        scale = box_h / geo_h
        offset_x = box_x0 + (box_w - geo_w * scale) / 2
        offset_y = box_y0
    else:
        scale = box_w / geo_w
        offset_x = box_x0
        offset_y = box_y0 + (box_h - geo_h * scale) / 2

    for name, rate, ceil, lat, lng in settlements:
        x = offset_x + (lng - lng_min) * scale
        y = offset_y + (lat_max - lat) * scale
        radius = 3 if rate < 14 else 4 if rate < 18 else 5
        color = RATE_COLORS[rate]
        draw.ellipse([x - radius, y - radius, x + radius, y + radius], fill=color, outline=(255, 255, 255), width=1)

    # --- RIGHT: text block (RTL — anchored to right edge x=1140) ---
    right_x = 1140
    f_kicker = load_font(FONT_BOLD, 22)
    f_title = load_font(FONT_BOLD, 58)
    f_title2 = load_font(FONT_BOLD, 58)
    f_sub = load_font(FONT_REG, 26)
    f_stat_num = load_font(FONT_BOLD, 48)
    f_stat_lbl = load_font(FONT_REG, 18)
    f_footer = load_font(FONT_REG, 20)

    # Kicker
    kicker_box_w = 220
    kicker_h = 38
    draw.rounded_rectangle([right_x - kicker_box_w, 80, right_x, 80 + kicker_h], radius=10, fill=ACCENT_BG)
    draw_text_rtl(draw, (right_x - 14, 80 + kicker_h / 2), "מס הכנסה · 2026", f_kicker, fill=ACCENT, anchor="rm")

    # Title
    draw_text_rtl(draw, (right_x, 150), "מפת הטבות מס", f_title, fill=TEXT)
    draw_text_rtl(draw, (right_x, 220), "ליישובים מוטבים", f_title2, fill=TEXT)

    # Subtitle
    draw_text_rtl(draw, (right_x, 310), f"כל {total} היישובים · שיעורי הטבה 7%-20%", f_sub, fill=TEXT_SECONDARY)
    draw_text_rtl(draw, (right_x, 348), "מחשבון חיסכון אישי לפי משכורת ויישוב", f_sub, fill=TEXT_SECONDARY)

    # Stats row (right-aligned)
    stats = [
        (str(total), "יישובים"),
        ("20%", "שיעור מקס׳"),
        ("₪53.5K", "חיסכון שנתי"),
    ]
    stat_w = 200
    stat_gap = 16
    stat_y = 420
    cur_x = right_x
    for num, lbl in stats:
        x0 = cur_x - stat_w
        y0 = stat_y
        x1 = cur_x
        y1 = stat_y + 110
        draw.rounded_rectangle([x0, y0, x1, y1], radius=14, fill=(255, 255, 255), outline=(0, 0, 0, 20), width=1)
        draw_text_rtl(draw, (x1 - 16, y0 + 14), num, f_stat_num, fill=ACCENT, anchor="ra")
        draw_text_rtl(draw, (x1 - 16, y0 + 78), lbl, f_stat_lbl, fill=TEXT_SECONDARY, anchor="ra")
        cur_x -= stat_w + stat_gap

    # Footer (right-aligned site URL on left, source on right)
    draw_text_rtl(draw, (right_x, 580), "מבוסס על נתוני רשות המסים", f_footer, fill=TEXT_TERTIARY)
    draw.text((60, 580), "myitzhak.github.io/tax-benefit-map-il", font=f_footer, fill=TEXT_TERTIARY)

    img.save(OUT, "PNG", optimize=True)
    print(f"Wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
