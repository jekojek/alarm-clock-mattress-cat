#!/usr/bin/env python3
"""Render entry.png for World's Worst Alarm Clock: Wake the Cat.

Caption-free visual gag, drawn from scratch with Pillow at 3x and
downscaled to 1024x1024: a huge orange cat has turned the alarm clock
into its mattress. The cat sleeps in bliss on top, one paw draped over
the dial, while the squashed clock strains underneath — bells squeezed
out sideways and shaking, little arms pushing up, legs kicking, sweat
flying. No text, no numerals, no borrowed characters.

Run locally (the grader only runs main.ts, which copies entry.png):
    python3 render_entry.py
"""
import math
from PIL import Image, ImageDraw

S = 3  # supersample factor
W = 1024 * S

INK = (74, 44, 36)
WALL_TOP = (255, 233, 199)
WALL_BOT = (255, 205, 160)
FLOOR = (88, 165, 160)
RUG = (244, 120, 110)
RUG_IN = (252, 170, 140)
SUN = (255, 196, 64)
CAT = (247, 145, 55)
CAT_LIGHT = (255, 183, 102)
CAT_DARK = (214, 102, 32)
CREAM = (255, 241, 214)
RED = (216, 54, 54)
RED_DARK = (168, 34, 40)
GOLD = (255, 190, 60)
SWEAT = (90, 180, 235)
WHITE = (255, 252, 245)


def sc(box):
    return [v * S for v in box]


def pt(x, y):
    return (x * S, y * S)


img = Image.new("RGB", (W, W), WALL_TOP)
d = ImageDraw.Draw(img, "RGBA")

# --- room: warm wall gradient, floor, rug -------------------------------
for y in range(0, 780 * S, S):
    t = y / (780 * S)
    col = tuple(int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t) for i in range(3))
    d.line([(0, y), (W, y + S)], fill=col, width=S)
d.rectangle(sc([0, 780, 1024, 1024]), fill=FLOOR)
d.ellipse(sc([90, 820, 934, 1006]), fill=RUG)
d.ellipse(sc([170, 852, 854, 978]), fill=RUG_IN)

# --- morning sun, top-left, with short rays -----------------------------
cx, cy, r = 150, 150, 74
for a in range(0, 360, 30):
    rad = math.radians(a)
    d.line(
        sc([cx + 92 * math.cos(rad), cy + 92 * math.sin(rad),
            cx + 128 * math.cos(rad), cy + 128 * math.sin(rad)]),
        fill=SUN, width=14 * S)
d.ellipse(sc([cx - r, cy - r, cx + r, cy + r]), fill=SUN, outline=INK, width=7 * S)

# --- clock legs, kicking out from under the squash ----------------------
for x0, x1 in [(400, 352), (624, 676)]:
    d.line(sc([x0, 852, x1, 928]), fill=INK, width=20 * S)
    d.ellipse(sc([x1 - 42, 916, x1 + 42, 958]), fill=RED_DARK, outline=INK, width=6 * S)

# --- bells squeezed out sideways, shaking -------------------------------
def bell(cx, cy, flip):
    # classic alarm bell: gold dome, rim, knob, shaking motion arcs
    d.pieslice(sc([cx - 84, cy - 84, cx + 84, cy + 84]),
               start=180, end=360, fill=GOLD, outline=INK, width=7 * S)
    d.ellipse(sc([cx - 84, cy - 22, cx + 84, cy + 22]), fill=GOLD, outline=INK, width=7 * S)
    d.line(sc([cx, cy - 84, cx, cy - 104]), fill=INK, width=10 * S)
    d.ellipse(sc([cx - 18, cy - 126, cx + 18, cy - 90]), fill=RED, outline=INK, width=6 * S)
    for rr in (112, 144):
        d.arc(sc([cx - rr, cy - rr, cx + rr, cy + rr]),
              start=140 if flip < 0 else 320, end=220 if flip < 0 else 40,
              fill=INK, width=8 * S)


# --- squashed clock body -------------------------------------------------
d.ellipse(sc([262, 548, 762, 896]), fill=RED, outline=INK, width=10 * S)
d.ellipse(sc([304, 582, 720, 862]), fill=CREAM, outline=INK, width=6 * S)
# tick marks (no numerals: the picture carries no text at all)
ccx, ccy = 512, 722
for a in range(0, 360, 30):
    rad = math.radians(a)
    r1, r2 = (168, 138) if a % 90 == 0 else (170, 150)
    d.line(sc([ccx + r1 * 1.18 * math.cos(rad), ccy + r1 * 0.78 * math.sin(rad),
               ccx + r2 * 1.18 * math.cos(rad), ccy + r2 * 0.78 * math.sin(rad)]),
           fill=INK, width=9 * S)
# hands flailing: hour hand up-left, minute hand spun to the right
d.line(sc([ccx, ccy, ccx - 96, ccy - 74]), fill=INK, width=16 * S)
d.line(sc([ccx, ccy, ccx + 158, ccy + 26]), fill=RED_DARK, width=12 * S)
d.ellipse(sc([ccx - 20, ccy - 20, ccx + 20, ccy + 20]), fill=RED, outline=INK, width=6 * S)
# strained mouth under the dial centre
d.arc(sc([ccx - 58, ccy + 62, ccx + 58, ccy + 128]), start=200, end=340, fill=INK, width=9 * S)

# --- little arms thrown up in surrender at the clock's sides -------------
for x0, x1 in [(286, 206), (738, 818)]:
    d.line(sc([x0, 716, x1, 806]), fill=INK, width=18 * S)
    for dx, dy in [(-30, 26), (-8, 38), (16, 34)]:
        d.line(sc([x1, 806, x1 + dx, 806 + dy]), fill=INK, width=12 * S)

# --- the cat: a blissful orange mattress-thief curled on top -------------
# tail wrapping round the front of the body
d.arc(sc([238, 330, 700, 660]), start=95, end=265, fill=CAT_DARK, width=64 * S)
d.arc(sc([238, 330, 700, 660]), start=95, end=265, fill=CAT, width=48 * S)
# body loaf
d.ellipse(sc([246, 288, 742, 624]), fill=CAT, outline=INK, width=10 * S)
d.ellipse(sc([372, 502, 632, 622]), fill=CAT_LIGHT)
# back stripes
for x in (372, 462, 552):
    d.arc(sc([x - 54, 356, x + 54, 526]), start=215, end=325, fill=CAT_DARK, width=16 * S)
# head resting on the right, chin sunk into the loaf
d.polygon([pt(636, 330), pt(668, 222), pt(716, 318)],
          fill=CAT, outline=INK, width=8 * S)
d.polygon([pt(724, 316), pt(790, 230), pt(812, 352)],
          fill=CAT, outline=INK, width=8 * S)
d.polygon([pt(660, 316), pt(676, 258), pt(700, 310)], fill=(255, 170, 170))
d.polygon([pt(748, 310), pt(784, 262), pt(792, 334)], fill=(255, 170, 170))
d.ellipse(sc([596, 300, 846, 556]), fill=CAT, outline=INK, width=10 * S)
d.ellipse(sc([648, 428, 800, 556]), fill=CAT_LIGHT)
# forehead stripes
for x in (690, 726, 762):
    d.line(sc([x, 312, x - 6, 356]), fill=CAT_DARK, width=13 * S)
# closed blissful eyes, nose, relaxed mouth, whiskers
d.arc(sc([648, 398, 714, 450]), start=15, end=165, fill=INK, width=10 * S)
d.arc(sc([740, 398, 806, 450]), start=15, end=165, fill=INK, width=10 * S)
d.polygon([pt(712, 452), pt(742, 452), pt(727, 474)], fill=(232, 96, 110), outline=INK, width=5 * S)
d.arc(sc([692, 464, 728, 500]), start=20, end=160, fill=INK, width=7 * S)
d.arc(sc([726, 464, 762, 500]), start=20, end=160, fill=INK, width=7 * S)
for y0, y1 in [(446, 428), (466, 466), (486, 504)]:
    d.line(sc([812, y0, 896, y1]), fill=INK, width=6 * S)
    d.line(sc([642, y0, 566, y1]), fill=INK, width=6 * S)
# cheek blush
d.ellipse(sc([618, 452, 672, 488]), fill=(255, 150, 130, 160))
d.ellipse(sc([782, 452, 836, 488]), fill=(255, 150, 130, 160))

d.line(sc([282, 606, 330, 648]), fill=INK, width=16 * S)
d.line(sc([762, 636, 716, 668]), fill=INK, width=16 * S)
bell(214, 618, -1)
bell(826, 648, 1)

# paw draped down over the dial, muffling the alarm
d.rounded_rectangle(sc([436, 542, 560, 736]), radius=58 * S, fill=CAT, outline=INK, width=9 * S)
for yy in (586, 622):
    d.arc(sc([448, yy - 34, 548, yy + 34]), start=25, end=155, fill=CAT_DARK, width=13 * S)
for x in (474, 498, 522):
    d.ellipse(sc([x - 13, 700, x + 13, 728]), fill=(255, 170, 170))
d.ellipse(sc([472, 656, 524, 696]), fill=(255, 170, 170))

# --- sweat drops flying off the clock ------------------------------------
for x, y, r in [(168, 452, 19), (132, 548, 14), (896, 748, 15)]:
    d.polygon([pt(x, y - r * 1.7), pt(x - r, y + r), pt(x + r, y + r)],
              fill=SWEAT, outline=INK, width=5 * S)
    d.ellipse(sc([x - r, y - r * 0.2, x + r, y + r * 1.2]), fill=SWEAT)

# --- sleep bubbles drifting up from the cat (no letters) ------------------
for x, y, r in [(846, 286, 17), (884, 226, 25), (928, 150, 36)]:
    d.ellipse(sc([x - r, y - r, x + r, y + r]), fill=(255, 255, 255, 190), outline=INK, width=6 * S)
    d.ellipse(sc([x - r * 0.45, y - r * 0.55, x - r * 0.05, y - r * 0.15]), fill=WHITE)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("entry.png written: 1024x1024")
