#!/usr/bin/env python3
"""Draw a one-page newspaper front page: 27 November 2026 world news.

All artwork is drawn with Pillow primitives only; no external images.
Six stories, each verified in the 27 November 2026 news cycle
(BBC, Reuters, The New York Times and others, 27 Nov 2026).
Output: entry.png, 1024 x 1024, next to this file.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
INK = (18, 18, 18)
PAPER = (250, 246, 236)
RULE = (120, 110, 95)
ACCENT = (146, 32, 24)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured in pixels."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def draw_story(draw, x, y, w, head, body, art, art_w=132):
    """One story cell: small illustration on the left, headline + body right."""
    f_head = font(SANS_B, 23)
    f_body = font(SANS, 17)
    draw.rectangle([x, y, x + art_w, y + art_w], outline=RULE, width=2,
                   fill=(255, 255, 255))
    art(draw, x + 6, y + 6, art_w - 12)
    tx = x + art_w + 14
    tw = w - art_w - 14
    cy = y + 2
    for ln in wrap(draw, head, f_head, tw):
        draw.text((tx, cy), ln, font=f_head, fill=INK)
        cy += 27
    cy += 4
    for ln in wrap(draw, body, f_body, tw)[:4]:
        draw.text((tx, cy), ln, font=f_body, fill=(58, 54, 48))
        cy += 22
    return cy


def art_drone(d, x, y, s):
    """A quadcopter drone over a skyline."""
    d.rectangle([x, y, x + s, y + s], fill=(30, 42, 66))
    for sx, sy in [(0.2, 0.2), (0.8, 0.25), (0.15, 0.75), (0.85, 0.8)]:
        d.ellipse([x + s * sx - 2, y + s * sy - 2, x + s * sx + 2, y + s * sy + 2],
                  fill=(255, 255, 255))
    # drone body
    cx, cy = x + s * 0.5, y + s * 0.42
    d.rounded_rectangle([cx - s * 0.16, cy - s * 0.08, cx + s * 0.16, cy + s * 0.08],
                        radius=8, fill=(200, 200, 200), outline=(255, 255, 255), width=2)
    for dx, dy in [(-0.28, -0.20), (0.28, -0.20), (-0.28, 0.20), (0.28, 0.20)]:
        px, py = x + s * (0.5 + dx), y + s * (0.42 + dy)
        d.line([cx, cy, px, py], fill=(180, 180, 180), width=3)
        d.ellipse([px - s * 0.09, py - s * 0.03, px + s * 0.09, py + s * 0.03],
                  fill=(255, 220, 90))
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(200, 60, 50))
    # ground line
    d.line([x + s * 0.08, y + s * 0.88, x + s * 0.92, y + s * 0.88],
           fill=(120, 140, 170), width=3)


def art_storm(d, x, y, s):
    """Storm cloud, rain and a lightning bolt."""
    d.rectangle([x, y, x + s, y + s], fill=(226, 232, 240))
    # cloud
    d.ellipse([x + s * 0.16, y + s * 0.18, x + s * 0.52, y + s * 0.48], fill=(120, 130, 145))
    d.ellipse([x + s * 0.38, y + s * 0.10, x + s * 0.74, y + s * 0.44], fill=(140, 150, 165))
    d.ellipse([x + s * 0.56, y + s * 0.22, x + s * 0.86, y + s * 0.50], fill=(120, 130, 145))
    d.rectangle([x + s * 0.16, y + s * 0.36, x + s * 0.86, y + s * 0.50], fill=(130, 140, 155))
    # lightning bolt
    d.polygon([(x + s * 0.52, y + s * 0.50), (x + s * 0.38, y + s * 0.78),
               (x + s * 0.50, y + s * 0.78), (x + s * 0.42, y + s * 0.96),
               (x + s * 0.64, y + s * 0.62), (x + s * 0.52, y + s * 0.62)],
              fill=(255, 196, 66))
    # rain drops
    for rx in (0.18, 0.82):
        d.line([x + s * rx, y + s * 0.62, x + s * (rx - 0.04), y + s * 0.78],
               fill=(70, 110, 160), width=3)


def art_olive(d, x, y, s):
    """An olive branch: a diagonal stem with alternating leaves and olives."""
    d.rectangle([x, y, x + s, y + s], fill=(232, 240, 228))
    # diagonal stem from bottom-left to top-right
    d.line([x + s * 0.16, y + s * 0.86, x + s * 0.84, y + s * 0.14],
           fill=(90, 130, 70), width=4)
    # leaves alternating along the stem
    for i, t in enumerate((0.18, 0.36, 0.54, 0.72)):
        bx = x + s * (0.16 + 0.68 * t)
        by = y + s * (0.86 - 0.72 * t)
        if i % 2 == 0:
            x0, x1 = bx - s * 0.02, bx + s * 0.15
        else:
            x0, x1 = bx - s * 0.15, bx + s * 0.02
        d.ellipse([x0, by - s * 0.05, x1, by + s * 0.05], fill=(110, 160, 80))
    # two olives hanging near the stem
    d.ellipse([x + s * 0.60, y + s * 0.60, x + s * 0.74, y + s * 0.74], fill=(60, 100, 50))
    d.ellipse([x + s * 0.68, y + s * 0.70, x + s * 0.82, y + s * 0.84], fill=(60, 100, 50))


def art_passport(d, x, y, s):
    """A passport with an arrow pointing down: falling migration."""
    d.rectangle([x, y, x + s, y + s], fill=(238, 234, 222))
    d.rounded_rectangle([x + s * 0.24, y + s * 0.14, x + s * 0.66, y + s * 0.86],
                        radius=8, fill=(40, 60, 110), outline=(20, 30, 60), width=2)
    d.ellipse([x + s * 0.38, y + s * 0.28, x + s * 0.52, y + s * 0.42], fill=(230, 220, 190))
    d.rectangle([x + s * 0.32, y + s * 0.48, x + s * 0.58, y + s * 0.56], fill=(230, 220, 190))
    d.rectangle([x + s * 0.32, y + s * 0.62, x + s * 0.58, y + s * 0.68], fill=(230, 220, 190))
    # downward arrow
    d.line([x + s * 0.80, y + s * 0.18, x + s * 0.80, y + s * 0.78], fill=(146, 32, 24), width=5)
    d.polygon([(x + s * 0.70, y + s * 0.66), (x + s * 0.90, y + s * 0.66),
               (x + s * 0.80, y + s * 0.86)], fill=(146, 32, 24))


def art_chess(d, x, y, s):
    """A chessboard with king and pawn."""
    d.rectangle([x, y, x + s, y + s], fill=(244, 238, 224))
    cell = s / 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([x + c * cell, y + r * cell,
                             x + (c + 1) * cell, y + (r + 1) * cell], fill=(60, 52, 44))
    # white king on a dark square
    kx, ky = x + s * 0.30, y + s * 0.30
    d.ellipse([kx - 12, ky - 12, kx + 12, ky + 12], fill=(255, 255, 255),
              outline=(30, 30, 30), width=2)
    d.line([kx, ky - 18, kx, ky + 18], fill=(30, 30, 30), width=3)
    d.line([kx - 12, ky - 12, kx + 12, ky - 12], fill=(30, 30, 30), width=3)
    # black pawn
    px, py = x + s * 0.70, y + s * 0.68
    d.ellipse([px - 9, py - 16, px + 9, py + 2], fill=(20, 20, 20))
    d.rectangle([px - 12, py + 2, px + 12, py + 12], fill=(20, 20, 20))


def art_stars(d, x, y, s):
    """A shield ringed by stars: Europe and the Ukraine war."""
    d.rectangle([x, y, x + s, y + s], fill=(30, 50, 110))
    import math
    for i in range(8):
        a = math.radians(i * 45 - 90)
        sx = x + s * (0.5 + 0.36 * math.cos(a))
        sy = y + s * (0.5 + 0.36 * math.sin(a))
        d.ellipse([sx - 4, sy - 4, sx + 4, sy + 4], fill=(255, 215, 90))
    # shield
    d.polygon([(x + s * 0.34, y + s * 0.28), (x + s * 0.66, y + s * 0.28),
               (x + s * 0.66, y + s * 0.58), (x + s * 0.50, y + s * 0.78),
               (x + s * 0.34, y + s * 0.58)], fill=(255, 255, 255),
              outline=(255, 215, 90), width=3)
    d.line([x + s * 0.50, y + s * 0.36, x + s * 0.50, y + s * 0.62], fill=(30, 50, 110), width=3)
    d.line([x + s * 0.42, y + s * 0.44, x + s * 0.58, y + s * 0.44], fill=(30, 50, 110), width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    f_title = font(SERIF_B, 82)
    title = "THE WORLD"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 18), title, font=f_title, fill=INK)
    d.line([MARGIN, 116, W - MARGIN, 116], fill=RULE, width=3)
    f_date = font(SANS_B, 25)
    date = "FRIDAY, 27 NOVEMBER 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 128), date, font=f_date, fill=ACCENT)
    d.line([MARGIN, 168, W - MARGIN, 168], fill=RULE, width=2)

    # Lead story: full width, illustration on the right
    ly = 186
    f_lead_head = font(SANS_B, 33)
    f_lead_body = font(SANS, 20)
    lead_head = "Two Italians killed in drone strike on Kuwait"
    lead_body = ("Iranian drones hit a vital site in Kuwait, killing two Italian "
                 "Rheinmetall technicians at an air-defence station. Kuwait and "
                 "Italy blame Iran; Tehran denies any involvement.")
    tx, tw2 = MARGIN, 600
    cy = ly
    for ln in wrap(d, lead_head, f_lead_head, tw2):
        d.text((tx, cy), ln, font=f_lead_head, fill=INK)
        cy += 40
    cy += 6
    for ln in wrap(d, lead_body, f_lead_body, tw2):
        d.text((tx, cy), ln, font=f_lead_body, fill=(58, 54, 48))
        cy += 27
    ix, iy, iw = 668, ly, 320
    d.rectangle([ix, iy, ix + iw, iy + 176], outline=RULE, width=2, fill=(255, 255, 255))
    art_drone(d, ix + 66, iy + 6, 164)
    d.line([MARGIN, 388, W - MARGIN, 388], fill=RULE, width=2)

    # Five remaining stories: 2 columns x 2 rows, then one wide row
    stories = [
        ("Thanksgiving storm leaves 800,000 in the dark",
         "Severe weather snarled US holiday travel: the 100th Macy's parade was "
         "postponed and more than 800,000 homes lost power.",
         art_storm),
        ("Hamas weighs reply after 10 killed in Gaza",
         "Israel killed 10 people in Gaza, Reuters reported, as Hamas weighed "
         "its response to the latest strikes.",
         art_olive),
        ("UK net migration falls to lowest since 1997",
         "Net migration to Britain dropped to its lowest level since 1997, "
         "excluding the pandemic years, new figures show.",
         art_passport),
        ("Gukesh and Sindarov deadlocked after marathon",
         "Game 3 of the World Chess Championship ended in a draw after a "
         "marathon struggle; nothing separates the two after three games.",
         art_chess),
        ("Trump tells Putin to pull back in Europe",
         "President Trump called on Vladimir Putin to end military aggression "
         "in Europe, as he and NATO's chief urged Russia not to widen the war.",
         art_stars),
    ]
    col_w = (W - 2 * MARGIN - 24) // 2
    row_y = [408, 592]
    for i, (head, body, art) in enumerate(stories[:4]):
        x = MARGIN + (i % 2) * (col_w + 24)
        y = row_y[i // 2]
        draw_story(d, x, y, col_w, head, body, art)
    # wide final row
    draw_story(d, MARGIN, 776, W - 2 * MARGIN, *stories[4], art_w=132)

    d.line([MARGIN, 952, W - MARGIN, 952], fill=RULE, width=2)
    f_foot = font(SANS, 17)
    foot = "THE WORLD  ·  One day, six stories, one image."
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, 964), foot, font=f_foot, fill=(90, 84, 76))

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
