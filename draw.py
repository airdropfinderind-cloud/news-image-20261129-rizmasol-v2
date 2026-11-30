#!/usr/bin/env python3
"""draw.py — v2 builder for news-image-20261129 (@rizmasol).

Fresh design for v2 (36 stories, Spain hero). Draws entry.png, 1024x1024,
all-English text, flat code-drawn art with Pillow + DejaVu fonts.
Run:  python3 draw.py            (writes entry.png next to this file)
Story data lives in STORIES below; counts for the masthead chips are
computed from that data, never typed by hand.
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
PAPER = (255, 255, 255)
INK = (26, 26, 26)
NAVY = (22, 50, 79)
NAVY2 = (35, 80, 130)
RED = (176, 30, 30)
GREEN = (30, 122, 52)
BLUE = (29, 78, 137)
AMBER = (183, 121, 31)
SKY = (214, 230, 242)
LAND = (140, 165, 190)
LAND2 = (100, 130, 160)
GREY = (110, 110, 110)
LIGHT = (238, 242, 246)
GOLD = (212, 160, 40)
PP_BLUE = (0, 102, 179)
PSOE_RED = (200, 40, 40)
VOX_GREEN = (96, 160, 60)
UPN_NAVY = (40, 60, 110)
OTH_GREY = (150, 150, 150)

REGION_COLORS = {
    "EUROPE": (22, 50, 79),
    "MIDDLE EAST": (176, 30, 30),
    "ASIA": (29, 78, 137),
    "N. AMERICA": (30, 122, 52),
    "AFRICA": (183, 121, 31),
    "S. AMERICA": (120, 60, 140),
    "OCEANIA": (0, 130, 130),
}


def serif(size, bold=True):
    name = "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


def sans(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"{FONT_DIR}/{name}", size)


# ---------------------------------------------------------------- stories
# kind: hero | lead | medium | index.  lon/lat only used for the 10 pictured pins.
STORIES = [
    # hero
    dict(kind="hero", num="H1", title="Spain Turns Right: PP Wins, Vox Kingmaker",
         city="MADRID", lon=-3.70, lat=40.42, field="Elections", region="EUROPE",
         time="21:00", source="Le Monde / Reuters", badge="CONFIRMED",
         deck="PP 132 seats, Vox 52, PSOE 116. Right bloc 186 of 350, past the 176 majority.",
         why="Far right enters national government for the first time since 1975."),
    # leads
    dict(kind="lead", num="L1", title="US Downs Mine-Laying Drone in Hormuz",
         city="HORMUZ STRAIT", lon=56.25, lat=26.20, field="Conflict", region="MIDDLE EAST",
         time="12:00", source="CENTCOM / Reuters", badge="CONFIRMED",
         deck="US aircraft destroys an IRGC sea drone before it can lay mines; routes stay clear. "
              "IRGC claims 3 tankers hit - not confirmed."),
    dict(kind="lead", num="L2", title="Kyiv Warns of Big Russian Grid Attack",
         city="KYIV", lon=29, lat=50, field="Conflict", region="EUROPE",
         time="09:00", source="AP", badge="CONFIRMED",
         deck="Zelenskyy says Moscow readies a major strike on the energy grid; 10 killed. "
              "Millions face a winter with no heat or light."),
    dict(kind="lead", num="L3", title="China's Shenzhou-23 Heads Home",
         city="BEIJING", lon=116.40, lat=39.90, field="Space", region="ASIA",
         time="15:42", source="Reuters", badge="CONFIRMED",
         deck="Three astronauts, incl. the first Pakistani in orbit, leave Tiangong station "
              "after five days in space."),
    # medium
    dict(kind="medium", num="1", title="Pakistan Sends Troops to Saudi Arabia",
         city="RIYADH", lon=46.68, lat=24.71, field="Conflict", region="MIDDLE EAST",
         time="11:26", source="Reuters", badge="CONFIRMED",
         deck="Troops leave after Houthi missile attacks."),
    dict(kind="medium", num="2", title="Duterte to Face ICC Trial Monday",
         city="THE HAGUE", lon=6, lat=52.5, field="Justice", region="EUROPE",
         time="08:00", source="Reuters", badge="CONFIRMED",
         deck="Ex-president, 81, faces ICC trial."),
    dict(kind="medium", num="3", title="Uganda Begins First mRNA Ebola Trial",
         city="KAMPALA", lon=32.58, lat=0.35, field="Health", region="AFRICA",
         time="10:00", source="Al Jazeera", badge="CONFIRMED",
         deck="First African mRNA trial vs Bundibugyo Ebola."),
    dict(kind="medium", num="4", title="El Nino Floods Kill 34 in Ecuador",
         city="QUITO", lon=-78.52, lat=-0.22, field="Disaster", region="S. AMERICA",
         time="14:00", source="Al Jazeera", badge="CONFIRMED",
         deck="El Nino rains flood coastal cities."),
    dict(kind="medium", num="5", title="France Win Rugby Title 40-34",
         city="TWICKENHAM", lon=-4, lat=51, field="Sport", region="EUROPE",
         time="18:00", source="Reuters", badge="CONFIRMED",
         deck="Last-play try beats South Africa in final."),
    dict(kind="medium", num="6", title="Tirana Protests Turn Violent Again",
         city="TIRANA", lon=21, lat=42.5, field="Protest", region="EUROPE",
         time="15:00", source="Reuters", badge="CONFIRMED",
         deck="12 hurt as students demand PM Rama resign."),
    # index: (number, city, phrase) — phrase is the whole story in one line
    dict(kind="index", num="07", city="TAIPEI", phrase="DPP doubles local wins",
         field="Elections", region="ASIA", time="01:00", source="Al Jazeera", badge="CONFIRMED"),
    dict(kind="index", num="08", city="LOS ANGELES", phrase="Quake rattles city",
         field="Disaster", region="N. AMERICA", time="02:00", source="Reuters", badge="REPORTED"),
    dict(kind="index", num="09", city="MELBOURNE", phrase="Coalition wins state",
         field="Elections", region="OCEANIA", time="03:00", source="ABC", badge="CONFIRMED"),
    dict(kind="index", num="10", city="BOLOGNA", phrase="Italy into Davis final",
         field="Sport", region="EUROPE", time="04:00", source="AP", badge="CONFIRMED"),
    dict(kind="index", num="11", city="ASADABAD", phrase="School blast kills 10",
         field="Conflict", region="ASIA", time="05:00", source="Reuters", badge="CONFIRMED"),
    dict(kind="index", num="12", city="JERUSALEM", phrase="Unity talks begin",
         field="Politics", region="MIDDLE EAST", time="06:00", source="Reuters", badge="REPORTED"),
    dict(kind="index", num="13", city="MEXICO CITY", phrase="US hotline angers",
         field="Diplomacy", region="N. AMERICA", time="07:00", source="CBS / AFP", badge="CONFIRMED"),
    dict(kind="index", num="14", city="WASHINGTON", phrase="USAF cloud hacked",
         field="Cyber", region="N. AMERICA", time="08:00", source="Reuters", badge="REPORTED"),
    dict(kind="index", num="15", city="KOHLU", phrase="Gunmen kill 11 miners",
         field="Conflict", region="ASIA", time="09:30", source="Reuters / AP", badge="CONFIRMED"),
    dict(kind="index", num="16", city="HERAKLION", phrase="190 rescued off Crete",
         field="Migration", region="EUROPE", time="10:00", source="Reuters", badge="CONFIRMED"),
    dict(kind="index", num="17", city="SHARIATPUR", phrase="Hasina clashes kill 2",
         field="Protest", region="ASIA", time="11:00", source="AP", badge="CONFIRMED"),
    dict(kind="index", num="18", city="ILOCOS NORTE", phrase="Philippines challenges China",
         field="Diplomacy", region="ASIA", time="12:30", source="Reuters", badge="CONFIRMED"),
    dict(kind="index", num="19", city="HAWTHORNE", phrase="SpaceX denies Starlink claim",
         field="Technology", region="N. AMERICA", time="13:00", source="Reuters", badge="REPORTED"),
    dict(kind="index", num="20", city="JEDDAH", phrase="Houthis claim port hit",
         field="Conflict", region="MIDDLE EAST", time="14:00", source="Xinhua", badge="CLAIM"),
    dict(kind="index", num="21", city="BENI", phrase="Ebola deaths hit 6,025",
         field="Health", region="AFRICA", time="15:00", source="AP / AFP", badge="CONFIRMED"),
    dict(kind="index", num="22", city="BEIJING", phrase="China vows reunification",
         field="Diplomacy", region="ASIA", time="16:00", source="Al Jazeera", badge="CONFIRMED"),
    dict(kind="index", num="23", city="MOSCOW", phrase="Kremlin blames Europe for peace stall",
         field="Diplomacy", region="EUROPE", time="17:00", source="Reuters", badge="REPORTED"),
    dict(kind="index", num="24", city="LIVERPOOL", phrase="Everton hold Liverpool 1-1",
         field="Sport", region="EUROPE", time="12:00", source="AFP", badge="CONFIRMED"),
    dict(kind="index", num="25", city="KYIV", phrase="Zelenskyy chases interceptors",
         field="Conflict", region="EUROPE", time="14:24", source="Ukrinform", badge="CONFIRMED"),
    dict(kind="index", num="26", city="TWICKENHAM", phrase="Argentina beat Scotland 34-26",
         field="Sport", region="EUROPE", time="13:10", source="Reuters", badge="CONFIRMED"),
    dict(kind="index", num="27", city="HULL", phrase="Hull stun Palace 3-2",
         field="Sport", region="EUROPE", time="14:05", source="AFP", badge="CONFIRMED"),
    dict(kind="index", num="28", city="SUNDERLAND", phrase="Spurs win 2-0",
         field="Sport", region="EUROPE", time="14:05", source="AFP", badge="CONFIRMED"),
    dict(kind="index", num="29", city="BRIGHTON", phrase="Newcastle win 1-0",
         field="Sport", region="EUROPE", time="14:05", source="AFP", badge="CONFIRMED"),
    dict(kind="index", num="30", city="RAS ISA", phrase="Coalition strikes Houthi port",
         field="Conflict", region="MIDDLE EAST", time="16:00", source="Reuters", badge="CONFIRMED"),
    dict(kind="index", num="31", city="LONDON", phrase="Arsenal 2-2 City in title clash",
         field="Sport", region="EUROPE", time="18:15", source="AP", badge="CONFIRMED"),
    dict(kind="index", num="32", city="MADRID", phrase="Sanchez concedes defeat",
         field="Elections", region="EUROPE", time="22:00", source="Al Jazeera", badge="CONFIRMED"),
]

NUMBERS = [
    ("186", "SEATS, RIGHT BLOC IN SPAIN"),
    ("52", "VOX SEATS, UP 19 FROM 2023"),
    ("40-34", "FRANCE WIN RUGBY FINAL"),
    ("6,025", "CONGO EBOLA DEATHS"),
    ("190", "RESCUED OFF CRETE SUNDAY"),
    ("11", "MINERS KILLED IN KOHLU"),
]

TIMELINE = [
    ("07:00", "Spain polls open"),
    ("09:00", "Kyiv warning"),
    ("12:00", "Hormuz drone down"),
    ("15:42", "Shenzhou undocks"),
    ("18:00", "France lift trophy"),
    ("21:00", "Spain results night"),
]

SPAIN_BARS = [
    ("PP", 132, "32.5%", PP_BLUE),
    ("PSOE", 116, "28.9%", PSOE_RED),
    ("VOX", 52, "16.1%", VOX_GREEN),
    ("UPN", 2, "0.6%", UPN_NAVY),
    ("OTHERS", 48, "22.0%", OTH_GREY),
]


def wrap(d, text, font, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def ellipsize(d, text, font, max_w):
    """Cut text with an ellipsis so it fits max_w."""
    if d.textlength(text, font=font) <= max_w:
        return text
    while text and d.textlength(text + "…", font=font) > max_w:
        text = text[:-1]
    return text + "…"


def badge_circle(d, x, y, r, label, fill=NAVY):
    d.ellipse([x - r, y - r, x + r, y + r], fill=fill, outline=(255, 255, 255), width=2)
    f = sans(11, bold=True)
    tw = d.textlength(label, font=f)
    d.text((x - tw / 2, y - 7), label, font=f, fill=(255, 255, 255))


def source_line(d, x, y, story, font_size=9):
    f = sans(font_size, bold=True)
    badge_col = {"CONFIRMED": BLUE, "REPORTED": AMBER, "CLAIM": RED,
                 "OFFICIAL": GREEN}.get(story["badge"], BLUE)
    txt = f"{story['badge']} — {story['source']} · {story['time']} UTC"
    d.text((x, y), txt, font=f, fill=badge_col)


# ------------------------------------------------------- world map (own rough outlines)
# Coarse continent outlines in (lon, lat). Written from general geography for
# this drawing only; pins are checked against them by tools/verify_spec.py.
MAP_POLYS = {
    "NORTH AMERICA": [(-168, 66), (-150, 70), (-130, 71), (-110, 73), (-95, 80),
                      (-85, 74), (-70, 62), (-60, 58), (-55, 47), (-65, 44), (-70, 41),
                      (-76, 36), (-81, 31), (-84, 30), (-90, 21), (-97, 26), (-105, 20),
                      (-95, 16), (-86, 13), (-83, 9), (-90, 14), (-97, 16), (-105, 20),
                      (-110, 24), (-117, 33), (-124, 40), (-125, 49), (-135, 58),
                      (-155, 58), (-165, 60)],
    "SOUTH AMERICA": [(-79, 9), (-75, 5), (-70, 0), (-60, 0), (-52, 4), (-50, -2),
                      (-44, -3), (-35, -8), (-39, -15), (-41, -23), (-49, -28),
                      (-58, -34), (-62, -41), (-68, -50), (-71, -54), (-74, -44),
                      (-73, -33), (-71, -20), (-77, -12), (-81, -6), (-80, 1)],
    "EUROPE": [(-9, 37), (-9, 43), (-2, 44), (-1, 46), (-4, 48), (0, 50), (2, 51),
               (5, 53), (8, 55), (8, 57), (11, 59), (18, 56), (21, 55), (24, 58),
               (28, 60), (30, 62), (28, 65), (24, 69), (19, 70), (15, 68), (12, 65),
               (10, 62), (5, 60), (5, 58), (8, 57), (10, 54), (14, 54), (19, 54),
               (23, 54), (28, 54), (30, 50), (28, 46), (30, 44), (28, 41), (23, 40),
               (19, 42), (15, 44), (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-6, 36)],
    "UK": [(-5, 50), (-3, 53), (-5, 55), (-3, 58), (-1, 57), (1, 53), (1, 51), (-2, 50)],
    "IRELAND": [(-10, 51.5), (-8, 51.5), (-6, 52), (-6, 54), (-8, 55), (-10, 54), (-10, 52)],
    "AFRICA": [(-17, 15), (-16, 20), (-10, 29), (-6, 33), (0, 36), (10, 37), (11, 34),
               (20, 32), (25, 32), (32, 31), (34, 28), (37, 22), (39, 18), (43, 12),
               (48, 11), (51, 11), (48, 2), (42, -5), (40, -12), (36, -18), (33, -26),
               (28, -33), (20, -35), (17, -32), (15, -27), (13, -18), (12, -10),
               (13, -5), (9, 4), (4, 6), (-8, 5), (-13, 8), (-17, 12)],
    "ASIA": [(26, 36), (30, 36), (36, 36), (36, 42), (42, 42), (48, 40), (50, 44),
             (54, 46), (60, 46), (66, 44), (70, 45), (72, 50), (78, 52), (85, 55),
             (95, 58), (105, 62), (115, 68), (125, 71), (135, 72), (150, 70),
             (162, 69), (170, 66), (173, 64), (162, 60), (158, 56), (150, 59),
             (142, 52), (142, 45), (135, 43), (130, 42), (127, 40), (122, 38),
             (120, 32), (122, 28), (118, 25), (110, 20), (108, 12), (105, 9),
             (103, 5), (101, 2), (100, 6), (98, 10), (95, 16), (92, 21), (88, 22),
             (84, 19), (80, 15), (77, 8), (74, 10), (72, 20), (68, 22), (62, 25),
             (58, 25), (57, 20), (55, 17), (51, 15), (48, 14), (44, 13), (43, 15),
             (42, 18), (40, 21), (39, 25), (37, 28), (36, 29), (35, 31), (34, 31),
             (32, 31), (30, 31), (28, 36)],
    "TAIWAN": [(120, 22), (121, 22), (122, 25), (121, 25), (120, 23)],
    "JAPAN": [(130, 31), (132, 33), (135, 34), (138, 35), (140, 37), (141, 40),
              (142, 43), (144, 44), (142, 42), (140, 39), (137, 36), (133, 34), (130, 32)],
    "AUSTRALIA": [(113, -22), (114, -30), (115, -33), (120, -34), (125, -32),
                  (130, -32), (135, -35), (140, -38), (146, -39), (150, -37),
                  (153, -27), (152, -24), (146, -19), (142, -11), (137, -12),
                  (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
                  (118, -20), (114, -22)],
}


# ------------------------------------------------------- flat scene art
def art_parliament(d, x, y, w, h):
    """Spain hero art: sky, parliament building, ballot box, Spanish flag."""
    d.rectangle([x, y, x + w, y + h], fill=(200, 222, 240))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 150, 120))
    # flag stripes on a pole
    d.rectangle([x + w - 78, y + 14, x + w - 74, y + 78], fill=INK)
    d.rectangle([x + w - 74, y + 14, x + w - 20, y + 26], fill=RED)
    d.rectangle([x + w - 74, y + 26, x + w - 20, y + 38], fill=(255, 200, 40))
    d.rectangle([x + w - 74, y + 38, x + w - 20, y + 50], fill=RED)
    # parliament: base + columns + pediment + dome
    bx, by, bw, bh = x + 14, y + 62, w - 110, h - 62
    d.polygon([(bx, by + 34), (bx + bw / 2, by), (bx + bw, by + 34)], fill=NAVY)
    d.rectangle([bx, by + 34, bx + bw, by + bh], fill=(240, 236, 224))
    for i in range(5):
        cx = bx + 12 + i * (bw - 24) / 4
        d.rectangle([cx - 6, by + 44, cx + 6, by + bh - 8], fill=NAVY)
    d.rectangle([bx, by + bh - 8, bx + bw, by + bh], fill=NAVY)
    d.ellipse([bx + bw / 2 - 16, by - 6, bx + bw / 2 + 16, by + 26], fill=GOLD)
    # ballot box with a tick
    qx, qy = x + 22, y + h - 58
    d.rectangle([qx, qy, qx + 52, qy + 34], fill=(255, 255, 255), outline=NAVY, width=2)
    d.rectangle([qx + 8, qy - 8, qx + 44, qy], fill=NAVY)
    d.line([qx + 12, qy + 18, qx + 22, qy + 28, qx + 42, qy + 6], fill=GREEN, width=4)


def art_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 220, 240))
    d.ellipse([x + w - 34, y + 4, x + w - 10, y + 20], fill=(255, 210, 80))
    sea = y + int(h * 0.62)
    d.rectangle([x, sea, x + w, y + h], fill=(40, 110, 170))
    d.rectangle([x + 8, sea - 14, x + w - 8, sea], fill=(30, 30, 30))
    d.rectangle([x + 8, sea - 18, x + w - 8, sea - 14], fill=RED)
    for i, c in enumerate([(255, 200, 40), (220, 80, 40), (40, 140, 90)]):
        cx = x + 16 + i * 22
        d.rectangle([cx, y + 6, cx + 18, sea - 20], fill=c)
    # spiky mine
    mx, my, r = x + w - 26, y + h - 12, 7
    for a in range(0, 360, 45):
        import math
        x2 = mx + int(12 * math.cos(math.radians(a)))
        y2 = my + int(12 * math.sin(math.radians(a)))
        d.line([mx, my, x2, y2], fill=INK, width=2)
    d.ellipse([mx - r, my - r, mx + r, my + r], fill=INK)


def art_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 218, 238))
    d.rectangle([x, y + h - 10, x + w, y + h], fill=(140, 150, 160))
    # church with golden domes
    top = y + int(h * 0.42)
    d.rectangle([x + 12, top + 8, x + w - 12, y + h - 10], fill=(250, 248, 240))
    for cx in (x + 26, x + w // 2, x + w - 26):
        d.ellipse([cx - 9, top - 8, cx + 9, top + 8], fill=GOLD)
        d.line([cx, top - 14, cx, top - 8], fill=INK, width=2)
    d.rectangle([x + w // 2 - 7, top + 14, x + w // 2 + 7, y + h - 10], fill=NAVY)
    # lightning bolt + pylon
    d.polygon([(x + w - 30, y + 4), (x + w - 14, y + 4), (x + w - 22, y + 18),
               (x + w - 10, y + 18), (x + w - 28, y + 38), (x + w - 20, y + 20),
               (x + w - 32, y + 20)], fill=(255, 200, 40))
    d.line([x + 14, y + 6, x + 14, y + 26, x + 6, y + 38, x + 22, y + 38], fill=INK, width=3)


def art_space(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
    for sx, sy in [(10, 6), (30, 14), (55, 4), (75, 16), (20, 24), (62, 26)]:
        d.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
    # parachute + capsule
    top = y + 4
    d.pieslice([x + 12, top, x + w - 12, top + 26], 180, 360, fill=(220, 60, 50))
    d.pieslice([x + 26, top, x + w - 26, top + 26], 180, 360, fill=(255, 255, 255))
    cy = top + 26
    d.line([x + 14, cy - 4, x + w // 2, cy + 8], fill=(255, 255, 255), width=1)
    d.line([x + w - 14, cy - 4, x + w // 2, cy + 8], fill=(255, 255, 255), width=1)
    d.rounded_rectangle([x + w // 2 - 12, cy + 8, x + w // 2 + 12, y + h - 6],
                        radius=6, fill=(230, 140, 50), outline=(255, 255, 255), width=1)
    d.ellipse([x + w // 2 - 4, cy + 12, x + w // 2 + 4, cy + 20], fill=(180, 220, 240))


def art_small(d, x, y, w, h, kind):
    """Small square scene for a medium card."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHT)
    if kind == "troops":
        d.rectangle([x, y + h - 22, x + w, y + h], fill=(120, 140, 110))
        d.rectangle([x + 10, y + 24, x + 44, y + h - 24], fill=(60, 110, 60))
        d.rectangle([x + 44, y + 34, x + 58, y + h - 24], fill=(40, 90, 40))
        d.ellipse([x + 16, y + h - 28, x + 24, y + h - 20], fill=INK)
        d.ellipse([x + 44, y + h - 28, x + 52, y + h - 20], fill=INK)
        d.rectangle([x + 58, y + 8, x + 60, y + 30], fill=INK)
        d.rectangle([x + 60, y + 8, x + w - 6, y + 18], fill=(0, 130, 70))
    elif kind == "court":
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(150, 160, 170))
        d.rectangle([x + 12, y + 26, x + w - 12, y + h - 16], fill=(240, 236, 224))
        d.polygon([(x + 8, y + 26), (x + w // 2, y + 10), (x + w - 8, y + 26)], fill=NAVY)
        d.line([x + w // 2, y + 30, x + w // 2, y + 58], fill=INK, width=2)
        d.line([x + w // 2 - 16, y + 34, x + w // 2 + 16, y + 34], fill=INK, width=2)
        d.ellipse([x + w // 2 - 22, y + 34, x + w // 2 - 10, y + 46], fill=GOLD)
        d.ellipse([x + w // 2 + 10, y + 34, x + w // 2 + 22, y + 46], fill=GOLD)
    elif kind == "vial":
        d.rectangle([x + 18, y + 14, x + 34, y + 52], fill=(200, 230, 255), outline=NAVY, width=2)
        d.rectangle([x + 22, y + 8, x + 30, y + 14], fill=NAVY)
        d.rectangle([x + 18, y + 38, x + 34, y + 52], fill=(40, 140, 200))
        d.line([x + 44, y + 52, x + 62, y + 20], fill=GREY, width=3)
        d.polygon([(x + 62, y + 20), (x + 68, y + 12), (x + 70, y + 18)], fill=RED)
        d.ellipse([x + 52, y + 52, x + 68, y + 68], fill=(220, 80, 80))
    elif kind == "flood":
        d.rectangle([x, y + h - 26, x + w, y + h], fill=(50, 120, 190))
        d.polygon([(x + 12, y + 30), (x + w // 2, y + 12), (x + w - 12, y + 30)], fill=RED)
        d.rectangle([x + 16, y + 30, x + w - 16, y + 56], fill=(250, 240, 220))
        d.rectangle([x + w // 2 - 6, y + 40, x + w // 2 + 6, y + 56], fill=NAVY)
        d.arc([x + 4, y + h - 34, x + 30, y + h - 14], 0, 180, fill=(255, 255, 255), width=2)
        d.arc([x + 34, y + h - 30, x + 60, y + h - 10], 0, 180, fill=(255, 255, 255), width=2)
    elif kind == "rugby":
        d.rectangle([x, y, x + w, y + h], fill=(40, 140, 70))
        d.line([x + 8, y + h // 2, x + w - 8, y + h // 2], fill=(255, 255, 255), width=2)
        d.ellipse([x + 10, y + h // 2 - 4, x + w - 10, y + h // 2 + 4], fill=(255, 255, 255))
        d.line([x + 10, y + 8, x + 10, y + 26], fill=(255, 255, 255), width=3)
        d.line([x + 4, y + 8, x + 16, y + 8], fill=(255, 255, 255), width=3)
        d.ellipse([x + w // 2 - 14, y + h // 2 - 8, x + w // 2 + 14, y + h // 2 + 8],
                  fill=(150, 90, 40), outline=(255, 255, 255), width=2)
        d.line([x + w // 2 - 14, y + h // 2, x + w // 2 + 14, y + h // 2], fill=(255, 255, 255), width=1)
    elif kind == "protest":
        d.rectangle([x, y + h - 18, x + w, y + h], fill=(140, 140, 140))
        d.rectangle([x + 8, y + 34, x + w - 8, y + h - 18], fill=(200, 200, 200))
        for i in range(3):
            d.rectangle([x + 14 + i * 18, y + 40, x + 22 + i * 18, y + h - 18], fill=NAVY)
        d.ellipse([x + 34, y + 6, x + 62, y + 28], fill=(120, 120, 120))
        d.rectangle([x + 10, y + 48, x + 34, y + 62], fill=(255, 255, 255), outline=RED, width=2)
        d.text((x + 13, y + 51), "NO!", font=sans(9, bold=True), fill=RED)


ART = {"hero": art_parliament, "L1": art_tanker, "L2": art_kyiv, "L3": art_space}
MEDIUM_ART = {"1": "troops", "2": "court", "3": "vial", "4": "flood", "5": "rugby", "6": "protest"}


# ------------------------------------------------------- map helpers
def _project(lon, lat, ox, oy, scale):
    return ox + (lon + 180) * scale, oy + (85 - lat) * scale


def _point_in_poly(px, py, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > py) != (y2 > py):
            xin = (x2 - x1) * (py - y1) / (y2 - y1) + x1
            if px < xin:
                inside = not inside
    return inside


def pin_on_land(lon, lat):
    for poly in MAP_POLYS.values():
        if _point_in_poly(lon, lat, poly):
            return True
    return False


def draw_map(d, x, y, w, h):
    """World map: proportional equirectangular, centred in the box."""
    scale = min(w / 360.0, h / 145.0)
    mw, mh = 360 * scale, 145 * scale
    ox, oy = x + (w - mw) / 2, y + (h - mh) / 2
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    for name, poly in MAP_POLYS.items():
        pts = [_project(lon, lat, ox, oy, scale) for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND2)
    return ox, oy, scale


def draw_pin(d, ox, oy, scale, lon, lat, label):
    px, py = _project(lon, lat, ox, oy, scale)
    r = 6
    d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=2)
    f = sans(8, bold=True)
    tw = d.textlength(label, font=f)
    d.text((px - tw / 2, py - 5), label, font=f, fill=(255, 255, 255))
    return px, py


# ------------------------------------------------------- page sections
def draw_header(d, counts, n_fields):
    d.rectangle([0, 0, W, 22], fill=NAVY)
    d.text((12, 4), "THE WORLD ON ONE PAGE", font=serif(13), fill=(255, 255, 255))
    right = (f"{counts['total']} STORIES  •  7 REGIONS  •  {n_fields} FIELDS  •  "
             "ALL FROM SUNDAY 29 NOVEMBER 2026")
    f = sans(9, bold=True)
    d.text((W - 12 - d.textlength(right, font=f), 5), right, font=f, fill=(255, 255, 255))
    # giant date — the biggest text on the page
    fdate = serif(54)
    date = "Sunday 29 November 2026"
    d.text(((W - d.textlength(date, font=fdate)) / 2, 26), date, font=fdate, fill=INK)
    d.text((12, 82), "From Madrid's ballot boxes to a spacecraft coming home.",
           font=serif(13), fill=NAVY)
    stamp = "EDITION: 29 NOV 2026"
    fs = sans(10, bold=True)
    sw = d.textlength(stamp, font=fs) + 18
    d.rounded_rectangle([W - 12 - sw, 80, W - 12, 96], radius=4, fill=NAVY)
    d.text((W - 12 - sw + 9, 83), stamp, font=fs, fill=(255, 255, 255))
    # region chips
    chips = [(r, counts["regions"][r]) for r in
             ["EUROPE", "MIDDLE EAST", "ASIA", "N. AMERICA", "AFRICA", "S. AMERICA", "OCEANIA"]
             if counts["regions"].get(r)]
    cx, cy = 12, 96
    fchip = sans(10, bold=True)
    for name, n in chips:
        label = f"{name} {n}"
        cw = d.textlength(label, font=fchip) + 16
        d.rounded_rectangle([cx, cy, cx + cw, cy + 14], radius=7, fill=REGION_COLORS[name])
        d.text((cx + 8, cy + 2), label, font=fchip, fill=(255, 255, 255))
        cx += cw + 8
    # timeline
    y0 = 114
    d.line([12, y0, W - 12, y0], fill=NAVY, width=2)
    for i, (t, label) in enumerate(TIMELINE):
        tx = 30 + i * 165
        d.ellipse([tx - 4, y0 - 4, tx + 4, y0 + 4], fill=RED, outline=(255, 255, 255), width=1)
        d.text((tx - 14, y0 + 5), t, font=sans(8, bold=True), fill=NAVY)
        d.text((tx + 18, y0 + 5), label, font=sans(8), fill=GREY)


def draw_hero(d, hero):
    x, y, w, h = 12, 132, 1000, 186
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=2)
    ART["hero"](d, x + 2, y + 2, 296, h - 4)
    tx = x + 310
    d.text((tx, y + 8), "MADRID  •  ELECTIONS  •  SPAIN DECIDES", font=sans(10, bold=True), fill=NAVY)
    lines = wrap(d, hero["title"], serif(24), 350)
    yy = y + 26
    for ln in lines[:3]:
        d.text((tx, yy), ln, font=serif(24), fill=INK)
        yy += 28
    for ln in wrap(d, hero["deck"], sans(12), 350):
        d.text((tx, yy), ln, font=sans(12), fill=INK)
        yy += 16
    d.text((tx, yy + 2), hero["why"], font=sans(11, bold=True), fill=RED)
    source_line(d, tx, yy + 20, hero, 9)
    d.text((tx, yy + 36), "Provisional, 99.99% counted. Sanchez concedes after 8 years.",
           font=sans(9), fill=GREY)
    # seat chart (right)
    cx = x + 690
    d.line([cx - 8, y + 10, cx - 8, y + h - 10], fill=GREY, width=1)
    d.text((cx, y + 8), "SEATS IN CONGRESS — 350 TOTAL", font=sans(10, bold=True), fill=NAVY)
    d.text((cx, y + 26), "186", font=serif(30), fill=RED)
    d.text((cx + 78, y + 30), "RIGHT BLOC  •  MAJORITY 176",
           font=sans(10, bold=True), fill=INK)
    d.text((cx + 78, y + 46), "PP + VOX + UPN", font=sans(9), fill=GREY)
    by = y + 68
    for name, seats, share, col in SPAIN_BARS:
        d.text((cx, by), name, font=sans(10, bold=True), fill=INK)
        bw = int(150 * seats / 132)
        d.rectangle([cx + 62, by + 2, cx + 62 + bw, by + 12], fill=col)
        d.text((cx + 62 + bw + 6, by), f"{seats}  {share}", font=sans(10, bold=True), fill=INK)
        by += 22
    d.line([cx + 62 + int(150 * 176 / 350), y + 66, cx + 62 + int(150 * 176 / 350), by - 4],
           fill=RED, width=2)
    d.text((cx + 62 + int(150 * 176 / 350) - 14, by + 2), "176", font=sans(8, bold=True), fill=RED)


def draw_numbers(d):
    x, y, w, h = 12, 318, 1000, 36
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cw = w / len(NUMBERS)
    for i, (num, label) in enumerate(NUMBERS):
        cx = x + i * cw
        fn = serif(19) if len(num) <= 5 else serif(16)
        tw = d.textlength(num, font=fn)
        d.text((cx + (cw - tw) / 2, y + 2), num, font=fn, fill=(255, 255, 255))
        fl = sans(7, bold=True)
        lw = d.textlength(label, font=fl)
        d.text((cx + (cw - lw) / 2, y + 23), label, font=fl, fill=(200, 220, 240))
        if i:
            d.line([cx, y + 5, cx, y + h - 5], fill=(80, 110, 150), width=1)


def draw_leads(d, leads):
    y, h = 354, 170
    for i, s in enumerate(leads):
        x = 12 + i * 340
        w = 320
        ART[s["num"]](d, x, y, w, 62)
        badge_circle(d, x + 14, y + 14, 12, s["num"][1:])
        yy = y + 68
        d.text((x, yy), f"{s['city']}  •  {s['field'].upper()}", font=sans(9, bold=True), fill=NAVY)
        yy += 13
        for ln in wrap(d, s["title"], serif(17), w)[:2]:
            d.text((x, yy), ln, font=serif(17), fill=INK)
            yy += 21
        for ln in wrap(d, s["deck"], sans(11), w)[:2]:
            d.text((x, yy), ln, font=sans(11), fill=INK)
            yy += 14
        source_line(d, x, yy + 2, s, 9)
        d.line([x, y + h - 1, x + w, y + h - 1], fill=GREY, width=1)


def draw_medium(d, mediums):
    y0 = 524
    for r in range(2):
        for c in range(3):
            s = mediums[r * 3 + c]
            x = 12 + c * 340
            y = y0 + r * 85
            w = 320
            art_small(d, x, y, 78, 82, MEDIUM_ART[s["num"]])
            badge_circle(d, x + 12, y + 12, 11, s["num"])
            tx = x + 86
            d.text((tx, y + 2), f"{s['city']}  •  {s['field'].upper()}",
                   font=sans(8, bold=True), fill=NAVY)
            yy = y + 15
            for ln in wrap(d, s["title"], sans(12, bold=True), w - 86)[:2]:
                d.text((tx, yy), ln, font=sans(12, bold=True), fill=INK)
                yy += 15
            deck1 = ellipsize(d, s["deck"], sans(10), w - 86)
            d.text((tx, y + 48), deck1, font=sans(10), fill=INK)
            source_line(d, tx, y + 70, s, 8)


def draw_index_map(d, index, pictured):
    x, y, w, h = 12, 694, 1000, 260
    d.text((x, y), "ALSO ON SUNDAY", font=sans(12, bold=True), fill=NAVY)
    d.text((x + 180, y), f"— {len(index)} more stories", font=sans(11), fill=GREY)
    # index: 2 columns x 13 rows
    col_w, row_h = 275, 18
    fidx = sans(10)
    for i, s in enumerate(index):
        col, row = divmod(i, 13)
        ix = x + col * (col_w + 10)
        iy = y + 24 + row * row_h
        line = f"{s['num']}. {s['city']} — {s['phrase']}"
        line = ellipsize(d, line, fidx, col_w)
        d.text((ix, iy), line, font=fidx, fill=INK)
    # map on the right
    mx, my, mw, mh = 592, y, 420, h
    d.text((mx, my), "WHERE IT HAPPENED", font=sans(12, bold=True), fill=NAVY)
    d.text((mx + 168, my), "— numbered stories", font=sans(11), fill=GREY)
    ox, oy, scale = draw_map(d, mx, my + 22, mw, mh - 22)
    for s in pictured:
        draw_pin(d, ox, oy, scale, s["lon"], s["lat"], s["num"] if s["num"] != "H1" else "H")
    d.text((mx, my + h - 14), "Pins: H = Spain hero, L1-L3 leads, 1-6 medium stories.",
           font=sans(8), fill=GREY)


def draw_footer(d):
    y = 962
    d.line([12, y - 6, W - 12, y - 6], fill=NAVY, width=1)
    d.text((12, y), "HOW SURE — OFFICIAL: an official authority  •  CONFIRMED: 2+ reputable outlets  •  "
                    "REPORTED: 1 reputable outlet  •  CLAIM: one party's claim, not independently confirmed",
           font=sans(9), fill=INK)
    d.text((12, y + 14), "Every story happened or was first reported on Sunday 29 November 2026. "
                         "Sources named on every story. All times are UTC.",
           font=sans(9), fill=INK)
    d.text((12, y + 28), "Original code-drawn art and map. No speculation shown as fact.",
           font=sans(8), fill=GREY)


# ------------------------------------------------------- build
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    hero = next(s for s in STORIES if s["kind"] == "hero")
    leads = [s for s in STORIES if s["kind"] == "lead"]
    mediums = [s for s in STORIES if s["kind"] == "medium"]
    index = [s for s in STORIES if s["kind"] == "index"]
    pictured = [hero] + leads + mediums
    regions = {}
    for s in STORIES:
        regions[s["region"]] = regions.get(s["region"], 0) + 1
    fields = sorted({s["field"] for s in STORIES})
    counts = {"total": len(STORIES), "regions": regions}
    draw_header(d, counts, len(fields))
    draw_hero(d, hero)
    draw_numbers(d)
    draw_leads(d, leads)
    draw_medium(d, mediums)
    draw_index_map(d, index, pictured)
    draw_footer(d)
    img.save(OUT, optimize=True)
    size = OUT.stat().st_size
    print(f"stories={len(STORIES)} hero=1 leads={len(leads)} medium={len(mediums)} index={len(index)}")
    print(f"regions={regions} fields={len(fields)} {fields}")
    print(f"pins_on_land={[pin_on_land(s['lon'], s['lat']) for s in pictured]}")
    print(f"saved {OUT} {size} bytes")
    if size > 1_048_576:
        print("FAIL: over 1 MiB")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
