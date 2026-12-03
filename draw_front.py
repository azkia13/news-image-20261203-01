#!/usr/bin/env python3
"""Draw the front page for Thursday, 3 December 2026.

Deterministic: fixed geometry, fixed seed, no timestamps in the image.
Only the date 3 December 2026 appears. Run: python3 draw_front.py
Writes entry.png next to this script (1024x1024, PNG).
"""
import random
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (17, 17, 17)
MUTED = (90, 86, 78)
RED = (178, 34, 34)
RULE = (60, 58, 52)
ACCENT = (31, 58, 95)

FONT_DIR = "/usr/share/fonts/truetype"
SERIF_B = FONT_DIR + "/liberation/LiberationSerif-Bold.ttf"
SERIF = FONT_DIR + "/liberation/LiberationSerif-Regular.ttf"
SERIF_I = FONT_DIR + "/liberation/LiberationSerif-Italic.ttf"
SANS_B = FONT_DIR + "/liberation/LiberationSans-Bold.ttf"
SANS = FONT_DIR + "/liberation/LiberationSans-Regular.ttf"

rng = random.Random(20261203)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    """Draw a wrapped paragraph; returns the y below it."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- icons
def draw_icon(d, kind, box, color):
    """Small white pictogram on a coloured square. box = (x, y, s)."""
    x, y, s = box
    d.rectangle([x, y, x + s, y + s], fill=color)
    w = (255, 255, 255)
    p = s / 46.0  # scale unit
    if kind == "doc":  # Epstein files: document
        d.rectangle([x + 14 * p, y + 8 * p, x + 32 * p, y + 38 * p], fill=w)
        d.polygon([(x + 32 * p, y + 8 * p), (x + 38 * p, y + 14 * p),
                   (x + 32 * p, y + 14 * p)], fill=w)
        for i, yy in enumerate((18, 24, 30)):
            d.line([(x + 18 * p, y + yy * p), (x + 34 * p, y + yy * p)],
                   fill=color, width=2)
    elif kind == "train":  # Kim / Beijing: train
        d.rectangle([x + 8 * p, y + 12 * p, x + 38 * p, y + 34 * p], fill=w)
        for wx in (13, 22, 31):
            d.rectangle([x + wx * p, y + 17 * p, x + (wx + 5) * p,
                         y + 23 * p], fill=color)
        for cx in (14, 32):
            d.ellipse([x + cx * p, y + 34 * p, x + (cx + 6) * p,
                       y + 40 * p], fill=w)
    elif kind == "scales":  # UN report: scales of justice
        d.line([(x + 23 * p, y + 8 * p), (x + 23 * p, y + 36 * p)],
               fill=w, width=3)
        d.line([(x + 10 * p, y + 13 * p), (x + 36 * p, y + 13 * p)],
               fill=w, width=3)
        for cx in (10, 36):
            d.line([(x + cx * p, y + 13 * p), (x + cx * p, y + 22 * p)],
                   fill=w, width=2)
            d.polygon([(x + (cx - 6) * p, y + 22 * p),
                       (x + (cx + 6) * p, y + 22 * p),
                       (x + cx * p, y + 30 * p)], outline=w, width=2)
        d.line([(x + 15 * p, y + 38 * p), (x + 31 * p, y + 38 * p)],
               fill=w, width=3)
    elif kind == "wave":  # Alaska quake / tsunami: wave
        pts = []
        for i in range(33):
            px = x + 7 * p + i * p
            py = y + 24 * p + (10 if i % 8 < 4 else -10) * p * 0.9
            pts.append((px, py))
        d.line(pts, fill=w, width=3, joint="curve")
        pts2 = [(px, py + 10 * p) for px, py in pts]
        d.line(pts2, fill=w, width=2, joint="curve")
    elif kind == "bus":  # Myanmar bus crash: bus
        d.rounded_rectangle([x + 7 * p, y + 12 * p, x + 39 * p, y + 32 * p],
                            radius=4, fill=w)
        for wx in (11, 20, 29):
            d.rectangle([x + wx * p, y + 16 * p, x + (wx + 6) * p,
                         y + 22 * p], fill=color)
        for cx in (13, 31):
            d.ellipse([x + cx * p, y + 32 * p, x + (cx + 7) * p,
                       y + 39 * p], fill=w)
    elif kind == "quake":  # Mexico quake: seismograph zigzag
        pts = [(x + 7 * p, y + 24 * p), (x + 14 * p, y + 24 * p),
               (x + 18 * p, y + 12 * p), (x + 23 * p, y + 36 * p),
               (x + 27 * p, y + 16 * p), (x + 31 * p, y + 28 * p),
               (x + 39 * p, y + 24 * p)]
        d.line(pts, fill=w, width=3, joint="curve")
    elif kind == "chess":  # Gukesh: pawn
        d.ellipse([x + 18 * p, y + 9 * p, x + 28 * p, y + 19 * p], fill=w)
        d.polygon([(x + 20 * p, y + 21 * p), (x + 26 * p, y + 21 * p),
                   (x + 30 * p, y + 36 * p), (x + 16 * p, y + 36 * p)],
                  fill=w)
        d.rectangle([x + 14 * p, y + 36 * p, x + 32 * p, y + 39 * p], fill=w)
    elif kind == "fruit":  # NASA fruit: strawberry
        d.ellipse([x + 13 * p, y + 15 * p, x + 33 * p, y + 39 * p], fill=w)
        d.polygon([(x + 23 * p, y + 15 * p), (x + 14 * p, y + 9 * p),
                   (x + 20 * p, y + 13 * p), (x + 23 * p, y + 8 * p),
                   (x + 26 * p, y + 13 * p), (x + 32 * p, y + 9 * p)],
                  fill=(120, 200, 90))
        for dx, dy in ((19, 22), (27, 22), (23, 28), (19, 30), (27, 30)):
            d.ellipse([x + dx * p, y + dy * p, x + (dx + 2) * p,
                       y + (dy + 2) * p], fill=color)
    elif kind == "ball":  # Football: ball
        d.ellipse([x + 10 * p, y + 10 * p, x + 36 * p, y + 36 * p],
                  outline=w, width=3)
        d.polygon([(x + 23 * p, y + 18 * p), (x + 28 * p, y + 22 * p),
                   (x + 26 * p, y + 28 * p), (x + 20 * p, y + 28 * p),
                   (x + 18 * p, y + 22 * p)], fill=w)
        for ax, ay, bx, by in ((23, 18, 23, 11), (28, 22, 34, 20),
                               (26, 28, 30, 34), (20, 28, 16, 34),
                               (18, 22, 12, 20)):
            d.line([(x + ax * p, y + ay * p), (x + bx * p, y + by * p)],
                   fill=w, width=2)


# ------------------------------------------------------- lead illustration
def draw_lead_art(img, x, y, w, h):
    """Dusk skyline of Kyiv under attack: silhouettes, smoke, glow."""
    art = Image.new("RGB", (w, h))
    a = ImageDraw.Draw(art)
    # dusk gradient sky, dark blue-grey down to ember orange
    top = (43, 54, 78)
    mid = (94, 88, 96)
    bot = (232, 150, 74)
    for yy in range(h):
        t = yy / max(h - 1, 1)
        if t < 0.55:
            u = t / 0.55
            c = tuple(int(top[i] + (mid[i] - top[i]) * u) for i in range(3))
        else:
            u = (t - 0.55) / 0.45
            c = tuple(int(mid[i] + (bot[i] - mid[i]) * u) for i in range(3))
        a.line([(0, yy), (w, yy)], fill=c)
    # low sun, half-hidden by smoke
    a.ellipse([w - 150, h - 150, w - 70, h - 70], fill=(244, 196, 110))
    # explosion glow behind the skyline
    glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse([w // 2 - 120, h - 190, w // 2 + 60, h - 10],
              fill=(255, 176, 66, 170))
    g.ellipse([w // 2 - 70, h - 140, w // 2 + 10, h - 40],
              fill=(255, 220, 130, 200))
    art = Image.alpha_composite(art.convert("RGBA"), glow)
    a = ImageDraw.Draw(art)
    # smoke plumes, soft grey ellipses
    smoke = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    s = ImageDraw.Draw(smoke)
    for cx, cy, rx, ry, al in (
            (w // 2 - 30, 58, 46, 30, 150), (w // 2 + 8, 34, 58, 34, 130),
            (w // 2 + 44, 62, 40, 26, 140), (w - 130, 84, 44, 28, 120),
            (110, 74, 38, 24, 110)):
        s.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                  fill=(120, 118, 112, al))
    art = Image.alpha_composite(art, smoke)
    a = ImageDraw.Draw(art)
    # skyline silhouettes, back row then front row
    # building coords are authored in a 600x240 space, scaled to (w, h)
    sx, sy = w / 600.0, h / 240.0
    buildings = [(0, 150, 46, 92), (40, 128, 60, 114), (96, 142, 52, 100),
                 (144, 118, 44, 124), (184, 146, 58, 96), (238, 132, 48, 110),
                 (282, 150, 56, 92), (334, 126, 46, 116), (376, 144, 60, 98),
                 (432, 134, 50, 108), (478, 148, 56, 94), (530, 138, 44, 104)]
    buildings = [(int(bx * sx), int(by * sy), int(bw * sx), int(bh * sy))
                 for bx, by, bw, bh in buildings]
    for bx, by, bw, bh in buildings:
        a.rectangle([bx, by, bx + bw, h], fill=(24, 28, 44))
    # church dome and spire, centre-left
    a.polygon([(int(150 * sx), int(118 * sy)), (int(168 * sx), int(78 * sy)),
               (int(186 * sx), int(118 * sy))], fill=(24, 28, 44))
    a.ellipse([int(152 * sx), int(96 * sy), int(184 * sx), int(128 * sy)],
              fill=(24, 28, 44))
    a.rectangle([int(166 * sx), int(66 * sy), int(170 * sx), int(80 * sy)],
                fill=(24, 28, 44))
    # lit windows, deterministic
    for bx, by, bw, bh in buildings:
        for _ in range(6):
            wx = bx + rng.randint(4, max(5, bw - 10))
            wy = by + rng.randint(6, max(7, bh - 12))
            a.rectangle([wx, wy, wx + 4, wy + 6],
                        fill=(244, 196, 110) if rng.random() < 0.7
                        else (180, 190, 210))
    # drones: small dark crosses in the sky
    for dx, dy in ((90, 40), (300, 26), (470, 52), (520, 30)):
        a.line([(dx - 7, dy), (dx + 7, dy)], fill=(20, 22, 34), width=2)
        a.line([(dx, dy - 7), (dx, dy + 7)], fill=(20, 22, 34), width=2)
    img.paste(art.convert("RGB"), (x, y))


# ------------------------------------------------------------------ layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    X1 = W - M

    # ---- masthead
    title_f = font(SERIF_B, 56)
    d.text((W / 2, 12), "THE DAY IN THE WORLD", font=title_f,
           fill=INK, anchor="ma")
    date_f = font(SERIF, 22)
    d.text((W / 2, 78), "Thursday, 3 December 2026", font=date_f,
           fill=MUTED, anchor="ma")
    rule(d, M, X1, 116, width=3)
    rule(d, M, X1, 122, width=1)

    # ---- lead
    ly = 132
    kick_f = font(SANS_B, 17)
    d.text((M, ly), "LEAD  ·  UKRAINE", font=kick_f, fill=RED)
    head_f = font(SERIF_B, 38)
    y = para(d, M, ly + 24,
             "Russian strikes kill 24 across Ukraine; "
             "German embassy in Kyiv damaged",
             head_f, X1 - M, 45)
    art_y = y + 8
    draw_lead_art(img, M, art_y, 560, 210)
    d = ImageDraw.Draw(img)
    cap_f = font(SERIF_I, 15)
    d.text((M, art_y + 216),
           "Smoke rises over Kyiv after Wednesday's strikes. (Illustration)",
           font=cap_f, fill=MUTED)
    # lead summary, right of the art (short, so it fits beside it)
    sx = M + 560 + 20
    sw = X1 - sx
    sum_f = font(SERIF, 18)
    y2 = para(d, sx, art_y,
              "Russian drone and missile strikes on Wednesday "
              "killed at least 24 people and injured more than 90 "
              "across Ukraine, including Kyiv, Kharkiv and "
              "Zaporizhzhia.",
              sum_f, sw, 22)
    y2 = para(d, sx, y2 + 8,
              "A drone came down about 30 m from the German "
              "embassy in Kyiv, shattering windows; no staff were "
              "hurt. A strike on Kharkiv's bus station killed six.",
              sum_f, sw, 22)
    y2 = para(d, sx, y2 + 8,
              "Germany called it intimidation; Ukraine called it "
              "state terrorism.",
              font(SERIF_I, 18), sw, 22)
    lead_bottom = max(art_y + 210 + 24, y2) + 10
    rule(d, M, X1, lead_bottom, width=2)

    # ---- nine tiles, 3 x 3
    tiles = [
        ("doc", (178, 34, 34), "Epstein files bill heads to Trump",
         "Senate passes the Epstein Files Transparency Act II "
         "unanimously; the House passed it 419–4. Trump has not "
         "said if he will sign."),
        ("train", (31, 58, 95), "Kim wraps up first state visit to China",
         "Kim Jong Un's first state visit to Beijing since 1982: "
         "a 21-gun salute, talks and a banquet with Xi."),
        ("scales", (90, 70, 110), "UN: Israel committed war crimes in Lebanon",
         "A UN report finds Israeli forces violated international "
         "law in Lebanon during the recent conflict."),
        ("wave", (18, 110, 130), "M7.5 quake off Alaska; tsunami warning",
         "A magnitude 7.5 earthquake strikes near the Aleutian "
         "Islands; a tsunami warning is issued."),
        ("bus", (150, 90, 20), "Myanmar bus crash kills 24",
         "At least 24 killed, including students and staff, "
         "in a bus crash."),
        ("quake", (120, 60, 40), "M6.8 quake rattles southern Mexico",
         "A magnitude 6.8 earthquake is felt in Mexico City."),
        ("chess", (60, 60, 60), "Gukesh draws Game 7, still trails Sindarov",
         "World Chess Championship: Gukesh holds Sindarov to a "
         "draw but still trails."),
        ("fruit", (40, 120, 60), "NASA grows fruit in space-like chambers",
         "Strawberries, cucumbers and melons grown in chambers "
         "mimicking life on the ISS."),
        ("ball", (20, 90, 50), "City win, United sink",
         "Man City beat Leeds 2–0; Manchester United slide deeper "
         "into relegation trouble after losing to Newcastle."),
    ]
    gap = 10
    tw = (X1 - M - 2 * gap) // 3
    th = 120
    ty0 = lead_bottom + 12
    for i, (kind, color, head, body) in enumerate(tiles):
        r, c = divmod(i, 3)
        tx = M + c * (tw + gap)
        ty = ty0 + r * (th + gap)
        # hairline frame
        d.rectangle([tx, ty, tx + tw, ty + th], outline=(200, 196, 186),
                    width=1)
        draw_icon(d, kind, (tx + 10, ty + 10, 46), color)
        hf = font(SANS_B, 18)
        para(d, tx + 66, ty + 9, head, hf, tw - 76, 21)
        bf = font(SANS, 14)
        para(d, tx + 10, ty + 62, body, bf, tw - 20, 18)

    # ---- wire strip
    wy = ty0 + 3 * th + 2 * gap + 8
    rule(d, M, X1, wy, width=2)
    d.text((M, wy + 8), "THE WIRE", font=font(SANS_B, 17), fill=RED)
    wire = [
        "Pope Leo XIV condemns 'racist' attacks on Palestinian churches",
        "Salesforce shares drop 10% on weak Q4 guidance",
        "Google to invest $17bn in Georgia data-centre campus",
        "Karoline Leavitt to step down as White House press secretary",
        "Spain: Feijóo set to govern with Vox after Sánchez quits",
        "Oscar-winning actor Michael Caine dies at 93",
        "UK Parliament bans smart glasses on its grounds",
        "Albania: clashes in Tirana as protesters demand PM's resignation",
    ]
    wf = font(SANS, 14)
    col_w = (X1 - M) // 2
    for i, item in enumerate(wire):
        cx = M + (i // 4) * col_w
        cy = wy + 34 + (i % 4) * 19
        d.text((cx, cy), "•  " + item, font=wf, fill=INK)
    rule(d, M, X1, H - 12, width=2)
    return img


def main():
    img = build()
    img.save("entry.png", format="PNG", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
