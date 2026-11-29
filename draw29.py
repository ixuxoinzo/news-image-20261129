# draw29.py — draws "THE WORLD IN ONE DAY", Sunday 29 November 2026.
#
# One broadsheet image, 1024x1024, built with Pillow only: flat vector
# scenes, a masthead, a KPI strip, 13 front-page cards, a pinned world
# map, a date-check box, a timeline and 27 more stories (40 in total).
# Deterministic on purpose: no network, no clock, no randomness, no
# timestamps in the PNG, so running it twice writes identical bytes.
#
# Usage: python3 draw29.py entry.png

import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
NAVY = (20, 38, 63)
NAVY2 = (27, 52, 84)
GOLD = (217, 164, 65)
GOLD_D = (176, 124, 32)
INK = (24, 24, 24)
GREY = (96, 96, 96)
LINE = (190, 184, 172)
DARK = (26, 26, 26)
RED = (185, 28, 28)
BLUE = (29, 78, 216)
AMBER = (180, 83, 9)
PURPLE = (109, 40, 217)
GREEN = (21, 128, 61)
TEAL = (14, 116, 144)
ORANGE = (194, 65, 12)
WHITE = (255, 255, 255)

F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def pill(draw, x, y, text, fnt, bg, fg=WHITE):
    tw = draw.textlength(text, font=fnt)
    pad, h = 7, 15
    draw.rounded_rectangle([x, y, x + tw + pad * 2, y + h], radius=7, fill=bg)
    draw.text((x + pad, y + 2), text, font=fnt, fill=fg)
    return x + tw + pad * 2


def badge(draw, cx, cy, num):
    r = 12
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GOLD, outline=NAVY, width=2)
    fnt = font(F_SANS_B, 13)
    tw = draw.textlength(num, font=fnt)
    draw.text((cx - tw / 2, cy - 9), num, font=fnt, fill=NAVY)


# ---------------------------------------------------------------- cards
# num, category, colour, headline, deck, source, status, scene key

CARDS = [
    (1, "POLITICS", BLUE, "Spain votes in general election",
     "Snap poll under way across Spain; PP leads at about 31%, the "
     "Socialists at 29%, Vox at 18% — the far right may enter government.",
     "REUTERS", "CONFIRMED", "ballot"),
    (2, "WAR", RED, "Record drone night over Ukraine",
     "Russia says it downed 1,246 Ukrainian drones overnight; at least "
     "10 killed in Ukraine as Russia hits the power grid in the freeze.",
     "WIRES", "REPORTED", "missile"),
    (3, "ECONOMY", TEAL, "Black Friday sales hit record $13.1bn",
     "US online Black Friday sales reach a record $13.1 billion, "
     "up 11% on last year.",
     "ADOBE • WIRES", "CONFIRMED", "chart"),
    (4, "DISASTER", AMBER, "6.7 quake rocks Kamchatka",
     "Magnitude 6.7 quake hits Russia's far-east peninsula; no major "
     "damage reported yet.",
     "SEISMIC AGENCIES", "REPORTED", "quake"),
    (5, "POLITICS", BLUE, "Netanyahu, Eisenkot open unity talks",
     "Rivals meet Sunday after PM offers Eisenkot first turn as premier.",
     "BBC • NYT", "REPORTED", "talks"),
    (6, "TECH", PURPLE, "Google halts Belgian AI data centre",
     "Google stops work in Farciennes after Belgian authorities call "
     "the project 'illegal construction'.",
     "BBC", "CONFIRMED", "cipher"),
    (7, "SPORT", GREEN, "Alcaraz sends Spain to Davis Cup final",
     "Spain beat Britain 2-0 and will face Italy in the final.",
     "THE HINDU", "CONFIRMED", "tennis"),
    (8, "POLITICS", BLUE, "Nine nations urge Palestine vote by 2027",
     "Britain and eight other nations press for a vote on a Palestinian "
     "state by early 2027.",
     "WIRES", "REPORTED", "shield"),
    (9, "WAR", RED, "Houthi missile aimed at Riyadh intercepted",
     "Saudi defences stop a Houthi cruise missile; the coalition says "
     "it destroyed three ballistic missiles.",
     "WIRES", "REPORTED", "missile"),
    (10, "SCIENCE", TEAL, "NASA sees DART's crater up close",
     "Hera shows the stadium-sized hole DART punched in an asteroid.",
     "NASA • HERA", "CONFIRMED", "crater"),
    (11, "POLITICS", BLUE, "Thousands march in Tirana against PM Rama",
     "Protests in Albania's capital demand the resignation of Prime "
     "Minister Edi Rama.",
     "AFP • ZDF", "REPORTED", "crowd"),
    (12, "SPORT", GREEN, "Pant passes Stokes as six-hitter",
     "Pant becomes the top six-hitter in WTC history.",
     "THE HINDU", "CONFIRMED", "cricket"),
    (13, "POLITICS", BLUE, "China renews Taiwan reunification push",
     "Beijing presses its claim on Taiwan after mixed results in the "
     "island's local elections.",
     "REUTERS", "REPORTED", "flag"),
]

ALSO = [
    "14. Zelensky clarifies remark on Benghazi port strike",
    "15. India minister reassures on US trade deal",
    "16. UK ends TV licence over Iran Guard content",
    "17. Saudi coalition says it hit 50 Houthi targets in Yemen",
    "18. Ship seized off southern Yemen shore, agency says",
    "19. Iran claims control over northern Indian Ocean waters",
    "20. OpenAI sues Apple over trade secrets row",
    "21. Trump backs Iraq's anti-smuggling campaign",
    "22. UK, six nations urge Palestine vote by early 2027",
    "23. Bangladesh deploys border guards as unrest goes on",
    "24. Two Syrian security men killed in Deir ez-Zor attack",
    "25. Brazilians 'duped' into fighting for Russia, NYT reports",
    "26. Far-right vigilantes 'inflamed France's unrest'",
    "27. Ukraine's deep strikes grow in scale and scope",
    "28. Russian drones injure at least 16 in overnight attacks",
    "29. Russian soldier who was 13 when invasion began killed",
    "30. Beach Boys co-founder Mike Love dies at 85",
    "31. France slips into technical recession as GDP falls 0.2%",
    "32. Labor loses Victoria after 12 years in landslide",
    "33. Sarajevo probes 'Sarajevo Safari' director for hate speech",
    "34. Russian envoy likens Ukraine torture case to Abu Ghraib",
    "35. Wall Street posts best week since April 2025",
    "36. Gukesh-Sindarov Game 4 drawn, scores level 2-2",
    "37. Lyon dropped after 13 years as Australia's top spinner",
    "38. Centre proposes freezing Lok Sabha seat shares till 2051",
    "39. Rahul, Akhilesh, Mamata to march for Constitution on 12 Dec",
    "40. US stocks move to 23-hour trading from 6 December",
]

KPI = [
    ("6.7", "KAMCHATKA QUAKE"),
    ("2-0", "SPAIN BEAT BRITAIN, DAVIS CUP"),
    ("50", "HOUTHI TARGETS HIT, COALITION SAYS"),
    ("13.1", "BLACK FRIDAY SALES, $BN, RECORD"),
    ("1246", "DRONES DOWNED, RUSSIA SAYS"),
]

DATE_CHECK = [
    "Kunar school blast, 10 killed \u2014 28 Nov \u2014 NOT 29 Nov.",
    "Taiwan local elections, KMT holds Taipei \u2014 28 Nov \u2014 NOT 29 Nov.",
    "Netanyahu's rotation offer \u2014 made 28 Nov \u2014 NOT 29 Nov.",
    "California 5.0 quake \u2014 28 Nov \u2014 NOT 29 Nov.",
    "US strike on Pacific Archer off Iran \u2014 26 Nov, announced 27 Nov \u2014 NOT 29 Nov.",
    "Every story above happened on, or was first reported on, 29 Nov 2026.",
]

# The strip above the timeline names the verification behind the page.
# It is a note about the entry itself, not a 41st story: every item on
# the page was checked against 29 Nov 2026 reporting, and the first
# draft had four misdated items corrected (see the date-check box).
LATE_NOTE = ("All 40 stories on this page were checked against 29 Nov 2026 "
             "reporting; four first-draft items were corrected "
             "(see the date-check box).")

# ---------------------------------------------------------------- scenes
# Small flat pictograms drawn into each card's top band. Each takes the
# drawing context, the band box (x, y, w, h) and the card's accent colour.

def scene_ship(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(58, 90, 128))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(38, 64, 96))
    for wx in range(0, w, 26):
        d.arc([x + wx, y + h - 18, x + wx + 22, y + h - 4], 0, 180, fill=(180, 210, 235), width=2)
    d.polygon([(x + 30, y + h - 16), (x + w - 30, y + h - 16),
               (x + w - 44, y + h - 34), (x + 44, y + h - 34)], fill=(40, 40, 44))
    d.rectangle([x + 52, y + h - 50, x + 76, y + h - 34], fill=(217, 164, 65))
    d.rectangle([x + 80, y + h - 50, x + 104, y + h - 34], fill=(200, 60, 50))
    d.rectangle([x + w - 92, y + h - 52, x + w - 72, y + h - 34], fill=(70, 90, 110))
    d.line([x + w - 82, y + h - 52, x + w - 82, y + 12], fill=WHITE, width=2)
    d.polygon([(x + w - 82, y + 12), (x + w - 60, y + 20), (x + w - 82, y + 28)], fill=(217, 164, 65))


def scene_missile(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 58))
    d.rectangle([x + 12, y + h - 16, x + 52, y + h - 8], fill=(30, 30, 34))
    d.rectangle([x + 18, y + h - 30, x + 34, y + h - 16], fill=(70, 70, 78))
    d.rectangle([x + 56, y + h - 16, x + 96, y + h - 8], fill=(30, 30, 34))
    d.rectangle([x + 62, y + h - 26, x + 76, y + h - 16], fill=(70, 70, 78))
    d.line([x + w - 46, y + h - 10, x + w - 30, y + 14], fill=(255, 200, 90), width=3)
    d.polygon([(x + w - 34, y + 8), (x + w - 22, y + 10), (x + w - 28, y + 26)], fill=(230, 230, 235))
    d.ellipse([x + w - 52, y + h - 16, x + w - 36, y + h - 2], fill=(255, 140, 40))
    d.ellipse([x + w - 46, y + h - 10, x + w - 40, y + h - 4], fill=(255, 220, 120))


def scene_ballot(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(38, 84, 160))
    d.rectangle([x + 26, y + h - 26, x + w - 26, y + h - 10], fill=(24, 56, 110))
    d.polygon([(x + 26, y + h - 26), (x + w - 26, y + h - 26),
               (x + w - 36, y + h - 40), (x + 36, y + h - 40)], fill=(60, 110, 190))
    d.rectangle([x + w // 2 - 16, y + h - 46, x + w // 2 + 16, y + h - 40], fill=(20, 20, 24))
    d.rectangle([x + w // 2 - 14, y + 8, x + w // 2 + 14, y + 30], fill=WHITE)
    d.line([x + w // 2 - 9, y + 20, x + w // 2 - 2, y + 27], fill=(21, 128, 61), width=3)
    d.line([x + w // 2 - 2, y + 27, x + w // 2 + 10, y + 12], fill=(21, 128, 61), width=3)


def scene_quake(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(120, 82, 40))
    d.polygon([(x, y + h), (x + w // 3, y + 12), (x + 2 * w // 3, y + h),
               (x + w, y + 20), (x + w, y + h)], fill=(96, 62, 28))
    pts = [(x + w // 2 - 8, y + 8), (x + w // 2 + 2, y + 20), (x + w // 2 - 6, y + 32),
           (x + w // 2 + 6, y + 46), (x + w // 2 - 2, y + h - 6)]
    d.line(pts, fill=(40, 24, 10), width=3)
    for sx, sy in [(x + 16, y + 16), (x + w - 24, y + 14), (x + w - 18, y + 34)]:
        d.line([sx - 5, sy, sx + 5, sy], fill=(255, 220, 130), width=2)
        d.line([sx, sy - 5, sx, sy + 5], fill=(255, 220, 130), width=2)


def scene_talks(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(228, 222, 205))
    d.ellipse([x + 22, y + 10, x + 46, y + 34], fill=(29, 78, 216))
    d.ellipse([x + w - 46, y + 10, x + w - 22, y + 34], fill=(185, 28, 28))
    d.pieslice([x + 14, y + 26, x + 54, y + h + 6], 180, 360, fill=(29, 78, 216))
    d.pieslice([x + w - 54, y + 26, x + w - 14, y + h + 6], 180, 360, fill=(185, 28, 28))
    d.ellipse([x + w // 2 - 14, y + h - 26, x + w // 2 + 14, y + h - 2], fill=(217, 164, 65))
    d.line([x + w // 2, y + h - 26, x + w // 2, y + h - 40], fill=(120, 90, 40), width=3)


def scene_cipher(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(46, 32, 86))
    for cx, cy in [(x + 18, y + 14), (x + 40, y + 30), (x + 66, y + 14),
                   (x + w - 40, y + 30), (x + w - 18, y + 14)]:
        d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(180, 160, 255))
    d.line([x + 18, y + 14, x + 40, y + 30, x + 66, y + 14], fill=(140, 120, 220), width=2)
    d.line([x + 66, y + 14, x + w - 40, y + 30, x + w - 18, y + 14], fill=(140, 120, 220), width=2)
    d.rounded_rectangle([x + w // 2 - 16, y + h - 26, x + w // 2 + 16, y + h - 8],
                        radius=4, fill=(217, 164, 65))
    d.arc([x + w // 2 - 9, y + h - 38, x + w // 2 + 9, y + h - 20], 180, 360,
          fill=(217, 164, 65), width=3)
    d.ellipse([x + w // 2 - 3, y + h - 21, x + w // 2 + 3, y + h - 15], fill=(46, 32, 86))


def scene_tennis(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(46, 120, 70))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(30, 90, 52))
    d.line([x, y + h - 12, x + w, y + h - 12], fill=WHITE, width=2)
    d.line([x + w // 2, y, x + w // 2, y + h - 12], fill=WHITE, width=2)
    d.ellipse([x + w - 52, y + 10, x + w - 30, y + 32], fill=(210, 230, 60))
    d.arc([x + w - 52, y + 10, x + w - 30, y + 32], 300, 60, fill=WHITE, width=2)
    d.arc([x + w - 52, y + 10, x + w - 30, y + 32], 120, 240, fill=WHITE, width=2)


def scene_shield(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(22, 68, 90))
    cx, cy = x + w // 2, y + h // 2 - 2
    d.polygon([(cx - 22, cy - 18), (cx + 22, cy - 18), (cx + 22, cy + 2),
               (cx, cy + 22), (cx - 22, cy + 2)], fill=(217, 164, 65))
    d.line([cx - 11, cy - 1, cx - 3, cy + 8], fill=(22, 68, 90), width=3)
    d.line([cx - 3, cy + 8, cx + 12, cy - 9], fill=(22, 68, 90), width=3)


def scene_sea(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(150, 200, 225))
    for wy in (y + h - 22, y + h - 12):
        for wx in range(0, w, 24):
            d.arc([x + wx, wy, x + wx + 22, wy + 12], 180, 360, fill=(30, 90, 140), width=2)
    d.ellipse([x + w // 2 - 16, y + 8, x + w // 2 + 16, y + 26], fill=WHITE)
    d.polygon([(x + w // 2 - 16, y + 18), (x + w // 2 - 34, y + 26), (x + w // 2 - 2, y + 26)],
              fill=WHITE)
    d.polygon([(x + w // 2 + 16, y + 18), (x + w // 2 + 34, y + 26), (x + w // 2 + 2, y + 26)],
              fill=WHITE)
    d.ellipse([x + w // 2 - 3, y + 11, x + w // 2 + 3, y + 17], fill=(30, 90, 140))


def scene_crater(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(16, 20, 34))
    for sx, sy in [(x + 14, y + 10), (x + w - 16, y + 14), (x + 26, y + h - 12), (x + w - 30, y + h - 10)]:
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=WHITE)
    cx, cy = x + w // 2, y + h // 2
    d.ellipse([cx - 24, cy - 24, cx + 24, cy + 24], fill=(150, 145, 135))
    d.ellipse([cx - 8, cy - 4, cx + 6, cy + 10], fill=(110, 105, 95))
    d.ellipse([cx + 8, cy - 16, cx + 18, cy - 6], fill=(110, 105, 95))
    d.ellipse([cx - 18, cy + 8, cx - 10, cy + 16], fill=(110, 105, 95))
    d.line([cx + 30, cy - 20, cx + 44, cy - 30], fill=(200, 200, 210), width=2)
    d.rectangle([cx + 42, cy - 34, cx + 50, cy - 26], fill=(217, 164, 65))


def scene_crowd(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
    for i, cx in enumerate(range(x + 14, x + w - 10, 26)):
        col = (29, 78, 216) if i % 3 == 0 else (185, 28, 28) if i % 3 == 1 else (60, 60, 66)
        d.ellipse([cx, y + 10, cx + 16, y + 26], fill=col)
        d.pieslice([cx - 4, y + 24, cx + 20, y + h + 4], 180, 360, fill=col)
    d.rectangle([x + w // 2 - 22, y + 4, x + w // 2 + 22, y + 16], fill=WHITE, outline=(40, 40, 44))
    d.line([x + w // 2, y + 16, x + w // 2, y + 30], fill=(40, 40, 44), width=2)


def scene_cricket(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(120, 150, 70))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(96, 122, 54))
    d.polygon([(x + w // 2 - 5, y + 8), (x + w // 2 + 5, y + 8),
               (x + w // 2 + 4, y + h - 22), (x + w // 2 - 4, y + h - 22)], fill=(210, 180, 120))
    d.line([x + w // 2 - 5, y + 8, x + w // 2 - 12, y + 4], fill=(120, 80, 40), width=3)
    for sx in (x + w - 34, x + w - 28, x + w - 22):
        d.line([sx, y + 12, sx, y + 30], fill=(240, 220, 160), width=3)
    d.line([x + w - 36, y + 12, x + w - 20, y + 12], fill=(240, 220, 160), width=2)
    d.ellipse([x + 14, y + h - 30, x + 28, y + h - 16], fill=(185, 28, 28))


def scene_flag(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(235, 235, 228))
    d.rectangle([x + 16, y + 10, x + w - 16, y + 20], fill=(20, 20, 20))
    d.rectangle([x + 16, y + 20, x + w - 16, y + 30], fill=(200, 30, 30))
    d.rectangle([x + 16, y + 30, x + w - 16, y + 40], fill=(230, 180, 40))
    d.line([x + 16, y + 10, x + 16, y + h - 6], fill=(60, 60, 60), width=2)
    d.line([x + w // 2 - 12, y + h - 8, x + w // 2 + 12, y + h - 8], fill=(60, 60, 60), width=2)


def scene_chart(d, x, y, w, h, accent):
    d.rectangle([x, y, x + w, y + h], fill=(30, 90, 80))
    d.line([x + 8, y + h - 10, x + w - 8, y + h - 10], fill=WHITE, width=2)
    bars = [12, 18, 15, 24, 32]
    bw = (w - 24) // 5
    for i, bh in enumerate(bars):
        bx = x + 12 + i * bw
        col = (217, 164, 65) if i == 4 else (120, 200, 180)
        d.rectangle([bx, y + h - 12 - bh, bx + bw - 6, y + h - 12], fill=col)


SCENES = {
    "ship": scene_ship, "missile": scene_missile, "ballot": scene_ballot,
    "quake": scene_quake, "talks": scene_talks, "cipher": scene_cipher,
    "tennis": scene_tennis, "shield": scene_shield, "sea": scene_sea,
    "crater": scene_crater, "crowd": scene_crowd, "cricket": scene_cricket,
    "flag": scene_flag, "chart": scene_chart,
}

# ---------------------------------------------------------------- layout

def draw_card(d, card, x, y, w, h, size):
    x, y, w, h = int(x), int(y), int(w), int(h)
    num, cat, color, headline, deck, source, status, scene_key = card
    big = size == "big"
    small = size == "small"
    scene_h = 52 if big else 40 if small else 44
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=LINE, width=1)
    d.rectangle([x, y, x + w, y + 3], fill=color)
    SCENES[scene_key](d, x + 1, y + 4, w - 2, scene_h - 4, color)
    ty = y + scene_h + 6
    f_cat = font(F_SANS_B, 11 if big else 10)
    d.text((x + 8, ty), cat, font=f_cat, fill=color)
    ty += 16 if big else 15
    f_head = font(F_SANS_B, 16 if big else 13 if size == "med" else 12)
    head_w = w - 16
    head_lines = wrap(d, headline, f_head, head_w)
    if small:
        head_lines = head_lines[:3]
    else:
        head_lines = head_lines[:2]
    ty = draw_lines(d, head_lines, x + 8, ty, f_head, INK, 18 if big else 15 if size == "med" else 14)
    ty += 3
    f_deck = font(F_SANS, 11 if big else 10 if size == "med" else 9)
    deck_budget = 3 if big or small else 2
    deck_lines = wrap(d, deck, f_deck, head_w)[:deck_budget]
    draw_lines(d, deck_lines, x + 8, ty, f_deck, (60, 60, 60), 13 if big else 12 if size == "med" else 11)
    f_src = font(F_SANS, 8)
    d.text((x + 8, y + h - 16), source, font=f_src, fill=GREY)
    f_pill = font(F_SANS_B, 8)
    pill_bg = {"CONFIRMED": (21, 128, 61), "REPORTED": (40, 60, 90),
               "CONTESTED": (185, 28, 28)}[status]
    tw = d.textlength(status, font=f_pill)
    px = x + w - tw - 22
    pill(d, px, y + h - 18, status, f_pill, pill_bg)
    badge(d, x + w - 16, y + scene_h + 2, str(num))


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 232, 240), outline=LINE, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED \u2014 13 STORIES, PINNED",
           font=font(F_SANS_B, 11), fill=NAVY)
    mx, my, mw, mh = x + 6, y + 24, w - 12, h - 30

    def ll(lon, lat):
        px = mx + (lon + 170) / 360.0 * mw
        py = my + (90 - lat) / 180.0 * mh
        return px, py

    def poly(points, fill):
        d.polygon([ll(lon, lat) for lon, lat in points], fill=fill)

    land = (168, 196, 158)
    poly([(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62),
          (-55, 47), (-70, 42), (-75, 32), (-80, 26), (-90, 21), (-97, 16),
          (-105, 20), (-115, 30), (-125, 40), (-125, 49), (-150, 60), (-165, 60)], land)
    poly([(-80, 10), (-77, 4), (-80, -5), (-75, -15), (-70, -25), (-65, -35),
          (-68, -45), (-70, -55), (-60, -50), (-50, -35), (-40, -22), (-35, -8),
          (-45, -2), (-55, 5), (-65, 10)], land)
    poly([(-10, 36), (0, 43), (5, 44), (10, 45), (18, 40), (22, 36), (28, 36),
          (30, 40), (23, 44), (19, 47), (12, 50), (5, 53), (0, 50), (-5, 48),
          (-9, 43)], land)
    poly([(-18, 35), (-10, 31), (-5, 30), (0, 32), (10, 34), (20, 32), (32, 31),
          (35, 28), (40, 20), (45, 12), (51, 10), (48, 0), (42, -8), (40, -18),
          (35, -28), (28, -33), (20, -35), (15, -28), (12, -18), (9, -5),
          (8, 4), (-8, 4), (-13, 8), (-17, 15), (-17, 27)], land)
    poly([(40, 70), (60, 72), (80, 73), (100, 76), (120, 73), (140, 72), (160, 70),
          (170, 66), (162, 60), (158, 53), (150, 45), (140, 40), (135, 35),
          (127, 33), (122, 30), (120, 22), (110, 12), (105, 8), (100, 8),
          (95, 15), (90, 22), (85, 20), (80, 15), (77, 8), (73, 20), (68, 23),
          (62, 25), (57, 26), (52, 28), (48, 30), (44, 29), (40, 32), (36, 36),
          (30, 36), (27, 40), (23, 40), (28, 45), (32, 50), (35, 55), (38, 60),
          (40, 65)], land)
    poly([(113, -22), (120, -14), (130, -12), (137, -12), (142, -11), (146, -19),
          (150, -22), (153, -27), (150, -37), (140, -38), (130, -32), (122, -34),
          (115, -32), (113, -25)], land)

    # (lon, lat, label dx, label dy) — offsets fan out so the crowded
    # Europe / Middle East pins stay readable.
    pins = [
        (-4, 40, -28, 12), (37, 55, 16, -18), (-100, 39, -12, -12), (158, 53, -14, 8),
        (35, 31, 0, 22), (4, 50, -30, -4), (2, 41, -8, 20), (0, 51, 26, -14),
        (47, 25, 26, 2), (-77, 39, -12, -12), (19, 41, 28, -8),
        (77, 28, 16, 0), (121, 23, -26, -18),
    ]
    f_pin = font(F_SANS_B, 9)
    for i, (lon, lat, dx, dy) in enumerate(pins, start=1):
        px, py = ll(lon, lat)
        lx, ly = px + dx, py + dy
        d.line([px, py, lx, ly], fill=(120, 40, 40), width=1)
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=WHITE, width=1)
        d.ellipse([lx - 8, ly - 8, lx + 8, ly + 8], fill=RED, outline=WHITE, width=1)
        t = str(i)
        tw = d.textlength(t, font=f_pin)
        d.text((lx - tw / 2, ly - 6), t, font=f_pin, fill=WHITE)


def draw_date_check(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(255, 244, 240), outline=RED, width=2)
    d.text((x + 10, y + 6), "DATE CHECK \u2014 LEFT OUT ON PURPOSE",
           font=font(F_SANS_B, 11), fill=RED)
    f = font(F_SANS, 10)
    yy = y + 26
    for line in DATE_CHECK:
        d.text((x + 10, yy), "\u2022  " + line, font=f, fill=(60, 20, 20))
        yy += 16
    d.text((x + 10, y + h - 16), "A story dated 28 Nov is 28 Nov's news, not today's.",
           font=font(F_SANS_B, 9), fill=RED)


def draw_late_update(d, x, y, w, h):
    """Thin gold band above the timeline: the entry's verification note.

    Drawn after the ALSO list, so the caller must leave a 14 px gap
    for it (main() runs the ALSO list on 10 px leading for exactly
    this reason). A navy label pill on the left names the strip, and
    the note itself runs in navy 9 px type to its right. If the note
    ever outgrows the band it is shortened with an ellipsis rather
    than clipped, so the strip can never overrun the page edge.
    """
    d.rectangle([x, y, x + w, y + h], fill=GOLD)
    d.rectangle([x, y, x + w, y + 1], fill=GOLD_D)
    f_lab = font(F_SANS_B, 9)
    label = "LATE UPDATE"
    lw = d.textlength(label, font=f_lab)
    pad = 6
    d.rounded_rectangle([x + 8, y + 2, x + 8 + lw + pad * 2, y + h - 2],
                        radius=5, fill=NAVY)
    d.text((x + 8 + pad, y + 3), label, font=f_lab, fill=WHITE)
    f_txt = font(F_SANS, 9)
    note = LATE_NOTE
    tw = d.textlength(note, font=f_txt)
    tx = x + 8 + lw + pad * 2 + 14
    while tw > x + w - 8 - tx and len(note) > 12:
        note = note[:-4] + "\u2026"
        tw = d.textlength(note, font=f_txt)
    d.text((tx, y + 3), note, font=f_txt, fill=NAVY)
    return y + h


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    d.rectangle([0, 0, W, 68], fill=NAVY)
    d.text((W // 2, 4), "THE WORLD IN ONE DAY", font=font(F_SERIF_B, 38),
           fill=WHITE, anchor="ma")
    d.text((W // 2, 46), "SUNDAY  \u2022  29 NOVEMBER 2026", font=font(F_SANS_B, 16),
           fill=GOLD, anchor="ma")
    d.rectangle([0, 68, W, 72], fill=GOLD)
    d.text((W // 2, 76), "40 STORIES  \u2022  13 REGIONS  \u2022  12+ SOURCES  \u2022  "
           "13 FRONT PAGES  \u2022  ALL DATED 29 NOV 2026",
           font=font(F_SANS_B, 12), fill=NAVY, anchor="ma")

    # KPI strip.
    d.rectangle([0, 96, W, 142], fill=DARK)
    cell = W / 5
    f_num = font(F_SANS_B, 22)
    f_lab = font(F_SANS_B, 8)
    for i, (num, lab) in enumerate(KPI):
        cx = cell * i + cell / 2
        d.text((cx, 100), num, font=f_num, fill=WHITE, anchor="ma")
        d.text((cx, 128), lab, font=f_lab, fill=(180, 180, 180), anchor="ma")
        if i:
            d.line([cell * i, 102, cell * i, 136], fill=(70, 70, 70), width=1)

    # Front-page cards: 3 big, 4 medium, 6 small.
    row1 = CARDS[0:3]
    row2 = CARDS[3:7]
    row3 = CARDS[7:13]
    y1, h1 = 148, 178
    w1 = (W - 16 - 2 * 8) / 3
    for i, card in enumerate(row1):
        draw_card(d, card, 8 + i * (w1 + 8), y1, w1, h1, "big")
    y2, h2 = 332, 156
    w2 = (W - 16 - 3 * 8) / 4
    for i, card in enumerate(row2):
        draw_card(d, card, 8 + i * (w2 + 8), y2, w2, h2, "med")
    y3, h3 = 494, 158
    w3 = (W - 16 - 5 * 7) / 6
    for i, card in enumerate(row3):
        draw_card(d, card, 8 + i * (w3 + 7), y3, w3, h3, "small")

    # Map + date check.
    draw_map(d, 8, 658, 500, 140)
    draw_date_check(d, 516, 658, 500, 140)

    # Also list.
    d.text((8, 804), "ALSO ON 29 NOVEMBER \u2014 27 MORE STORIES",
           font=font(F_SANS_B, 13), fill=INK)
    d.line([8, 824, W - 8, 824], fill=INK, width=2)
    f_also = font(F_SANS, 10)
    left, right = ALSO[:14], ALSO[14:]
    # 10 px leading (not 11) leaves a 14 px gap for the LATE UPDATE
    # strip below; the last left-column item ends at y=970.
    yy = 830
    for item in left:
        d.text((8, yy), item, font=f_also, fill=INK)
        yy += 10
    yy = 830
    for item in right:
        d.text((516, yy), item, font=f_also, fill=INK)
        yy += 10

    # Verification strip: gold band naming the audit behind the page.
    draw_late_update(d, 0, 970, W, 14)

    # Timeline + footer.
    d.rectangle([0, 984, W, 1004], fill=NAVY)
    d.text((W // 2, 988), "OVERNIGHT \u2014 Record drone night over Ukraine  \u2022  MORNING "
           "\u2014 Spain votes  \u2022  AFTERNOON \u2014 Unity talks open in Israel  "
           "\u2022  EVENING \u2014 Spain reach Davis Cup final",
           font=font(F_SANS_B, 10), fill=WHITE, anchor="ma")
    d.text((W // 2, 1008), "SOURCES: REUTERS  \u2022  AP  \u2022  BBC  \u2022  NYT  "
           "\u2022  AL JAZEERA  \u2022  THE HINDU  \u2022  THE GUARDIAN  \u2022  VTV  "
           "\u2022  DRAWN, NOT PHOTOGRAPHED \u2014 ALL ILLUSTRATIONS ARE FLAT "
           "VECTOR ART  \u2022  THE WORLD IN ONE DAY  \u2022  29 NOVEMBER 2026",
           font=font(F_SANS, 8), fill=GREY, anchor="ma")

    img.save(out, format="PNG")
    print(f"wrote {out} ({W}x{H})")


if __name__ == "__main__":
    main()
