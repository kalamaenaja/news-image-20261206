#!/usr/bin/env python3
"""news-image-20261206 — fresh PIL generator (written 6 Dec 2026, post-opening).

LOCKED LAYOUT: 27 stories — 1 hero + 3 medium + 16 grid + 7 ticker.
1024x1024 PNG, deterministic (no randomness, no timestamps in the image).
Run: python3 build_image.py  -> writes entry.png next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Palette
PAPER   = (247, 245, 240)
INK     = (22, 35, 58)
NAVY    = (16, 35, 63)
NAVY2   = (24, 52, 92)
CARD    = (255, 255, 255)
BORDER  = (203, 210, 220)
RED     = (178, 34, 34)
AMBER   = (255, 176, 32)
GREY    = (90, 100, 114)
LIGHT   = (232, 236, 242)
TEAL    = (13, 110, 110)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(d, text, f, max_w):
    """Greedy word wrap by measured width."""
    lines, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def fit_lines(d, text, f, max_w, max_lines):
    """Wrap and hard-truncate with an ellipsis so text can never overflow."""
    lines = wrap(d, text, f, max_w)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        # trim last line until it fits with an ellipsis
        last = lines[-1]
        while last and d.textlength(last + "\u2026", font=f) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + "\u2026"
    return lines

def draw_block(d, x, y, w, lines, f, fill, leading):
    for i, ln in enumerate(lines):
        d.text((x, y + i * leading), ln, font=f, fill=fill)
    return y + len(lines) * leading

# ---------------------------------------------------------------- stories
HERO = {
    "kicker": "MIDDLE EAST  •  TOP STORY",
    "headline": "HORMUZ ON FIRE: TANKERS HIT, F-16 DOWN",
    "deck": ("IRGC claims five tankers ablaze in the strait; UKMTO logs four "
             "attacks off Fujairah. Desh Viraat hit, all 33 crew safe. "
             "A US F-16 goes down off Oman; its pilot is rescued."),
    "source": "Reuters  •  UKMTO  •  IRNA  •  CNN",
}

MEDIUMS = [
    {
        "kicker": "PAKISTAN",
        "headline": "REKO DIQ: 8 HOSTAGES EXECUTED",
        "deck": ("Gunmen kill 8 hostages at Barrick's Reko Diq mine \u2014 1 Australian, "
                 "2 South Africans, 5 Pakistanis. All 7 attackers killed."),
        "source": "CNN  •  AP  •  Reuters",
    },
    {
        "kicker": "UKRAINE WAR",
        "headline": "MI6: 600,000 RUSSIANS KILLED",
        "deck": ("MI6 chief Blaise Metreweli, at the Doha Forum: over 600,000 "
                 "Russian troops killed in Ukraine, 1.6m+ casualties in all."),
        "source": "CNN  •  AP",
    },
    {
        "kicker": "USA  •  ECONOMY",
        "headline": "US JOBS SHOCK: -6,000",
        "deck": ("November payrolls fall 6,000 vs +90,000 expected. Stocks "
                 "tumble: S&P -1.47%, Nasdaq -2.4%. Nvidia delays its 10-Q."),
        "source": "BLS  •  Reuters  •  WSJ",
    },
]

GRID = [
    ("UKRAINE",  "Kyiv dam targeted, 12 killed",
     "Russia hits Kaniv dam and Kyiv; 25 missiles, 123 drones. (Reuters; AP)"),
    ("INDONESIA", "Papua toll 64, calm urged",
     "62 dead in Papua, 2 in Kendari; 11,111 displaced. (Police)"),
    ("CHINA",    "Fujian tunnel fire kills 26",
     "Truck fire in an expressway tunnel in Fujian. (Xinhua)"),
    ("GAZA",     "Gaza camps flood, meningitis rises",
     "12 displacement camps flooded in storms as cases climb. (One Turn)"),
    ("GAMBIA",   "Gambia votes, count under way",
     "Barrow leads early reported tallies; result awaited. (Reuters)"),
    ("SPACE",    "Tianwen-2 samples asteroid",
     "China samples Kamo'oalewa, the smallest body ever sampled. (Wires)"),
    ("HEALTH",   "HIV drug reaches Zambia",
     "Generic lenacapavir, ~$40 a year, arrives via Global Fund. (News Obs.)"),
    ("USA",      "Trump renames forest for John Wayne",
     "San Bernardino forest + Santiago Peak renamed by order. (AP)"),
    ("SPORT",    "Utah stuns Texas Tech 34\u201333",
     "19-point comeback; Dampier 401 yds, 4 TDs; Utah to the CFP. (ESPN)"),
    ("F1",       "Hadjar takes first F1 pole",
     "1:23.956 at Abu Dhabi; champion Antonelli second. (FIA)"),
    ("NBA",      "Wemby drops 40",
     "Spurs beat Dallas 129\u2013122 in the NBA Cup; Flagg 38. (Yardbarker)"),
    ("EUROPE",   "EU gives Ukraine \u20ac10bn",
     "Military kit package; trilateral talks proposed. (Reuters)"),
    ("VENEZUELA", "Machado convoy stoned",
     "Stones, bottles thrown at opposition leader's convoy. (TRT)"),
    ("CLIMATE",  "El Ni\u00f1o strongest on record",
     "UN weather agency: strongest since records began in 1950. (One Turn)"),
    ("UFC",      "Kopylov stuns Adesanya",
     "UD 49\u201346, 48\u201347, 48\u201347 in Riyadh, on three days' notice. (UFC)"),
    ("SPORT",    "Wake Forest wins ACC 34\u201331",
     "First ACC title since 2006; No. 6 Miami beaten. (ESPN)"),
]

TICKER = [
    "Sarov blast: 5 dead at Russia's nuclear weapons centre",
    "RBI hikes to 6% \u2014 India's shock 50bp hike",
    "Klay passes Ray Allen \u2014 3rd all-time in threes",
    "Boise State wins Pac-12, 28\u201317 over San Diego State",
    "Illinois beats UConn 90\u201368 in Final Four rematch",
    "Saudi intercepts Houthi missile aimed at Riyadh",
    "Hezbollah protests turn tense in Beirut",
]

# ---------------------------------------------------------------- hero art
def draw_hero_art(d, x, y, w, h):
    """Burning tanker at dusk off Fujairah, PIL-drawn from primitives."""
    # dusk sky gradient: deep purple -> orange at the horizon
    top = (43, 27, 61)
    mid = (146, 52, 44)
    bot = (232, 114, 42)
    horizon = int(h * 0.62)
    for i in range(horizon):
        t = i / max(horizon - 1, 1)
        if t < 0.5:
            c = tuple(int(top[j] + (mid[j] - top[j]) * (t / 0.5)) for j in range(3))
        else:
            c = tuple(int(mid[j] + (bot[j] - mid[j]) * ((t - 0.5) / 0.5)) for j in range(3))
        d.line([(x, y + i), (x + w, y + i)], fill=c)
    # low sun
    sx, sy, sr = x + int(w * 0.72), y + horizon - 26, 17
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(255, 196, 66))
    d.ellipse([sx - sr - 6, sy - sr - 6, sx + sr + 6, sy + sr + 6],
              outline=(255, 196, 66, 90), width=2)
    # sea
    d.rectangle([x, y + horizon, x + w, y + h], fill=(14, 42, 63))
    for k in range(5):
        wy = y + horizon + 8 + k * 9
        d.line([(x + 8 + k * 13, wy), (x + 60 + k * 22, wy)],
               fill=(46, 94, 128), width=2)
    # tanker hull (black silhouette)
    hx0, hx1 = x + 18, x + w - 30
    hy = y + horizon - 6
    d.polygon([(hx0, hy), (hx1, hy), (hx1 - 14, hy + 26), (hx0 + 10, hy + 26)],
              fill=(10, 12, 16))
    d.rectangle([hx0 + 6, hy - 4, hx1 - 6, hy], fill=(28, 32, 40))
    # deck + superstructure
    d.rectangle([hx1 - 78, hy - 34, hx1 - 34, hy - 4], fill=(214, 218, 224))
    d.rectangle([hx1 - 72, hy - 44, hx1 - 40, hy - 34], fill=(240, 242, 245))
    d.rectangle([hx0 + 30, hy - 22, hx0 + 44, hy - 4], fill=(178, 34, 34))  # funnel
    # flames above midship
    fx = x + int(w * 0.42)
    for (dx, fh, col) in [(0, 52, (255, 122, 26)), (-16, 36, (255, 176, 32)),
                          (16, 38, (255, 176, 32)), (-30, 24, (255, 196, 66)),
                          (30, 26, (255, 196, 66))]:
        d.polygon([(fx + dx - 11, hy - 4), (fx + dx, hy - 4 - fh),
                   (fx + dx + 11, hy - 4)], fill=col)
    d.ellipse([fx - 9, hy - 30, fx + 9, hy - 12], fill=(255, 214, 90))
    # smoke (kept inside the panel: dy small, radii small)
    for (dx, dy, r) in [(-8, -40, 11), (6, -55, 13), (-2, -68, 15), (12, -80, 12)]:
        d.ellipse([fx + dx - r, hy + dy - r, fx + dx + r, hy + dy + r],
                  fill=(74, 74, 82))
    # rescue boat, lower right, with wake + light
    bx, by = x + w - 96, y + h - 30
    d.polygon([(bx, by), (bx + 56, by), (bx + 48, by + 12), (bx + 8, by + 12)],
              fill=(240, 242, 245))
    d.rectangle([bx + 18, by - 10, bx + 34, by], fill=(255, 122, 26))
    d.ellipse([bx + 24, by - 16, bx + 30, by - 10], fill=(255, 214, 90))
    d.line([(bx - 14, by + 14), (bx + 70, by + 14)], fill=(120, 170, 205), width=2)

# ---------------------------------------------------------------- build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- header (16..74)
    d.rounded_rectangle([20, 16, 1004, 74], radius=10, fill=NAVY)
    d.text((36, 28), "THE WORLD ON 6 DECEMBER 2026",
           font=font(FONT_B, 30), fill=(255, 255, 255))
    pill = "27 STORIES"
    pw = d.textlength(pill, font=font(FONT_B, 16)) + 24
    d.rounded_rectangle([1004 - 16 - pw, 28, 1004 - 16, 62], radius=16, fill=AMBER)
    d.text((1004 - 16 - pw + 12, 34), pill, font=font(FONT_B, 16), fill=NAVY)

    # ---- hero card (86..278)
    d.rounded_rectangle([20, 86, 1004, 278], radius=10, fill=CARD, outline=BORDER, width=1)
    draw_hero_art(d, 32, 96, 316, 168)
    tx = 368
    d.text((tx, 100), HERO["kicker"], font=font(FONT_B, 12), fill=RED)
    hl = fit_lines(d, HERO["headline"], font(FONT_B, 28), 1004 - 16 - tx, 2)
    y = draw_block(d, tx, 122, 0, hl, font(FONT_B, 28), INK, 34)
    dk = fit_lines(d, HERO["deck"], font(FONT_R, 15), 1004 - 16 - tx, 3)
    y = draw_block(d, tx, y + 8, 0, dk, font(FONT_R, 15), (52, 62, 78), 20)
    d.text((tx, y + 6), HERO["source"], font=font(FONT_R, 12), fill=GREY)

    # ---- mediums (290..442), 3 cards
    my, mh, mw, gap = 290, 152, 320, 12
    for i, m in enumerate(MEDIUMS):
        mx = 20 + i * (mw + gap)
        d.rounded_rectangle([mx, my, mx + mw, my + mh], radius=8,
                            fill=CARD, outline=BORDER, width=1)
        px, pw_ = mx + 14, mw - 28
        d.text((px, my + 10), m["kicker"], font=font(FONT_B, 11), fill=RED)
        hl = fit_lines(d, m["headline"], font(FONT_B, 18), pw_, 2)
        y = draw_block(d, px, my + 30, 0, hl, font(FONT_B, 18), INK, 22)
        dk = fit_lines(d, m["deck"], font(FONT_R, 13), pw_, 3)
        y = draw_block(d, px, y + 4, 0, dk, font(FONT_R, 13), (52, 62, 78), 17)
        d.text((px, y + 5), m["source"], font=font(FONT_R, 11), fill=GREY)

    # ---- grid (454..854): 4 cols x 4 rows
    gy, gh, gw, ggap = 454, 94, 240, 8
    for i, (region, head, deck) in enumerate(GRID):
        r, c = divmod(i, 4)
        gx = 20 + c * (gw + ggap)
        gyi = gy + r * (gh + ggap)
        d.rounded_rectangle([gx, gyi, gx + gw, gyi + gh], radius=7,
                            fill=CARD, outline=BORDER, width=1)
        px, pw_ = gx + 10, gw - 20
        d.text((px, gyi + 7), region, font=font(FONT_B, 10), fill=TEAL)
        hl = fit_lines(d, head, font(FONT_B, 14), pw_, 2)
        y = draw_block(d, px, gyi + 23, 0, hl, font(FONT_B, 14), INK, 17)
        dk = fit_lines(d, deck, font(FONT_R, 11), pw_, 2)
        draw_block(d, px, y + 2, 0, dk, font(FONT_R, 11), (52, 62, 78), 14)

    # ---- ticker (862..968), two columns
    d.rounded_rectangle([20, 862, 1004, 968], radius=8, fill=NAVY2)
    d.text((36, 870), "ALSO TODAY", font=font(FONT_B, 13), fill=AMBER)
    for i, t in enumerate(TICKER):
        col, row = divmod(i, 4)
        tx2 = 36 if col == 0 else 520
        d.text((tx2, 892 + row * 19), "\u2022  " + t, font=font(FONT_R, 12),
               fill=(235, 238, 243))

    # ---- footer (976..1006)
    foot = ("Times are UTC  •  All drawings made in code  •  Sources: Reuters, AP, "
            "CNN, BBC, BLS, UFC, ESPN, FIA")
    fw = d.textlength(foot, font=font(FONT_R, 11))
    d.text(((W - fw) / 2, 978), foot, font=font(FONT_R, 11), fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    build()
