#!/usr/bin/env python3
"""Render the front page for Friday 4 December 2026 as entry.png.

Deterministic: no clock, no unseeded randomness, no network.
Run:  python3 render.py   (writes entry.png next to this file)
"""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (163, 51, 39)
BLUE = (30, 58, 95)
GOLD = (201, 162, 39)
GREY = (85, 85, 85)
LIGHT = (235, 228, 210)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_hero(x0, y0, x1, y1):
    """Night skyline of Kyiv: St Sophia domes, smoke, fire glow, half-mast flag.

    Renders into its own cropped image so nothing outside the hero band
    is touched; the caller pastes it at (x0, y0).
    """
    w, h = x1 - x0, y1 - y0
    hero = Image.new("RGB", (w, h), PAPER)
    d = ImageDraw.Draw(hero)
    rng = random.Random(20261204)
    # sky gradient
    for y in range(h):
        t = y / max(1, h - 1)
        r = int(13 + (34 - 13) * t)
        g = int(27 + (52 - 27) * t)
        b = int(46 + (78 - 46) * t)
        d.line([(0, y), (w, y)], fill=(r, g, b))
    # stars
    for _ in range(46):
        sx = rng.randint(8, w - 8)
        sy = rng.randint(6, 70)
        s = rng.choice([1, 1, 2])
        d.ellipse([sx, sy, sx + s, sy + s], fill=(220, 225, 235))
    # moon
    d.ellipse([w - 118, 14, w - 78, 54], fill=(238, 232, 205))
    d.ellipse([w - 108, 20, w - 82, 46], fill=(52, 74, 104))
    # fire glow behind skyline (orange, layered)
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for cx, cy, rx, ry, a in [
        (272, h - 8, 240, 90, 70),
        (272, h - 4, 150, 60, 110),
        (732, h - 10, 200, 80, 60),
        (732, h - 6, 120, 52, 100),
    ]:
        gd.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(255, 122, 26, a))
    hero = Image.alpha_composite(hero.convert("RGBA"), glow).convert("RGB")
    d = ImageDraw.Draw(hero)
    # far skyline (darker blue-grey)
    far = [(0, h - 66), (60, h - 66), (60, h - 96), (110, h - 96),
           (110, h - 72), (180, h - 72), (180, h - 104),
           (240, h - 104), (240, h - 60), (420, h - 60),
           (420, h - 88), (470, h - 88), (470, h - 64),
           (640, h - 64), (640, h - 98), (700, h - 98),
           (700, h - 70), (830, h - 70), (830, h - 92),
           (890, h - 92), (890, h - 62), (w, h - 62), (w, h), (0, h)]
    d.polygon(far, fill=(24, 38, 58))
    # St Sophia bell tower + golden domes, left of centre (fit inside h)
    tx = 430
    d.rectangle([tx, h - 140, tx + 34, h - 60], fill=(16, 26, 42))
    d.polygon([(tx - 6, h - 140), (tx + 17, h - 158), (tx + 40, h - 140)],
              fill=(16, 26, 42))
    d.ellipse([tx + 10, h - 166, tx + 24, h - 152], fill=GOLD)
    d.rectangle([tx + 15, h - 172, tx + 19, h - 160], fill=GOLD)
    for dx, dw, dh in [(350, 46, 120), (500, 38, 104), (560, 30, 88)]:
        bx = dx
        d.rectangle([bx, h - dh, bx + dw, h - 60], fill=(16, 26, 42))
        d.ellipse([bx + 4, h - dh - 26, bx + dw - 4, h - dh + 6], fill=GOLD)
        d.rectangle([bx + dw // 2 - 2, h - dh - 32, bx + dw // 2 + 2, h - dh - 20],
                    fill=GOLD)
    # near skyline with lit windows
    near = [(0, h - 40), (90, h - 40), (90, h - 58),
            (150, h - 58), (150, h - 34), (250, h - 34),
            (250, h - 52), (330, h - 52), (330, h - 30),
            (620, h - 30), (620, h - 56), (700, h - 56),
            (700, h - 36), (820, h - 36), (820, h - 54),
            (900, h - 54), (900, h - 32), (w, h - 32), (w, h), (0, h)]
    d.polygon(near, fill=(10, 17, 29))
    for _ in range(60):
        wx = rng.randint(6, w - 12)
        wy = rng.randint(h - 56, h - 8)
        if rng.random() < 0.5:
            d.rectangle([wx, wy, wx + 4, wy + 5],
                        fill=(255, 190, 90) if rng.random() < 0.7 else (180, 200, 230))
    # smoke columns (soft grey, rising from the fire)
    smoke = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    sd = ImageDraw.Draw(smoke)
    for cx, top, wdt in [(272, 30, 46), (732, 44, 40), (92, 60, 30)]:
        for i in range(7):
            yy = h - 40 - i * 16
            off = (i % 2) * 10 - 5
            sd.ellipse([cx - wdt // 2 + off, yy - 14, cx + wdt // 2 + off, yy + 14],
                       fill=(150, 150, 150, 46))
    hero = Image.alpha_composite(hero.convert("RGBA"), smoke).convert("RGB")
    d = ImageDraw.Draw(hero)
    # flames at the base of the glow
    for fx, fh in [(242, 26), (272, 34), (302, 22), (707, 24), (734, 32), (762, 20)]:
        d.polygon([(fx - 10, h - 30), (fx, h - 30 - fh), (fx + 10, h - 30)],
                  fill=(255, 140, 40))
        d.polygon([(fx - 5, h - 30), (fx, h - 30 - fh + 12), (fx + 5, h - 30)],
                  fill=(255, 210, 90))
    # half-mast flag pole, right side
    px = w - 60
    d.rectangle([px, 58, px + 4, h - 30], fill=(8, 12, 20))
    d.rectangle([px + 4, 78, px + 44, 90], fill=(0, 87, 184))
    d.rectangle([px + 4, 90, px + 44, 102], fill=(255, 215, 0))
    d.ellipse([px - 2, 52, px + 10, 62], fill=GOLD)
    return hero


STORIES = [
    ("WAR", "Houthi strike kills four Syrian officers",
     "Attack on a Saudi base; navy chief among dead."),
    ("WAR", "Gaza force to deploy within 60 days",
     "500 troops to deploy, based at Rafah."),
    ("TECH", "US Senate grills Nvidia chief",
     "Questioned over chip smuggling to China."),
    ("TECH", "Tech giants warn AI may break encryption",
     "OpenAI, Google, Apple and others sound alarm."),
    ("MARKETS", "Bitcoin hits a two-year low",
     "Lowest in two years on AI and quantum fears."),
    ("WORLD", "Five die at Russian nuclear site",
     "No radiation threat, officials say."),
    ("WORLD", "Kremlin reads out 'fake' call transcript",
     "Paris and London deny the published call."),
    ("WORLD", "Trump signs permitting overhaul",
     "Signs overhaul; promotes Keystone XL pipeline."),
    ("WORLD", "Trump grants 63 pardons",
     "63 pardons and commutations in one day."),
    ("WORLD", "Nepal declares 3,915 flood missing dead",
     "Toll from August glacier floods now 5,366."),
    ("WORLD", "Kim Jong Un heads home by armoured train",
     "Returns after a state visit to China."),
    ("MARKETS", "Oil falls about $2 a barrel",
     "Brent crude near $92.94 as prices slide."),
    ("WORLD", "US allows military aid to Syria",
     "Washington allows aid; Damascus welcomes it."),
    ("WORLD", "Venezuela opposition leader returns",
     "Edmundo Gonzalez comes home from exile."),
    ("WAR", "Russia threatens Poland over missile plan",
     "Moscow warns Warsaw over the missile plan."),
    ("WAR", "Rubio: Russia 'not serious' on peace",
     "Tells closed NATO meeting Moscow is stalling."),
    ("SCIENCE", "Europa Clipper swings by Earth",
     "Flies past Earth for a boost to Jupiter."),
    ("WORLD", "TikTok deletes migration posts in Senegal",
     "Removed at police request amid deadly crossings."),
    ("WORLD", "Al Green files impeachment articles",
     "Congressman files articles over the Iran war."),
    ("WAR", "Three tankers hit by mines in Hormuz",
     "US turns back 163 ships after mine strikes."),
    ("TECH", "DoorDash confirms AI-aided breach",
     "AI-assisted intrusion leaked customer data."),
    ("TECH", "EU Commission IT outage hits staff",
     "Thousands of staff unable to work."),
    ("MARKETS", "German power prices spike",
     "Peak hit 994 euros per MWh on 3 December."),
    ("WORLD", "Estonia to ban Russian property buys",
     "Ban on Russian, Belarusian buyers from 2027."),
    ("WORLD", "Manchester arena evacuated in CS scare",
     "Evacuated over a suspected CS spray incident."),
    ("WORLD", "Jurong Island silo fire: seven treated",
     "Seven treated after a fire on Jurong Island."),
    ("WORLD", "Duterte testifies at impeachment trial",
     "Vice-President testifies in impeachment trial."),
    ("CULTURE", "Hanukkah begins as Kyiv mourns",
     "First candle lit on Hanukkah's first night."),
    ("CULTURE", "'Project Hail Mary' tops critics' list",
     "Named best film by National Board of Review."),
    ("CULTURE", "Actor Chi McBride dies at 65",
     "Star of 'Boston Public' dies aged 65."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin

    # --- masthead ---
    d.rectangle([0, 0, W, 5], fill=INK)
    f_mast = font(SERIF_B, 92)
    d.text((W / 2, 12), "THE WORLD", font=f_mast, fill=INK, anchor="ma")
    f_date = font(SANS_B, 33)
    d.text((W / 2, 112), "FRIDAY, 4 DECEMBER 2026", font=f_date, fill=RED, anchor="ma")
    f_tag = font(SERIF_I, 20)
    d.text((W / 2, 152), "One day's world news, in one image", font=f_tag, fill=GREY,
           anchor="ma")
    d.line([(mx, 180), (W - mx, 180)], fill=INK, width=2)

    # --- hero illustration ---
    img.paste(draw_hero(mx, 188, W - mx, 356), (mx, 188))
    d = ImageDraw.Draw(img)
    d.rectangle([mx, 356, W - mx, 358], fill=INK)

    # --- hero kicker + headline + deck ---
    f_kick = font(SANS_B, 16)
    d.text((mx, 368), "KYIV  —  DAY OF MOURNING", font=f_kick, fill=RED)
    f_head = font(SERIF_B, 45)
    d.text((mx, 392), "KYIV MOURNS AS THE BOMBS FALL", font=f_head, fill=INK)
    d.text((mx, 442), "FOR A THIRD DAY", font=f_head, fill=INK)
    f_deck = font(SERIF, 19)
    deck = ("A mall in Obolon is hit, four killed; the National Opera is damaged and "
            "its bass, Oleksandr Melnyk, is dead. Fourteen killed in two days of strikes.")
    dl = wrap(d, deck, f_deck, W - 2 * mx)
    y = 500
    for line in dl[:2]:
        d.text((mx, y), line, font=f_deck, fill=INK)
        y += 24
    d.line([(mx, 552), (W - mx, 552)], fill=INK, width=2)
    d.line([(mx, 556), (W - mx, 556)], fill=INK, width=1)

    # --- story grid: 3 columns x 10 ---
    # Layout per row (42 px): section label + headline line 1 on one line,
    # headline line 2 below, summary line last. Column rules separate columns.
    f_lab = font(SANS_B, 12)
    f_h = font(SANS_B, 14)
    f_s = font(SANS, 12)
    col_w = (W - 2 * mx - 2 * 20) // 3
    row_h = 42
    top = 566
    for cx in (mx + col_w + 10, mx + 2 * col_w + 30):
        d.line([(cx, top), (cx, top + 10 * row_h - 4)], fill=(210, 203, 186), width=1)
    for i, (sec, head, summ) in enumerate(STORIES):
        col = i // 10
        row = i % 10
        x = mx + col * (col_w + 20)
        y = top + row * row_h
        colour = RED if sec in ("WAR",) else (BLUE if sec in ("TECH", "SCIENCE") else GREY)
        label = sec + "  "
        lw = d.textlength(label, font=f_lab)
        d.text((x, y), label, font=f_lab, fill=colour)
        hl = wrap(d, head, f_h, col_w - lw)
        d.text((x + lw, y), hl[0], font=f_h, fill=INK)
        if len(hl) > 1:
            d.text((x, y + 15), hl[1], font=f_h, fill=INK)
        sl = wrap(d, summ, f_s, col_w)
        if sl:
            d.text((x, y + 30), sl[0], font=f_s, fill=GREY)

    # --- footer ---
    d.line([(mx, 994), (W - mx, 994)], fill=INK, width=1)
    f_foot = font(SANS, 13)
    d.text((W / 2, 1002),
           "Sources: AP, Reuters, BBC, The Wall Street Journal, Just Security, The Straits Times",
           font=f_foot, fill=GREY, anchor="ma")

    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
