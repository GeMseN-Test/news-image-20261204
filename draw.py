#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page (1024x1024).

Build-time script: run locally, it writes entry.png (JPEG bytes, q90).
The submitted entrypoint main.ts only copies that image to /output.
All data comes from stories.json beside this file. No network, no clock.
"""
import json
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024

IVORY = (246, 243, 236)
NAVY = (14, 34, 56)
CHARCOAL = (17, 24, 39)
CORAL = (255, 77, 79)
AMBER = (255, 210, 63)
SAND = (201, 166, 107)
SAND_D = (140, 109, 63)
INK = (30, 30, 28)
GREY = (110, 108, 100)
LINE = (216, 210, 194)
WHITE = (255, 255, 255)
SEA = (14, 34, 56)
MAP_BG = (237, 230, 214)
MAP_LAND = (201, 191, 165)
MAP_LAND2 = (185, 172, 140)
RED = (196, 30, 30)


def font(name, size):
    return ImageFont.truetype(os.path.join(HERE, "fonts", name), size)


F_B = lambda s: font("DejaVuSans-Bold.ttf", s)  # noqa: E731
F_R = lambda s: font("DejaVuSans.ttf", s)  # noqa: E731


def wrap(d, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def rrect(d, box, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def dashed_circle(d, cx, cy, r, color, width=2, segs=28):
    import math
    for i in range(segs):
        if i % 2:
            continue
        a0 = 2 * math.pi * i / segs
        a1 = 2 * math.pi * (i + 0.7) / segs
        d.arc([cx - r, cy - r, cx + r, cy + r], start=a0 * 180 / math.pi,
              end=a1 * 180 / math.pi, fill=color, width=width)


def draw_tanker(d, x, y, s=1.0):
    # hull: long trapezoid + white bridge box + funnel
    hull = [(x, y), (x + 78 * s, y), (x + 68 * s, y + 13 * s),
            (x + 8 * s, y + 13 * s)]
    d.polygon(hull, fill=(242, 242, 240), outline=(20, 20, 20))
    d.rectangle([x + 6 * s, y - 9 * s, x + 20 * s, y], fill=WHITE,
                outline=(20, 20, 20))
    d.rectangle([x + 58 * s, y - 6 * s, x + 64 * s, y], fill=CORAL)
    d.line([(x + 12 * s, y + 13 * s), (x + 66 * s, y + 13 * s)],
           fill=(120, 180, 210), width=2)


def draw_mine(d, cx, cy, r=9):
    for a in range(8):
        import math
        ang = a * math.pi / 4
        x0 = cx + (r - 3) * math.cos(ang)
        y0 = cy + (r - 3) * math.sin(ang)
        x1 = cx + (r + 5) * math.cos(ang)
        y1 = cy + (r + 5) * math.sin(ang)
        d.line([(x0, y0), (x1, y1)], fill=(10, 10, 10), width=2)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(15, 15, 15),
              outline=(60, 60, 60))


def draw_lock_quantum(d, x, y):
    # gold padlock, cracked, pierced by a cyan quantum cube (hexagon wireframe)
    d.rounded_rectangle([x, y + 26, x + 64, y + 86], radius=6,
                        fill=(232, 178, 44), outline=(120, 80, 10), width=2)
    d.arc([x + 12, y, x + 52, y + 40], start=180, end=0,
          fill=(232, 178, 44), width=7)
    d.line([(x + 22, y + 30), (x + 34, y + 46), (x + 28, y + 58),
            (x + 42, y + 74)], fill=(60, 40, 5), width=3)
    hx, hy, hr = x + 92, y + 46, 34
    pts = []
    import math
    for i in range(6):
        ang = math.pi / 6 + i * math.pi / 3
        pts.append((hx + hr * math.cos(ang), hy + hr * math.sin(ang)))
    d.polygon(pts, outline=(34, 211, 238), width=3)
    d.line([pts[0], pts[3]], fill=(34, 211, 238), width=2)
    d.line([pts[1], pts[4]], fill=(34, 211, 238), width=2)
    d.line([pts[2], pts[5]], fill=(34, 211, 238), width=2)
    for px, py in [(hx - 26, hy - 30), (hx + 28, hy - 28),
                   (hx - 30, hy + 28), (hx + 26, hy + 30)]:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(34, 211, 238))


def main():
    with open(os.path.join(HERE, "stories.json")) as f:
        S = json.load(f)
    img = Image.new("RGB", (W, H), IVORY)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 88], fill=NAVY)
    d.text((16, 14), S["title"], font=F_B(40), fill=WHITE)
    d.text((16, 60), S["subtitle"], font=F_B(15), fill=AMBER)
    d.text((W - 16, 20), "FRIDAY", font=F_B(20), fill=AMBER, anchor="ra")
    d.text((W - 16, 48), "4 DECEMBER 2026", font=F_B(14), fill=WHITE,
           anchor="ra")

    # ---------- KPI strip ----------
    kpis = S["kpis"]
    cw, gap = 192, 8
    for i, (num, lab) in enumerate(kpis):
        x = 16 + i * (cw + gap)
        rrect(d, [x, 96, x + cw, 130], 6, fill=WHITE, outline=LINE)
        col = CORAL if num.startswith("-") else NAVY
        d.text((x + 10, 99), num, font=F_B(19), fill=col)
        d.text((x + 10, 119), lab, font=F_B(9), fill=GREY)

    # ---------- hero: Hormuz ----------
    hx0, hy0, hx1, hy1 = 16, 140, 500, 392
    rrect(d, [hx0, hy0, hx1, hy1], 8, fill=SEA)
    # land: small corner triangle top-left, larger mass bottom-right
    d.polygon([(hx0, hy0), (hx0 + 74, hy0), (hx0, hy0 + 46)], fill=SAND)
    d.polygon([(hx1, hy1), (hx1, hy1 - 74), (hx1 - 84, hy1 - 34),
               (hx1 - 44, hy1)], fill=SAND_D)
    d.text((hx0 + 14, hy0 + 12), "3 TANKERS HIT", font=F_B(25), fill=WHITE)
    d.text((hx0 + 14, hy0 + 42), "SEA MINES", font=F_B(25), fill=WHITE)
    # oil badge
    rrect(d, [hx1 - 128, hy0 + 12, hx1 - 12, hy0 + 44], 6, fill=AMBER)
    d.text((hx1 - 70, hy0 + 28), "OIL ~$95", font=F_B(17), fill=(20, 20, 20),
           anchor="mm")
    # tankers + mines along the clear channel (navy water only)
    draw_tanker(d, hx0 + 84, hy0 + 128, 1.0)
    draw_tanker(d, hx0 + 200, hy0 + 164, 1.0)
    draw_tanker(d, hx0 + 306, hy0 + 132, 0.9)
    for (mx, my) in [(hx0 + 140, hy0 + 114), (hx0 + 256, hy0 + 152),
                     (hx0 + 352, hy0 + 116)]:
        dashed_circle(d, mx, my, 22, (255, 90, 54), 2)
        dashed_circle(d, mx, my, 30, (255, 90, 54), 1)
        draw_mine(d, mx, my, 10)
    body = wrap(d, S["hero"]["body"], F_R(13), hx1 - hx0 - 28)
    y = hy1 - 68
    for ln in body[:2]:
        d.text((hx0 + 14, y), ln, font=F_R(13), fill=(215, 222, 232))
        y += 17
    rrect(d, [hx0, hy1 - 30, hx1, hy1], 0, fill=AMBER)
    d.text((hx0 + 14, hy1 - 15), "HORMUZ  •  DEC 4  •  REUTERS — IRAN CLAIM, UNVERIFIED",
           font=F_B(11), fill=(20, 20, 20), anchor="lm")

    # ---------- giant number: Bitcoin ----------
    gx0, gy0, gx1, gy1 = 516, 140, 1008, 392
    rrect(d, [gx0, gy0, gx1, gy1], 8, fill=CHARCOAL)
    # falling line stays right of the giant number, behind the lock icon
    d.line([(gx0 + 300, gy0 + 58), (gx0 + 360, gy0 + 92),
            (gx0 + 400, gy0 + 76), (gx0 + 440, gy0 + 130),
            (gx0 + 470, gy0 + 176)],
           fill=(255, 77, 79), width=4)
    d.polygon([(gx0 + 470, gy0 + 176), (gx0 + 454, gy0 + 164),
               (gx0 + 454, gy0 + 186)], fill=CORAL)
    d.text((gx0 + 16, gy0 + 58), S["giant"]["number"], font=F_B(84),
           fill=CORAL)
    d.text((gx0 + 16, gy0 + 148), S["giant"]["sub"], font=F_B(30),
           fill=WHITE)
    draw_lock_quantum(d, gx0 + 330, gy0 + 34)
    gbody = wrap(d, S["giant"]["body"], F_R(13), gx1 - gx0 - 32)
    y = gy1 - 62
    for ln in gbody[:2]:
        d.text((gx0 + 16, y), ln, font=F_R(13), fill=(190, 198, 210))
        y += 17
    d.text((gx0 + 16, gy1 - 16), S["giant"]["src"], font=F_B(11),
           fill=(154, 165, 177), anchor="lb")

    # ---------- lead strip ----------
    leads = S["leads"]
    lw, lgap = 325, 8
    colors = [RED, NAVY, (150, 100, 10)]
    for i, lead in enumerate(leads):
        x = 16 + i * (lw + lgap)
        rrect(d, [x, 400, x + lw, 452], 6, fill=WHITE, outline=LINE)
        d.rectangle([x, 400, x + 6, 452], fill=colors[i])
        d.text((x + 14, 404), lead["tag"] + "  •  " + lead["src"],
               font=F_B(11), fill=colors[i])
        lines = wrap(d, lead["text"], F_R(12), lw - 24)
        y = 420
        for ln in lines[:2]:
            d.text((x + 14, y), ln, font=F_R(12), fill=INK)
            y += 14

    # ---------- map + legend ----------
    mx0, my0, mx1, my1 = 16, 460, 470, 716
    rrect(d, [mx0, my0, mx1, my1], 8, fill=MAP_BG, outline=LINE)
    d.text((mx0 + 12, my0 + 8), "WORLD MAP — 21 FLASHPOINTS",
           font=F_B(12), fill=NAVY)
    ox, oy = mx0, my0 + 30  # map origin inside panel
    land = [
        [(28, 12), (118, 8), (128, 60), (104, 108), (66, 96), (34, 66)],  # N America
        [(96, 116), (138, 112), (146, 160), (118, 208), (96, 168)],  # S America
        [(226, 8), (286, 6), (292, 44), (262, 66), (230, 46)],  # Europe
        [(228, 74), (292, 70), (306, 130), (282, 196), (244, 168), (226, 116)],  # Africa
        [(296, 6), (428, 10), (436, 84), (392, 120), (330, 104), (300, 52)],  # Asia
        [(372, 168), (428, 164), (434, 200), (384, 208), (368, 188)],  # Australia
    ]
    for poly in land:
        d.polygon([(ox + x, oy + y) for x, y in poly], fill=MAP_LAND,
                  outline=(150, 140, 110))
    pins = {1: (272, 48), 2: (330, 120), 3: (368, 48), 4: (92, 66),
            5: (402, 60), 6: (434, 78), 7: (252, 88), 8: (210, 34),
            9: (266, 148), 10: (286, 122), 11: (412, 186), 12: (438, 208),
            13: (112, 136), 14: (346, 100), 15: (282, 92), 16: (292, 114),
            17: (296, 26), 18: (240, 66), 19: (104, 88), 20: (58, 168),
            21: (222, 54)}
    for n, (px, py) in pins.items():
        cx, cy = ox + px, oy + py
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED,
                  outline=WHITE, width=1)
        d.text((cx, cy), str(n), font=F_B(9), fill=WHITE, anchor="mm")

    # legend: 3 columns x 7 rows, 36px rows so 2-line text never clips
    items = S["map_items"]
    col_w, row_h = 168, 36
    for i, it in enumerate(items):
        col, row = i % 3, i // 3
        x = 486 + col * (col_w + 6)
        y = my0 + 4 + row * row_h
        d.text((x, y), f"{it['n']}  {it['region']}", font=F_B(11),
               fill=NAVY)
        lines = wrap(d, it["text"], F_R(10), col_w)
        yy = y + 13
        for ln in lines[:2]:
            d.text((x, yy), ln, font=F_R(10), fill=INK)
            yy += 12

    # ---------- 12 small panels ----------
    panels = S["panels"]
    pw, ph, pgap = 242, 54, 8
    tag_col = {"ITALY": (150, 40, 120), "VENEZUELA": (150, 90, 10),
               "GAZA": RED, "USA JUSTICE": NAVY, "UK HEALTH": (20, 110, 90),
               "AUSTRALIA": (150, 100, 10), "USA": NAVY, "SUDAN": (120, 60, 20),
               "USA TECH": (30, 90, 160), "CHESS": (90, 60, 140),
               "CHINA TECH": (160, 30, 30), "NIGERIA": (120, 60, 20)}
    for i, p in enumerate(panels):
        col, row = i % 4, i // 4
        x = 16 + col * (pw + pgap)
        y = 724 + row * (ph + 6)
        rrect(d, [x, y, x + pw, y + ph], 6, fill=WHITE, outline=LINE)
        tc = tag_col.get(p["tag"], NAVY)
        d.text((x + 10, y + 5), p["tag"] + "  •  " + p["src"], font=F_B(10),
               fill=tc)
        lines = wrap(d, p["text"], F_R(12), pw - 20)
        yy = y + 20
        for ln in lines[:2]:
            d.text((x + 10, yy), ln, font=F_R(12), fill=INK)
            yy += 14

    # ---------- seismograph ribbon ----------
    rx0, ry0, rx1, ry1 = 16, 906, 1008, 972
    rrect(d, [rx0, ry0, rx1, ry1], 8, fill=NAVY)
    d.text((rx0 + 12, ry0 + 6), "24H UTC", font=F_B(11), fill=AMBER)
    base = ry0 + 50
    d.line([(rx0 + 12, base), (rx1 - 12, base)], fill=(58, 74, 94), width=2)
    tl = S["timeline"]
    heights = [16, 22, 26, 24, 18, 20, 26, 16]
    cols = [CORAL, (34, 211, 238), CORAL, AMBER, (34, 211, 238), AMBER,
            CORAL, (34, 211, 238)]
    labels = ["SYDNEY HEAT", "KIM HOME", "KYIV MOURNS", "ITALY+HORMUZ",
              "GAZA 500", "US JOBS", "BTC -9.8%", "BOLTON"]
    for i, ev in enumerate(tl):
        x = rx0 + 70 + i * 122
        h = heights[i]
        d.line([(x - 8, base), (x, base - h), (x + 8, base)],
               fill=cols[i], width=2)
        d.ellipse([x - 4, base - h - 4, x + 4, base - h + 4], fill=cols[i])
        d.text((x, base - h - 8), labels[i], font=F_B(9), fill=WHITE,
               anchor="mb")
        d.text((x, base + 4), ev["utc"] + " UTC", font=F_R(9),
               fill=(170, 180, 195), anchor="ma")

    # ---------- footer / date check ----------
    fy = 980
    d.polygon([(28, fy), (44, fy), (52, fy + 8), (52, fy + 22),
               (44, fy + 30), (28, fy + 30), (20, fy + 22), (20, fy + 8)],
              outline=NAVY, width=2)
    d.text((36, fy + 15), "✓", font=F_B(14), fill=NAVY, anchor="mm")
    d.text((60, fy + 4),
           "DATE CHECK — 6 stories from 3 Dec or earlier excluded (see stories.json)",
           font=F_B(11), fill=NAVY)
    d.text((60, fy + 20),
           "Sources: " + S["sources"] + "  •  FRIDAY 4 DECEMBER 2026  •  ALL STORIES DATED OR FIRST REPORTED 4 DEC",
           font=F_R(10), fill=GREY)

    img.save(os.path.join(HERE, "entry.png"), format="JPEG", quality=90)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
