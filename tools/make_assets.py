#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Reflects the real UI: dawn-coral dark glass, prototype bench with
idea/prototype/test columns and project cards.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
CORAL = (255, 107, 74); AMBER = (255, 179, 71); ROSE = (192, 132, 151)


def font(size, bold=False):
    path = "/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else "")
    return ImageFont.truetype(path, size) if os.path.exists(path) else ImageFont.load_default()


COLS = [("IDEA", ROSE, [("Micro Forest Kit", 56.0), ("Solar Kite Signal", 39.0)]),
        ("PROTOTYPE", AMBER, [("Rainwater Reading Bench", 70.0), ("Grandparent Story Booth", 69.0)]),
        ("TEST", CORAL, [("Shade Sail for Bus Stops", 83.0), ("Night Sky Postcards", 70.5)])]


def frame(t=0.0):
    W, H = 1200, 750
    img = Image.new("RGB", (W, H), (23, 10, 16)); d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)], fill=(23 + int(20 * y / H), 10 + int(6 * y / H), 16 + int(8 * y / H)))
    # dawn glow rising with t
    sun_y = 300 - int(120 * t)
    d.ellipse([880, sun_y - 190, 1260, sun_y + 190], fill=CORAL + (46,))
    d.ellipse([990, sun_y - 80, 1150, sun_y + 80], fill=AMBER + (70,))
    d.ellipse([-200, -240, 420, 300], fill=(124, 45, 62, 90))
    # top pills
    d.rounded_rectangle([48, 36, 620, 92], 28, fill=(255, 255, 255, 18), outline=(255, 255, 255, 45))
    d.text((72, 50), "ARA 1394 · Possible Futures Atelier", font=font(25, True), fill=(255, 241, 232))
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 36, x + 60, 92], 28, fill=CORAL if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 52), lab, font=font(20, True), fill=(43, 13, 5) if i == 0 else (255, 217, 201))
    d.text((52, 116), "Prototype bench · dawn coral", font=font(32, True), fill=(255, 244, 236))
    # KPI strip
    for i, (lab, val) in enumerate([("PROJECTS", "6"), ("TOTAL HOURS", "218"), ("AVG SCORE", "64.6"), ("READY", "4")]):
        x = 48 + i * 282
        d.rounded_rectangle([x, 168, x + 262, 252], 24, fill=(255, 255, 255, 16), outline=(255, 255, 255, 45))
        d.text((x + 22, 182), lab, font=font(17, True), fill=(255, 181, 157))
        d.text((x + 22, 206), val, font=font(34, True), fill=(255, 255, 255))
    # bench columns
    for ci, (lab, col, cards) in enumerate(COLS):
        x = 48 + ci * 382
        d.rounded_rectangle([x, 282, x + 362, 700], 28, fill=(255, 255, 255, 13), outline=(255, 255, 255, 42), width=2)
        d.ellipse([x + 24, 306, x + 44, 326], fill=col)
        d.text((x + 56, 302), lab, font=font(22, True), fill=(255, 244, 236))
        for ri, (name, score) in enumerate(cards):
            y = 348 + ri * 168
            hot = (ci == 2 and ri == 0)
            d.rounded_rectangle([x + 20, y, x + 342, y + 148], 22,
                                fill=(255, 255, 255, 24), outline=CORAL if hot else (255, 255, 255, 40),
                                width=3 if hot else 1)
            words, line, lines = name.split(), "", []
            for w in words:
                if len(line + " " + w) > 24:
                    lines.append(line); line = w
                else:
                    line = (line + " " + w).strip()
            lines.append(line)
            for li, ln in enumerate(lines[:2]):
                d.text((x + 38, y + 16 + li * 28), ln, font=font(21, True), fill=(255, 244, 236))
            d.text((x + 38, y + 82), f"{score:.1f}", font=font(32, True), fill=col)
            bx = x + 130
            d.rounded_rectangle([bx, y + 94, x + 322, y + 110], 8, fill=(255, 255, 255, 35))
            fill_w = int((x + 322 - bx) * score / 100 * (0.75 + 0.25 * t))
            d.rounded_rectangle([bx, y + 94, bx + fill_w, y + 110], 8, fill=col)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.6).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
