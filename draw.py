#!/usr/bin/env python3
"""Draw the front page for Thursday, 3 December 2026 as a 1024x1024 PNG.

Everything is drawn from basic shapes with Pillow; no photos, no logos.
Layout (top to bottom): masthead, red date band, lead story (Buffett),
five story cards, footer headlines.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 243, 234, 255)
INK = (22, 22, 22, 255)
NAVY = (20, 33, 61, 255)
RED = (139, 26, 26, 255)
GOLD = (176, 141, 44, 255)
CARD = (255, 255, 255, 255)
MUTED = (96, 90, 80, 255)
SKIN = (232, 196, 160, 255)
HAIR = (210, 210, 205, 255)
SUIT = (32, 45, 70, 255)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def star(d, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


# ---------- pictograms (each drawn inside a square box) ----------

def pic_flags(d, x, y, s):
    """Two overlapping flags: China-style red flag + a red flag with a star."""
    d.rectangle([x, y + 8, x + s * 0.62, y + s * 0.62], fill=(200, 30, 30, 255),
                outline=INK, width=2)
    star(d, x + s * 0.22, y + s * 0.26, 13, 5, 5, (255, 215, 0, 255))
    d.rectangle([x + s * 0.38, y + s * 0.34, x + s, y + s * 0.88],
                fill=(178, 34, 34, 255), outline=INK, width=2)
    star(d, x + s * 0.60, y + s * 0.55, 12, 5, 5, (255, 215, 0, 255))
    d.rectangle([x + s * 0.10, y + s * 0.86, x + s * 0.16, y + s], fill=INK)
    d.rectangle([x + s * 0.78, y + s * 0.86, x + s * 0.84, y + s], fill=INK)


def pic_blast(d, x, y, s):
    """Explosion burst over a dark city skyline."""
    d.rectangle([x, y + s * 0.62, x + s, y + s], fill=NAVY)
    for bx, bw, bh in [(0.05, 0.22, 0.30), (0.32, 0.18, 0.42),
                       (0.55, 0.20, 0.26), (0.78, 0.17, 0.36)]:
        d.rectangle([x + s * bx, y + s * (0.92 - bh), x + s * (bx + bw),
                     y + s * 0.92], fill=(12, 20, 38, 255))
    star(d, x + s * 0.50, y + s * 0.38, s * 0.38, s * 0.16, 8,
         (255, 176, 32, 255))
    star(d, x + s * 0.50, y + s * 0.38, s * 0.20, s * 0.08, 8,
         (255, 90, 20, 255))


def pic_document(d, x, y, s):
    """A document with a seal: a bill on its way to the president's desk."""
    d.rectangle([x + s * 0.14, y + s * 0.06, x + s * 0.86, y + s * 0.94],
                fill=(255, 255, 255, 255), outline=INK, width=2)
    for i, ly in enumerate([0.22, 0.36, 0.50, 0.64]):
        d.line([x + s * 0.24, y + s * ly, x + s * 0.76, y + s * ly],
               fill=MUTED, width=3)
    d.ellipse([x + s * 0.58, y + s * 0.68, x + s * 0.86, y + s * 0.96],
              fill=(200, 30, 30, 255), outline=INK, width=2)
    star(d, x + s * 0.72, y + s * 0.82, 9, 4, 5, (255, 255, 255, 255))


def pic_barrier(d, x, y, s):
    """A striped border barrier, closed."""
    d.rectangle([x + s * 0.08, y + s * 0.72, x + s * 0.16, y + s * 0.96],
                fill=INK)
    d.rectangle([x + s * 0.84, y + s * 0.72, x + s * 0.92, y + s * 0.96],
                fill=INK)
    # striped bar
    d.rectangle([x + s * 0.04, y + s * 0.38, x + s * 0.96, y + s * 0.60],
                fill=(255, 255, 255, 255), outline=INK, width=2)
    for i in range(5):
        x0 = x + s * (0.04 + i * 0.184)
        d.polygon([(x0, y + s * 0.60), (x0 + s * 0.09, y + s * 0.60),
                   (x0 + s * 0.184, y + s * 0.38), (x0 + s * 0.094, y + s * 0.38)],
                  fill=(200, 30, 30, 255))
    d.ellipse([x + s * 0.36, y + s * 0.08, x + s * 0.64, y + s * 0.32],
              fill=RED, outline=INK, width=2)
    d.text((x + s * 0.50, y + s * 0.20), "!", font=SANS_B(16),
           fill=(255, 255, 255, 255), anchor="mm")


def pic_boat(d, x, y, s):
    """A small boat tipping on waves."""
    d.polygon([(x + s * 0.10, y + s * 0.42), (x + s * 0.90, y + s * 0.30),
               (x + s * 0.80, y + s * 0.58), (x + s * 0.22, y + s * 0.66)],
              fill=(120, 72, 20, 255), outline=INK, width=2)
    d.line([x + s * 0.55, y + s * 0.36, x + s * 0.55, y + s * 0.10],
           fill=INK, width=3)
    d.polygon([(x + s * 0.55, y + s * 0.10), (x + s * 0.80, y + s * 0.30),
               (x + s * 0.55, y + s * 0.30)], fill=(255, 255, 255, 255),
              outline=INK, width=2)
    for wy in (0.72, 0.84, 0.95):
        d.arc([x, y + s * wy, x + s * 0.5, y + s * (wy + 0.14)], 0, 180,
              fill=(30, 90, 160, 255), width=4)
        d.arc([x + s * 0.5, y + s * wy, x + s, y + s * (wy + 0.14)], 0, 180,
              fill=(30, 90, 160, 255), width=4)


def pic_portrait(d, x, y, s):
    """Stylised portrait of an elderly man in a suit and glasses."""
    # gold coin behind the head
    d.ellipse([x + s * 0.62, y + s * 0.04, x + s * 0.96, y + s * 0.38],
              fill=(212, 175, 55, 255), outline=GOLD, width=3)
    d.text((x + s * 0.79, y + s * 0.21), "$", font=SERIF_B(int(s * 0.20)),
           fill=(255, 255, 255, 255), anchor="mm")
    # shoulders / suit
    d.polygon([(x + s * 0.08, y + s), (x + s * 0.92, y + s),
               (x + s * 0.78, y + s * 0.66), (x + s * 0.22, y + s * 0.66)],
              fill=SUIT)
    # shirt + tie
    d.polygon([(x + s * 0.44, y + s * 0.66), (x + s * 0.56, y + s * 0.66),
               (x + s * 0.50, y + s * 0.86)], fill=(255, 255, 255, 255))
    d.polygon([(x + s * 0.475, y + s * 0.68), (x + s * 0.525, y + s * 0.68),
               (x + s * 0.53, y + s * 0.88), (x + s * 0.50, y + s * 0.94),
               (x + s * 0.47, y + s * 0.88)], fill=RED)
    # head
    d.ellipse([x + s * 0.32, y + s * 0.16, x + s * 0.68, y + s * 0.62],
              fill=SKIN, outline=INK, width=2)
    # grey hair
    d.pieslice([x + s * 0.32, y + s * 0.16, x + s * 0.68, y + s * 0.44],
               180, 360, fill=HAIR)
    d.arc([x + s * 0.32, y + s * 0.16, x + s * 0.68, y + s * 0.62],
          180, 360, fill=INK, width=2)
    # glasses
    for gx in (0.41, 0.59):
        d.ellipse([x + s * (gx - 0.065), y + s * 0.36,
                   x + s * (gx + 0.065), y + s * 0.48],
                  outline=INK, width=3)
    d.line([x + s * 0.475, y + s * 0.42, x + s * 0.525, y + s * 0.42],
           fill=INK, width=3)
    # smile
    d.arc([x + s * 0.44, y + s * 0.50, x + s * 0.56, y + s * 0.58],
          20, 160, fill=INK, width=3)


# ---------- page ----------

def draw_page():
    img = Image.new("RGB", (W, H), PAPER[:3])
    d = ImageDraw.Draw(img)

    # top rule
    d.rectangle([0, 0, W, 10], fill=NAVY)
    d.rectangle([0, 14, W, 17], fill=NAVY)

    # masthead
    title = "THE WORLD TODAY"
    tf = SERIF_B(66)
    d.text((W // 2, 92), title, font=tf, fill=NAVY, anchor="mm")
    d.text((W // 2, 132), "ONE DAY  •  ONE FRONT PAGE  •  THE NEWS THAT MATTERED",
           font=SANS_B(15), fill=MUTED, anchor="mm")

    # red date band
    d.rectangle([0, 152, W, 206], fill=RED)
    d.text((W // 2, 179), "THURSDAY, 3 DECEMBER 2026", font=SANS_B(36),
           fill=(255, 255, 255, 255), anchor="mm")

    # ---- lead story: Buffett ----
    lx, ly = 30, 226
    d.rectangle([lx, ly, lx + 300, ly + 300], fill=(255, 255, 255, 255),
                outline=NAVY, width=3)
    pic_portrait(d, lx + 10, ly + 6, 280)

    tx = 360
    d.text((tx, 232), "OBITUARY  •  OMAHA, NEBRASKA", font=SANS_B(19), fill=RED)
    y = 262
    for line in ["WARREN BUFFETT", "DIES AGED 96"]:
        d.text((tx, y), line, font=SERIF_B(56), fill=INK)
        y += 62
    y += 6
    lead = ("The \u201cOracle of Omaha\u201d \u2014 the world\u2019s most famous "
            "investor \u2014 has died aged 96. Tributes pour in from leaders "
            "and investors around the world.")
    y = text_block(d, tx, y, wrap(d, lead, SANS(24), 634), SANS(24), INK, 32)
    y += 10
    d.text((tx, y), "Berkshire Hathaway built an empire on patience.",
           font=SERIF(22), fill=MUTED)

    # divider + section header
    d.line([24, 548, 1000, 548], fill=NAVY, width=3)
    d.text((24, 562), "ALSO TODAY", font=SANS_B(22), fill=NAVY)
    d.line([170, 590, 1000, 590], fill=(180, 175, 165, 255), width=2)

    # ---- five story cards ----
    # Pictogram top-left, headline beside it, sub-line full width below.
    cards = [
        ("Xi welcomes Kim to Beijing",
         "Kim\u2019s first state visit; China and North Korea pledge closer ties.",
         pic_flags),
        ("Russian strikes kill 24 in Ukraine",
         "Missiles and drones hit Kyiv; opera house struck, embassies damaged.",
         pic_blast),
        ("Epstein files bill heads to Trump",
         "After passing the US Senate, the bill now awaits the president.",
         pic_document),
        ("Estonia closes border with Russia",
         "Closed indefinitely over security fears after suspected sabotage.",
         pic_barrier),
        ("Migrant boat capsizes off Mauritania",
         "At least 50 migrants dead and dozens missing.",
         pic_boat),
    ]
    cw, ch, gap = 316, 160, 18
    positions = [(24, 596), (358, 596), (692, 596), (191, 768), (525, 768)]
    for (headline, sub, pic), (cx, cy) in zip(cards, positions):
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD,
                    outline=(200, 195, 185, 255), width=2)
        pic(d, cx + 12, cy + 10, 76)
        hx = cx + 100
        text_block(d, hx, cy + 12,
                   wrap(d, headline, SANS_B(19), cw - 112), SANS_B(19), INK, 24)
        text_block(d, cx + 12, cy + 96,
                   wrap(d, sub, SANS(15), cw - 24), SANS(15), MUTED, 19)

    # ---- footer headlines ----
    fy = 942
    d.line([24, fy, 1000, fy], fill=NAVY, width=2)
    d.text((24, fy + 8), "MORE HEADLINES", font=SANS_B(16), fill=RED)
    foot = [
        "UN inquiry: Israel may have committed war crimes in Lebanon",
        "EU force boards suspected Russian \u2018shadow fleet\u2019 ship",
        "Gukesh draws Game 7 at the World Chess Championship",
        "NASA grows strawberries in chambers mimicking the ISS",
    ]
    col_w = 480
    for i, item in enumerate(foot):
        fx = 24 + (i % 2) * (col_w + 16)
        fyy = fy + 30 + (i // 2) * 24
        d.text((fx, fyy), "\u2022  " + item, font=SANS(15), fill=INK)

    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    draw_page().save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")
