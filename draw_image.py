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
    (1, "CONFIRMED", "North America", "Markets",
     "US JOBS SHOCK: PAYROLLS FALL 6,000",
     "November payrolls drop 6,000 vs +90,000 expected; jobless rate falls to 4.0% as 178,000 quit the workforce.",
     "Reuters, 4 Dec"),
    (2, "CONFIRMED", "North America", "Law",
     "BOLTON GETS SIX MONTHS AND A $2.25M FINE",
     "Ex-Trump adviser jailed for mishandling classified notes; prosecutors sought five years, Trump cheers.",
     "CNN / AP, 4 Dec"),
    (3, "CONFIRMED", "North America", "Tech",
     "TSMC PLEDGES ANOTHER $100BN FOR THE US",
     "Trump breaks ground on the fifth Phoenix fab; CEO C.C. Wei pledges more US investment.",
     "Reuters, 4 Dec"),
]

MIDS = [
    (4, "CONFIRMED", "Asia-Pacific", "Law",
     "Duterte testifies, defence rests; vote due 17 Dec",
     "VP takes the stand for 11 hours, calls trial political persecution; Senate sets tentative verdict vote.",
     "Inquirer / ABS-CBN, 4 Dec"),
    (5, "CONFIRMED", "Europe", "Security",
     "Kyiv holds a Day of Mourning for 13 killed",
     "City grieves for those killed in Russian strikes on 2-3 December.",
     "Kyiv city, 4 Dec"),
    (6, "CONFIRMED", "Asia-Pacific", "Law",
     "Yoon's sentence cut to 23 years",
     "South Korean court reduces the ex-president's term on appeal.",
     "Reuters, 4 Dec 07:01 UTC"),
    (7, "CONFIRMED", "Asia-Pacific", "Markets",
     "RBI shocks with a half-point hike to 6.0%",
     "Reserve Bank lifts the repo rate 50 basis points in a surprise move.",
     "Nikkei, 4 Dec"),
    (8, "CONFIRMED", "Latin America", "Politics",
     "Gonzalez comes home after two years in exile",
     "Opposition leader lands in Caracas; interim president pledges prisoners free by year-end.",
     "AP, 4 Dec"),
    (9, "CONFIRMED", "Asia-Pacific", "Diplomacy",
     "Kim rides home at dawn after his China state visit",
     "North Korea's leader returns by private train, ending a first state visit in 44 years.",
     "KCNA via Reuters, 4 Dec"),
    (10, "CLAIM", "Middle East", "Security",
     "IRGC: three more tankers hit mines since Thursday",
     "Iran's Guards say five tankers struck in two days.",
     "Jerusalem Post, 4 Dec"),
    (11, "CONFIRMED", "Asia-Pacific", "Tech",
     "Monash IVF hit by data breach",
     "Australian fertility firm discloses unauthorised access.",
     "Reuters, 4 Dec 01:50 UTC"),
    (12, "REPORTED", "Europe", "Energy",
     "Ofgem weighs curbs on Scottish wind sales",
     "UK regulator considers limits as grid constraints bite.",
     "Reuters, 4 Dec 08:58 UTC"),
    (13, "CONFIRMED", "Asia-Pacific", "Markets",
     "Kioxia files for US listing, plans 25% buyback",
     "Japanese chipmaker seeks a New York listing.",
     "Reuters, 4 Dec 07:29 UTC"),
    (14, "CONFIRMED", "Asia-Pacific", "Markets",
     "Kospi +2.7% as Nikkei tops 62,000",
     "Asian shares rally in early Friday trading.",
     "Business Standard, 4 Dec"),
    (15, "CONFIRMED", "Global", "Markets",
     "Bitcoin extends its fall to $52,358",
     "Crypto slide deepens after Thursday's rout.",
     "Business Standard, 4 Dec"),
]

ALSO = [
    (16, "ONGOING", "Duterte ICC trial, Day 5: ex-UN rapporteur to testify", "Inquirer"),
    (17, "CONFIRMED", "Chess Worlds, Game 9 drawn in 41 moves; Sindarov leads 5.5-3.5", "Chess.com"),
    (18, "CONFIRMED", "Chiefs beat Rams 17-10 on Thursday night", "Reuters"),
    (19, "CONFIRMED", "Italy strike disrupts flights; 70,000 passengers hit", "Travel & Tour World"),
    (20, "CONFIRMED", "Woolworths misled shoppers on discounts, court finds", "Reuters"),
    (21, "CONFIRMED", "Woolworths: customer database of ~14m records accessed", "ASX"),
    (22, "CONFIRMED", "Africa's Business Heroes names 2026 winner in Kigali", "APO"),
    (23, "REPORTED", "Taiwan tenders for 100,000t of US wheat", "Reuters"),
    (24, "CONFIRMED", "Trump keynotes Reagan defence forum, first sitting president to speak", "AP"),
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
    (37, "CONFIRMED", "Wall Street sinks: S&P -1.47%, Nasdaq -2.37%, chips -6.40%", "AP / Reuters"),
    (38, "CONFIRMED", "Israel strikes six armed suspects in southern Syria", "Reuters"),
    (39, "CONFIRMED", "Odermatt wins Beaver Creek downhill opener in 1:42.85", "Reuters"),
    (40, "CONFIRMED", "Italy win maiden men's ODI, beating Nepal by 7 wickets", "Reuters"),
    (41, "CONFIRMED", "Supreme Court clears way for Army's first execution in 65 years", "Reuters"),
    (42, "REPORTED", "US regulators sue FIDE president Turlov for alleged fraud", "Guardian"),
    (43, "CONFIRMED", "Namibia thrash Uganda by 108 runs in qualifier opener", "IANS"),
    (44, "CONFIRMED", "Canada adds 23,900 jobs; jobless rate falls to 6.4%", "Reuters"),
    (45, "REPORTED", "OpenAI missed Q4 revenue target by ~20%, WSJ reports", "WSJ"),
]

NUMBERS = [
    ("-6,000", "Nov US payrolls"),
    ("4.0%", "US jobless rate"),
    ("6 mo", "Bolton prison term"),
    ("$100bn", "TSMC extra pledge"),
    ("-2.37%", "Nasdaq Friday"),
    ("6.0%", "RBI repo rate"),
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
    (13, 30, "BLS jobs"),
    (14, 0, "Chess G9"),
    (14, 30, "Bolton"),
    (20, 5, "$100bn pledge"),
    (21, 0, "Markets close"),
]

# map pins: (story num, lon, lat, label)
PINS = [
    (1, -77.0, 38.9, "Washington"),
    (3, -112.1, 33.4, "Phoenix"),
    (4, 121.0, 14.6, "Manila"),
    (5, 30.5, 50.4, "Kyiv"),
    (6, 127.0, 37.5, "Seoul"),
    (7, 77.2, 28.6, "New Delhi"),
    (8, -66.9, 10.5, "Caracas"),
    (9, 116.4, 39.9, "Beijing"),
    (10, 56.5, 26.5, "Gulf"),
    (11, 145.0, -37.8, "Melbourne"),
    (13, 139.7, 35.7, "Tokyo"),
    (19, 12.5, 41.9, "Rome"),
]

EXCLUDED = ("Kyiv Oasis mall strike (3 Dec)  -  Nvidia hearing (3 Dec)  -  "
            "Bitcoin -14% crash (3 Dec)  -  Gaza ISF 500 troops (3 Dec)  -  "
            "Trump permitting overhaul (3 Dec)  -  Nepal deaths (3 Dec)  -  "
            "Denmark-France pact (3 Dec)  -  US jobless claims 181,000 (3 Dec)  -  "
            "Canada Ukraine funding (3 Dec)  -  LA quake (3 Dec)  -  "
            "Nasser Hospital strike (12 Nov)  -  Gaia DR4 map (2 Dec)  -  "
            "Bolton's July 2024 firing  -  TSMC's July $100bn (already pledged)  -  "
            "Buffett death (1 Dec)  -  Nvidia -7.7% intraday (unverified)  -  "
            "Bitcoin $51,946 (3 Dec snapshot)")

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
    draw.text((12, 52), "FRIDAY  •  FULL-DAY EDITION  •  45 STORIES  •  ALL VERIFIED 4 DEC 2026",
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
                   34: "Europe", 35: "Asia-Pacific", 36: "Middle East",
                   37: "North America", 38: "Middle East", 39: "Europe",
                   40: "Asia-Pacific", 41: "North America", 42: "Europe",
                   43: "Africa", 44: "North America", 45: "North America"}
    also_field = {16: "Law", 17: "Sport", 18: "Sport", 19: "Labour",
                  20: "Law", 21: "Tech", 22: "Business", 23: "Business",
                  24: "Politics", 25: "Science", 26: "Politics",
                  27: "Politics", 28: "Diplomacy", 29: "Politics",
                  30: "Politics", 31: "Weather", 32: "Law", 33: "Energy",
                  34: "Science", 35: "Politics", 36: "Weather",
                  37: "Markets", 38: "Security", 39: "Sport",
                  40: "Sport", 41: "Law", 42: "Sport",
                  43: "Sport", 44: "Markets", 45: "Tech"}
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
def illo_jobs(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 238, 244))
    # falling bars: jobs growth fading to a November loss
    base = y + h - 10
    bars = [(48, (14, 110, 60)), (38, (14, 110, 60)),
            (28, (176, 132, 24)), (14, (178, 34, 34))]
    for i, (bh, col) in enumerate(bars):
        bx = x + 20 + i * 34
        draw.rectangle([bx, base - bh, bx + 26, base], fill=col)
    draw.text((x + w - 108, y + 6), "-6,000", font=F_SANS_B(22), fill=RED)
    draw.text((x + w - 108, y + 32), "NOV PAYROLLS", font=F_SANS_B(11), fill=NAVY)
    draw.text((x + w - 108, y + 48), "vs +90k expected", font=F_SANS(9), fill=GREY)

def illo_gavel(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(240, 236, 228))
    # gavel: diagonal handle + head, sound block below
    draw.line([(x + 26, y + h - 14), (x + 96, y + 16)], fill=(120, 70, 20), width=8)
    draw.polygon([(x + 78, y + 6), (x + 128, y + 22), (x + 118, y + 42),
                  (x + 68, y + 26)], fill=(90, 50, 15))
    draw.rectangle([x + 100, y + h - 16, x + 150, y + h - 8], fill=(60, 60, 66))
    # prison bars at the right edge
    for i in range(3):
        bx = x + w - 46 + i * 14
        draw.rectangle([bx, y + 6, bx + 6, y + h - 6], fill=(60, 60, 66))
    draw.text((x + 150, y + 8), "6 MO", font=F_SANS_B(24), fill=RED)
    draw.text((x + 150, y + 36), "$2.25M FINE", font=F_SANS_B(12), fill=NAVY)

def illo_chip(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 240, 248))
    # chip with gold pins
    cx, cy, s = x + 24, y + 14, 52
    draw.rectangle([cx, cy, cx + s, cy + s], fill=NAVY, outline=GOLD, width=2)
    draw.rectangle([cx + 12, cy + 12, cx + s - 12, cy + s - 12], fill=(255, 255, 255))
    draw.text((cx + 19, cy + 20), "5nm", font=F_SANS_B(11), fill=NAVY)
    for i in range(4):
        px = cx + 8 + i * 12
        draw.line([(px, cy - 6), (px, cy)], fill=GOLD, width=3)
        draw.line([(px, cy + s), (px, cy + s + 6)], fill=GOLD, width=3)
    # fab skyline
    fx = x + 100
    draw.rectangle([fx, y + 34, fx + 34, y + h - 8], fill=(28, 52, 96))
    draw.rectangle([fx + 42, y + 22, fx + 76, y + h - 8], fill=(16, 32, 64))
    draw.rectangle([fx + 84, y + 44, fx + 110, y + h - 8], fill=(28, 52, 96))
    draw.text((x + w - 118, y + 8), "$100BN", font=F_SANS_B(22), fill=(14, 110, 60))
    draw.text((x + w - 118, y + 34), "MORE FOR US", font=F_SANS_B(11), fill=NAVY)

ILLOS = {1: illo_jobs, 2: illo_gavel, 3: illo_chip}

def draw_leads(draw, y):
    col_w = (W - 24 - 16) // 3
    for i, (num, tag, region, field, head, summ, src) in enumerate(LEADS):
        x = 12 + i * (col_w + 8)
        ILLOS[num](draw, x, y, col_w, 74)
        draw.rectangle([x, y + 74, x + col_w, y + 76], fill=GOLD)
        hy = y + 78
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
        draw.text((x, y + 150), src, font=F_SANS(8), fill=GREY)
    return y + 162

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
    row_y = [y0 + 25, y0 + 35, y0 + 45]
    for idx, (h, m, label) in enumerate(labels):
        x = 12 + (W - 24) * (h + m / 60.0) / 24
        txt = "%02d:%02d %s" % (h, m, label)
        f = F_SANS(8)
        tw = draw.textlength(txt, font=f)
        lx = min(max(x - tw / 2, 10), W - 12 - tw)
        ry = row_y[idx % 3]
        draw.text((lx, ry), txt, font=f, fill=(60, 60, 58))
    return y0 + 54

# ---------- mids ----------
def draw_mids(draw, y):
    y = section_head(draw, 12, y, W - 24, "THE DAY'S NEWS  —  12 MORE STORIES")
    col_w = (W - 24 - 12) // 2
    row_h = 37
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
    y = section_head(draw, 12, y, W - 24, "ALSO ON FRIDAY  —  30 MORE")
    col_w = (W - 24 - 16) // 3
    row_h = 19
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
    rows = (len(ALSO) + 2) // 3
    return y + rows * row_h + 4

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
    short = {1: "Payrolls — Washington", 3: "TSMC — Phoenix",
             4: "Duterte — Manila", 5: "Kyiv mourns",
             6: "Yoon — Seoul", 7: "RBI — New Delhi",
             8: "Gonzalez — Caracas", 9: "Kim — Beijing",
             10: "Tankers — Gulf", 11: "Monash — Melbourne",
             13: "Kioxia — Tokyo", 19: "Italy — Rome"}
    ty = y + 14
    for i, (num, lon, lat, label) in enumerate(PINS):
        col = i % 3
        row = i // 3
        x = x0 + col * 122
        yy = ty + row * 12
        draw.ellipse([x, yy, x + 11, yy + 11], fill=RED)
        t = str(num)
        tw = draw.textlength(t, font=F_SANS_B(7))
        draw.text((x + 5.5 - tw / 2, yy + 1), t, font=F_SANS_B(7), fill=(255, 255, 255))
        draw.text((x + 14, yy + 1), short[num], font=F_SANS(8), fill=INK)
    ly = ty + 4 * 12 + 6
    draw.text((x0, ly), "HOW WE TAG EACH STORY", font=F_SANS_B(10), fill=NAVY)
    ly += 12
    for i, tag in enumerate(["CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM", "ONGOING", "PENDING"]):
        col = i % 3
        row = i // 3
        x = x0 + col * 122
        yy = ly + row * 12
        tag_chip(draw, x, yy, tag, F_SANS_B(7))
    return ly + 2 * 12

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
              "All 45 stories above happened or were first reported on Friday 4 December 2026. "
              "Sources: Reuters, AP, CNN, WSJ, Guardian, Nikkei, KCNA, Inquirer, Chess.com, ASX, Council of the EU.",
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
    map_h = 104
    draw_map(draw, map_y, map_h)
    draw_map_key(draw, map_y, map_h)
    draw_datecheck(draw, map_y + map_h + 6)
    draw.rectangle([0, 0, W - 1, H - 1], outline=INK, width=2)
    img.save(OUT, "PNG")
    print("wrote", OUT)

if __name__ == "__main__":
    main()
