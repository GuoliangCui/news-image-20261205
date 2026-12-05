#!/usr/bin/env python3
"""Compose entry.png for the news-image-20261205 make.fun entry.

Takes the text-free 2x2 panel illustration generated for this entry and
lays it out as a newspaper front page: a masthead naming the day, and a
caption bar under each panel naming the story it shows.

Stories (all reported on 5 December 2026):
  top-left     Sarov, Russia: explosion at the nuclear research centre, 5 dead
  top-right    Kyiv: Russian strikes kill 25, German embassy building damaged
  bottom-left  Bitcoin in free fall, crashing under $50,000
  bottom-right Papua, Indonesia: unrest death toll reaches 62
"""
from PIL import Image, ImageDraw, ImageFont

SRC = "panels.png"
OUT = "entry.png"

W = H = 1024
PAPER = (247, 243, 234)
INK = (18, 26, 46)
RED = (178, 34, 30)
BAR = (18, 26, 46)

BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
DISP_BOLD = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_font(draw, text, path, start, min_size, max_width):
    size = start
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_width:
            return f
        size -= 2
    return font(path, min_size)


def main():
    img = Image.open(SRC).convert("RGB")
    sw, sh = img.size
    qw, qh = sw // 2, sh // 2
    quads = [
        img.crop((0, 0, qw, qh)),
        img.crop((qw, 0, sw, qh)),
        img.crop((0, qh, qw, sh)),
        img.crop((qw, qh, sw, sh)),
    ]
    captions = [
        "SAROV, RUSSIA — BLAST AT NUCLEAR CENTRE KILLS 5",
        "KYIV — RUSSIAN STRIKES KILL 25, EMBASSY HIT",
        "BITCOIN IN FREE FALL — CRASHES UNDER $50,000",
        "PAPUA, INDONESIA — UNREST DEATH TOLL HITS 62",
    ]

    page = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(page)

    # Masthead
    f_title = fit_font(d, "THE WORLD TODAY", DISP_BOLD, 64, 30, W - 48)
    d.text((24, 14), "THE WORLD TODAY", font=f_title, fill=INK)
    f_date = fit_font(d, "FRIDAY · 5 DECEMBER 2026", BOLD, 40, 24, W - 48)
    d.text((24, 84), "FRIDAY · 5 DECEMBER 2026", font=f_date, fill=RED)
    d.line([(0, 138), (W, 138)], fill=INK, width=4)

    # Grid
    margin, gutter = 12, 12
    grid_top, grid_bottom = 150, H - 12
    pw = (W - 2 * margin - gutter) // 2
    rh = (grid_bottom - grid_top - gutter) // 2
    cap_h = 58
    pic_h = rh - cap_h

    for i, (quad, cap) in enumerate(zip(quads, captions)):
        col, row = i % 2, i // 2
        x = margin + col * (pw + gutter)
        y = grid_top + row * (rh + gutter)
        # center-crop the quadrant to the picture box ratio
        target = pw / pic_h
        qw2, qh2 = quad.size
        ratio = qw2 / qh2
        if ratio > target:
            nw = int(qh2 * target)
            x0 = (qw2 - nw) // 2
            crop = quad.crop((x0, 0, x0 + nw, qh2))
        else:
            nh = int(qw2 / target)
            y0 = (qh2 - nh) // 2
            crop = quad.crop((0, y0, qw2, y0 + nh))
        page.paste(crop.resize((pw, pic_h)), (x, y))
        # caption bar
        d.rectangle([x, y + pic_h, x + pw, y + pic_h + cap_h], fill=BAR)
        f_cap = fit_font(d, cap, BOLD, 23, 15, pw - 16)
        tw = d.textlength(cap, font=f_cap)
        d.text((x + (pw - tw) / 2, y + pic_h + (cap_h - f_cap.size) / 2 - 2),
               cap, font=f_cap, fill=(255, 255, 255))

    page.save(OUT, optimize=True)
    print("wrote", OUT, page.size)


if __name__ == "__main__":
    main()
