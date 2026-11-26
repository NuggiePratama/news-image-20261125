#!/usr/bin/env python3
"""Draw the 25 November 2026 world-news image (1024x1024 PNG).

Standalone Pillow program. No network, no clock, no randomness, no
input files: the story table lives in this file, so re-running it
always writes the same bytes to entry.png beside this script.

Page order, top to bottom: navy masthead; amber DATE CHECK strip
(two lines); hero band with two hand-drawn glyphs (a rocket for
Shenzhou-24, a refinery for Ras Tanura) plus a red news line; a
dotted UTC timeline with six stops; the story grid (50 stories in
7 regions, packed into three columns, tallest region first);
a navy "By the numbers" band; a three-line ticker; a sources footer.

Confidence marks on every story:
  [H] confirmed by two or more major sources, or an official statement
  [M] one source only, or agencies report the figures differently
  [R] reported and attributed, not independently confirmed
Nothing in the image is dated before Wednesday 25 November 2026:
events that happened earlier are only mentioned inside a story whose
own news is the 25 November development, and the DATE CHECK strip
names the 24 November items a reader might mistake for today's.
"""
import os

from PIL import Image, ImageDraw, ImageFont

CANVAS_W, CANVAS_H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "entry.png")

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# region, mark, headline, one-line brief
NEWS = [
    # ---- Middle East (9) ----
    ("MIDDLE EAST", "R", "Two tankers hit mines in Hormuz",
     "IRGC claim; ships unnamed, unconfirmed."),
    ("MIDDLE EAST", "H", "US tells citizens: leave Iran now",
     "Alert after attacks on US assets in Gulf."),
    ("MIDDLE EAST", "M", "Houthis claim Ras Tanura refinery hit",
     "Smoke seen; Riyadh says 4 drones downed."),
    ("MIDDLE EAST", "H", "Saudi coalition hits Hodeidah port",
     "Strikes on Yemen port, Saada and Amran."),
    ("MIDDLE EAST", "H", "Saudi defences down Houthi drones",
     "4 over Ras Tanura, 3 in Eastern Province."),
    ("MIDDLE EAST", "M", "Houthis advance on Aden",
     "Fighters 50 miles north; residents flee."),
    ("MIDDLE EAST", "H", "Judges: drop Netanyahu bribery case",
     "Case 4000 conviction chances 'low'."),
    ("MIDDLE EAST", "H", "Gaza strike kills Hamas security chief",
     "Abu al-Awf, wife, 2 daughters killed."),
    ("MIDDLE EAST", "H", "Iraq court backs federal oil control",
     "Troops at borders, oversight of oilfields."),
    # ---- Europe & Ukraine (10) ----
    ("EUROPE & UKRAINE", "M", "Ukraine hits Savasleyka airbase",
     "3 MiG-31s, 2 Su-34s knocked out - Kyiv."),
    ("EUROPE & UKRAINE", "M", "Ukraine drones hit 2 Samara refineries",
     "Syzran, Kuibyshev ablaze overnight."),
    ("EUROPE & UKRAINE", "H", "Russia strikes cut power in 5 regions",
     "DTEK plant halted; Naftogaz site ablaze."),
    ("EUROPE & UKRAINE", "H", "Zaporizhzhia plant loses power again",
     "17th blackout this year; diesels on."),
    ("EUROPE & UKRAINE", "H", "Leak: 490,334 Russian war dead",
     "BBC/Mediazona count from Rosstat files."),
    ("EUROPE & UKRAINE", "H", "Poland plans no-fly zone by Ukraine",
     "After Russian airspace incursions."),
    ("EUROPE & UKRAINE", "H", "UK warns of Russian sabotage threat",
     "MoD, MI5 alert firms backing Ukraine."),
    ("EUROPE & UKRAINE", "H", "Ukraine needs EUR 115bn for 2027",
     "EUR 90bn secured; EUR 25bn gap - Zelensky."),
    ("EUROPE & UKRAINE", "H", "US approves $621.9m F-16 sale",
     "Europe-funded upkeep; no US cash."),
    ("EUROPE & UKRAINE", "M", "Ukraine laser 'Blysk' downs drone",
     "First-ever laser intercept claim - Kyiv."),
    # ---- Americas (9) ----
    ("AMERICAS", "H", "US proposes tariffs on 14 partners",
     "Section 301 duties target overcapacity."),
    ("AMERICAS", "H", "US economy grew 4.3% in Q3",
     "GDP revised up; Oct PCE inflation 3.8%."),
    ("AMERICAS", "H", "Wall St mixed before Thanksgiving",
     "Dow +0.3% tops 50,183; Nasdaq -0.6%."),
    ("AMERICAS", "H", "Abrego Garcia lands in Spain",
     "Leaves US on own terms; speaks in Madrid."),
    ("AMERICAS", "H", "Judge refuses ban on pro-Trump ads",
     "Taxpayer-funded spots can run; DNC loses."),
    ("AMERICAS", "H", "Steelers release Aaron Rodgers",
     "Hours after he rips coach McCarthy on TV."),
    ("AMERICAS", "H", "Six die in Cessna crash off Mississippi",
     "Two boys, 8 and 10, among the dead."),
    ("AMERICAS", "M", "King tides flood California",
     "Peak tide Wed; roads shut, evacuations."),
    ("AMERICAS", "H", "Cartagena siege ends; hostages freed",
     "Police storm shop; all survivors safe."),
    # ---- Asia-Pacific (7) ----
    ("ASIA-PACIFIC", "H", "Solomons pick Australia over China",
     "Treaty bans foreign bases; $740m, 10 yrs."),
    ("ASIA-PACIFIC", "H", "China probes Shanghai party chief",
     "Chen Jining, a Politburo star, probed."),
    ("ASIA-PACIFIC", "H", "Bangladesh raises garment wage 36%",
     "Minimum pay now 17,000 taka a month."),
    ("ASIA-PACIFIC", "H", "Malaysia sues Google for $146m",
     "Two suits over YouTube gambling, scams."),
    ("ASIA-PACIFIC", "M", "Asian tech shares tumble",
     "SoftBank -15%, Advantest -13% in AI rout."),
    ("ASIA-PACIFIC", "M", "Dozens trapped in flooded Java mine",
     "Illegal gold mine floods; 26-29 missing."),
    ("ASIA-PACIFIC", "H", "N. Korea expels Swiss diplomat",
     "Orders Pyongyang office shut in 48 hours."),
    # ---- Africa (7) ----
    ("AFRICA", "H", "Cairo tanker fire kills 31",
     "Fuel tanker overturns; 31 dead, 21 hurt."),
    ("AFRICA", "M", "Sudan drones kill 19 in Blue Nile",
     "RSF drones hit Damazin homes; 19 dead."),
    ("AFRICA", "R", "Congo rebels pull back near Bunia",
     "Army retakes Iga-Barriere - one source."),
    ("AFRICA", "M", "Guinea creates $1bn wealth fund",
     "Simandou fund law passed; $1bn in 5 yrs."),
    ("AFRICA", "M", "Senegal MPs defy budget decree",
     "Assembly votes to scrap Faye's decree."),
    ("AFRICA", "M", "S. Africa holds line on AGOA",
     "No trade-off on empowerment for tariffs."),
    ("AFRICA", "H", "Haftar meets Erdogan in Ankara",
     "First official Turkey visit; rivals thaw."),
    # ---- Markets & Tech (5) ----
    ("MARKETS & TECH", "H", "Oil jumps on refinery attack",
     "Brent $94.61, WTI $83.68 after claim."),
    ("MARKETS & TECH", "H", "S&P puts Nvidia on downgrade watch",
     "Board flaws exposed by Huang exit, return."),
    ("MARKETS & TECH", "M", "Dell falls despite record quarter",
     "Revenue $54.9bn, AI servers $22bn."),
    ("MARKETS & TECH", "M", "Gold slides below $3,500",
     "Sinks as Fed hike bets harden."),
    ("MARKETS & TECH", "H", "FCC clears 1m SpaceX AI satellites",
     "Starmind orbital data centres approved."),
    # ---- Science, Space, Sport & World (3) ----
    ("SCIENCE, SPACE, SPORT & WORLD", "H", "Shenzhou-24 docks, first foreigner",
     "Pakistan's Ali joins Tiangong; crew of 3."),
    ("SCIENCE, SPACE, SPORT & WORLD", "H", "Champions League: Bayern fall",
     "Lille 2-1 Bayern; PSG 2-2 Roma; Reds win."),
    ("SCIENCE, SPACE, SPORT & WORLD", "M", "2 Libyan officers die of wounds",
     "Hurt in the Merkury attack off Benghazi."),
]

# (UTC time, short label) — six stops across the day
DAYLINE = [
    ("00:18", "Shenzhou-24 launches"),
    ("03:56", "Shenzhou docks"),
    ("09:13", "US: leave Iran now"),
    ("13:30", "US GDP 4.3%; tariffs"),
    ("16:59", "Ras Tanura claim"),
    ("19:28", "Netanyahu case call"),
]

# (big value, small label) — eight figures from the day
FIGURES = [
    ("50", "stories"),
    ("7", "regions"),
    ("4.3%", "US GDP"),
    ("3.8%", "Oct PCE"),
    ("$94.61", "Brent"),
    ("490,334", "Russian dead"),
    ("EUR 115bn", "Ukraine 2027"),
    ("31", "Cairo dead"),
]

TICKER = [
    "Also: Saudi man kidnapped in Niger [R]  -  Shein agrees $100m FTC settlement [M]  -  Xiamen Air orders 50 Boeing 737-8 [M]",
    "Deere profit misses; tractor sales -15% [H]  -  Army destroys 4,400kg lead azide in Iowa [H]  -  S. Sudan attack toll disputed [M]",
    "Not 25 Nov: Huawei verdict, turkey pardon, Ariane 6 launch and US confidence (103.3) all happened on 24 Nov.",
]

BLACK = (16, 20, 32)
PAPER = (250, 247, 238)
DEEP = (14, 42, 68)
GOLD = (245, 196, 66)
TEAL = (14, 110, 110)
CRIMSON = (176, 32, 32)
MUSTARD = (150, 110, 0)
MUTE = (90, 92, 100)
CARD_BG = (255, 255, 255)
RULE = (205, 200, 186)
STRIP = (232, 228, 216)

# Story-grid geometry. The grid is three columns of region blocks; every
# measurement below is derived from these six numbers, so a layout tweak
# touches one place instead of a dozen scattered literals.
MARGIN = 14    # page margin at the left and right edges (px)
GUTTER = 30    # gap between two story columns (px)
COL_W = 312    # story column width (px)
HEADER_H = 20  # region header band height (px)
CARD_H = 36    # story card pitch: headline row + body row + gap (px)
CARD_BOX_H = 34  # story card rectangle height (px)


def typeface(size, bold=False):
    return ImageFont.truetype(SANS_BOLD if bold else SANS, size)


def fit(draw, text, fnt, limit):
    """Shorten text with an ellipsis until it fits inside limit pixels."""
    if draw.textlength(text, font=fnt) <= limit:
        return text
    dots = "..."
    low, high = 0, len(text)
    while low < high:
        mid = (low + high + 1) // 2
        if draw.textlength(text[:mid] + dots, font=fnt) <= limit:
            low = mid
        else:
            high = mid - 1
    return text[:low] + dots


def mark_colour(mark):
    if mark == "H":
        return TEAL
    if mark == "R":
        return CRIMSON
    return MUSTARD


def glyph_rocket(d, x, y, k, col):
    """Small rocket: nose cone, body, fins, flame."""
    d.polygon([(x + 14 * k, y), (x + 22 * k, y + 12 * k),
               (x + 6 * k, y + 12 * k)], fill=col)
    d.rectangle([x + 6 * k, y + 12 * k, x + 22 * k, y + 34 * k], fill=col)
    d.polygon([(x + 6 * k, y + 26 * k), (x, y + 38 * k),
               (x + 6 * k, y + 34 * k)], fill=col)
    d.polygon([(x + 22 * k, y + 26 * k), (x + 28 * k, y + 38 * k),
               (x + 22 * k, y + 34 * k)], fill=col)
    d.polygon([(x + 11 * k, y + 34 * k), (x + 17 * k, y + 34 * k),
               (x + 14 * k, y + 44 * k)], fill=CRIMSON)


def glyph_refinery(d, x, y, k, col):
    """Small refinery: two towers, a tank, a flame."""
    d.rectangle([x + 4 * k, y + 14 * k, x + 12 * k, y + 40 * k], fill=col)
    d.rectangle([x + 16 * k, y + 6 * k, x + 24 * k, y + 40 * k], fill=col)
    d.rectangle([x + 30 * k, y + 24 * k, x + 52 * k, y + 40 * k], fill=col)
    d.polygon([(x + 18 * k, y + 6 * k), (x + 22 * k, y + 6 * k),
               (x + 20 * k, y - 4 * k)], fill=CRIMSON)
    d.arc([x + 34 * k, y + 40 * k, x + 48 * k, y + 48 * k], 180, 360,
          fill=col, width=2)


def group_by_region(rows):
    groups = []
    for row in rows:
        if not groups or groups[-1][0] != row[0]:
            groups.append((row[0], [row]))
        else:
            groups[-1][1].append(row)
    return groups


def block_height(n_stories):
    # region header (HEADER_H) + one CARD_H pitch per story
    return HEADER_H + CARD_H * n_stories


def draw():
    pic = Image.new("RGB", (CANVAS_W, CANVAS_H), PAPER)
    d = ImageDraw.Draw(pic)

    # ---- Masthead ----
    d.rectangle([0, 0, CANVAS_W, 58], fill=DEEP)
    d.text((14, 8), "THE WORLD IN ONE IMAGE", font=typeface(26, True),
           fill=(255, 255, 255))
    d.text((14, 38), "50 date-checked stories  -  7 regions  -  one UTC timeline",
           font=typeface(12), fill=(190, 200, 220))
    day = "WEDNESDAY 25 NOVEMBER 2026"
    d.text((CANVAS_W - 14 - d.textlength(day, font=typeface(20, True)), 12),
           day, font=typeface(20, True), fill=GOLD)
    note = "All times UTC"
    d.text((CANVAS_W - 14 - d.textlength(note, font=typeface(11)), 38),
           note, font=typeface(11), fill=(190, 200, 220))

    # ---- DATE CHECK strip, two lines ----
    d.rectangle([0, 58, CANVAS_W, 96], fill=GOLD)
    d.text((14, 62),
           "DATE CHECK - Wed 25 Nov 2026  -  Every story first reported or confirmed on 25 Nov (UTC)",
           font=typeface(11, True), fill=BLACK)
    d.text((14, 78),
           "[H] confirmed by 2+ sources or an official statement  -  [M] one source / figures differ  -  "
           "[R] reported, attributed, not independently confirmed",
           font=typeface(11, True), fill=BLACK)

    # ---- Hero band ----
    d.rectangle([0, 96, CANVAS_W, 156], fill=CARD_BG)
    d.line([0, 156, CANVAS_W, 156], fill=RULE, width=1)
    glyph_rocket(d, 18, 102, 0.7, DEEP)
    d.text((56, 102), "Shenzhou-24 docks with first foreigner aboard",
           font=typeface(14, True), fill=BLACK)
    d.text((56, 120), "Pakistan's Zeeshan Ali joins Tiangong; crew of three.",
           font=typeface(11), fill=MUTE)
    glyph_refinery(d, 547, 104, 0.7, TEAL)
    d.text((600, 102), "Houthis claim Ras Tanura refinery hit; oil jumps",
           font=typeface(14, True), fill=BLACK)
    d.text((600, 120), "Brent $94.61, +3.5%; two tankers hit mines in Hormuz.",
           font=typeface(11), fill=MUTE)
    d.text((14, 140),
           "US proposes tariffs on 14 partners  -  GDP +4.3%, inflation 3.8%  -  Dow tops 50,183",
           font=typeface(11, True), fill=CRIMSON)

    # ---- UTC timeline: dotted line, six stops ----
    d.rectangle([0, 156, CANVAS_W, 192], fill=STRIP)
    rail_y = 176
    first_x, last_x = 70, CANVAS_W - 70
    for i in range(first_x, last_x + 1, 6):
        d.point((i, rail_y), fill=MUTE)
    for idx, (when, what) in enumerate(DAYLINE):
        cx = first_x + idx * (last_x - first_x) // (len(DAYLINE) - 1)
        d.ellipse([cx - 4, rail_y - 4, cx + 4, rail_y + 4], fill=DEEP)
        t = when
        d.text((cx - d.textlength(t, font=typeface(10, True)) / 2, 159),
               t, font=typeface(10, True), fill=DEEP)
        lab = fit(d, what, typeface(9), 150)
        d.text((cx - d.textlength(lab, font=typeface(9)) / 2, 181),
               lab, font=typeface(9), fill=BLACK)
    d.line([0, 192, CANVAS_W, 192], fill=RULE, width=1)

    # ---- Story grid: three columns, tallest region block first ----
    groups = group_by_region(NEWS)
    groups.sort(key=lambda g: block_height(len(g[1])), reverse=True)
    columns = [[], [], []]
    heights = [0, 0, 0]
    for name, items in groups:
        pick = heights.index(min(heights))
        columns[pick].append((name, items))
        heights[pick] += block_height(len(items)) + 10
    top, bottom = 200, 934
    col_x = [MARGIN, MARGIN + COL_W + GUTTER, MARGIN + 2 * (COL_W + GUTTER)]
    col_w = COL_W
    lowest = top
    for ci, blocks in enumerate(columns):
        used = sum(block_height(len(items)) + 10 for _, items in blocks) - 10
        slack = (bottom - top - used) // max(1, len(blocks))
        y = top
        for name, items in blocks:
            d.rectangle([col_x[ci], y, col_x[ci] + col_w, y + HEADER_H], fill=DEEP)
            d.text((col_x[ci] + 8, y + 3), name, font=typeface(12, True),
                   fill=(255, 255, 255))
            count = str(len(items))
            d.text((col_x[ci] + col_w - 8 - d.textlength(count, font=typeface(11, True)),
                    y + 4), count, font=typeface(11, True), fill=GOLD)
            y += HEADER_H
            for _, mark, head, body in items:
                d.rectangle([col_x[ci], y + 1, col_x[ci] + col_w, y + 1 + CARD_BOX_H],
                            fill=CARD_BG, outline=RULE)
                d.text((col_x[ci] + 5, y + 4), "[%s]" % mark,
                       font=typeface(11, True), fill=mark_colour(mark))
                d.text((col_x[ci] + 34, y + 4),
                       fit(d, head, typeface(11, True), col_w - 40),
                       font=typeface(11, True), fill=BLACK)
                d.text((col_x[ci] + 5, y + 20),
                       fit(d, body, typeface(10), col_w - 10),
                       font=typeface(10), fill=MUTE)
                y += CARD_H
            y += slack + 10
        lowest = max(lowest, y)
    assert lowest <= bottom + 12, "grid overflow: %d" % lowest

    # ---- By the numbers: eight even slots ----
    d.rectangle([0, 934, CANVAS_W, 972], fill=DEEP)
    d.text((14, 940), "BY THE NUMBERS", font=typeface(12, True), fill=GOLD)
    slot = (CANVAS_W - 180) / len(FIGURES)
    for i, (val, lab) in enumerate(FIGURES):
        sx = 168 + int(i * slot)
        d.text((sx, 938), val, font=typeface(15, True), fill=(255, 255, 255))
        d.text((sx, 956), lab, font=typeface(10), fill=(190, 200, 220))

    # ---- Ticker (three lines) and footer ----
    ty = 976
    for line in TICKER:
        d.text((14, ty), fit(d, line, typeface(10), CANVAS_W - 28),
               font=typeface(10), fill=BLACK)
        ty += 13
    d.text((14, 1014),
           "Sources: Reuters, AP, AFP, BBC, CNN, dailysummaryof.com, official statements, company releases.",
           font=typeface(9), fill=MUTE)

    pic.save(TARGET, optimize=True)
    return TARGET


if __name__ == "__main__":
    out = draw()
    print("wrote %s %d bytes" % (out, os.path.getsize(out)))
