#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page (local render only).

The judged entry is entry.png, rendered here with Pillow from
stories reported on 3 December 2026 in the Reuters world news
summary. main.py (stdlib only) copies the finished PNG to the
output directory at grade time; this script is not run by the
grader. Layout: a newspaper front page -- masthead with the
date, one lead story, six panels across regions and fields,
and a footer ticker of further stories from the same day.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (247, 242, 231)
INK = (24, 24, 28)
RED = (178, 34, 34)
NAVY = (27, 48, 92)
GOLD = (184, 134, 11)
TEAL = (16, 105, 105)
GREY = (96, 96, 104)
PANEL = (255, 253, 248)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, max_w, fill=INK, leading=1.18):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def panel(draw, x, y, w, h, colour):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 8], fill=colour)


def kicker(draw, x, y, place, colour):
    draw.text((x, y), place, font=font(SANS_B, 19), fill=colour)
    return y + 26


def icon_skyline(draw, x, y, w, colour):
    """City skyline under interceptor arcs (Kyiv lead)."""
    base = y + 92
    heights = [46, 70, 38, 82, 56, 66, 42]
    bw = w // len(heights)
    for i, bh in enumerate(heights):
        bx = x + i * bw + 3
        draw.rectangle([bx, base - bh, bx + bw - 6, base], fill=colour)
        for wy in range(base - bh + 8, base - 6, 12):
            draw.rectangle([bx + 5, wy, bx + 10, wy + 5], fill=(250, 214, 90))
    draw.line([x, base, x + w, base], fill=INK, width=3)
    for cx in (x + w // 3, x + 2 * w // 3):
        draw.arc([cx - 90, y - 6, cx + 90, y + 74], start=200, end=340, fill=RED, width=4)
        draw.ellipse([cx - 5, y + 18, cx + 5, y + 28], fill=RED)


def icon_chip(draw, x, y, s, colour):
    draw.rectangle([x, y, x + s, y + s], outline=colour, width=4)
    draw.rectangle([x + s // 4, y + s // 4, x + 3 * s // 4, y + 3 * s // 4], fill=colour)
    for i in range(4):
        px = x + 8 + i * (s - 16) // 3
        draw.line([px, y - 10, px, y], fill=colour, width=3)
        draw.line([px, y + s, px, y + s + 10], fill=colour, width=3)
        py = y + 8 + i * (s - 16) // 3
        draw.line([x - 10, py, x, py], fill=colour, width=3)
        draw.line([x + s, py, x + s + 10, py], fill=colour, width=3)


def icon_flags(draw, x, y, colour_a, colour_b):
    for dx, col in ((0, colour_a), (64, colour_b)):
        draw.line([x + dx, y, x + dx, y + 72], fill=INK, width=4)
        draw.rectangle([x + dx, y, x + dx + 44, y + 28], fill=col)


def icon_smoke(draw, x, y, colour):
    draw.rectangle([x, y + 58, x + 30, y + 92], fill=colour)
    draw.rectangle([x + 38, y + 40, x + 66, y + 92], fill=colour)
    for cx, cy, r in ((x + 52, y + 26, 20), (x + 76, y + 12, 15), (x + 34, y + 8, 12)):
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 150, 158))


def icon_waves(draw, x, y, w, colour):
    for row in range(3):
        yy = y + row * 20
        pts = []
        for i in range(25):
            px = x + i * w // 24
            py = yy + (7 if i % 2 else -7)
            pts.append((px, py))
        draw.line(pts, fill=colour, width=4)


def icon_houses(draw, x, y, colour):
    for dx in (0, 52, 104):
        draw.rectangle([x + dx, y + 26, x + dx + 40, y + 62], outline=colour, width=3)
        draw.polygon([(x + dx - 3, y + 26), (x + dx + 20, y + 8), (x + dx + 43, y + 26)], fill=colour)
    draw.line([x + 8, y + 70, x + 140, y + 14], fill=RED, width=4)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 128], fill=INK)
    title = "THE WORLD TODAY"
    tf = font(SERIF, 56)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 16), title, font=tf, fill=(255, 255, 255))
    sub = "Thursday, 3 December 2026  -  the day's world news on one page"
    sf = font(SANS_B, 22)
    sw = d.textlength(sub, font=sf)
    d.text(((W - sw) / 2, 86), sub, font=sf, fill=(250, 214, 90))

    # Lead story: Kyiv
    panel(d, 24, 148, 566, 372, RED)
    y = kicker(d, 44, 166, "KYIV  -  UKRAINE WAR", RED)
    y = text_block(d, 44, y, "Russian strikes kill at least 17", font(SERIF, 38), 526)
    icon_skyline(d, 60, y + 8, 500, NAVY)
    y = y + 118
    y = text_block(
        d, 44, y,
        "Zelenskiy appeals for more air defences, with 60 Patriot "
        "interceptors awaiting US approval. A drone strike hit Kyiv's "
        "National Opera, killing an orchestra member.",
        font(SANS, 20), 526,
    )

    # Right column
    rx, rw = 610, 390
    panel(d, rx, 148, rw, 186, GOLD)
    y = kicker(d, rx + 18, 164, "BEIJING  -  DIPLOMACY", GOLD)
    y = text_block(d, rx + 18, y, "Kim Jong Un in Beijing", font(SERIF, 27), rw - 36)
    icon_flags(d, rx + 20, y + 6, RED, NAVY)
    text_block(
        d, rx + 156, y + 4,
        "Xi welcomes Kim on the first state visit by a North Korean "
        "leader since 1982.",
        font(SANS, 16), rw - 174,
    )

    panel(d, rx, 342, rw, 186, TEAL)
    y = kicker(d, rx + 18, 358, "WASHINGTON  -  AI CHIPS", TEAL)
    y = text_block(d, rx + 18, y, "Nvidia chief back on the Hill", font(SERIF, 27), rw - 36)
    icon_chip(d, rx + 28, y + 12, 54, TEAL)
    text_block(
        d, rx + 120, y + 4,
        "Huang and Nvidia's top lawyer face questions on AI chips "
        "reaching China.",
        font(SANS, 16), rw - 138,
    )

    panel(d, rx, 536, rw, 186, NAVY)
    y = kicker(d, rx + 18, 552, "WEST BANK  -  CRACKDOWN", NAVY)
    y = text_block(d, rx + 18, y, "Six settler outposts demolished", font(SERIF, 27), rw - 36)
    icon_houses(d, rx + 20, y + 8, NAVY)
    text_block(
        d, rx + 186, y + 4,
        "Troops dismantled six unauthorised outposts near Ramallah; "
        "13 settlers arrested.",
        font(SANS, 16), rw - 204,
    )

    # Bottom row
    by, bh = 536, 252
    panel(d, 24, by, 272, bh, RED)
    y = kicker(d, 40, by + 16, "RIYADH  -  BREAKING", RED)
    y = text_block(d, 40, y, "Boom and smoke in Riyadh", font(SERIF, 24), 240)
    icon_smoke(d, 44, y + 4, GREY)
    text_block(
        d, 40, y + 100,
        "Smoke rose over Olaya on Thursday after a loud boom; "
        "emergency vehicles rushed in.",
        font(SANS, 15), 240,
    )

    panel(d, 312, by, 272, bh, GOLD)
    y = kicker(d, 328, by + 16, "SUDAN  -  CIVIL WAR", GOLD)
    y = text_block(d, 328, y, "UAE quits Sudan peace group", font(SERIF, 24), 240)
    text_block(
        d, 328, y + 6,
        "The Emirates pulled out of the four-country group brokering an "
        "end to Sudan's civil war, leaving a faltering effort in doubt. "
        "The war since April 2023 has displaced millions.",
        font(SANS, 16), 240,
    )

    # Tijuana panel spans the bottom left
    panel(d, 24, 804, 560, 196, TEAL)
    y = kicker(d, 44, 820, "TIJUANA  -  STORMS", TEAL)
    y = text_block(d, 44, y, "Floodwaters sweep the border city", font(SERIF, 29), 520)
    icon_waves(d, 48, y + 10, 220, TEAL)
    text_block(
        d, 292, y + 2,
        "Pacific storms flooded Tijuana's streets, stranding "
        "motorists and forcing rescues.",
        font(SANS, 17), 272,
    )

    panel(d, 610, 730, 390, 62, GREY)
    d.text((628, 740), "OSLO  -  NOBEL", font=font(SANS_B, 16), fill=GREY)
    text_block(
        d, 628, 762,
        "Peace Prize chief denied a new term.",
        font(SANS, 15), 356,
    )

    # Footer ticker
    d.rectangle([600, 804, 1000, 1000], fill=INK)
    d.text((620, 820), "ALSO TODAY", font=font(SANS_B, 20), fill=(250, 214, 90))
    text_block(
        d, 620, 852,
        "Germany plans a 6.7bn euro space-defence package. A US judge "
        "approved a $35m Epstein-estate settlement. Senegal asked TikTok "
        "to remove migrant-boat content amid deaths at sea.",
        font(SANS, 17), 360, fill=(255, 255, 255),
    )
    d.text((620, 972), "As reported 3 Dec 2026 (Reuters).", font=font(SANS, 14), fill=(200, 200, 210))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
