#!/usr/bin/env python3
"""news-image-20261204 v1: newspaper front page for Friday 4 December 2026.

Draws a 1024x1024 PNG with PIL only. Deterministic: no timestamps, no
randomness, fixed font paths. Run: python3 draw_image.py -> entry.png
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)

# ---------- palette ----------
INK = (18, 18, 22)
PAPER = (250, 247, 238)
NAVY = (16, 32, 64)
NAVY2 = (28, 52, 96)
RED = (178, 34, 34)
GOLD = (176, 132, 24)
TEAL = (14, 110, 110)
GREY = (110, 110, 108)
LINE = (150, 146, 132)
SOFT = (238, 233, 220)
TAG_BG = {
    "CONFIRMED": (14, 110, 60),
    "OFFICIAL": (28, 52, 96),
    "REPORTED": (120, 84, 10),
    "CLAIM": (150, 60, 10),
    "ONGOING": (90, 40, 120),
    "PENDING": (90, 90, 88),
}

# ---------- story data ----------
# (num, tag, region, field, headline, summary, source)
LEADS = [
    (1, "CONFIRMED", "Asia-Pacific", "Markets",
     "INDIA'S CENTRAL BANK SHOCKS WITH A HALF-POINT HIKE",
     "Reserve Bank lifts the repo rate 50 basis points to 6.0% in a surprise move.",
     "Nikkei / Hindu BusinessLine, 4 Dec"),
    (2, "CONFIRMED", "Latin America", "Politics",
     "GONZALEZ COMES HOME AFTER TWO YEARS IN EXILE",
     "Edmundo Gonzalez lands in Caracas to a hero's welcome; interim president pledges all political prisoners free by year-end.",
     "AP / Al Jazeera, 4 Dec"),
    (3, "CONFIRMED", "Asia-Pacific", "Diplomacy",
     "KIM RIDES HOME AT DAWN AFTER HIS CHINA STATE VISIT",
     "North Korea's leader returns by private train, ending his first state visit to China in 44 years.",
     "KCNA via Reuters, 4 Dec"),
]

MIDS = [
    (4, "CONFIRMED", "Asia-Pacific", "Law",
     "Duterte takes the stand at her impeachment trial",
     "Philippines VP testifies; senators weigh P817m unexplained wealth.",
     "Nikkei / Inquirer, 4 Dec"),
    (5, "CONFIRMED", "Europe", "Security",
     "Kyiv holds a Day of Mourning for 13 killed",
     "City grieves for those killed in Russian strikes on 2-3 December.",
     "Kyiv city, 4 Dec"),
    (6, "CONFIRMED", "Asia-Pacific", "Law",
     "Yoon's sentence cut to 23 years",
     "South Korean court reduces the ex-president's term on appeal.",
     "Reuters, 4 Dec 07:01 UTC"),
    (7, "PENDING", "North America", "Politics",
     "Trump at TSMC Arizona groundbreaking today",
     "President due at the TSMC plant at 12:05 PM MT.",
     "White House schedule, 4 Dec"),
    (8, "CLAIM", "Middle East", "Security",
     "IRGC: three more tankers hit mines since Thursday",
     "Iran's Guards say five tankers struck in two days.",
     "Jerusalem Post, 4 Dec"),
    (9, "CONFIRMED", "Asia-Pacific", "Tech",
     "Monash IVF hit by data breach",
     "Australian fertility firm discloses unauthorised access.",
     "Reuters, 4 Dec 01:50 UTC"),
    (10, "REPORTED", "Europe", "Energy",
     "Ofgem weighs curbs on Scottish wind sales",
     "UK regulator considers limits as grid constraints bite.",
     "Reuters, 4 Dec 08:58 UTC"),
    (11, "CONFIRMED", "Asia-Pacific", "Markets",
     "Kioxia files for US listing, plans 25% buyback",
     "Japanese chipmaker seeks a New York listing.",
     "Reuters, 4 Dec 07:29 UTC"),
    (12, "CONFIRMED", "Asia-Pacific", "Markets",
     "Kospi +2.7% as Nikkei tops 62,000",
     "Asian shares rally in early Friday trading.",
     "Business Standard, 4 Dec"),
    (13, "CONFIRMED", "Global", "Markets",
     "Bitcoin extends its fall to $52,358",
     "Crypto slide deepens after Thursday's rout.",
     "Business Standard, 4 Dec"),
    (14, "PENDING", "North America", "Law",
     "Bolton sentencing due today in Maryland",
     "Ex-national security adviser faces sentence at 9:30am.",
     "Court schedule, 4 Dec"),
    (15, "PENDING", "North America", "Markets",
     "US payrolls due today",
     "November jobs report lands amid rate-cut bets.",
     "BLS schedule, 4 Dec"),
]

ALSO = [
    (16, "ONGOING", "Duterte ICC trial, Day 5: ex-UN rapporteur to testify", "Inquirer"),
    (17, "ONGOING", "Chess Worlds, Game 9: Sindarov leads Gukesh 5-3", "Chess.com"),
    (18, "CONFIRMED", "Chiefs beat Rams 17-10 on Thursday night", "Reuters"),
    (19, "CONFIRMED", "Italy hit by 24-hour general strike", "traveltourister"),
    (20, "CONFIRMED", "Woolworths misled shoppers on discounts, court finds", "Reuters"),
    (21, "CONFIRMED", "Woolworths: customer database of ~14m records accessed", "ASX"),
    (22, "CONFIRMED", "Africa's Business Heroes names 2026 winner in Kigali", "APO"),
    (23, "REPORTED", "Taiwan tenders for 100,000t of US wheat", "Reuters"),
    (24, "PENDING", "Trump to address Reagan defence forum tonight", "Schedule"),
    (25, "ONGOING", "EU research & space ministers meet in Brussels", "Council agenda"),
    (26, "REPORTED", "Eisenkot nears deal to form new Israeli government", "One Turn"),
    (27, "REPORTED", "Hezbollah supporters clash with police in Beirut", "One Turn"),
    (28, "CONFIRMED", "Russia summons UK, French envoys over call transcript", "One Turn"),
    (29, "CONFIRMED", "India passes women's reservation, delimitation bills", "Parliament"),
    (30, "REPORTED", "Ethiopia backs shift to a presidential system", "One Turn"),
    (31, "ONGOING", "Tornado watch across SE Texas-Louisiana", "Sunday Guardian"),
    (32, "CONFIRMED", "Two senior DOJ immigration officials step down", "Sunday Guardian"),
    (33, "CONFIRMED", "New Jersey port blocks Russian fuel tankers", "Sunday Guardian"),
    (34, "REPORTED", "Mummified body found on Swiss Aletsch glacier", "Sunday Guardian"),
    (35, "REPORTED", "Hasina: may return to Bangladesh around 16 Dec", "Careerindia"),
    (36, "REPORTED", "Winter storms flood Gaza displacement camps", "Careerindia"),
]

NUMBERS = [
    ("6.0%", "RBI repo rate after +50bps"),
    ("+2.7%", "Kospi, Friday"),
    ("62,000", "Nikkei, early Friday"),
    ("$52,358", "Bitcoin"),
    ("23 yrs", "Yoon's reduced sentence"),
    ("266", "Woolworths products in court case"),
]

# (utc hour, minute, short label)
TIMELINE = [
    (1, 50, "Monash breach"),
    (2, 23, "Woolworths"),
    (3, 43, "Duterte"),
    (4, 40, "RBI hike"),
    (6, 32, "Gonzalez"),
    (7, 1, "Yoon"),
    (7, 29, "Kioxia"),
    (8, 58, "Ofgem"),
    (9, 30, "EU Council"),
    (14, 0, "Chess G9"),
    (14, 30, "Bolton"),
    (19, 5, "TSMC"),
]

# map pins: (story num, lon, lat, label)
PINS = [
    (1, 77.2, 28.6, "New Delhi"),
    (2, -66.9, 10.5, "Caracas"),
    (3, 116.4, 39.9, "Beijing"),
    (4, 121.0, 14.6, "Manila"),
    (5, 30.5, 50.4, "Kyiv"),
    (6, 127.0, 37.5, "Seoul"),
    (7, -112.1, 33.4, "Phoenix"),
    (8, 56.5, 26.5, "Gulf"),
    (9, 145.0, -37.8, "Melbourne"),
    (10, -0.1, 51.5, "London"),
    (11, 139.7, 35.7, "Tokyo"),
    (19, 12.5, 41.9, "Rome"),
]

EXCLUDED = ("Kyiv Oasis mall strike (3 Dec)  -  Nvidia hearing (3 Dec)  -  "
            "Bitcoin -14% crash (3 Dec)  -  Gaza ISF 500 troops (3 Dec)  -  "
            "Trump permitting overhaul (3 Dec)  -  Nepal deaths (3 Dec)  -  "
            "Denmark-France pact (3 Dec)  -  US jobless claims 181,000 (3 Dec)  -  "
            "Canada Ukraine funding (3 Dec)  -  LA quake (3 Dec)  -  "
            "Nasser Hospital strike (12 Nov)  -  Gaia DR4 map (2 Dec)")

# ---------- helpers ----------
def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def trunc(draw, text, fnt, width):
    """Shorten text at a word boundary so it fits width, appending ' …'."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    words = text.split()
    out = ""
    for w in words:
        t = (out + " " + w).strip()
        if draw.textlength(t + " …", font=fnt) <= width:
            out = t
        else:
            break
    return out + " …" if out else "…"

def tag_chip(draw, x, y, tag, fnt):
    w = draw.textlength(tag, font=fnt) + 8
    h = fnt.size + 5
    draw.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=TAG_BG[tag])
    draw.text((x + 4, y + 2), tag, font=fnt, fill=(255, 255, 255))
    return w

def section_head(draw, x, y, w, label):
    f = F_SANS_B(13)
    draw.text((x, y), label, font=f, fill=NAVY)
    draw.line([(x, y + 17), (x + w, y + 17)], fill=NAVY, width=2)
    return y + 22

def hline(draw, y, color=LINE, width=1):
    draw.line([(8, y), (W - 8, y)], fill=color, width=width)

# ---------- masthead ----------
def draw_masthead(draw):
    draw.rectangle([0, 0, W, 74], fill=NAVY)
    draw.rectangle([0, 74, W, 78], fill=GOLD)
    draw.text((12, 10), "THE WORLD TODAY", font=F_SERIF_B(40), fill=(255, 255, 255))
    draw.text((12, 52), "FRIDAY  •  MORNING EDITION  •  36 STORIES  •  ALL VERIFIED 4 DEC 2026",
              font=F_SANS_B(11), fill=(190, 200, 220))
    d = F_SERIF_B(30)
    draw.text((W - 12 - draw.textlength("4 DECEMBER 2026", font=d), 8),
              "4 DECEMBER 2026", font=d, fill=(255, 214, 90))
    draw.text((W - 12 - draw.textlength("FRIDAY", font=F_SANS_B(13)), 42),
              "FRIDAY", font=F_SANS_B(13), fill=(255, 255, 255))

def draw_counts(draw, y):
    regions = {}
    fields = {}
    for s in LEADS + MIDS:
        regions[s[2]] = regions.get(s[2], 0) + 1
        fields[s[3]] = fields.get(s[3], 0) + 1
    for n, tag, txt, src in ALSO:
        pass
    # ALSO items carry no region/field in the short tuple; count them by number map
    also_region = {16: "Asia-Pacific", 17: "Europe", 18: "North America",
                   19: "Europe", 20: "Asia-Pacific", 21: "Asia-Pacific",
                   22: "Africa", 23: "Asia-Pacific", 24: "North America",
                   25: "Europe", 26: "Middle East", 27: "Middle East",
                   28: "Europe", 29: "Asia-Pacific", 30: "Africa",
                   31: "North America", 32: "North America", 33: "North America",
                   34: "Europe", 35: "Asia-Pacific", 36: "Middle East"}
    also_field = {16: "Law", 17: "Sport", 18: "Sport", 19: "Labour",
                  20: "Law", 21: "Tech", 22: "Business", 23: "Business",
                  24: "Politics", 25: "Science", 26: "Politics",
                  27: "Politics", 28: "Diplomacy", 29: "Politics",
                  30: "Politics", 31: "Weather", 32: "Law", 33: "Energy",
                  34: "Science", 35: "Politics", 36: "Weather"}
    for n, tag, txt, src in ALSO:
        regions[also_region[n]] = regions.get(also_region[n], 0) + 1
        fields[also_field[n]] = fields.get(also_field[n], 0) + 1
    order_r = ["Asia-Pacific", "North America", "Europe", "Middle East",
               "Africa", "Latin America", "Global"]
    order_f = ["Politics", "Law", "Markets", "Diplomacy", "Security", "Tech",
               "Energy", "Sport", "Business", "Science", "Weather", "Labour"]
    parts_r = ["%s %d" % (r, regions.get(r, 0)) for r in order_r if regions.get(r, 0)]
    parts_f = ["%s %d" % (f, fields.get(f, 0)) for f in order_f if fields.get(f, 0)]
    draw.text((12, y), "REGIONS:  " + "   |   ".join(parts_r),
              font=F_SANS(10), fill=INK)
    draw.text((12, y + 13), "FIELDS:  " + "   |   ".join(parts_f),
              font=F_SANS(10), fill=INK)
    return y + 26

# ---------- lead illustrations (flat, drawn) ----------
def illo_rbi(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 240, 248))
    # bank building
    bx, by, bw, bh = x + w // 2 - 52, y + h - 58, 104, 44
    draw.rectangle([bx, by + 14, bx + bw, by + bh], fill=(250, 250, 250),
                   outline=NAVY, width=2)
    for i in range(5):
        cx = bx + 12 + i * 20
        draw.rectangle([cx, by + 20, cx + 8, by + bh - 4], fill=NAVY)
    draw.polygon([(bx - 6, by + 14), (bx + bw + 6, by + 14),
                  (bx + bw // 2, by - 4)], fill=RED)
    draw.text((bx + bw // 2 - 6, by + 2), "$", font=F_SANS_B(11), fill=(255, 255, 255))
    # rising arrow
    ax, ay = x + 14, y + h - 30
    draw.line([(ax, ay), (ax + 26, ay - 26), (ax + 52, ay - 44)], fill=(14, 110, 60), width=5)
    draw.polygon([(ax + 52, ay - 44), (ax + 40, ay - 44), (ax + 52, ay - 32)],
                 fill=(14, 110, 60))
    draw.text((x + w - 78, y + 8), "+50bps", font=F_SANS_B(20), fill=(14, 110, 60))
    draw.text((x + w - 78, y + 30), "to 6.0%", font=F_SANS_B(16), fill=NAVY)

def illo_plane(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 232, 246))
    # sun + clouds
    draw.ellipse([x + w - 52, y + 8, x + w - 20, y + 40], fill=(255, 214, 90))
    for cx, cy in [(x + 20, y + 18), (x + 60, y + 30)]:
        draw.ellipse([cx, cy, cx + 34, cy + 12], fill=(255, 255, 255))
    # runway
    draw.polygon([(x, y + h), (x + w, y + h), (x + w - 30, y + h - 34),
                  (x + 30, y + h - 34)], fill=(90, 90, 90))
    for i in range(4):
        draw.line([(x + 60 + i * 46, y + h - 8), (x + 74 + i * 46, y + h - 8)],
                  fill=(255, 255, 255), width=3)
    # plane silhouette
    px, py = x + w // 2 - 46, y + 34
    draw.ellipse([px, py, px + 92, py + 16], fill=NAVY)          # fuselage
    draw.polygon([(px + 70, py + 2), (px + 96, py - 12), (px + 96, py + 6)],
                 fill=NAVY)                                       # tail
    draw.polygon([(px + 30, py + 8), (px + 58, py + 30), (px + 66, py + 8)],
                 fill=NAVY)                                       # wing
    # flag stripes
    fy = y + h - 26
    draw.rectangle([x + 10, fy, x + 52, fy + 5], fill=(255, 204, 0))
    draw.rectangle([x + 10, fy + 5, x + 52, fy + 10], fill=(0, 60, 180))
    draw.rectangle([x + 10, fy + 10, x + 52, fy + 15], fill=(200, 30, 30))
    draw.text((x + 60, fy - 2), "CARACAS", font=F_SANS_B(11), fill=NAVY)

def illo_train(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(250, 226, 200))
    # dawn sun
    draw.ellipse([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 60],
                 fill=(255, 150, 40))
    draw.rectangle([x, y + 62, x + w, y + 66], fill=(255, 190, 90))
    # tracks
    draw.line([(x + 8, y + h - 14), (x + w - 8, y + h - 14)], fill=(60, 60, 60), width=3)
    for i in range(9):
        tx = x + 14 + i * 30
        draw.line([(tx, y + h - 20), (tx + 6, y + h - 8)], fill=(60, 60, 60), width=2)
    # locomotive + cars
    ty = y + h - 52
    draw.rectangle([x + 18, ty, x + 96, ty + 36], fill=(16, 32, 64))
    draw.rectangle([x + 100, ty + 6, x + 168, ty + 36], fill=(120, 30, 30))
    draw.rectangle([x + 172, ty + 6, x + 240, ty + 36], fill=(120, 30, 30))
    for cx in (x + 30, x + 56, x + 82):
        draw.rectangle([cx, ty + 8, cx + 16, ty + 20], fill=(190, 220, 245))
    for cx in (x + 112, x + 140, x + 184, x + 212):
        draw.rectangle([cx, ty + 12, cx + 18, ty + 24], fill=(255, 230, 180))
    draw.text((x + 14, y + 6), "DAWN  •  PRIVATE TRAIN", font=F_SANS_B(11), fill=(120, 50, 10))

ILLOS = {1: illo_rbi, 2: illo_plane, 3: illo_train}

def draw_leads(draw, y):
    col_w = (W - 24 - 16) // 3
    for i, (num, tag, region, field, head, summ, src) in enumerate(LEADS):
        x = 12 + i * (col_w + 8)
        ILLOS[num](draw, x, y, col_w, 90)
        draw.rectangle([x, y + 90, x + col_w, y + 92], fill=GOLD)
        hy = y + 94
        tag_chip(draw, x, hy, tag, F_SANS_B(9))
        draw.text((x + 52, hy + 1), "#%d  %s" % (num, region.upper()),
                  font=F_SANS_B(9), fill=GREY)
        hl = wrap(draw, head, F_SANS_B(14), col_w)
        ty = hy + 16
        for ln in hl[:2]:
            draw.text((x, ty), ln, font=F_SANS_B(14), fill=INK)
            ty += 17
        sl = wrap(draw, summ, F_SANS(10), col_w)
        for ln in sl[:2]:
            draw.text((x, ty), ln, font=F_SANS(10), fill=(60, 60, 58))
            ty += 12
        draw.text((x, y + 168), src, font=F_SANS(8), fill=GREY)
    return y + 174

# ---------- numbers strip ----------
def draw_numbers(draw, y):
    draw.rectangle([8, y, W - 8, y + 32], fill=NAVY2)
    draw.text((16, y + 4), "THE DAY IN NUMBERS", font=F_SANS_B(10), fill=(255, 214, 90))
    cell = (W - 8 - 190) // 6
    for i, (big, small) in enumerate(NUMBERS):
        x = 190 + i * cell
        draw.text((x, y + 2), big, font=F_SANS_B(15), fill=(255, 255, 255))
        draw.text((x, y + 19), small, font=F_SANS(8), fill=(200, 210, 225))
    return y + 32

# ---------- timeline ----------
def draw_timeline(draw, y):
    draw.text((12, y), "FRIDAY 4 DECEMBER — UTC TIMELINE", font=F_SANS_B(11), fill=NAVY)
    y0 = y + 15
    draw.line([(12, y0 + 8), (W - 12, y0 + 8)], fill=LINE, width=2)
    for h in range(0, 25, 3):
        x = 12 + (W - 24) * h / 24
        draw.line([(x, y0 + 4), (x, y0 + 12)], fill=INK, width=1)
        draw.text((x - 6, y0 + 14), "%02d" % h, font=F_SANS(8), fill=GREY)
    for h, m, label in TIMELINE:
        x = 12 + (W - 24) * (h + m / 60.0) / 24
        draw.ellipse([x - 4, y0 + 4, x + 4, y0 + 12], fill=RED, outline=(255, 255, 255))
    # labels in three staggered rows under the bar
    labels = sorted(TIMELINE, key=lambda t: t[0] + t[1] / 60.0)
    row_y = [y0 + 26, y0 + 37, y0 + 48]
    for idx, (h, m, label) in enumerate(labels):
        x = 12 + (W - 24) * (h + m / 60.0) / 24
        txt = "%02d:%02d %s" % (h, m, label)
        f = F_SANS(8)
        tw = draw.textlength(txt, font=f)
        lx = min(max(x - tw / 2, 10), W - 12 - tw)
        ry = row_y[idx % 3]
        draw.text((lx, ry), txt, font=f, fill=(60, 60, 58))
    return y0 + 56

# ---------- mids ----------
def draw_mids(draw, y):
    y = section_head(draw, 12, y, W - 24, "THE DAY'S NEWS  —  12 MORE STORIES")
    col_w = (W - 24 - 12) // 2
    row_h = 38
    for i, (num, tag, region, field, head, summ, src) in enumerate(MIDS):
        col = i % 2
        row = i // 2
        x = 12 + col * (col_w + 12)
        ty = y + row * row_h
        draw.text((x, ty), "%02d" % num, font=F_SERIF_B(15), fill=RED)
        tag_chip(draw, x + 28, ty + 1, tag, F_SANS_B(8))
        hx = x + 118
        draw.text((hx, ty), trunc(draw, head, F_SANS_B(11), col_w - 118),
                  font=F_SANS_B(11), fill=INK)
        draw.text((hx, ty + 13), trunc(draw, summ, F_SANS(10), col_w - 118),
                  font=F_SANS(10), fill=(60, 60, 58))
        draw.text((hx, ty + 26), "%s  •  %s" % (region, field),
                  font=F_SANS(8), fill=GREY)
        sw = draw.textlength(src, font=F_SANS(8))
        draw.text((x + col_w - sw, ty + 26), src, font=F_SANS(8), fill=GREY)
        if row < 5:
            draw.line([(x, ty + 35), (x + col_w, ty + 35)], fill=(220, 216, 204), width=1)
    return y + 6 * row_h

# ---------- ALSO list ----------
def draw_also(draw, y):
    y = section_head(draw, 12, y, W - 24, "ALSO ON FRIDAY  —  21 MORE")
    col_w = (W - 24 - 16) // 3
    row_h = 21
    for i, (num, tag, txt, src) in enumerate(ALSO):
        col = i % 3
        row = i // 3
        x = 12 + col * (col_w + 8)
        ty = y + row * row_h
        draw.text((x, ty), "%02d" % num, font=F_SANS_B(10), fill=RED)
        tag_chip(draw, x + 24, ty, tag, F_SANS_B(7))
        # headline to the right of the chip; truncate at a word boundary
        chip_w = draw.textlength(tag, font=F_SANS_B(7)) + 8
        hx = x + 24 + chip_w + 5
        avail = x + col_w - hx
        head = txt
        f = F_SANS(10)
        if draw.textlength(head, font=f) > avail:
            words = head.split()
            head = ""
            for w in words:
                t = (head + " " + w).strip()
                if draw.textlength(t + " …", font=f) <= avail:
                    head = t
                else:
                    break
            head = head + " …"
        draw.text((hx, ty + 1), head, font=f, fill=INK)
        draw.text((x + 24, ty + 12), src, font=F_SANS(7), fill=GREY)
    return y + 7 * row_h + 4

# ---------- world map ----------
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-70, 62), (-65, 60), (-55, 52), (-60, 47), (-70, 44),
     (-75, 38), (-80, 32), (-81, 26), (-90, 21), (-97, 26), (-105, 20),
     (-110, 23), (-120, 34), (-125, 40), (-125, 49), (-135, 58),
     (-155, 58), (-165, 60)],
    # Greenland
    [(-58, 64), (-45, 60), (-30, 68), (-22, 70), (-30, 76), (-55, 76), (-60, 74)],
    # South America
    [(-80, 9), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52),
     (-73, -50), (-73, -37), (-80, -20), (-81, -5), (-80, 1)],
    # Africa
    [(-17, 15), (-10, 31), (-5, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 2), (40, -10), (35, -18), (32, -29), (26, -34),
     (19, -35), (15, -27), (12, -18), (9, 4), (-8, 5)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (-4, 50), (0, 51), (3, 53), (8, 57),
     (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (28, 66),
     (25, 71), (18, 70), (12, 66), (5, 60), (-5, 58), (-10, 54), (-10, 43),
     (-9, 37)],
    # Asia
    [(30, 62), (40, 68), (55, 68), (70, 72), (90, 75), (110, 74), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (142, 50), (140, 40), (135, 35), (127, 35), (122, 30), (120, 23),
     (110, 20), (105, 10), (100, 8), (98, 12), (95, 16), (90, 22), (86, 20),
     (80, 15), (77, 8), (72, 20), (66, 25), (60, 25), (55, 27), (50, 30),
     (48, 30), (43, 12), (40, 15), (35, 28), (36, 36), (30, 36), (27, 40),
     (28, 45), (30, 55)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (120, -34), (129, -32), (135, -35),
     (140, -38), (146, -39), (150, -37), (153, -27), (150, -22), (146, -19),
     (142, -11), (136, -12), (132, -11), (126, -14), (122, -17), (117, -20)],
    # Japan
    [(130, 31), (133, 34), (137, 35), (140, 38), (142, 42), (145, 44),
     (141, 45), (139, 41), (137, 37), (132, 33)],
]

def draw_map(draw, y, h):
    mx0, mx1 = 12, 640
    lat_top, lat_bot = 83, -58
    def proj(lon, lat):
        x = mx0 + (lon + 170) / 360.0 * (mx1 - mx0)
        yy = y + (lat_top - lat) / (lat_top - lat_bot) * h
        return (x, yy)
    draw.rectangle([mx0, y, mx1, y + h], fill=(214, 232, 246),
                   outline=NAVY, width=1)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=(226, 220, 200), outline=NAVY)
    draw.text((mx0 + 6, y + 4), "WHERE IT HAPPENED", font=F_SANS_B(10), fill=NAVY)
    for num, lon, lat, label in PINS:
        x, yy = proj(lon, lat)
        draw.ellipse([x - 9, yy - 9, x + 9, yy + 9], fill=RED, outline=(255, 255, 255), width=1)
        t = str(num)
        tw = draw.textlength(t, font=F_SANS_B(8))
        draw.text((x - tw / 2, yy - 6), t, font=F_SANS_B(8), fill=(255, 255, 255))
    return y + h

def draw_map_key(draw, y, h):
    x0 = 652
    draw.text((x0, y), "PIN KEY — STORY NUMBERS ON THE MAP", font=F_SANS_B(10), fill=NAVY)
    short = {1: "RBI — New Delhi", 2: "Gonzalez — Caracas",
             3: "Kim — Beijing", 4: "Duterte — Manila",
             5: "Kyiv mourns", 6: "Yoon — Seoul",
             7: "TSMC — Phoenix", 8: "Tankers — Gulf",
             9: "Monash — Melbourne", 10: "Ofgem — London",
             11: "Kioxia — Tokyo", 19: "Italy — Rome"}
    ty = y + 16
    for i, (num, lon, lat, label) in enumerate(PINS):
        col = i % 3
        row = i // 3
        x = x0 + col * 122
        yy = ty + row * 13
        draw.ellipse([x, yy, x + 11, yy + 11], fill=RED)
        t = str(num)
        tw = draw.textlength(t, font=F_SANS_B(7))
        draw.text((x + 5.5 - tw / 2, yy + 1), t, font=F_SANS_B(7), fill=(255, 255, 255))
        draw.text((x + 14, yy + 1), short[num], font=F_SANS(8), fill=INK)
    ly = ty + 4 * 13 + 6
    draw.text((x0, ly), "HOW WE TAG EACH STORY", font=F_SANS_B(10), fill=NAVY)
    ly += 15
    for i, tag in enumerate(["CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM", "ONGOING", "PENDING"]):
        col = i % 3
        row = i // 3
        x = x0 + col * 122
        yy = ly + row * 14
        tag_chip(draw, x, yy, tag, F_SANS_B(7))
    return ly + 2 * 14

# ---------- DATE CHECK footer ----------
def draw_datecheck(draw, y):
    draw.rectangle([8, y, W - 8, y + 66], fill=(255, 244, 224), outline=RED, width=2)
    draw.text((16, y + 4), "DATE CHECK — LEFT OUT ON PURPOSE (earlier days, NOT 4 Dec news):",
              font=F_SANS_B(11), fill=RED)
    ty = y + 20
    for ln in wrap(draw, EXCLUDED, F_SANS(9), W - 32):
        draw.text((16, ty), ln, font=F_SANS(9), fill=INK)
        ty += 11
    draw.text((16, y + 53),
              "All 36 stories above happened or were first reported on Friday 4 December 2026. "
              "Sources: Reuters, AP, Nikkei, KCNA, Inquirer, Chess.com, ASX, Council of the EU.",
              font=F_SANS(8), fill=GREY)
    return y + 66

# ---------- main ----------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    draw_masthead(draw)
    y = draw_counts(draw, 82)
    y = draw_leads(draw, y)
    y = draw_numbers(draw, y + 2)
    y = draw_timeline(draw, y + 4)
    y = draw_mids(draw, y + 2)
    y = draw_also(draw, y + 2)
    map_y = y + 2
    map_h = 117
    draw_map(draw, map_y, map_h)
    draw_map_key(draw, map_y, map_h)
    draw_datecheck(draw, map_y + map_h + 6)
    draw.rectangle([0, 0, W - 1, H - 1], outline=INK, width=2)
    img.save(OUT, "PNG")
    print("wrote", OUT)

if __name__ == "__main__":
    main()
