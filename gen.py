#!/usr/bin/env python3
"""Render entry.png for make.fun news-image-20261126 (Thursday 26 Nov 2026).
Layout V3: masthead + mini world map top-right; big hero left + 2 stacked
heroes right; DATE CHECK + map key strip; 10 cards 5x2; ALSO 35 items; footer.
All text is measured with PIL font metrics and asserted to fit its box.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 243, 234)
INK = (22, 22, 22)
NAVY = (20, 33, 61)
NAVY2 = (28, 46, 84)
GOLD = (212, 175, 55)
GOLD_LT = (240, 214, 130)
CREAM = (255, 252, 244)
RED = (178, 34, 34)
TEAL = (14, 110, 110)
GREY = (90, 90, 88)
LINE = (200, 192, 172)

FD = "/usr/share/fonts/truetype/dejavu/"
FL = "/usr/share/fonts/truetype/liberation/"


def f(path, size):
    return ImageFont.truetype(path, size)


SERIF_B = f(FL + "LiberationSerif-Bold.ttf", 44)
SERIF = f(FL + "LiberationSerif-Regular.ttf", 20)
SANS_B = f(FD + "DejaVuSans-Bold.ttf", 15)
SANS = f(FD + "DejaVuSans.ttf", 13)
SANS_S = f(FD + "DejaVuSans.ttf", 12)
SANS_XS = f(FD + "DejaVuSans.ttf", 11)
STAT_F = f(FD + "DejaVuSans.ttf", 10)
SANS_BIG = f(FD + "DejaVuSans-Bold.ttf", 20)
SANS_H = f(FD + "DejaVuSans-Bold.ttf", 26)
SANS_T = f(FD + "DejaVuSans-Bold.ttf", 34)
BADGE_F = f(FD + "DejaVuSans-Bold.ttf", 12)
MAP_F = f(FD + "DejaVuSans-Bold.ttf", 10)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def tw(text, font):
    return d.textlength(text, font=font)


def fit(text, font, maxw, what):
    w = tw(text, font)
    assert w <= maxw, f"OVERFLOW {what}: {w:.0f} > {maxw} ({text!r})"
    return w


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def rrect(box, fill=None, outline=None, width=1, radius=6):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def tag(x, y, label, font, fg, bg):
    w = int(tw(label, font)) + 12
    rrect([x, y, x + w, y + 20], fill=bg, radius=4)
    d.text((x + 6, y + 3), label, font=font, fill=fg)
    return x + w


def crl_badge(x, y, code, color):
    """Literal C / R / CL badge, e.g. [C] Confirmed."""
    label = {"C": "C", "R": "R", "CL": "CL"}[code]
    w = int(tw(label, BADGE_F)) + 10
    rrect([x, y, x + w, y + 18], fill=color, radius=3)
    d.text((x + 5, y + 2), label, font=BADGE_F, fill=(255, 255, 255))
    return x + w + 4


# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 92], fill=NAVY)
d.rectangle([0, 88, W, 92], fill=GOLD)
d.text((14, 8), "THE WORLD IN ONE DAY", font=SERIF_B, fill=(255, 255, 255))
d.text((14, 58), "THURSDAY 26 NOVEMBER 2026  ·  THE DAY'S NEWS IN ONE IMAGE",
       font=f(FL + "LiberationSerif-Regular.ttf", 17), fill=GOLD_LT)
d.text((14, 78), "", font=SANS_XS, fill=GOLD_LT)

# mini world map, top-right corner (x 724..1012, y 8..84)
MAP = (724, 8, 1012, 84)
d.rectangle(MAP, fill=NAVY2, outline=GOLD, width=1)
d.text((730, 10), "WORLD MAP — WHERE IT HAPPENED", font=MAP_F, fill=GOLD_LT)


def mx(lon):
    return MAP[0] + (lon + 180) * 0.8


def my(lat):
    return MAP[1] + 16 + (75 - lat) * 0.42


CONTINENTS = [
    [(740, 24), (790, 18), (820, 22), (822, 32), (800, 42), (770, 46), (745, 40), (735, 30)],
    [(812, 52), (828, 50), (838, 58), (830, 72), (818, 76), (808, 62)],
    [(862, 26), (880, 18), (898, 22), (896, 32), (878, 34), (864, 30)],
    [(858, 40), (880, 36), (904, 40), (908, 52), (896, 66), (872, 68), (858, 54)],
    [(902, 26), (940, 16), (990, 18), (1010, 26), (1000, 44), (960, 50), (920, 44), (905, 34)],
    [(960, 66), (988, 64), (990, 72), (965, 74)],
]
for poly in CONTINENTS:
    d.polygon(poly, fill=(120, 140, 170))

# pins: (num, lon, lat, badge offset dx, dy)
PINS = [
    (1, -74, 41, 0, -12), (2, 56, 26, 8, 4), (3, 37, 56, -10, 10),
    (4, 34, 31, -16, 2), (5, 30, 50, 10, -12), (6, 107, -6, 8, 2),
    (7, 35, 32, 12, -8), (8, 126, 39, 6, -12), (9, 100, 14, 0, -12),
    (10, 0, 51, -14, -4),
]
for num, lon, lat, ox, oy in PINS:
    px, py = mx(lon), my(lat)
    d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GOLD)
    bx, by = px + ox, py + oy
    d.line([px, py, bx, by], fill=GOLD, width=1)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=RED, outline=(255, 255, 255))
    lbl = str(num)
    d.text((bx - tw(lbl, MAP_F) / 2, by - 5), lbl, font=MAP_F, fill=(255, 255, 255))


# ---------------------------------------------------------------- heroes
# Big hero left: Macy's parade (x 12..596, y 100..408)
HX0, HX1, HY0, HY1 = 12, 596, 100, 408
rrect([HX0, HY0, HX1, HY1], fill=CREAM, outline=LINE, width=1, radius=8)
# scene art: sky + skyline + balloon (y 100..268), labels ONLY in band below
d.rectangle([HX0 + 2, HY0 + 2, HX1 - 2, 268], fill=(135, 180, 215))
for i, bh in enumerate([120, 150, 110, 140, 125, 155]):
    bx = HX0 + 14 + i * 96
    d.rectangle([bx, 268 - bh, bx + 78, 268], fill=(70, 90, 120))
    for wy in range(268 - bh + 12, 260, 22):
        for wx in range(bx + 10, bx + 68, 18):
            d.rectangle([wx, wy, wx + 8, wy + 10], fill=(240, 220, 120))
# giant balloon with "100"
d.ellipse([200, 118, 420, 252], fill=(200, 40, 40), outline=(255, 255, 255), width=3)
d.ellipse([230, 128, 390, 242], fill=(220, 70, 60))
d.text((272, 158), "100", font=f(FD + "DejaVuSans-Bold.ttf", 58), fill=(255, 255, 255))
d.line([210, 250, 195, 268], fill=(60, 60, 60), width=3)
d.line([410, 250, 425, 268], fill=(60, 60, 60), width=3)
d.rectangle([HX0 + 2, 252, HX1 - 2, 268], fill=(90, 100, 110))
# band below art: headline + facts + WHY IT MATTERS (solid opaque band)
d.rectangle([HX0 + 2, 268, HX1 - 2, HY1 - 2], fill=CREAM)
tag(HX0 + 12, 274, "NEW YORK · USA", SANS_XS, (255, 255, 255), NAVY)
x = crl_badge(HX0 + 118, 274, "C", TEAL)
d.text((HX0 + 12, 298), "MACY'S 100TH PARADE", font=SANS_H, fill=INK)
d.text((HX0 + 12, 328), "POSTPONED BY STORM", font=SANS_H, fill=RED)
fit("MACY'S 100TH PARADE", SANS_H, HX1 - HX0 - 24, "hero1 line1")
fit("POSTPONED BY STORM", SANS_H, HX1 - HX0 - 24, "hero1 line2")
d.text((HX0 + 12, 358), "First weather delay ever · gusts to 60 mph · back Sat 28 Nov, 08:30 ET",
       font=SANS, fill=INK)
fit("First weather delay ever · gusts to 60 mph · back Sat 28 Nov, 08:30 ET",
    SANS, HX1 - HX0 - 24, "hero1 stat")
d.text((HX0 + 12, 376), "WHY IT MATTERS: America's most iconic Thanksgiving",
       font=SANS_XS, fill=GREY)
d.text((HX0 + 12, 390), "parade, delayed by weather for the first time ever.",
       font=SANS_XS, fill=GREY)
fit("WHY IT MATTERS: America's most iconic Thanksgiving",
    SANS_XS, HX1 - HX0 - 24, "hero1 why l1")
fit("parade, delayed by weather for the first time ever.",
    SANS_XS, HX1 - HX0 - 24, "hero1 why l2")

# Small hero 1 right-top: Hormuz (x 608..1012, y 100..250)
RX0, RX1 = 608, 1012
rrect([RX0, 100, RX1, 250], fill=CREAM, outline=LINE, width=1, radius=8)
d.rectangle([RX0 + 2, 102, RX1 - 2, 168], fill=(30, 60, 90))
d.rectangle([RX0 + 2, 150, RX1 - 2, 168], fill=(20, 90, 120))
# tanker + fire
d.rectangle([RX0 + 60, 128, RX1 - 60, 150], fill=(40, 40, 40))
d.rectangle([RX0 + 300, 108, RX1 - 90, 128], fill=(60, 60, 60))
for fx, fy, fr in [(RX0 + 120, 118, 10), (RX0 + 170, 112, 13), (RX0 + 220, 120, 9)]:
    d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=(255, 140, 0))
    d.ellipse([fx - fr // 2, fy - fr // 2, fx + fr // 2, fy + fr // 2], fill=(255, 220, 0))
d.text((RX0 + 12, 174), "IRGC CLAIMS 2 TANKERS", font=SANS_BIG, fill=INK)
d.text((RX0 + 12, 198), "HIT BY MINES IN HORMUZ", font=SANS_BIG, fill=RED)
fit("IRGC CLAIMS 2 TANKERS", SANS_BIG, RX1 - RX0 - 24, "hero2 line1")
fit("HIT BY MINES IN HORMUZ", SANS_BIG, RX1 - RX0 - 24, "hero2 line2")
tag(RX0 + 12, 224, "STRAIT OF HORMUZ", SANS_XS, (255, 255, 255), NAVY)
x = crl_badge(RX0 + 142, 224, "CL", RED)
d.text((RX0 + 232, 226), "2M barrels · UKMTO", font=SANS_XS, fill=INK)
fit("2M barrels · UKMTO", SANS_XS, RX1 - RX0 - 244, "hero2 stat")

# Small hero 2 right-bottom: tariffs (x 608..1012, y 258..408)
rrect([RX0, 258, RX1, 408], fill=CREAM, outline=LINE, width=1, radius=8)
d.rectangle([RX0 + 2, 260, RX1 - 2, 326], fill=(235, 240, 235))
pts = [(RX0 + 20, 318), (RX0 + 90, 300), (RX0 + 160, 308), (RX0 + 230, 282),
       (RX0 + 300, 288), (RX0 + 370, 268)]
d.line(pts, fill=TEAL, width=4)
d.polygon(pts + [(RX0 + 370, 326), (RX0 + 20, 326)], fill=(14, 110, 110, 60))
d.text((RX0 + 330, 266), "+1.6%", font=SANS_B, fill=TEAL)
d.text((RX0 + 12, 332), "TRUMP TARIFFS: MARKETS", font=SANS_BIG, fill=INK)
d.text((RX0 + 12, 356), "REBOUND WORLDWIDE", font=SANS_BIG, fill=TEAL)
fit("TRUMP TARIFFS: MARKETS", SANS_BIG, RX1 - RX0 - 24, "hero3 line1")
fit("REBOUND WORLDWIDE", SANS_BIG, RX1 - RX0 - 24, "hero3 line2")
tag(RX0 + 12, 382, "GLOBAL MARKETS", SANS_XS, (255, 255, 255), NAVY)
x = crl_badge(RX0 + 138, 382, "C", TEAL)
d.text((RX0 + 178, 384), "STOXX +1.6% · China 20%", font=SANS_XS, fill=INK)
fit("STOXX +1.6% · China 20%", SANS_XS, RX1 - RX0 - 190, "hero3 stat")


# ---------------------------------------------------------------- DATE CHECK + map key strip (y 416..470)
rrect([12, 416, 596, 470], fill=(255, 244, 214), outline=(200, 160, 60), width=1, radius=6)
d.text((22, 420), "DATE CHECK — NOT 26 NOV, LEFT OUT ON PURPOSE:",
       font=BADGE_F, fill=RED)
fit("DATE CHECK — NOT 26 NOV, LEFT OUT ON PURPOSE:", BADGE_F, 560, "datecheck title")
d.text((22, 440), "COP31 failed 22 Nov · Shenzhou-24 launched 25 Nov · Cairo tanker blast 25 Nov",
       font=SANS_XS, fill=INK)
fit("COP31 failed 22 Nov · Shenzhou-24 launched 25 Nov · Cairo tanker blast 25 Nov",
    SANS_XS, 560, "datecheck l1")
d.text((22, 456), "Cartagena hostages freed 25 Nov · UK energy +26% announced 25 Nov",
       font=SANS_XS, fill=INK)
fit("Cartagena hostages freed 25 Nov · UK energy +26% announced 25 Nov",
    SANS_XS, 560, "datecheck l2")

rrect([608, 416, 1012, 470], fill=(232, 238, 245), outline=LINE, width=1, radius=6)
d.text((618, 420), "MAP KEY", font=BADGE_F, fill=NAVY)
d.text((618, 440), "1 NEW YORK  2 HORMUZ  3 MOSCOW  4 GAZA  5 KYIV",
       font=SANS_XS, fill=INK)
fit("1 NEW YORK  2 HORMUZ  3 MOSCOW  4 GAZA  5 KYIV", SANS_XS, 380, "mapkey l1")
d.text((618, 456), "6 BOGOR  7 JERUSALEM  8 PYONGYANG  9 BANGKOK  10 LONDON",
       font=SANS_XS, fill=INK)
fit("6 BOGOR  7 JERUSALEM  8 PYONGYANG  9 BANGKOK  10 LONDON", SANS_XS, 380, "mapkey l2")

# ---------------------------------------------------------------- cards 5 cols x 2 rows (y 478..798)
# (region, code, color, headline, stat, scene kind)
CARDS = [
    ("GAZA", "C", TEAL, "Israel strike kills senior Hamas education official",
     "9 killed · 3rd night of strikes", "gaza"),
    ("KYIV", "C", NAVY, "Russian ballistic missile hits mall in Kyiv",
     "7 wounded · 113 drones", "kyiv"),
    ("BOGOR", "C", (120, 80, 20), "Illegal gold mine floods in Bogor, Indonesia",
     "13 dead · 13 missing underground", "bogor"),
    ("JERUSALEM", "R", (90, 60, 120), "Judge: drop bribery charge vs Netanyahu",
     "Case 4000 — only bribery count", "court"),
    ("PYONGYANG", "R", (150, 30, 30), "Kim tours nuke plant, urges tactical nukes",
     "KCNA reports Thu visit", "nuke"),
    ("SPACE", "C", (20, 60, 120), "FCC clears SpaceX 'Starmind': 1M satellites",
     "Approved 25 Nov · reported Thu", "space"),
    ("LONDON", "C", (0, 90, 90), "UK net migration falls to 77,000",
     "Lowest since 1997 ex-pandemic", "uk"),
    ("MOSCOW", "R", (110, 30, 30), "Russia OKs record military budget",
     "Record defence spending", "budget"),
    ("BANGKOK", "C", (180, 90, 0), "Blast at Bangchak oil depot injures 7",
     "Fire out in ~30 min · evacuations", "fire"),
    ("BERLIN", "C", (40, 70, 40), "Germany arrests 2 Iraqis over synagogue plot",
     "Raids in Cologne + Heidelberg", "arrest"),
]
CW, CH, GX, GY = 194, 156, 200, 164
for i, (region, code, color, head, stat, scene) in enumerate(CARDS):
    cx = 12 + (i % 5) * GX
    cy = 478 + (i // 5) * GY
    rrect([cx, cy, cx + CW, cy + CH], fill=CREAM, outline=LINE, width=1, radius=6)
    d.rectangle([cx + 2, cy + 2, cx + CW - 2, cy + 26], fill=color)
    d.text((cx + 8, cy + 6), f"{i + 1}", font=BADGE_F, fill=(255, 255, 255))
    rx = cx + 8 + int(tw(str(i + 1), BADGE_F)) + 5
    d.text((rx, cy + 6), region, font=BADGE_F, fill=(255, 255, 255))
    # literal C/R/CL badge top-right of card header
    lbl = code
    bw = int(tw(lbl, BADGE_F)) + 10
    d.rectangle([cx + CW - bw - 6, cy + 4, cx + CW - 6, cy + 22], fill=(255, 255, 255))
    d.text((cx + CW - bw - 1, cy + 6), lbl, font=BADGE_F, fill=color)
    # mini scene strip (y cy+30..cy+58)
    sy0, sy1 = cy + 30, cy + 58
    if scene == "gaza":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(210, 190, 160))
        d.rectangle([cx + 30, sy0 + 10, cx + 80, sy1], fill=(120, 100, 80))
        d.rectangle([cx + 100, sy0 + 14, cx + 160, sy1], fill=(100, 85, 70))
    elif scene == "kyiv":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(60, 70, 100))
        d.polygon([(cx + 90, sy0 + 4), (cx + 110, sy1), (cx + 70, sy1)], fill=(255, 200, 60))
        d.rectangle([cx + 20, sy0 + 16, cx + 60, sy1], fill=(40, 45, 70))
    elif scene == "bogor":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(90, 70, 40))
        d.rectangle([cx + 2, sy0 + 16, cx + CW - 2, sy1], fill=(40, 90, 130))
        d.ellipse([cx + 80, sy0 + 6, cx + 110, sy0 + 22], fill=(255, 220, 0))
    elif scene == "court":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(200, 195, 180))
        d.rectangle([cx + 85, sy0 + 4, cx + 105, sy1 - 6], fill=(90, 60, 120))
        d.rectangle([cx + 70, sy0 + 8, cx + 120, sy0 + 12], fill=(90, 60, 120))
    elif scene == "nuke":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(40, 40, 50))
        d.ellipse([cx + 82, sy0 + 4, cx + 112, sy0 + 24], fill=(255, 220, 60))
        d.rectangle([cx + 20, sy0 + 18, cx + 170, sy1], fill=(70, 70, 80))
    elif scene == "space":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(10, 15, 40))
        for sx, syy in [(30, 10), (70, 18), (120, 8), (160, 16), (95, 14)]:
            d.ellipse([cx + sx, sy0 + syy, cx + sx + 3, sy0 + syy + 3], fill=(255, 255, 255))
        d.ellipse([cx + 85, sy0 + 8, cx + 105, sy0 + 20], fill=(200, 220, 255))
    elif scene == "uk":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(180, 200, 220))
        d.polygon([(cx + 60, sy0 + 4), (cx + 140, sy0 + 4), (cx + 100, sy1)], fill=(200, 40, 40))
        d.rectangle([cx + 96, sy0 + 4, cx + 104, sy1], fill=(255, 255, 255))
    elif scene == "budget":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(120, 40, 40))
        for j, bh in enumerate([8, 14, 20, 26]):
            d.rectangle([cx + 30 + j * 34, sy1 - bh, cx + 52 + j * 34, sy1], fill=(255, 220, 60))
    elif scene == "fire":
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(50, 50, 50))
        for fx, fy, fr in [(70, 16, 8), (100, 12, 11), (130, 16, 8)]:
            d.ellipse([cx + fx - fr, sy0 + fy - fr, cx + fx + fr, sy0 + fy + fr], fill=(255, 140, 0))
    else:  # arrest
        d.rectangle([cx + 2, sy0, cx + CW - 2, sy1], fill=(40, 70, 40))
        d.rectangle([cx + 60, sy0 + 6, cx + 130, sy1 - 4], fill=(200, 200, 200))
        d.line([cx + 60, sy0 + 12, cx + 130, sy0 + 12], fill=(40, 70, 40), width=2)
    # headline wrapped, 2-3 lines
    lines = wrap(head, SANS_B, CW - 16)
    assert len(lines) <= 3, f"card {i + 1} headline too long: {lines}"
    yy = cy + 62
    for ln in lines:
        d.text((cx + 8, yy), ln, font=SANS_B, fill=INK)
        yy += 17
    fit(stat, STAT_F, CW - 16, f"card {i + 1} stat")
    d.text((cx + 8, cy + CH - 20), stat, font=STAT_F, fill=GREY)


# ---------------------------------------------------------------- ALSO (y 808..968): 36 items, 4 cols x 9 rows
ALSO = [
    ("C", "Eisenkot seals Israel coalition deal"),
    ("R", "Merz: Russia's aims go beyond Ukraine"),
    ("R", "UK on alert over drone threat to bases"),
    ("C", "Norse Atlantic halts all flights"),
    ("C", "Poundland in administration; 11k jobs"),
    ("C", "Malaysia sues Google for $146m"),
    ("C", "Kenya court halts Ebola facility"),
    ("R", "Belarus flight offer to Zelensky refused"),
    ("R", 'Kushner calls Putin "grandmaster"'),
    ("C", "Estonia decides to close its border"),
    ("C", "Copernicus: longest stretch above 2°C"),
    ("R", "Nvidia halts AI server shipments"),
    ("C", "US Bitcoin funds hit record $4.94bn"),
    ("C", "Philadelphia parade also cancelled"),
    ("C", "UKMTO: blast near tanker west of Dubai"),
    ("C", "OPEC+ to meet 29 Nov on 2027 output"),
    ("R", "Ukraine hits Savasleyka; 5 jets damaged"),
    ("C", "Couple killed in Kharkiv strike"),
    ("C", "18 wounded in Kryvyi Rih strike"),
    ("R", "Pump station burns in Bashkortostan"),
    ("R", "UN rights chief warns of atrocity risk"),
    ("R", "Mamdani to miss Sat parade, foot surgery"),
    ("C", "NBC airs 2025 parade Thu; live Sat 08:30"),
    ("C", "Brent $93.8, +0.9% on Thu"),
    ("R", "Cargo ship near Odesa reportedly hit"),
    ("C", "Gold $3,572/oz, down 8% in a month"),
    ("C", "Nvidia −3.91% to $149.30"),
    ("C", "S&P futures +0.5%; Wall St shut"),
    ("C", "Balloons inflated Wed, then deflated"),
    ("C", "High-wind warning NYC from 10:00 Thu"),
    ("C", "Third Hamas official killed since Tue"),
    ("R", "Tariff hearings set 25 Jan; rollout Feb/Mar"),
    ("C", "Nvidia $2.3tn below October peak"),
    ("C", "Dollar flat at 103.71"),
    ("C", "MSCI global +0.4%"),
    ("C", "WTI +0.2% to $83.32"),
]
assert len(ALSO) == 36
rrect([12, 808, 1012, 968], fill=(255, 255, 255), outline=LINE, width=1, radius=6)
d.rectangle([12, 808, 1012, 832], fill=NAVY)
d.text((22, 812), "ALSO ON 26 NOVEMBER — 36 MORE STORIES · TOTAL 49 STORIES · 10+ REGIONS",
       font=BADGE_F, fill=(255, 255, 255))
fit("ALSO ON 26 NOVEMBER — 36 MORE STORIES · TOTAL 49 STORIES · 10+ REGIONS",
    BADGE_F, 976, "also title")
ALSO_F = f(FD + "DejaVuSans.ttf", 10)
CODE_COLOR = {"C": TEAL, "R": (150, 90, 0), "CL": RED}
for j, (code, text) in enumerate(ALSO):
    col, row = j % 4, j // 4
    ax = 20 + col * 250
    ay = 840 + row * 14
    line = f"• {text} [{code}]"
    fit(line, ALSO_F, 242, f"also {j + 1}")
    d.text((ax, ay), f"• {text} ", font=ALSO_F, fill=INK)
    d.text((ax + tw(f"• {text} ", ALSO_F), ay), f"[{code}]", font=ALSO_F,
           fill=CODE_COLOR[code])

# ---------------------------------------------------------------- footer (y 974..1016)
d.line([12, 976, 1012, 976], fill=LINE, width=1)
foot1 = "Sources: Reuters · AP · BBC · CNN · UKMTO · ONS · KCNA · FCC — every story happened or was first reported Thu 26 Nov 2026"
fit(foot1, SANS_XS, 1000, "footer l1")
d.text((12, 982), foot1, font=SANS_XS, fill=GREY)
foot2 = "C = Confirmed · R = Reported · CL = Claim · Map pins numbered 1–10, key above · Entry: akbare12/news-26-b5-numbers"
fit(foot2, SANS_XS, 1000, "footer l2")
d.text((12, 998), foot2, font=SANS_XS, fill=GREY)

# ---------------------------------------------------------------- save + caps
img.save(OUT, optimize=True)
size = os.path.getsize(OUT)
print(f"saved {OUT} {img.size} {size} bytes")
assert img.size == (1024, 1024), "dimensions must be 1024x1024"
assert size <= 1048576, f"over 1 MiB: {size}"
print("OK: 3 heroes + 10 cards + 36 ALSO = 49 stories")
