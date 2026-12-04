#!/usr/bin/env python3
"""Draws the 4 December 2026 world-news broadsheet (1024x1024 PNG).

Every scene is drawn with plain shapes in this file: no downloaded
images, fonts beyond the system DejaVu family, or external data files.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (13, 27, 48)
CREAM = (247, 242, 231)
PAPER = (255, 253, 248)
INK = (24, 24, 28)
RED = (178, 34, 34)
GOLD = (201, 148, 44)
GREY = (92, 92, 98)
LINE = (205, 196, 178)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, width, fill=INK, leading=None, max_lines=9):
    leading = leading or int(fnt.size * 1.22)
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def tag(draw, x, y, label, colour):
    fnt = font(SANSB, 10)
    w = int(draw.textlength(label, font=fnt)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 16], 3, fill=colour)
    draw.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return w


def badge(draw, x, y, num):
    draw.ellipse([x, y, x + 24, y + 24], fill=RED, outline=(255, 255, 255), width=2)
    fnt = font(SANSB, 13)
    s = str(num)
    draw.text((x + 12 - draw.textlength(s, font=fnt) / 2, y + 4), s, font=fnt, fill=(255, 255, 255))


# ---------------------------------------------------------------- scenes
def scene_candles(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(24, 34, 58))
    for i, bh in enumerate([46, 62, 38, 70, 52, 80, 44, 66, 56]):
        bx = x + 14 + i * (w - 28) // 9
        d.rectangle([bx, y + h - bh, bx + 20, y + h], fill=(38, 50, 76))
        for wy in range(y + h - bh + 8, y + h - 8, 14):
            d.rectangle([bx + 5, wy, bx + 10, wy + 6], fill=(240, 196, 92))
    d.rectangle([x + 16, y + 12, x + 62, y + 24], fill=(0, 110, 190))
    d.rectangle([x + 16, y + 24, x + 62, y + 36], fill=(250, 205, 40))
    for i in range(13):
        cx = x + 84 + i * (w - 110) // 13
        d.rectangle([cx, y + h - 34, cx + 5, y + h - 6], fill=(245, 240, 225))
        d.ellipse([cx - 1, y + h - 44, cx + 6, y + h - 33], fill=(255, 176, 48))
    d.text((x + w - 118, y + 12), "13 CANDLES", font=font(SANSB, 13), fill=(255, 220, 150))


def scene_papua(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(86, 44, 30))
    d.polygon([(x, y + h), (x + w * 0.34, y + 18), (x + w * 0.62, y + h)], fill=(52, 84, 52))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.74, y + 8), (x + w, y + h)], fill=(40, 70, 46))
    for i in range(7):
        hx = x + 22 + i * (w - 60) // 7
        hy = y + h - 34 - (i % 3) * 7
        d.rectangle([hx, hy, hx + 26, hy + 20], fill=(232, 214, 180))
        d.polygon([(hx - 3, hy), (hx + 13, hy - 13), (hx + 29, hy)], fill=(120, 62, 34))
    for fx, fy in [(0.3, 0.42), (0.52, 0.3), (0.7, 0.48)]:
        px, py = x + w * fx, y + h * fy
        d.polygon([(px, py - 26), (px - 9, py + 4), (px + 9, py + 4)], fill=(255, 122, 26))
        d.polygon([(px, py - 14), (px - 5, py + 4), (px + 5, py + 4)], fill=(255, 196, 64))
    d.text((x + w - 88, y + 10), "62 DEAD", font=font(SANSB, 16), fill=(255, 255, 255))


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h * 0.62], fill=(240, 178, 110))
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(30, 84, 120))
    for i in range(6):
        wy = y + h * 0.68 + i * 6
        d.line([(x + 8 + (i % 2) * 26, wy), (x + 90 + (i % 2) * 26, wy)], fill=(150, 200, 225), width=3)
        d.line([(x + w - 120, wy), (x + w - 30, wy)], fill=(150, 200, 225), width=3)
    hull = [(x + 36, y + h * 0.52), (x + w - 60, y + h * 0.52),
            (x + w - 88, y + h * 0.72), (x + 62, y + h * 0.72)]
    d.polygon(hull, fill=(34, 38, 46))
    d.rectangle([x + 70, y + h * 0.34, x + 120, y + h * 0.52], fill=(70, 76, 88))
    d.rectangle([x + 150, y + h * 0.4, x + w - 120, y + h * 0.52], fill=(150, 58, 40))
    px, py = x + w - 74, y + h * 0.34
    d.polygon([(px, py - 30), (px - 11, py + 6), (px + 11, py + 6)], fill=(255, 110, 20))
    d.polygon([(px, py - 16), (px - 6, py + 6), (px + 6, py + 6)], fill=(255, 200, 70))
    mx, my = x + w - 52, y + h * 0.84
    d.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=(16, 16, 20))
    for dx, dy in [(0, -18), (0, 18), (-18, 0), (18, 0), (-13, -13), (13, 13), (-13, 13), (13, -13)]:
        d.line([(mx, my), (mx + dx, my + dy)], fill=(16, 16, 20), width=4)
    d.text((x + 40, y + 10), "UNVERIFIED CLAIM", font=font(SANSB, 13), fill=(120, 30, 20))


def scene_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 244, 238))
    d.polygon([(x + 10, y + 22), (x + 62, y + 6), (x + 114, y + 22)], fill=(28, 110, 66))
    d.rectangle([x + 10, y + 22, x + 114, y + 28], fill=(28, 110, 66))
    for i in range(4):
        cx = x + 18 + i * 26
        d.rectangle([cx, y + 30, cx + 11, y + h - 12], fill=(28, 110, 66))
    d.rectangle([x + 8, y + h - 10, x + 116, y + h - 4], fill=(28, 110, 66))
    d.text((x + w - 78, y + 8), "6.00%", font=font(SERIF, 22), fill=RED)
    d.text((x + w - 74, y + 36), "was 5.50%", font=font(SANSB, 10), fill=GREY)
    d.text((x + w - 74, y + 49), "+0.50 pt", font=font(SANSB, 10), fill=RED)


def scene_train(d, x, y, w, h, night=True):
    d.rectangle([x, y, x + w, y + h], fill=(20, 30, 54) if night else (250, 226, 190))
    d.ellipse([x + w - 44, y + 6, x + w - 16, y + 34], fill=(255, 196, 80))
    d.polygon([(x, y + h), (x + 60, y + 22), (x + 130, y + h)], fill=(44, 74, 54))
    d.rectangle([x + 8, y + h - 30, x + w - 8, y + h - 8], fill=(46, 96, 58))
    for i in range(5):
        wx = x + 18 + i * 36
        d.rectangle([wx, y + h - 24, wx + 24, y + h - 15], fill=(255, 224, 150))
    d.rectangle([x, y + h - 6, x + w, y + h - 3], fill=(120, 120, 120))


def scene_bars(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(244, 246, 250))
    heights = [30, 38, 34, 46, 18]
    for i, bh in enumerate(heights):
        bx = x + 14 + i * 22
        d.rectangle([bx, y + h - 10 - bh, bx + 16, y + h - 10],
                    fill=RED if i == 4 else (52, 92, 160))
    d.text((x + w - 70, y + 8), "-6,000", font=font(SERIF, 19), fill=RED)
    d.text((x + w - 66, y + 34), "exp. +90k", font=font(SANSB, 10), fill=GREY)
    d.text((x + w - 66, y + 47), "jobless 4.0%", font=font(SANSB, 9), fill=GREY)


def scene_strike(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(252, 240, 226))
    d.rectangle([x + 10, y + 14, x + 128, y + h - 16], fill=(200, 40, 44))
    for i in range(3):
        wx = x + 20 + i * 38
        d.rectangle([wx, y + 22, wx + 28, y + 38], fill=(255, 240, 220))
    d.ellipse([x + w - 58, y + 8, x + w - 8, y + 58], fill=(200, 40, 44))
    d.rectangle([x + w - 50, y + 28, x + w - 16, y + 38], fill=(255, 255, 255))
    d.text((x + 12, y + h - 15), "24-HOUR WALKOUT", font=font(SANSB, 11), fill=(140, 30, 30))


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(242, 236, 224))
    d.polygon([(x + 16, y + 20), (x + 84, y + 6), (x + 152, y + 20)], fill=(150, 128, 96))
    for i in range(4):
        cx = x + 26 + i * 34
        d.rectangle([cx, y + 24, cx + 11, y + h - 12], fill=(150, 128, 96))
    d.rectangle([x + 14, y + h - 10, x + 154, y + h - 4], fill=(150, 128, 96))
    d.line([(x + w - 34, y + 16), (x + w - 58, y + 44)], fill=(90, 60, 30), width=6)
    d.rectangle([x + w - 72, y + 8, x + w - 40, y + 20], fill=(90, 60, 30))


def scene_heat(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 224, 178))
    d.ellipse([x + 36, y + 6, x + 70, y + 40], fill=(255, 150, 30))
    for bx, bh in [(10, 26), (44, 36), (80, 30), (112, 42)]:
        d.rectangle([x + bx, y + h - bh, x + bx + 28, y + h], fill=(150, 70, 50))
    d.rounded_rectangle([x + w - 34, y + 6, x + w - 20, y + h - 16], 7,
                        outline=(170, 40, 30), width=3)
    d.rectangle([x + w - 30, y + 16, x + w - 24, y + h - 18], fill=(210, 50, 36))
    d.ellipse([x + w - 38, y + h - 24, x + w - 16, y + h - 2], fill=(210, 50, 36))
    d.text((x + 80, y + 8), "41.7°C", font=font(SERIF, 18), fill=(170, 40, 30))
    d.text((x + 82, y + 32), "fire bans", font=font(SANSB, 10), fill=(170, 40, 30))


def scene_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 240, 246))
    d.rounded_rectangle([x + 18, y + 12, x + 66, y + 60], 5, fill=(30, 36, 52))
    d.text((x + 30, y + 26), "AI", font=font(SANSB, 20), fill=(255, 255, 255))
    for i in range(4):
        py = y + 16 + i * 12
        d.line([(x + 8, py), (x + 18, py)], fill=(30, 36, 52), width=3)
        d.line([(x + 66, py), (x + 76, py)], fill=(30, 36, 52), width=3)
    pts = [(x + 92, y + 14), (x + 122, y + 26), (x + 148, y + 22), (x + w - 12, y + 52)]
    d.line(pts, fill=RED, width=4)
    d.polygon([(x + w - 12, y + 58), (x + w - 24, y + 46), (x + w - 4, y + 44)], fill=RED)
    d.text((x + 92, y + h - 16), "~$50bn flat", font=font(SANSB, 11), fill=GREY)


def scene_summit(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 240, 246))
    d.ellipse([x + 30, y + 26, x + w - 30, y + h - 2], fill=(120, 84, 52))
    d.ellipse([x + 52, y + 36, x + w - 52, y + h - 12], fill=(150, 108, 70))
    flags = [(0, 122, 190), (250, 205, 40), (40, 160, 80), (200, 40, 44)]
    for i, c in enumerate(flags):
        fx = x + 34 + i * 38
        d.line([(fx, y + 8), (fx, y + 34)], fill=(80, 80, 80), width=3)
        d.rectangle([fx, y + 8, fx + 24, y + 22], fill=c)
    d.text((x + 12, y + h - 14), "Milei · Lula", font=font(SANSB, 9), fill=(90, 60, 30))


def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 246, 238))
    d.rectangle([x + 52, y + 30, x + 142, y + h - 6], fill=(40, 110, 70))
    d.rectangle([x + 78, y + 38, x + 116, y + 44], fill=(20, 60, 40))
    d.rectangle([x + 82, y + 6, x + 112, y + 40], fill=(255, 255, 255), outline=GREY)
    d.line([(x + 88, y + 22), (x + 96, y + 30), (x + 108, y + 12)], fill=RED, width=4)
    d.text((x + 14, y + 36), "VOTE", font=font(SANSB, 13), fill=(40, 110, 70))
    d.text((x + w - 48, y + 36), "EVE", font=font(SANSB, 13), fill=(40, 110, 70))
    d.text((x + 14, y + 52), "3rd term?", font=font(SANSB, 10), fill=GREY)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(246, 240, 228))
    sq = 11
    for r in range(5):
        for c in range(8):
            if (r + c) % 2 == 0:
                d.rectangle([x + 14 + c * sq, y + 8 + r * sq,
                             x + 14 + (c + 1) * sq, y + 8 + (r + 1) * sq], fill=(120, 96, 70))
    d.rectangle([x + 14, y + 8, x + 14 + 8 * sq, y + 8 + 5 * sq], outline=(90, 70, 50), width=2)
    d.text((x + w - 72, y + 10), "5-3", font=font(SERIF, 30), fill=INK)
    d.text((x + w - 76, y + 46), "GAME 9", font=font(SANSB, 11), fill=RED)


SCENES = {
    "candles": scene_candles, "papua": scene_papua, "tanker": scene_tanker,
    "bank": scene_bank, "train": scene_train, "bars": scene_bars,
    "strike": scene_strike, "court": scene_court, "heat": scene_heat,
    "chip": scene_chip, "summit": scene_summit, "ballot": scene_ballot,
    "chess": scene_chess,
}

LEADS = [
    ("candles", "UKRAINE · WAR", "Kyiv holds a day of mourning for 13 killed",
     "Flags at half-mast, shows cancelled, after 2-3 Dec strikes hit homes and an Obolon mall. Zelenskyy seeks interceptors.",
     "WHY IT MATTERS Air-defence shortages leave cities exposed.", "Kyiv city admin · Reuters · BBC", "CONFIRMED", (28, 110, 66)),
    ("papua", "INDONESIA · PAPUA", "Papua riots kill 62; 11,000 flee homes",
     "Police said Friday recent unrest killed at least 62, injured 69 and displaced 11,000+ — the day's deadliest toll.",
     "WHY IT MATTERS A regional crisis Jakarta must now answer for.", "National police · Reuters", "OFFICIAL", (52, 92, 160)),
    ("tanker", "IRAN · STRAIT OF HORMUZ", "Iran says more tankers hit sea mines",
     "IRGC: a tanker caught fire on a mine in a covert exit amid a US blockade. Not independently verified.",
     "WHY IT MATTERS About a fifth of world oil sails this strait.", "IRGC via Al Jazeera · CBS", "CLAIM", (190, 120, 20)),
]

# Card bodies are capped at two printed lines each (see fixed band below).
CARDS = [
    ("bank", "INDIA · ECONOMY", "India surprises with half-point rate hike",
     "5-1 vote; inflation 6.09% breached ceiling, growth view 7.5%.", "RBI · Reuters", "OFFICIAL", (52, 92, 160)),
    ("train", "N. KOREA · CHINA", "Kim back home by train at dawn",
     "First state visit to China ends after Xi talks, Tianjin tour.", "KCNA · Reuters", "OFFICIAL", (52, 92, 160)),
    ("bars", "UNITED STATES · JOBS", "US payrolls shrink by 6,000",
     "Vs +90,000 expected; jobless 4.0%, revisions -78,000.", "BLS · CNBC", "OFFICIAL", (52, 92, 160)),
    ("strike", "ITALY · LABOUR", "24-hour general strike stops trains",
     "Pay and budget walkout hits flights, schools; ~70k flyers.", "Transport ministry", "CONFIRMED", (28, 110, 66)),
    ("court", "PHILIPPINES · POLITICS", "Sara Duterte takes the stand",
     "VP testifies under oath over unexplained-wealth claims.", "Philstar · Al Jazeera", "CONFIRMED", (28, 110, 66)),
    ("heat", "AUSTRALIA · WEATHER", "Sydney's first big heatwave",
     "40-41°C in west; total fire bans, cooling centres open.", "BoM · Reuters", "CONFIRMED", (28, 110, 66)),
    ("chip", "UNITED STATES · TECH", "AI stocks slide on OpenAI report",
     "WSJ: ~20% below revenue goal. Kospi -5%, Nikkei -2.7%.", "WSJ · Reuters", "CONFIRMED", (28, 110, 66)),
    ("summit", "URUGUAY · MERCOSUR", "Mercosur summit in Montevideo",
     "Milei and Lula face to face; EU deal and flexibility weighed.", "Reuters · MercoPress", "TODAY", (128, 70, 160)),
    ("ballot", "GAMBIA · ELECTION", "Vote eve: Barrow seeks a 3rd term",
     "Incumbent campaigns on jobs and migration.", "Reuters · AFP", "TODAY", (128, 70, 160)),
    ("chess", "SWITZERLAND · CHESS", "Sindarov leads Gukesh into Game 9",
     "Challenger has White in Geneva vs world champion.", "FIDE", "TODAY", (128, 70, 160)),
]

# Also-items are one printed line each: place tag plus a short clause.
ALSO = [
    ("SAUDI", "Houthi missile downed, 4 hurt"),
    ("AUSTRALIA", "Woolworths discounts misled"),
    ("EUROPE", "Summer extremes cost €112bn"),
    ("US JUSTICE", "Bolton sentencing, Maryland"),
    ("SPACE", "Falcon 9 window 20:02 UTC"),
    ("NIGERIA", "Boko Haram kills nine"),
    ("S. KOREA", "Yoon term cut to 23 years"),
    ("S. KOREA", "Kospi -5% after +21% run"),
    ("ETHIOPIA", "Abiy presidency path backed"),
    ("SUDAN", "19m acute food insecurity"),
    ("KENYA", "Turkana crude output begins"),
    ("SENEGAL", "Navy rescues 1,350 migrants"),
    ("BOTSWANA", "41 elephants dead; pump?"),
    ("GHANA", "Financial self-reliance push"),
    ("MALAWI", "$6.4bn debt reprofile plan"),
    ("HAITI", "Forces retake gang sites"),
    ("URUGUAY", "Inflation 5.04%, 4th rise"),
    ("US", "Trump at TSMC Arizona"),
    ("S. AFRICA", "Level-4 wind warnings"),
    ("FAITH", "Hanukkah candle at sundown"),
    ("FOOTBALL", "COSAFA U-17 opens Maputo"),
    ("FOOTBALL", "Japan v Colombia U-17 Cup"),
    ("S. ASIA", "Bangladesh urges Ganga talks"),
    ("US TECH", "AI-accord signers meet"),
    ("CANADA", "Carney drops 2030 goal"),
    ("RUSSIA", "UK, French envoys summoned"),
    ("UKRAINE", "Rubio meets allied aides"),
]

NUMBERS = [
    ("62", "dead in Papua riots"),
    ("13", "civilians mourned in Kyiv"),
    ("6.00%", "India repo rate, +0.50 pt"),
    ("-6,000", "US payrolls, exp. +90,000"),
    ("41.7°C", "Sydney Airport heat peak"),
    ("5-3", "Sindarov's chess lead"),
]

# Simplified continent shapes, drawn from memory of a world map.
CONTINENTS = [
    [(18, 34), (52, 16), (92, 20), (104, 44), (88, 62), (66, 58), (52, 78), (40, 62), (20, 56)],
    [(62, 84), (86, 80), (96, 104), (84, 140), (72, 150), (64, 116)],
    [(128, 30), (158, 20), (176, 34), (168, 52), (142, 54), (130, 44)],
    [(136, 62), (168, 58), (184, 84), (172, 122), (152, 130), (138, 96)],
    [(178, 26), (238, 14), (272, 34), (258, 62), (224, 66), (206, 84), (188, 58)],
    [(232, 108), (268, 104), (278, 126), (252, 140), (234, 128)],
]
# Pins follow card order 1-13: Kyiv, Papua, Hormuz, India, N.Korea, US jobs,
# Italy, Philippines, Sydney, US tech, Uruguay, Gambia, Geneva.
PINS = [(168, 40), (258, 96), (196, 62), (222, 70), (252, 52), (58, 44), (148, 38),
        (246, 82), (256, 126), (36, 54), (84, 132), (126, 84), (144, 40)]


def draw_map(d, x, y):
    d.rounded_rectangle([x, y, x + 300, y + 188], 6, fill=(226, 236, 242), outline=LINE)
    d.text((x + 10, y + 7), "WHERE IT HAPPENED", font=font(SANSB, 12), fill=NAVY)
    d.text((x + 218, y + 7), "PINS 1-13", font=font(SANSB, 11), fill=GREY)
    for poly in CONTINENTS:
        d.polygon([(x + px, y + 22 + py) for px, py in poly], fill=(214, 196, 158),
                  outline=(180, 162, 122))
    for i, (px, py) in enumerate(PINS, 1):
        cx, cy = x + px, y + 22 + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=1)
        fnt = font(SANSB, 9)
        s = str(i)
        d.text((cx - d.textlength(s, font=fnt) / 2, cy - 6), s, font=fnt, fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((16, 10), "THE WORLD IN ONE DAY", font=font(SANSB, 15), fill=(240, 205, 130))
    right = "40 STORIES · 6 CONTINENTS · ALL TIMES UTC"
    d.text((W - 16 - d.textlength(right, font=font(SANSB, 14)), 10), right,
           font=font(SANSB, 14), fill=(220, 228, 240))
    d.text((14, 28), "Friday 4 December 2026", font=font(SERIF, 52), fill=(255, 255, 255))
    d.text((16, 92), "Papua's 62 dead · Kyiv mourns · Hormuz mine claim · India's rate shock — each dated 4 Dec",
           font=font(SANSB, 15), fill=(255, 226, 170))

    # Numbers strip
    d.rounded_rectangle([14, 126, W - 14, 172], 6, fill=PAPER, outline=LINE)
    cell = (W - 28) // 6
    for i, (num, label) in enumerate(NUMBERS):
        cx = 14 + i * cell
        if i:
            d.line([(cx, 132), (cx, 166)], fill=LINE, width=1)
        d.text((cx + 12, 130), num, font=font(SERIF, 24), fill=INK)
        text_block(d, cx + 12, 158, label, font(SANS, 10), cell - 18, fill=GREY, leading=11, max_lines=1)

    # Timeline
    d.rectangle([14, 178, W - 14, 198], fill=(250, 244, 228))
    d.text((20, 182), "THE DAY IN UTC   dawn Kim home · 06:00 Riyadh intercept reported · 13:30 US payrolls · 14:00 Chess Game 9 · 14:30 Bolton sentencing · 20:02 Falcon 9 window",
           font=font(SANSB, 11), fill=(110, 70, 20))

    # Lead cards
    lead_w, lead_y, lead_h = 326, 204, 252
    for i, (scene, kicker, head, body, why, src, tg, tc) in enumerate(LEADS):
        x = 14 + i * (lead_w + 9)
        d.rounded_rectangle([x, lead_y, x + lead_w, lead_y + lead_h], 7, fill=PAPER, outline=LINE)
        SCENES[scene](d, x + 1, lead_y + 1, lead_w - 2, 78)
        badge(d, x + 8, lead_y + 8, i + 1)
        ty = lead_y + 84
        d.text((x + 12, ty), kicker, font=font(SANSB, 12), fill=RED)
        ty = text_block(d, x + 12, ty + 16, head, font(SERIF, 23), lead_w - 24, leading=25, max_lines=2)
        # Body sits in a fixed band so it can never reach the why-it-matters rule.
        body_y = lead_y + 154
        text_block(d, x + 12, body_y, body, font(SANS, 12), lead_w - 24, fill=(52, 52, 58), leading=15, max_lines=3)
        d.rectangle([x + 12, lead_y + lead_h - 52, x + 15, lead_y + lead_h - 30], fill=RED)
        text_block(d, x + 21, lead_y + lead_h - 52, why, font(SANSB, 11), lead_w - 34,
                   fill=(120, 40, 30), leading=13, max_lines=2)
        d.text((x + 12, lead_y + lead_h - 20), src, font=font(SANS, 10), fill=GREY)
        tag(d, x + lead_w - 92, lead_y + lead_h - 22, tg, tc)

    # Ten smaller cards, two rows of five
    card_w, card_h = 194, 152
    for i, (scene, kicker, head, body, src, tg, tc) in enumerate(CARDS):
        row, col = divmod(i, 5)
        x = 14 + col * (card_w + 6)
        y = 464 + row * (card_h + 8)
        d.rounded_rectangle([x, y, x + card_w, y + card_h], 7, fill=PAPER, outline=LINE)
        SCENES[scene](d, x + 1, y + 1, card_w - 2, 62)
        badge(d, x + 7, y + 7, i + 4)
        ty = y + 66
        d.text((x + 10, ty), kicker, font=font(SANSB, 10), fill=RED)
        text_block(d, x + 10, ty + 13, head, font(SERIF, 15), card_w - 20, leading=17, max_lines=2)
        # Fixed body band: two headline lines always end above it.
        text_block(d, x + 10, y + 110, body, font(SANS, 10), card_w - 20,
                   fill=(52, 52, 58), leading=12, max_lines=2)
        d.text((x + 10, y + card_h - 14), src, font=font(SANS, 9), fill=GREY)
        tag(d, x + card_w - 84, y + card_h - 19, tg, tc)

    # Bottom: map + also list
    by = 780
    draw_map(d, 14, by)
    ax = 322
    d.rounded_rectangle([ax, by, W - 14, by + 188], 6, fill=PAPER, outline=LINE)
    d.text((ax + 12, by + 7), "ALSO ON FRIDAY 4 DECEMBER · 27 MORE", font=font(SANSB, 13), fill=NAVY)
    col_w = (W - 14 - ax - 24) // 3
    for i, (place, item) in enumerate(ALSO):
        col, row = divmod(i, 9)
        x = ax + 12 + col * col_w
        y = by + 30 + row * 17
        d.text((x, y), f"{i + 14}", font=font(SANSB, 10), fill=RED)
        # Bold place tag, then the clause on the same single line.
        tag_f = font(SANSB, 9)
        d.text((x + 20, y + 1), place, font=tag_f, fill=(150, 40, 30))
        off = 20 + int(d.textlength(place + " ", font=tag_f))
        # 9px clause keeps every also-item on one complete line.
        text_block(d, x + off, y + 1, item, font(SANS, 9), col_w - off - 2, leading=11, max_lines=1)

    # Date-check footer
    d.rectangle([0, 976, W, H], fill=NAVY)
    d.text((14, 982), "DATE CHECK — not 4 December, so left out: Huang Senate hearing (3 Dec) · González lands in Caracas (3 Dec) · Buffett dies (1 Dec)",
           font=font(SANSB, 12), fill=(255, 220, 160))
    d.text((14, 1001), "England flu figures (3 Dec) · Gaza force announced (3 Dec) · Sarov fire (3 Dec eve) · Nepal declaration (1-3 Dec)   ·   Scenes are illustrations, not photos.",
           font=font(SANS, 11), fill=(205, 216, 232))

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
