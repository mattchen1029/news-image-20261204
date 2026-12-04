#!/usr/bin/env python3
"""news-image-20261204: a one-day world news front page, Friday 4 December 2026.

Single-file Python 3 program, standard library only, no network, no
external files. It draws a 1024x1024 newspaper front page for 4 December
2026 (46 verified stories) and writes it to $MAKEFUN_OUTPUT_DIR/entry.png
(or ./entry.png). Two runs produce byte-identical output.

Anchor quoted in the build session before the first counted write:
makefun anchor: drand round 34532860
"""

import os
import struct
import zlib

W, H = 1024, 1024

# ---------------------------------------------------------------- palette
PAPER = (250, 244, 230)      # warm newsprint
CARD = (255, 251, 242)
INK = (28, 28, 30)           # body text
MAST = (15, 34, 40)          # masthead, deep teal-ink
MAST_LT = (176, 196, 198)    # masthead subline
GOLD = (198, 158, 40)
GOLD_LT = (232, 204, 120)
RED = (178, 44, 30)
RED_DK = (140, 32, 22)
MUTED = (98, 92, 80)
SKY = (178, 208, 226)
SEA = (46, 98, 130)
SEA_DK = (30, 70, 98)
TEAL = (32, 122, 110)
GREEN = (48, 126, 52)
WHITE = (255, 255, 255)
SAND = (233, 215, 177)
CREAM = (216, 228, 224)
NIGHT = (13, 22, 46)
STORM = (72, 82, 102)
YELLOW = (242, 202, 62)
ORANGE = (214, 110, 40)

# ---------------------------------------------------------------- PNG output
def _chunk(kind, payload):
    blob = struct.pack(">I", len(payload)) + kind + payload
    return blob + struct.pack(">I", zlib.crc32(kind + payload) & 0xFFFFFFFF)


def save_png(path, w, h, px):
    raw = b"".join(b"\x00" + bytes(px[y * w * 3:(y + 1) * w * 3])
                   for y in range(h))
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    blob = (b"\x89PNG\r\n\x1a\n" + _chunk(b"IHDR", ihdr)
            + _chunk(b"IDAT", zlib.compress(raw, 9)) + _chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(blob)


# ---------------------------------------------------------------- canvas
class Sheet:
    """A plain RGB pixel buffer with small shape helpers."""

    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.px = bytearray(w * h * 3)
        self.fill(0, 0, w, h, bg)

    def _set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i], self.px[i + 1], self.px[i + 2] = c

    def fill(self, x, y, w, h, c):
        x0, y0 = max(0, x), max(0, y)
        x1, y1 = min(self.w, x + w), min(self.h, y + h)
        for yy in range(y0, y1):
            i = (yy * self.w + x0) * 3
            for _ in range(x0, x1):
                self.px[i], self.px[i + 1], self.px[i + 2] = c
                i += 3

    def hbar(self, x, y, w, c, t=1):
        self.fill(x, y, w, t, c)

    def vbar(self, x, y, h, c, t=1):
        self.fill(x, y, t, h, c)

    def seg(self, x0, y0, x1, y1, c, t=1):
        dx, dy = abs(x1 - x0), abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err, x, y = dx - dy, x0, y0
        while True:
            self.fill(x - t // 2, y - t // 2, t, t, c)
            if x == x1 and y == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x += sx
            if e2 < dx:
                err += dx
                y += sy

    def spot(self, cx, cy, r, c, fill=True):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                d = (xx - cx) ** 2 + (yy - cy) ** 2
                if fill:
                    if d <= r * r:
                        self._set(xx, yy, c)
                else:
                    if r * r - 2 * r <= d <= r * r:
                        self._set(xx, yy, c)

    def tri(self, x0, y0, x1, y1, x2, y2, c):
        minx, maxx = min(x0, x1, x2), max(x0, x1, x2)
        miny, maxy = min(y0, y1, y2), max(y0, y1, y2)
        d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if d == 0:
            return
        for yy in range(miny, maxy + 1):
            for xx in range(minx, maxx + 1):
                a = ((y1 - y2) * (xx - x2) + (x2 - x1) * (yy - y2)) / d
                b = ((y2 - y0) * (xx - x2) + (x0 - x2) * (yy - y2)) / d
                if a >= 0 and b >= 0 and 1 - a - b >= 0:
                    self._set(xx, yy, c)

# ---------------------------------------------------------------- 5x7 font
# Each glyph: 7 rows of 5 cells, '#' = ink. Designed for this entry.
GLYPHS = {
    "A": (".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "B": ("####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."),
    "C": (".####", "#....", "#....", "#....", "#....", "#....", ".####"),
    "D": ("###..", "#..#.", "#...#", "#...#", "#...#", "#..#.", "###.."),
    "E": ("#####", "#....", "#....", "####.", "#....", "#....", "#####"),
    "F": ("#####", "#....", "#....", "####.", "#....", "#....", "#...."),
    "G": (".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."),
    "H": ("#...#", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"),
    "I": ("###..", ".#...", ".#...", ".#...", ".#...", ".#...", "###.."),
    "J": ("..###", "...#.", "...#.", "...#.", "...#.", "#..#.", ".##.."),
    "K": ("#...#", "#..#.", "#.#..", "##...", "#.#..", "#..#.", "#...#"),
    "L": ("#....", "#....", "#....", "#....", "#....", "#....", "#####"),
    "M": ("#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"),
    "N": ("#...#", "#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#"),
    "O": (".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "P": ("####.", "#...#", "#...#", "####.", "#....", "#....", "#...."),
    "Q": (".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"),
    "R": ("####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"),
    "S": (".####", "#....", "#....", ".###.", "....#", "....#", "####."),
    "T": ("#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."),
    "U": ("#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."),
    "V": ("#...#", "#...#", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "W": ("#...#", "#...#", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."),
    "X": ("#...#", ".#.#.", "..#..", "..#..", "..#..", ".#.#.", "#...#"),
    "Y": ("#...#", "#...#", ".#.#.", "..#..", "..#..", "..#..", "..#.."),
    "Z": ("#####", "....#", "...#.", "..#..", ".#...", "#....", "#####"),
    "a": (".....", ".....", ".####", "....#", ".####", "#...#", ".###."),
    "b": ("#....", "#....", "####.", "#...#", "#...#", "#...#", "####."),
    "c": (".....", ".....", ".####", "#....", "#....", "#....", ".####"),
    "d": ("....#", "....#", ".####", "#...#", "#...#", "#...#", ".###."),
    "e": (".....", ".....", ".###.", "#...#", "#####", "#....", ".###."),
    "f": (".##..", "#....", "#....", "####.", "#....", "#....", "#...."),
    "g": (".....", ".###.", "#...#", "#...#", ".###.", "....#", ".###."),
    "h": ("#....", "#....", "####.", "#...#", "#...#", "#...#", "#...#"),
    "i": (".....", "..#..", ".....", ".##..", "..#..", "..#..", ".###."),
    "j": ("...#.", ".....", "..##.", "...#.", "...#.", "...#.", "##..."),
    "k": ("#....", "#....", "#..#.", "#.#..", "##...", "#.#..", "#..#."),
    "l": (".##..", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "m": (".....", ".....", "##.#.", "#.#.#", "#.#.#", "#.#.#", "#.#.#"),
    "n": (".....", ".....", "####.", "#...#", "#...#", "#...#", "#...#"),
    "o": (".....", ".....", ".###.", "#...#", "#...#", "#...#", ".###."),
    "p": (".....", ".....", "####.", "#...#", "#...#", "####.", "#...."),
    "q": (".....", ".....", ".####", "#...#", "#...#", ".####", "....#"),
    "r": (".....", ".....", "#.##.", "##..#", "#....", "#....", "#...."),
    "s": (".....", ".....", ".####", "#....", ".###.", "....#", "####."),
    "t": (".#...", ".#...", "####.", ".#...", ".#...", ".#...", "..##."),
    "u": (".....", ".....", "#...#", "#...#", "#...#", "#..##", ".##.#"),
    "v": (".....", ".....", "#...#", "#...#", "#...#", ".#.#.", "..#.."),
    "w": (".....", ".....", "#...#", "#.#.#", "#.#.#", "#.#.#", ".#.#."),
    "x": (".....", ".....", "#...#", ".#.#.", "..#..", ".#.#.", "#...#"),
    "y": (".....", ".....", "#...#", "#...#", ".####", "....#", ".###."),
    "z": (".....", ".....", "#####", "...#.", "..#..", ".#...", "#####"),
    "0": (".###.", "#...#", "#..##", "#.#.#", "##..#", "#...#", ".###."),
    "1": ("..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."),
    "2": (".###.", "#...#", "....#", "...#.", "..#..", ".#...", "#####"),
    "3": ("####.", "....#", "....#", ".###.", "....#", "....#", "####."),
    "4": ("...#.", "..##.", ".#.#.", "#..#.", "#####", "...#.", "...#."),
    "5": ("#####", "#....", "####.", "....#", "....#", "#...#", ".###."),
    "6": (".###.", "#....", "#....", "####.", "#...#", "#...#", ".###."),
    "7": ("#####", "....#", "...#.", "...#.", "..#..", "..#..", "..#.."),
    "8": (".###.", "#...#", "#...#", ".###.", "#...#", "#...#", ".###."),
    "9": (".###.", "#...#", "#...#", ".####", "....#", "....#", ".###."),
    " ": (".....", ".....", ".....", ".....", ".....", ".....", "....."),
    ".": (".....", ".....", ".....", ".....", ".....", ".##..", ".##.."),
    ",": (".....", ".....", ".....", ".....", ".....", ".##..", ".#..."),
    ":": (".....", ".##..", ".##..", ".....", ".##..", ".##..", "....."),
    ";": (".....", ".##..", ".##..", ".....", ".##..", ".##..", ".#..."),
    "!": ("..#..", "..#..", "..#..", "..#..", "..#..", ".....", "..#.."),
    "?": (".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."),
    "'": ("..#..", "..#..", ".#...", ".....", ".....", ".....", "....."),
    '"': (".#.#.", ".#.#.", ".#.#.", ".....", ".....", ".....", "....."),
    "(": ("...#.", "..#..", ".#...", ".#...", ".#...", "..#..", "...#."),
    ")": (".#...", "..#..", "...#.", "...#.", "...#.", "..#..", ".#..."),
    "-": (".....", ".....", ".....", "#####", ".....", ".....", "....."),
    "\u00b7": (".....", ".....", ".....", ".##..", ".##..", ".....", "....."),
    "/": ("....#", "...#.", "...#.", "..#..", ".#...", ".#...", "#...."),
    "%": ("#...#", "#..#.", "...#.", "..#..", ".#...", "#..#.", "#...#"),
    "$": ("..#..", ".####", "#.#..", ".###.", "..#.#", "####.", "..#.."),
    "\u00a3": ("..##.", ".#...", ".#...", "####.", ".#...", "#####", "....."),
    "+": (".....", "..#..", "..#..", "#####", "..#..", "..#..", "....."),
    "=": (".....", ".....", "#####", ".....", "#####", ".....", "....."),
    "&": (".##..", "#..#.", "#..#.", ".#...", "#.#.#", "#..#.", ".##.#"),
    "@": (".###.", "#...#", "#.###", "#.#.#", "#.###", "#....", ".###."),
    "*": (".....", ".#.#.", "..#..", "#####", "..#..", ".#.#.", "....."),
    "_": (".....", ".....", ".....", ".....", ".....", ".....", "#####"),
    "[": (".###.", ".#...", ".#...", ".#...", ".#...", ".#...", ".###."),
    "]": (".###.", "...#.", "...#.", "...#.", "...#.", "...#.", ".###."),
}


def str_w(s, scale=1, spacing=1):
    return len(s) * (5 * scale + spacing) - spacing


def ink_text(sh, x, y, s, color, scale=1, bold=False, spacing=1):
    """Draw text at (x, y); y is the top of the 7-row glyphs."""
    cx = x
    adv = 5 * scale + spacing
    for ch in s:
        g = GLYPHS.get(ch)
        if g is None:
            cx += adv
            continue
        for r in range(7):
            row = g[r]
            for cc in range(5):
                if row[cc] == "#":
                    sh.fill(cx + cc * scale, y + r * scale, scale, scale, color)
                    if bold:
                        sh.fill(cx + cc * scale + max(1, scale // 3),
                                y + r * scale, scale, scale, color)
        cx += adv
    return cx


def fit_words(s, max_w, scale=1, spacing=1):
    """Greedy word wrap; returns lines that fit max_w."""
    words = s.split(" ")
    lines, cur = [], ""
    for wd in words:
        trial = wd if not cur else cur + " " + wd
        if str_w(trial, scale, spacing) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def ink_lines(sh, x, y, lines, color, scale=1, lh=None, bold=False, spacing=1):
    if lh is None:
        lh = 7 * scale + 3
    for i, ln in enumerate(lines):
        ink_text(sh, x, y + i * lh, ln, color, scale=scale,
                 bold=bold, spacing=spacing)
    return y + len(lines) * lh

# ---------------------------------------------------------------- stories
# All 46 verified with browser.search against 4 December 2026 reporting.
HEADLINES = [
    dict(num=1, tag="MIDDLE EAST \u00b7 CONFLICT", art="riyadh",
         title="Saudi defences stop missile over Riyadh",
         body="Saudi air defences stopped a cruise missile aimed at Riyadh, "
              "a day after debris from another one injured four people."),
    dict(num=2, tag="EUROPE \u00b7 RUSSIA", art="sarov",
         title="Blast kills five at Russian nuclear centre",
         body="Five people died in an explosives accident at a nuclear "
              "research centre in Sarov, officials said. No wider risk "
              "was reported."),
    dict(num=3, tag="ASIA \u00b7 POLITICS", art="court",
         title="Appeals court cuts Yoon term to 23 years",
         body="A South Korean appeals court cut ex-president Yoon Suk "
              "Yeol's sentence to 23 years for ordering drones to fly "
              "over North Korea."),
]

SECONDARY = [
    dict(num=4, tag="UNITED STATES \u00b7 ECONOMY", icon="chart",
         title="US jobs fall short as payrolls drop 6,000",
         body="Payrolls fell 6,000 in November, far below the 90,000 "
              "expected. The jobless rate eased to 4.0%."),
    dict(num=5, tag="TECHNOLOGY \u00b7 CHIPS", icon="chip",
         title="Trump at TSMC Arizona groundbreaking",
         body="Trump attended the groundbreaking for the fifth phase of "
              "TSMC's Phoenix campus, a $265bn investment."),
    dict(num=6, tag="EUROPE \u00b7 WAR", icon="dove",
         title="Kyiv marks a day of mourning for war dead",
         body="Kyiv declared 4 December a day of mourning for victims of "
              "the 2-3 December attacks."),
    dict(num=7, tag="ASIA \u00b7 INDONESIA", icon="flame",
         title="At least 62 killed in Papua unrest",
         body="Indonesian police said at least 62 people were killed in "
              "unrest in Papua."),
    dict(num=8, tag="CLIMATE \u00b7 AUSTRALIA", icon="sun",
         title="Sydney swelters as heatwave peaks at 41.7C",
         body="Sydney Airport hit 41.7C as the first major heatwave of "
              "summer gripped south-east Australia. Total fire bans were "
              "in force."),
    dict(num=9, tag="MARKETS \u00b7 WEALTH", icon="coins",
         title="Billionaires pass 3,000 for the first time",
         body="UBS counted more than 3,000 billionaires for the first "
              "time, with combined wealth of nearly $20tn."),
    dict(num=10, tag="TECHNOLOGY \u00b7 AI", icon="robot",
         title="Tech giants agree 10 AI rules with King",
         body="Tech firms agreed ten rules for AI development after "
              "meeting the King."),
    dict(num=11, tag="ASIA \u00b7 PHILIPPINES", icon="gavel",
         title="Duterte testifies at her impeachment trial",
         body="Philippine Vice President Sara Duterte testified at her "
              "impeachment trial as protesters outside demanded her "
              "conviction."),
    dict(num=12, tag="AFRICA \u00b7 ELECTIONS", icon="ballot",
         title="Gambia votes on Saturday as Barrow seeks third term",
         body="More than 1.1 million Gambians vote on Saturday, with "
              "President Adama Barrow seeking a third term against six "
              "rivals."),
]

NUMBERS = [
    ("23", "years in jail for Yoon after his sentence is cut on appeal"),
    ("6,000", "US jobs lost in November, against 90,000 expected"),
    ("41.7C", "Sydney Airport's peak as a heatwave grips Australia"),
    ("3,000", "billionaires worldwide for the first time, UBS finds"),
]

TIMELINE = [
    ("07:01", "Yoon's sentence cut to 23 years"),
    ("08:54", "Five killed at nuclear centre"),
    ("10:45", "Verstappen tops Abu Dhabi practice"),
    ("13:30", "US payrolls fall 6,000 in November"),
]

BRIEFS = [
    "Houthi says 94 air strikes hit Yemen in 24 hours",
    "IRGC warns US blockade states face one reply",
    "150 commercial ships attacked in 2026, IMO says",
    "Grenade wounds three soldiers in Beirut protests",
    "Bodies of Syrian officers return from Saudi Arabia",
    "Russia summons UK and French envoys over fake call",
    "Russia lost 68,000 troops in November for 20 sq km",
    "Ukraine downs 44 of 71 Russian drones overnight",
    "Witkoff and Kushner meet Europe advisers on peace",
    "Hong Kong convicts four over Abby Choi murder",
    "Indian minister uses slur against Muslims in house",
    "Sadr draws huge crowd to pray for reform",
    "Storms batter Gaza as aid obstacles are condemned",
    "Ethiopia's Abiy set to become president in shake-up",
    "African Union and UK hold high-level dialogue",
    "Rodriguez urges unity as Edmundo returns",
    "Young Africans keen to study and work in China",
    "OECD lifts UK growth outlook, warns on inflation",
    "OECD sees world economy growing 3.2% in 2026",
    "Bitcoin slides to $52,358 on encryption fears",
    "Asian shares rise; Kospi up 2.7%, Nikkei at top",
    "Ofgem weighs curbs on Scottish wind farm sales",
    "Monash IVF says breach exposed patients' records",
    "SpaceX launches four radar satellites into orbit",
    "Rome hospitals start drone flights for blood",
    "Amazon fires in November hit a two-decade high",
    "Blazers rally from 18 down to beat Jazz 118-109",
    "ECB may block players from Afghanistan league",
    "Dutch FA condemns three players over racist posts",
    "Maresca wants VAR audio after Arsenal review error",
    "Beckham backs Pochettino to revive Man Utd",
    "Celine Dion announces first UK shows in 8 years",
    "Paul Smith pledges his whole estate to a foundation",
    "Taylor Swift explains missing wedding dress photos",
]

N_STORIES = 3 + 9 + len(BRIEFS)   # 46
N_CONTINENTS = 6

# ---------------------------------------------------------------- art
def art_riyadh(sh, x, y, w, h):
    """Night sky over Riyadh: towers, interceptor streaks, a burst."""
    sh.fill(x, y, w, h, NIGHT)
    sh.spot(x + 40, y + 20, 10, GOLD_LT)                 # moon
    sh.fill(x, y + h - 24, w, 24, (24, 30, 52))         # ground
    # towers
    sh.fill(x + 22, y + 34, 26, h - 58, (52, 66, 104))
    sh.fill(x + 58, y + 18, 30, h - 42, (64, 80, 122))
    sh.fill(x + 98, y + 44, 22, h - 68, (52, 66, 104))
    sh.fill(x + 130, y + 28, 34, h - 52, (64, 80, 122))
    sh.fill(x + 176, y + 48, 24, h - 72, (52, 66, 104))
    sh.fill(x + 212, y + 22, 28, h - 46, (64, 80, 122))
    sh.fill(x + 252, y + 40, 26, h - 64, (52, 66, 104))
    for wx in (28, 66, 104, 138, 182, 220, 258):
        for wy in (44, 58):
            sh.fill(x + wx, y + wy, 6, 7, GOLD_LT)
    # interceptor streaks crossing the sky
    sh.seg(x + 120, y + 74, x + 210, y + 16, WHITE, 3)
    sh.seg(x + 126, y + 78, x + 214, y + 22, GOLD_LT, 2)
    sh.seg(x + 250, y + 70, x + 196, y + 22, WHITE, 3)
    # burst where they meet
    bx, by = x + 208, y + 20
    sh.spot(bx, by, 10, YELLOW)
    sh.spot(bx, by, 5, RED)
    for dx, dy in ((-16, -8), (16, -8), (0, -18), (-18, 4), (18, 4)):
        sh.seg(bx + dx // 2, by + dy // 2, bx + dx, by + dy, YELLOW, 2)


def art_sarov(sh, x, y, w, h):
    """Nuclear research centre: domed halls, smoke plume, warning sign."""
    sh.fill(x, y, w, h, (58, 74, 110))
    sh.spot(x + w - 44, y + 22, 12, GOLD_LT)             # pale sun
    # halls
    sh.fill(x + 16, y + 52, 62, h - 52, MAST)
    sh.fill(x + 88, y + 36, 70, h - 36, (24, 44, 56))
    sh.fill(x + 168, y + 58, 56, h - 58, MAST)
    sh.fill(x + 234, y + 44, 52, h - 44, (24, 44, 56))
    # dome on the main hall
    sh.spot(x + 123, y + 38, 26, (24, 44, 56))
    sh.fill(x + 97, y + 38, 52, 8, (24, 44, 56))
    for wx in (26, 44, 62, 98, 118, 138, 178, 196, 244, 262):
        for wy in (62, 76):
            sh.fill(x + wx, y + wy, 7, 8, GOLD_LT)
    # smoke plume rising from the right hall
    sh.spot(x + 258, y + 30, 12, STORM)
    sh.spot(x + 246, y + 18, 9, STORM)
    sh.spot(x + 268, y + 12, 8, (110, 118, 132))
    # warning triangle + burst
    sh.tri(x + 52, y + 16, x + 34, y + 44, x + 70, y + 44, YELLOW)
    sh.fill(x + 50, y + 26, 4, 10, INK)
    sh.fill(x + 50, y + 38, 4, 4, INK)
    sh.fill(x, y + h - 8, w, 8, INK)


def art_court(sh, x, y, w, h):
    """Courtroom: columns, gavel, scales of justice."""
    sh.fill(x, y, w, h, (34, 52, 78))
    sh.fill(x, y + h - 18, w, 18, (20, 30, 48))         # floor
    # pediment
    sh.tri(x + 20, y + 12, x + w - 20, y + 12, x + w // 2, y + 34, SAND)
    sh.fill(x + 20, y + 34, w - 40, 6, SAND)
    # columns
    for cx in (44, 104, 164, 224, 272):
        sh.fill(x + cx, y + 40, 14, h - 58, SAND)
        sh.fill(x + cx - 3, y + 36, 20, 6, SAND)
    # gavel resting on the bench
    sh.fill(x + 96, y + h - 34, 120, 8, (120, 82, 40))
    sh.seg(x + 128, y + h - 36, x + 150, y + h - 60, (150, 104, 52), 5)
    sh.fill(x + 136, y + h - 64, 32, 11, (120, 82, 40))
    # scales
    sh.seg(x + 246, y + h - 62, x + 246, y + h - 30, GOLD_LT, 2)
    sh.seg(x + 228, y + h - 58, x + 264, y + h - 58, GOLD_LT, 2)
    sh.seg(x + 228, y + h - 58, x + 222, y + h - 40, GOLD_LT, 1)
    sh.seg(x + 228, y + h - 58, x + 234, y + h - 40, GOLD_LT, 1)
    sh.seg(x + 264, y + h - 58, x + 258, y + h - 40, GOLD_LT, 1)
    sh.seg(x + 264, y + h - 58, x + 270, y + h - 40, GOLD_LT, 1)
    sh.tri(x + 214, y + h - 40, x + 230, y + h - 40, x + 222, y + h - 30, GOLD)
    sh.tri(x + 256, y + h - 40, x + 272, y + h - 40, x + 264, y + h - 30, GOLD)


def draw_icon(sh, x, y, kind):
    """36x36 icon on a coloured tile."""
    tile = {"chart": MAST, "chip": NIGHT, "dove": TEAL, "flame": RED_DK,
            "sun": (150, 96, 20), "coins": (120, 96, 20),
            "robot": (74, 52, 110), "gavel": (90, 60, 30),
            "ballot": (40, 90, 60)}[kind]
    sh.fill(x, y, 36, 36, tile)
    c = WHITE
    if kind == "chart":
        sh.seg(x + 7, y + 28, x + 14, y + 18, c, 2)
        sh.seg(x + 14, y + 18, x + 21, y + 22, c, 2)
        sh.seg(x + 21, y + 22, x + 29, y + 8, c, 2)
        sh.tri(x + 29, y + 8, x + 24, y + 8, x + 29, y + 13, c)
    elif kind == "chip":
        sh.fill(x + 11, y + 11, 14, 14, GREEN)
        sh.fill(x + 15, y + 15, 6, 6, WHITE)
        for i in range(3):
            sh.seg(x + 14 + i * 4, y + 5, x + 14 + i * 4, y + 11, c, 2)
            sh.seg(x + 14 + i * 4, y + 25, x + 14 + i * 4, y + 31, c, 2)
            sh.seg(x + 5, y + 14 + i * 4, x + 11, y + 14 + i * 4, c, 2)
            sh.seg(x + 25, y + 14 + i * 4, x + 31, y + 14 + i * 4, c, 2)
    elif kind == "dove":
        sh.fill(x + 9, y + 14, 18, 10, c)
        sh.tri(x + 24, y + 10, x + 30, y + 6, x + 30, y + 16, c)
        sh.tri(x + 9, y + 14, x + 5, y + 24, x + 12, y + 22, c)
        sh.fill(x + 28, y + 9, 2, 2, INK)
        sh.fill(x + 8, y + 26, 20, 2, (200, 220, 220))
    elif kind == "flame":
        sh.tri(x + 18, y + 5, x + 8, y + 24, x + 28, y + 24, YELLOW)
        sh.tri(x + 18, y + 14, x + 12, y + 28, x + 24, y + 28, ORANGE)
        sh.fill(x + 8, y + 30, 20, 3, RED)
    elif kind == "sun":
        sh.spot(x + 18, y + 15, 7, YELLOW)
        for dx, dy in ((-12, 0), (12, 0), (0, -12), (0, 12),
                       (-8, -8), (8, -8), (-8, 8), (8, 8)):
            sh.seg(x + 18 + dx, y + 15 + dy, x + 18 + dx * 2,
                   y + 15 + dy * 2, YELLOW, 2)
        sh.fill(x + 7, y + 30, 22, 3, SKY)
    elif kind == "coins":
        sh.spot(x + 13, y + 14, 8, GOLD)
        sh.spot(x + 23, y + 20, 8, GOLD_LT)
        sh.fill(x + 11, y + 12, 4, 4, INK)
        sh.fill(x + 21, y + 18, 4, 4, INK)
        sh.fill(x + 8, y + 28, 20, 3, SAND)
    elif kind == "robot":
        sh.fill(x + 9, y + 10, 18, 14, c)
        sh.fill(x + 12, y + 14, 4, 4, INK)
        sh.fill(x + 20, y + 14, 4, 4, INK)
        sh.fill(x + 13, y + 20, 10, 2, INK)
        sh.seg(x + 18, y + 10, x + 18, y + 5, c, 2)
        sh.spot(x + 18, y + 5, 2, YELLOW)
        sh.seg(x + 9, y + 16, x + 5, y + 22, c, 2)
        sh.seg(x + 27, y + 16, x + 31, y + 22, c, 2)
        sh.fill(x + 13, y + 26, 10, 4, c)
    elif kind == "gavel":
        sh.seg(x + 10, y + 26, x + 26, y + 10, (220, 180, 120), 4)
        sh.fill(x + 22, y + 6, 10, 8, (220, 180, 120))
        sh.fill(x + 8, y + 28, 20, 3, (220, 180, 120))
    elif kind == "ballot":
        sh.fill(x + 9, y + 7, 18, 22, PAPER)
        sh.fill(x + 12, y + 11, 12, 2, INK)
        sh.fill(x + 12, y + 16, 12, 2, INK)
        sh.fill(x + 12, y + 21, 8, 2, INK)
        sh.seg(x + 21, y + 22, x + 25, y + 27, RED, 2)
        sh.seg(x + 25, y + 27, x + 31, y + 18, RED, 2)


# ---------------------------------------------------------------- map
MAP_SHAPES = [  # (cx, cy, rx, ry) in map-box coordinates
    (66, 52, 50, 30),    # North America
    (88, 142, 26, 40),   # South America
    (164, 50, 18, 15),   # Europe
    (168, 112, 26, 38),  # Africa
    (228, 58, 50, 34),   # Asia
    (258, 156, 15, 10),  # Oceania
]
MAP_DOTS = [  # (num, x, y)
    (1, 232, 88), (2, 198, 36), (3, 262, 66), (4, 56, 62),
    (5, 42, 76), (6, 170, 50), (7, 282, 128), (8, 280, 154),
    (9, 148, 30),
]


def draw_map(sh, x, y, w, h):
    sh.fill(x, y, w, h, CREAM)
    for (cx, cy, rx, ry) in MAP_SHAPES:
        for gy in range(y + 8, y + h - 8, 7):
            for gx in range(x + 8, x + w - 8, 7):
                dx = (gx + 3 - (x + cx)) / rx
                dy = (gy + 3 - (y + cy)) / ry
                if dx * dx + dy * dy <= 1.0:
                    sh.spot(gx + 3, gy + 3, 2, (108, 128, 108))
    for (n, dx, dy) in MAP_DOTS:
        sh.spot(x + dx, y + dy, 8, RED)
        sh.spot(x + dx, y + dy, 8, WHITE, fill=False)
        ink_text(sh, x + dx - 2, y + dy - 3, str(n), WHITE, scale=1, bold=True)

# ---------------------------------------------------------------- fit checks
def check_fits():
    assert N_STORIES == 46, N_STORIES
    assert len(BRIEFS) == 34
    for hd in HEADLINES:
        assert len(fit_words(hd["title"], 312, scale=2, spacing=1)) <= 2, hd["title"]
        assert len(fit_words(hd["body"], 312, scale=1, spacing=1)) <= 3, hd["body"]
        assert str_w(hd["tag"], 1, 1) <= 312
    for s in SECONDARY:
        assert len(fit_words(s["title"], 268, scale=1, spacing=1)) <= 2, s["title"]
        assert len(fit_words(s["body"], 268, scale=1, spacing=1)) <= 3, s["body"]
        assert str_w(s["tag"], 1, 1) <= 268
    for num, cap in NUMBERS:
        assert len(fit_words(cap, 205, scale=1, spacing=1)) <= 2, cap
    for t, txt in TIMELINE:
        assert str_w(txt, 1, 0) <= 205, txt
    for i, b in enumerate(BRIEFS):
        line = "%d. %s" % (13 + i, b)
        assert str_w(line, 1, 0) <= 328, (i, line, str_w(line, 1, 0))


# ---------------------------------------------------------------- build
def build():
    check_fits()
    sh = Sheet(W, H, PAPER)

    # ---- masthead
    sh.fill(0, 0, W, 112, MAST)
    ink_text(sh, 20, 12, "THE WORLD IN ONE DAY", GOLD_LT, scale=1, bold=True)
    right = "%d STORIES \u00b7 %d CONTINENTS \u00b7 ONE PAGE" % (N_STORIES, N_CONTINENTS)
    ink_text(sh, W - 20 - str_w(right, 1, 1), 12, right, GOLD_LT,
             scale=1, bold=True)
    ink_text(sh, 20, 32, "Friday 4 December 2026", WHITE, scale=4, bold=True)
    ink_text(sh, 20, 90,
             "Every story on this page happened, or was first reported, on this day.",
             MAST_LT, scale=1)
    sh.fill(0, 112, W, 3, GOLD)

    # ---- headlines
    cols = [20, 356, 692]
    for hd, cx in zip(HEADLINES, cols):
        art = {"riyadh": art_riyadh, "sarov": art_sarov,
               "court": art_court}[hd["art"]]
        art(sh, cx, 124, 312, 86)
        sh.spot(cx + 7, 221, 8, RED)
        ink_text(sh, cx + 5, 218, "%d" % hd["num"], WHITE, scale=1, bold=True)
        ink_text(sh, cx + 20, 218, hd["tag"], RED, scale=1, bold=True)
        ink_lines(sh, cx, 232, fit_words(hd["title"], 312, scale=2, spacing=1),
                  INK, scale=2, lh=19, bold=True)
        ink_lines(sh, cx, 274, fit_words(hd["body"], 312, scale=1, spacing=1),
                  (62, 60, 54), scale=1, lh=12)
    sh.hbar(20, 318, 984, INK, 2)

    # ---- secondary: 3 cols x 3 rows
    for i, s in enumerate(SECONDARY):
        col, row = i % 3, i // 3
        sx = 20 + col * 336
        sy = 330 + row * 74
        draw_icon(sh, sx, sy + 2, s["icon"])
        tx = sx + 44
        sh.spot(tx + 4, sy + 3, 7, RED)
        ink_text(sh, tx + 2, sy, "%d" % s["num"], WHITE, scale=1, bold=True)
        ink_text(sh, tx + 15, sy, s["tag"], RED, scale=1, bold=True)
        ink_lines(sh, tx, sy + 12,
                  fit_words(s["title"], 268, scale=1, spacing=1),
                  INK, scale=1, lh=11, bold=True)
        ink_lines(sh, tx, sy + 36,
                  fit_words(s["body"], 268, scale=1, spacing=1),
                  (62, 60, 54), scale=1, lh=11)
    sh.hbar(20, 560, 984, INK, 2)

    # ---- by the numbers
    ink_text(sh, 20, 572, "BY THE", RED, scale=1, bold=True)
    ink_text(sh, 20, 584, "NUMBERS", RED, scale=1, bold=True)
    for i, (num, cap) in enumerate(NUMBERS):
        nx = 150 + i * 215
        ink_text(sh, nx, 570, num, MAST, scale=3, bold=True)
        ink_lines(sh, nx, 598, fit_words(cap, 205, scale=1, spacing=1),
                  MUTED, scale=1, lh=11)
    sh.hbar(20, 632, 984, INK, 2)

    # ---- UTC timeline
    ink_text(sh, 20, 644, "THE DAY IN UTC", RED, scale=1, bold=True)
    for i, (t, txt) in enumerate(TIMELINE):
        tx = 150 + i * 215
        ink_text(sh, tx, 644, t, MAST, scale=1, bold=True)
        ink_text(sh, tx, 656, txt, MUTED, scale=1, spacing=0)
    sh.hbar(20, 676, 984, INK, 1)

    # ---- map + briefs
    ink_text(sh, 20, 688, "WHERE THE NEWS HAPPENED", MAST, scale=1, bold=True)
    draw_map(sh, 20, 704, 296, 208)
    ink_text(sh, 20, 920, "Numbered dots mark stories 1\u20139.",
             MUTED, scale=1)
    ink_text(sh, 336, 688,
             "ALSO ON FRIDAY 4 DECEMBER \u2014 %d MORE STORIES" % len(BRIEFS),
             MAST, scale=1, bold=True)
    for i, b in enumerate(BRIEFS):
        col, row = i // 17, i % 17
        bx = 336 + col * 340
        by = 704 + row * 13
        ink_text(sh, bx, by, "%d." % (13 + i), RED, scale=1, bold=True,
                 spacing=0)
        ink_text(sh, bx + str_w("%d. " % (13 + i), 1, 0), by, b, INK,
                 scale=1, spacing=0)
    sh.hbar(20, 940, 984, INK, 2)

    # ---- footer
    ink_text(sh, 20, 950,
             "All stories happened or were first reported on Friday 4 December 2026. "
             "Disputed claims are attributed.",
             INK, scale=1)
    ink_text(sh, 20, 964,
             "Sources: Reuters, AP, Al Jazeera, BBC, CNN, FT, UN, Euronews, Just Security, UBS. "
             "Original drawings.",
             MUTED, scale=1)
    return sh


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out, exist_ok=True)
    sh = build()
    save_png(os.path.join(out, "entry.png"), W, H, sh.px)


if __name__ == "__main__":
    main()
