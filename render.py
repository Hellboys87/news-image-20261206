#!/usr/bin/env python3
"""Render entry.png for news-image-20261206: a broadsheet front page
summing up Sunday, 6 December 2026. Six panels, one story each."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (250, 246, 235)
INK = (18, 18, 18)
RED = (158, 24, 24)
BLUE = (24, 52, 96)
GOLD = (176, 128, 20)
GREY = (90, 86, 78)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def center_text(draw, y, text, fnt, fill, x0=0, x1=W):
    w_ = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w_) / 2, y), text, font=fnt, fill=fill)

# ---- frame ----
d.rectangle([14, 14, W - 15, H - 15], outline=INK, width=3)
d.rectangle([22, 22, W - 23, H - 23], outline=INK, width=1)

# ---- masthead ----
center_text(d, 34, "THE WORLD IN ONE DAY", font(SERIF_B, 58), INK)
center_text(d, 104, "SUNDAY, 6 DECEMBER 2026", font(SANS_B, 30), RED)
d.line([60, 148, W - 60, 148], fill=INK, width=3)
center_text(d, 156, "Six stories that defined the day  \u00b7  From Fort Hood to Abu Dhabi",
            font(SERIF, 20), GREY)

# ---- panels: 2 cols x 3 rows ----
panels = [
    ("UNITED STATES", RED,
     "FIRST MILITARY",
     "EXECUTION SINCE 1961",
     "Former Army Maj. Nidal Hasan executed by firing squad at Fort Hood, Texas.",
     "flag"),
    ("PAKISTAN", BLUE,
     "MINE ATTACK KILLS",
     "8 HOSTAGES",
     "Militants hit Barrick's Reko Diq copper-gold mine. All 7 gunmen killed.",
     "mine"),
    ("CHINA", RED,
     "26 KILLED IN",
     "TUNNEL FIRE",
     "A truck blaze in a Fujian expressway tunnel kills 26 people.",
     "tunnel"),
    ("MIDDLE EAST", BLUE,
     "GULF TENSIONS",
     "FLARE",
     "Saudi-led coalition strikes as Houthis threaten Riyadh. U.S. F-16 down near Hormuz; pilot rescued.",
     "jet"),
    ("MARKETS & TECH", GOLD,
     "BITCOIN BELOW",
     "$41,000",
     "Halved in a month on AI and quantum encryption fears. OpenAI and Anthropic warn on web cryptography.",
     "coin"),
    ("SPORT", BLUE,
     "HADJAR'S MAIDEN",
     "F1 POLE",
     "Isack Hadjar takes his first pole at the Abu Dhabi Grand Prix. Brentford hold Man City 1-1.",
     "flag2"),
]

PW, PH = 474, 248
GX, GY = 28, 192
COL_GAP, ROW_GAP = 12, 12

def draw_icon(draw, kind, cx, cy):
    """Simple pictogram, ~70px tall, centred at (cx, cy)."""
    if kind == "flag":  # US flag
        x0, y0 = cx - 55, cy - 30
        for i in range(7):
            col = RED if i % 2 == 0 else PAPER
            draw.rectangle([x0, y0 + i * 9, x0 + 110, y0 + i * 9 + 9], fill=col)
        draw.rectangle([x0, y0, x0 + 48, y0 + 36], fill=BLUE)
        for r in range(3):
            for c in range(4):
                draw.ellipse([x0 + 6 + c * 11, y0 + 5 + r * 11,
                              x0 + 12 + c * 11, y0 + 11 + r * 11], fill=(255, 255, 255))
        draw.line([x0, y0, x0, y0 + 72], fill=INK, width=3)
    elif kind == "mine":  # mountain + shaft
        draw.polygon([(cx - 55, cy + 30), (cx, cy - 32), (cx + 55, cy + 30)],
                     fill=(120, 96, 64))
        draw.polygon([(cx - 22, cy + 30), (cx, cy - 4), (cx + 22, cy + 30)],
                     fill=(250, 246, 235))
        draw.rectangle([cx - 14, cy + 6, cx + 14, cy + 30], fill=(40, 40, 40))
        draw.ellipse([cx - 5, cy + 12, cx + 5, cy + 22], fill=(240, 200, 60))
    elif kind == "tunnel":  # tunnel arch + flames
        draw.rectangle([cx - 55, cy - 30, cx + 55, cy + 32], fill=(70, 70, 78))
        draw.pieslice([cx - 42, cy - 26, cx + 42, cy + 58], 180, 360, fill=(30, 30, 36))
        draw.polygon([(cx - 14, cy + 30), (cx - 4, cy - 6), (cx + 4, cy + 6),
                      (cx + 14, cy - 10), (cx + 8, cy + 30)], fill=(230, 120, 20))
        draw.polygon([(cx - 7, cy + 30), (cx, cy + 8), (cx + 7, cy + 30)],
                     fill=(250, 210, 60))
    elif kind == "jet":  # fighter jet silhouette
        draw.polygon([(cx - 58, cy + 6), (cx - 30, cy - 4), (cx + 20, cy - 10),
                      (cx + 58, cy - 2), (cx + 20, cy + 4), (cx - 10, cy + 8),
                      (cx - 30, cy + 16), (cx - 44, cy + 14)], fill=(60, 70, 90))
        draw.polygon([(cx - 6, cy - 8), (cx + 8, cy - 26), (cx + 16, cy - 8)],
                     fill=(60, 70, 90))
        draw.polygon([(cx - 52, cy + 2), (cx - 62, cy - 14), (cx - 44, cy - 2)],
                     fill=(60, 70, 90))
        draw.ellipse([cx + 30, cy - 8, cx + 44, cy + 0], fill=(140, 200, 230))
    elif kind == "coin":  # bitcoin coin
        draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], fill=(240, 170, 30))
        draw.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=(150, 100, 10), width=3)
        draw.text((cx - 13, cy - 22), "B", font=font(SANS_B, 44), fill=(255, 255, 255))
        # small red down-arrow at the coin's lower right
        draw.polygon([(cx + 30, cy + 26), (cx + 44, cy + 26), (cx + 37, cy + 40)],
                     fill=RED)
    elif kind == "flag2":  # checkered flag
        for r in range(4):
            for c in range(6):
                col = INK if (r + c) % 2 == 0 else (255, 255, 255)
                draw.rectangle([cx - 48 + c * 16, cy - 28 + r * 14,
                                cx - 32 + c * 16, cy - 14 + r * 14], fill=col)
        draw.rectangle([cx - 48, cy - 28, cx + 48, cy + 28], outline=INK, width=2)
        draw.line([cx - 48, cy - 28, cx - 48, cy + 44], fill=INK, width=3)

for i, (kicker, color, h1, h2, body, icon) in enumerate(panels):
    col, row = i % 2, i // 2
    x0 = GX + col * (PW + COL_GAP)
    y0 = GY + row * (PH + ROW_GAP)
    x1, y1 = x0 + PW, y0 + PH
    d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
    # kicker bar
    d.rectangle([x0, y0, x1, y0 + 30], fill=color)
    center_text(d, y0 + 4, kicker, font(SANS_B, 17), (255, 255, 255), x0, x1)
    # icon left, headline right (headline wrapped to fit the panel)
    ix = x0 + 78
    iy = y0 + 78
    draw_icon(d, icon, ix, iy)
    hx = x0 + 165
    hlines = wrap(d, h1 + " " + h2, font(SANS_B, 21), PW - 165 - 14)
    hy = y0 + 48
    for hl in hlines[:3]:
        d.text((hx, hy), hl, font=font(SANS_B, 21), fill=INK)
        hy += 27
    # body text
    lines = wrap(d, body, font(SANS, 17), PW - 28)
    ly = y0 + 128
    for ln in lines[:4]:
        d.text((x0 + 14, ly), ln, font=font(SANS, 17), fill=(40, 38, 34))
        ly += 24
    # divider between icon zone and body
    d.line([x0 + 14, y0 + 122, x1 - 14, y0 + 122], fill=(200, 194, 182), width=1)

# footer
d.line([60, H - 52, W - 60, H - 52], fill=INK, width=2)
center_text(d, H - 44, "All events first reported 5\u20136 December 2026  \u00b7  Sources: Reuters, BBC, CNN, Japan Today",
            font(SERIF, 16), GREY)

img.save("/home/hatch/workspace/makefun/news-image-20261206-entry/entry.png",
         optimize=True)
print("saved")
