#!/usr/bin/env python3
"""Render entry.png for news-image-20261125, account b156, NUMBERS variant.
50 stories, all 25 November 2026. 1024x1024, stdlib-free render (PIL only here,
build-time). Geometry is asserted: every fitted font is the font actually drawn,
every strip/column right edge is measured and asserted <= 1024.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, int(size))


def tw(d, s, f):
    return d.textlength(s, font=f)


def fit_font(d, s, start, max_w, bold=False, floor=8):
    """Largest font size <= start whose rendered width fits max_w. Returned font
    is the one actually used for drawing (never discarded)."""
    size = start
    while size > floor and tw(d, s, font(size, bold)) > max_w:
        size -= 0.5
    f = font(size, bold)
    assert tw(d, s, f) <= max_w + 0.5, f"cannot fit: {s!r}"
    return f


def wrap(d, s, f, max_w):
    """Greedy wrap; every returned line is measured to fit max_w."""
    lines, cur = [], ""
    for word in s.split(" "):
        trial = (cur + " " + word).strip()
        if tw(d, trial, f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    for ln in lines:
        assert tw(d, ln, f) <= max_w + 0.5, f"wrap overflow: {ln!r}"
    return lines


CHIP_COLORS = {"C": (0x1E, 0x7A, 0x34), "R": (0xB7, 0x79, 0x00), "CL": (0x6A, 0x3D, 0x9A)}
NAVY = (0x0B, 0x1F, 0x3A)
GOLD = (0xF2, 0xB7, 0x05)
RED = (0xC0, 0x39, 0x2B)
SLATE = (0x1E, 0x2A, 0x38)
BG = (0xF7, 0xF5, 0xF0)
INK = (0x14, 0x14, 0x14)
MUTED = (0x5A, 0x5A, 0x5A)

HEROES = [
    {
        "n": "01", "tag": "TRADE", "chip": "C", "color": (0x8B, 0x1A, 0x1A),
        "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
        "deck": "China faces 20% \u2014 the highest rate \u2014 and 40% if the truce fails.",
        "why": "The duties hit the world\u2019s biggest exporters at once.",
    },
    {
        "n": "02", "tag": "MARKETS", "chip": "C", "color": (0x0B, 0x3D, 0x91),
        "head": "KOSPI CRASHES 6.16% AS CHIP STOCKS TUMBLE",
        "deck": "Samsung \u22129.87%, SK Hynix \u221211.05% as chip stocks lead the fall.",
        "why": "The sell-off spread from Seoul across Asia.",
    },
    {
        "n": "03", "tag": "SPACE", "chip": "C", "color": (0x0E, 0x5E, 0x4B),
        "head": "SHENZHOU-24 DOCKS WITH FIRST FOREIGN ASTRONAUT",
        "deck": "Launch 08:18 Beijing; docking ~3.5 hours later. Pakistan\u2019s Ali, 40, joins Tiangong.",
        "why": "China\u2019s station goes international for the first time.",
    },
]

CARDS = [
    ("04", "GAZA STRIKE KILLS HAMAS SECURITY CHIEF",
     "COL. MOHAMMAD ABUELOUF, 47 \u2014 WIFE + 2 CHILDREN DIE IN SHATI", "C"),
    ("05", "9 DEAD IN BOGOR GOLD MINE FLOOD",
     "Pongkor / Mt Butak \u2014 17 trapped, 11 escape", "C"),
    ("06", "JUDGES: DROP NETANYAHU BRIBERY CASE",
     "Top charge \u2018unlikely to convict\u2019, court says", "C"),
    ("07", "CAIRO FUEL FIRE KILLS AT LEAST 30",
     "Tanker overturns on ring road in Imbaba", "C"),
    ("08", "POLAND PLANS NO-FLY ZONE AT BORDER",
     "After airspace incursions blamed on Russia", "C"),
    ("09", "ALL HOSTAGES FREED IN CARTAGENA",
     "Police storm supermarket, rescue everyone", "C"),
    ("10", "BANGLADESH RAISES GARMENT WAGE 36%",
     "Minimum now 17,000 takas a month", "C"),
    ("11", "N. KOREA EXPELS SWISS DIPLOMAT",
     "Orders Pyongyang office to close", "C"),
    ("12", "IRAQ COURT BACKS TROOPS AT BORDERS",
     "Federal control of oil fields upheld", "C"),
    ("13", "KARACHI BUILDING COLLAPSE KILLS 4",
     "17 missing after block falls", "R"),
]

ALSO = [
    ("14", "Ukraine needs \u20ac115bn for 2027", "C"),
    ("15", "Leaked data: 490,334 Russian soldiers dead", "R"),
    ("16", "Venezuela unveils $237.5bn debt", "C"),
    ("17", "Malaysia to return refugees to Myanmar", "C"),
    ("18", "Landmine casualties hit 5-year high", "C"),
    ("19", "WHO chief: end US fuel blockade on Cuba", "C"),
    ("20", "Sarkozy, Bruni face witness-tampering trial", "C"),
    ("21", "Solomon Islands signs Australia security pact", "C"),
    ("22", "US DOJ charges 800 in 400 anti-scam cases", "C"),
    ("23", "Coast Guard recovers 6 from Cessna crash", "C"),
    ("24", "India, Malaysia run Harimau Shakti drills", "C"),
    ("25", "UK: 100,000 veterans told to prep for recall", "R"),
    ("26", "Kim signals bigger nuclear arsenal", "R"),
    ("27", "9 killed in Gaza strikes, incl. deputy minister", "R"),
    ("28", "ISIS attack in Hasaka kills 2 Syrian officers", "R"),
    ("29", "Ukraine: 5 Russian jets damaged at airbase", "CL"),
    ("30", "Bank of Korea lifts rate to 3.25%", "C"),
    ("31", "Australia inflation jumps to 4.9%", "C"),
    ("32", "Trump, NATO\u2019s Rutte meet at Mar-a-Lago", "C"),
    ("33", "Russian barrage kills 3 in Kharkiv, 7 hurt in Kyiv", "C"),
    ("34", "Yakutia adopts 2027 budget, 2.7bn-ruble deficit", "C"),
    ("35", "DR Congo Ebola: health workers evacuated", "C"),
    ("36", "EU proposes 22nd Russia sanctions package", "C"),
    ("37", "Putin: retaliation \u201cinevitable\u201d; 355 drones a night", "C"),
    ("38", "Sinner out after knee surgery", "C"),
    ("39", "Doncic: 28 pts, 8 assists in Lakers win", "C"),
    ("40", "Pope Leo links prison ministries worldwide", "C"),
    ("41", "Rikers preps 6,000 lb of turkey for Thanksgiving", "C"),
    ("42", "COP31 talks push into final day", "C"),
    ("43", "Japan data-centre boom faces local revolt", "R"),
    ("44", "Canada curbs foreign students", "C"),
    ("45", "London Museum reopens in Victorian market", "C"),
    ("46", "Global airports court private capital", "R"),
    ("47", "Taiwan comedian gets security detail", "R"),
    ("48", "Hungary, Ukraine make fresh start on trade", "C"),
    ("49", "UK watchdog warns on AI; Meta launches Muse", "C"),
    ("50", "Myanmar rebel with artificial leg vows to fight on", "R"),
]

TIMELINE = [
    ("00:18", "SHENZHOU LIFTS OFF"),
    ("03:48", "DOCKING"),
    ("06:30", "KOSPI \u22126.16%"),
    ("~09:00", "BOGOR FLOOD"),
    ("~12:00", "GAZA STRIKE"),
    ("17:29", "CAIRO FIRE"),
    ("19:22", "POLAND NO-FLY"),
    ("19:28", "NETANYAHU CASE"),
    ("21:00", "WALL ST CLOSES"),
]

NUMBERS_STRIP = ("14 PARTNERS TARIFFED  \u00b7  20% TOP RATE  \u00b7  40% IF TRUCE FAILS  \u00b7  "
                 "\u22126.16% KOSPI  \u00b7  \u22129.87% SAMSUNG  \u00b7  \u221211.05% HYNIX  \u00b7  "
                 "08:18 LAUNCH  \u00b7  3.5H TO DOCK  \u00b7  50 STORIES")

DATECHECK_LEFT = ("Huawei verdict 24 Nov \u00b7 PIF Tower strike 24 Nov \u00b7 Sudan strikes 24 Nov \u00b7 "
                  "Nvidia CEO reinstated 23 Nov \u00b7 Hormuz mine claims 23-24 Nov")

# Map pins: (x, y, label, label dx, label dy). Hand-placed so no two pins touch
# and no label covers another pin (checked programmatically below).
PINS = [
    (258, 608, "WASHINGTON", -58, -16),
    (296, 650, "CARTAGENA", -30, 12),
    (540, 600, "WARSAW", -24, -16),
    (566, 632, "CAIRO", -14, 14),
    (600, 626, "GAZA", -34, 12),
    (618, 600, "BAGHDAD", -22, -16),
    (628, 640, "JERUSALEM", -30, 12),
    (738, 626, "DHAKA", -16, 14),
    (758, 606, "JIUQUAN", -26, -16),
    (782, 652, "BOGOR", -16, 12),
    (838, 612, "SEOUL", -12, -16),
    (842, 640, "PYONGYANG", -34, 12),
]


def fit_wrap(d, s, start, max_w, max_lines, bold=False, floor=8):
    """Largest font whose wrap of s fits max_w in <= max_lines lines. The
    returned font is the one actually drawn."""
    size = start
    while size > floor:
        f = font(size, bold)
        lines = wrap(d, s, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 0.5
    raise AssertionError(f"cannot wrap in {max_lines} lines: {s!r}")


def draw_chip(d, x, y, code):
    """Chip [C]/[R]/[CL] at (x, y); returns width used. Gap to badges >= 8px
    is enforced by callers placing chips away from the number badge."""
    f = font(10, bold=True)
    label = "[" + code + "]"
    w = tw(d, label, f) + 10
    d.rounded_rectangle([x, y, x + w, y + 16], radius=3,
                        fill=CHIP_COLORS[code])
    d.text((x + 5, y + 3), label, font=f, fill=(255, 255, 255))
    return w


def draw_header(d):
    d.rectangle([0, 0, W, 54], fill=NAVY)
    d.rectangle([0, 54, W, 57], fill=GOLD)
    f_title = fit_font(d, "WEDNESDAY 25 NOVEMBER 2026", 27, 640, bold=True)
    d.text((12, 13), "WEDNESDAY 25 NOVEMBER 2026", font=f_title, fill=(255, 255, 255))
    f_sub = font(11)
    d.text((12, 40), "THE WORLD IN ONE PAGE  \u00b7  NUMBERS EDITION", font=f_sub,
           fill=(0xB9, 0xC4, 0xD4))
    f_badge = font(16, bold=True)
    bw = tw(d, "50 STORIES", f_badge) + 24
    bx = W - 12 - bw
    d.rounded_rectangle([bx, 12, W - 12, 42], radius=5, fill=GOLD)
    d.text((bx + 12, 18), "50 STORIES", font=f_badge, fill=NAVY)
    return 57


def draw_numbers_strip(d, y):
    d.rectangle([0, y, W, y + 30], fill=SLATE)
    f = fit_font(d, NUMBERS_STRIP, 15, W - 24, bold=True)
    d.text((12, y + 8), NUMBERS_STRIP, font=f, fill=(255, 255, 255))
    return y + 30


def draw_timeline(d, y):
    """Timeline UTC: its own bar, separate y from the numbers strip above.
    Items are laid out from measured widths; the last item's right edge is
    asserted <= 1024 (b151 lesson: item 9 was cut at 1040px)."""
    d.rectangle([0, y, W, y + 28], fill=(0xE8, 0xE2, 0xD5))
    f_time = font(9.5, bold=True)
    f_lab = font(9.5)
    items = []
    total = 0
    for t, lab in TIMELINE:
        w = tw(d, t + "  ", f_time) + tw(d, lab, f_lab)
        items.append((t, lab, w))
        total += w
    n = len(items)
    gap = (W - 24 - total) / (n - 1)
    assert gap >= 6, f"timeline too wide: total={total:.0f} gap={gap:.1f}"
    x = 12
    for t, lab, w in items:
        d.text((x, y + 8), t, font=f_time, fill=NAVY)
        tx = x + tw(d, t + "  ", f_time)
        d.text((tx, y + 8), lab, font=f_lab, fill=INK)
        x += w + gap
    assert x - gap <= W - 8, f"timeline right edge {x - gap:.0f} > 1016"
    d.text((12, y + 8), "", font=f_lab)  # no-op keeps draw state simple
    return y + 28


def draw_heroes(d, y):
    """3 hero panels. Headline font comes from fit_font and is the font drawn;
    headline wraps to <= 3 lines, deck <= 2, WHY block <= 2 lines."""
    h = 206
    x0s = [8, 344, 680]
    pw = 328
    for hero, x0 in zip(HEROES, x0s):
        d.rounded_rectangle([x0, y, x0 + pw, y + h], radius=6, fill=(255, 255, 255),
                            outline=(0xD8, 0xD2, 0xC4))
        d.rectangle([x0, y, x0 + pw, y + 6], fill=hero["color"])
        inner = pw - 24
        # number badge + tag + chip row (chip kept >= 8px from the badge)
        f_num = font(20, bold=True)
        d.text((x0 + 12, y + 14), hero["n"], font=f_num, fill=hero["color"])
        f_tag = font(12, bold=True)
        d.text((x0 + 52, y + 20), hero["tag"], font=f_tag, fill=MUTED)
        cw = draw_chip(d, x0 + pw - 12 - 34, y + 16, hero["chip"])
        assert x0 + pw - 12 - 34 - (x0 + 52 + tw(d, hero["tag"], f_tag)) >= 8
        # headline
        f_head, lines = fit_wrap(d, hero["head"], 18, inner, 3, bold=True)
        yy = y + 44
        for ln in lines:
            d.text((x0 + 12, yy), ln, font=f_head, fill=INK)
            yy += 22
        # deck
        f_deck, dlines = fit_wrap(d, hero["deck"], 12, inner, 2)
        yy += 4
        for ln in dlines:
            d.text((x0 + 12, yy), ln, font=f_deck, fill=(0x33, 0x33, 0x33))
            yy += 15
        # WHY IT MATTERS on its own line(s)
        yy += 6
        d.line([x0 + 12, yy, x0 + pw - 12, yy], fill=(0xD8, 0xD2, 0xC4))
        yy += 8
        f_why = font(11.5, bold=True)
        d.text((x0 + 12, yy), "WHY IT MATTERS:", font=f_why, fill=RED)
        yy += 15
        f_why2, wlines = fit_wrap(d, hero["why"], 11.5, inner, 2)
        for ln in wlines:
            d.text((x0 + 12, yy), ln, font=f_why2, fill=INK)
            yy += 14
        assert yy <= y + h - 6, f"hero overflow: {hero['n']}"
    return y + h


def draw_cards(d, y):
    """10 cards, 5 cols x 2 rows. Title <= 2 lines, deck <= 3 lines, each line
    measured with the fitted font actually drawn."""
    f_sec = font(14, bold=True)
    d.text((8, y), "10 MORE STORIES", font=f_sec, fill=NAVY)
    f_leg = font(11)
    leg = "C = CONFIRMED   R = REPORTED   CL = CLAIM"
    d.text((W - 8 - tw(d, leg, f_leg), y + 2), leg, font=f_leg, fill=MUTED)
    y += 22
    cw, ch, gap = 194, 92, 8
    for i, (num, title, deck, chip) in enumerate(CARDS):
        row, col = divmod(i, 5)
        x0 = 8 + col * (cw + gap)
        y0 = y + row * (ch + gap)
        d.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=5,
                            fill=(255, 255, 255), outline=(0xD8, 0xD2, 0xC4))
        inner = cw - 16
        # number badge (left) and chip (right), >= 8px apart
        f_num = font(13, bold=True)
        d.text((x0 + 8, y0 + 6), num, font=f_num, fill=NAVY)
        chip_w = draw_chip(d, x0 + cw - 8 - 34, y0 + 6, chip)
        assert (x0 + cw - 8 - 34) - (x0 + 8 + tw(d, num, f_num)) >= 8
        # title
        f_t, tlines = fit_wrap(d, title, 11.5, inner, 2, bold=True)
        yy = y0 + 26
        for ln in tlines:
            d.text((x0 + 8, yy), ln, font=f_t, fill=INK)
            yy += 14
        # deck (max 2 lines; long verbatim decks shrink font rather than spill)
        f_d, dlines = fit_wrap(d, deck, 10, inner, 2)
        for ln in dlines:
            d.text((x0 + 8, yy), ln, font=f_d, fill=(0x33, 0x33, 0x33))
            yy += 12
        assert yy <= y0 + ch - 4, f"card overflow: {num}"
    return y + 2 * ch + gap


def draw_map(d, y):
    """Stylised world strip. Pins are hand-placed: pin-pin distance >= 26px and
    no label bbox may contain another pin (checked below)."""
    f_sec = font(14, bold=True)
    d.text((8, y), "WHERE IT HAPPENED", font=f_sec, fill=NAVY)
    y += 22
    mh = 118
    d.rectangle([8, y, W - 8, y + mh], fill=(0xDD, 0xE9, 0xF2),
                outline=(0xB9, 0xC4, 0xD4))
    land = (0xC9, 0xC9, 0xBE)
    # rough continent blobs (stylised strip map)
    d.polygon([(60, y + 8), (300, y + 6), (290, y + 55), (180, y + 62),
               (90, y + 50), (55, y + 28)], fill=land)          # N America
    d.polygon([(250, y + 66), (330, y + 64), (320, y + 108), (270, y + 112),
               (245, y + 88)], fill=land)                        # S America
    d.polygon([(480, y + 6), (565, y + 4), (570, y + 32), (520, y + 38),
               (478, y + 24)], fill=land)                        # Europe
    d.polygon([(520, y + 40), (625, y + 38), (640, y + 80), (600, y + 110),
               (540, y + 100), (515, y + 66)], fill=land)        # Africa
    d.polygon([(630, y + 6), (955, y + 4), (960, y + 55), (880, y + 70),
               (760, y + 62), (650, y + 45)], fill=land)          # Asia
    d.polygon([(845, y + 82), (920, y + 80), (925, y + 100), (850, y + 102)],
              fill=land)                                          # Australia
    f_lab = font(9, bold=True)
    for i, (px, py, lab, ldx, ldy) in enumerate(PINS):
        for j, (qx, qy, _, _, _) in enumerate(PINS):
            if i != j:
                dist = ((px - qx) ** 2 + (py - qy) ** 2) ** 0.5
                assert dist >= 26, f"pins {i} and {j} too close: {dist:.0f}px"
        lx, ly = px + ldx, py + ldy
        lw = tw(d, lab, f_lab)
        # label bbox must not cover any other pin
        for j, (qx, qy, _, _, _) in enumerate(PINS):
            if i != j:
                assert not (lx - 2 <= qx <= lx + lw + 2 and ly - 2 <= qy <= ly + 11), \
                    f"label {lab!r} covers pin {j}"
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED,
                  outline=(255, 255, 255))
        f_n = font(8, bold=True)
        num = str(i + 1)
        d.text((px - tw(d, num, f_n) / 2, py - 5), num, font=f_n,
               fill=(255, 255, 255))
        d.text((lx, ly), lab, font=f_lab, fill=NAVY)
    return y + mh


def draw_also(d, y):
    """37 items in 3 columns. Column width is fitted from the TEXT x position,
    not the column x0 (b153 lesson); col-3 right edge asserted <= 1024."""
    f_sec = font(14, bold=True)
    d.text((8, y), "ALSO \u2014 37 MORE IN NUMBERS", font=f_sec, fill=NAVY)
    y += 22
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    col_x = [8, 348, 688]
    col_w = 320
    lh = 18
    for ci, items in enumerate(cols):
        x0 = col_x[ci]
        yy = y
        for num, title, chip in items:
            f_n = font(11, bold=True)
            d.text((x0, yy), num + ".", font=f_n, fill=NAVY)
            num_w = tw(d, num + ". ", f_n)
            tx = x0 + num_w
            chip_label = "[" + chip + "]"
            f_c = font(10, bold=True)
            chip_w = tw(d, chip_label, f_c) + 4
            avail = (x0 + col_w) - tx - chip_w - 4
            f_t = fit_font(d, title, 11, avail)
            assert tx + tw(d, title, f_t) + 4 + chip_w <= x0 + col_w + 0.5, \
                f"ALSO overflow col {ci}: {title!r}"
            d.text((tx, yy), title, font=f_t, fill=INK)
            d.text((tx + tw(d, title, f_t) + 4, yy + 1), chip_label, font=f_c,
                   fill=CHIP_COLORS[chip])
            yy += lh
        assert x0 + col_w <= W - 8, f"ALSO col {ci} right edge {x0 + col_w} > 1016"
    return y + 13 * lh


def draw_datecheck(d, y):
    d.rectangle([0, y, W, y + 40], fill=(0xFD, 0xED, 0xEC))
    f1 = font(13, bold=True)
    d.text((12, y + 4), "DATE CHECK \u2014 THESE ARE NOT 25 NOVEMBER:", font=f1, fill=RED)
    f2 = fit_font(d, DATECHECK_LEFT, 12, W - 24)
    d.text((12, y + 22), DATECHECK_LEFT, font=f2, fill=INK)
    return y + 40


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    assert len(HEROES) == 3 and len(CARDS) == 10 and len(ALSO) == 37
    assert len(TIMELINE) == 9
    y = draw_header(d)
    y = draw_numbers_strip(d, y)
    y = draw_timeline(d, y)
    y += 4
    y = draw_heroes(d, y)
    y += 6
    y = draw_cards(d, y)
    y += 6
    y = draw_map(d, y)
    y += 6
    y = draw_also(d, y)
    y += 6
    y = draw_datecheck(d, y)
    f_src = font(9)
    src = "Sources: Reuters \u00b7 AP \u00b7 UN News \u00b7 Yonhap \u00b7 25 November 2026, UTC"
    d.text((12, y + 4), src, font=f_src, fill=MUTED)
    assert y + 16 <= H, f"layout overflow: y={y}"
    img.save(OUT, optimize=True)
    size = os.path.getsize(OUT)
    assert size < 1024 * 1024, f"entry.png too big: {size}"
    print(f"entry.png {size} bytes, layout ends y={y}")


if __name__ == "__main__":
    main()
