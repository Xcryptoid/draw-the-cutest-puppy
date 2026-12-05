#!/usr/bin/env python3
"""Draw the Cutest Puppy — a deterministic Pillow renderer.

Renders one 1024x1024 PNG of a big-headed golden puppy sitting on a rug:
floppy ears, huge round eyes, red polka-dot bandana, tiny bone beside it.
Draws at 2x scale and downsamples with LANCZOS so every edge is smooth.
Run:  python3 render.py   (writes entry.png next to this file)
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
SIZE = 1024
S = 2  # supersample factor

# Palette
CREAM_TOP = (255, 246, 232)
CREAM_BOT = (255, 227, 192)
RUG = (232, 168, 124)
RUG_INNER = (240, 190, 150)
FUR = (240, 190, 122)
FUR_LIGHT = (251, 227, 184)
EAR = (122, 74, 33)
EAR_INNER = (172, 122, 72)
DARK = (43, 29, 18)
NOSE = (58, 36, 24)
TONGUE = (242, 139, 139)
BLUSH = (244, 150, 140)
BANDANA = (217, 79, 61)
BANDANA_DARK = (192, 60, 44)
BONE = (255, 248, 236)
OUTLINE = (120, 74, 40)


def sc(v):
    """Scale a 1024-space coordinate to the supersampled canvas."""
    return int(round(v * S))


def ellipse(d, cx, cy, rx, ry, **kw):
    d.ellipse([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)], **kw)


def circle(d, cx, cy, r, **kw):
    ellipse(d, cx, cy, r, r, **kw)


def line(d, points, width=6, fill=DARK):
    pts = [(sc(x), sc(y)) for x, y in points]
    d.line(pts, fill=fill, width=sc(width), joint="curve")


def arc(d, cx, cy, rx, ry, start, end, width=6, fill=DARK):
    d.arc([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)],
          start, end, fill=fill, width=sc(width))


def bezier(points, n=40):
    """Quadratic/cubic Bezier sampled to a polyline (1024-space points)."""
    out = []
    if len(points) == 3:
        (x0, y0), (x1, y1), (x2, y2) = points
        for i in range(n + 1):
            t = i / n
            x = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * x1 + t * t * x2
            y = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * y1 + t * t * y2
            out.append((x, y))
    else:
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = points
        for i in range(n + 1):
            t = i / n
            x = ((1 - t) ** 3 * x0 + 3 * (1 - t) ** 2 * t * x1
                 + 3 * (1 - t) * t * t * x2 + t ** 3 * x3)
            y = ((1 - t) ** 3 * y0 + 3 * (1 - t) ** 2 * t * y1
                 + 3 * (1 - t) * t * t * y2 + t ** 3 * y3)
            out.append((x, y))
    return out


def rounded_poly(d, points, fill, width=0):
    """Fill a polygon and soften its corners by stroking the outline."""
    pts = [(sc(x), sc(y)) for x, y in points]
    d.polygon(pts, fill=fill)
    if width:
        d.line(pts + [pts[0]], fill=fill, width=sc(width), joint="curve")


def paw_print(d, cx, cy, scale, color, alpha=70):
    """A small faint paw print (one big pad + three toes)."""
    layer = Image.new("RGBA", (SIZE * S, SIZE * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    r = 16 * scale
    ellipse(ld, cx, cy + 8 * scale, r, r * 0.8, fill=color + (alpha,))
    for dx in (-20, 0, 20):
        circle(ld, cx + dx * scale, cy - 12 * scale, 8 * scale,
               fill=color + (alpha,))
    d._image.paste(layer, (0, 0), layer)


def heart(d, cx, cy, s, fill):
    """A small filled heart centred at (cx, cy), size s."""
    pts = []
    for i in range(61):
        t = i / 60 * 2 * math.pi
        x = 16 * math.sin(t) ** 3
        y = (13 * math.cos(t) - 5 * math.cos(2 * t)
             - 2 * math.cos(3 * t) - math.cos(4 * t))
        pts.append((cx + x * s / 16.0, cy - y * s / 16.0))
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)


def draw_background(img):
    d = ImageDraw.Draw(img, "RGBA")
    # Warm vertical gradient.
    for y in range(SIZE * S):
        t = y / (SIZE * S)
        r = int(CREAM_TOP[0] + (CREAM_BOT[0] - CREAM_TOP[0]) * t)
        g = int(CREAM_TOP[1] + (CREAM_BOT[1] - CREAM_TOP[1]) * t)
        b = int(CREAM_TOP[2] + (CREAM_BOT[2] - CREAM_TOP[2]) * t)
        d.line([(0, y), (SIZE * S, y)], fill=(r, g, b))
    # Soft sun glow behind the puppy.
    glow = Image.new("RGBA", (SIZE * S, SIZE * S), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    circle(gd, SIZE // 2, 430, 330, fill=(255, 255, 255, 60))
    glow = glow.filter(ImageFilter.GaussianBlur(sc(60)))
    img.paste(glow, (0, 0), glow)
    # Faint paw prints in the corners.
    paw_print(d, 120, 150, 1.0, (190, 130, 80))
    paw_print(d, 905, 130, 0.85, (190, 130, 80))
    paw_print(d, 90, 830, 0.8, (190, 130, 80))
    paw_print(d, 925, 850, 0.9, (190, 130, 80))
    # Rug.
    ellipse(d, SIZE // 2, 890, 380, 105, fill=RUG)
    ellipse(d, SIZE // 2, 890, 330, 80, fill=RUG_INNER)
    # A small floating heart, top right.
    heart(d, 760, 150, 26, (244, 150, 140, 200))


def draw_tail(img):
    """Wagging tail lying on the rug behind the puppy's right side.

    A short ground-level sweep, so it can only read as a tail: it starts
    behind the body, tapers to a rounded tip on the rug, with wag lines
    above the tip.
    """
    d = ImageDraw.Draw(img, "RGBA")
    spine = bezier([(660, 872), (730, 884), (790, 872), (826, 844)], 30)
    for (x, y) in spine:
        t = (x - 660) / 166.0
        r = 30 - 10 * t
        circle(d, x, y, max(r, 18), fill=FUR)
    # Wag motion lines above the tip.
    for k, off in enumerate((0, 22, 44)):
        arc(d, 852, 812 + off, 34, 22, -60, 70, width=6,
            fill=(190, 130, 80, 150))


def draw_body(img):
    d = ImageDraw.Draw(img, "RGBA")
    # Sitting body.
    ellipse(d, 512, 770, 195, 155, fill=FUR)
    # Cream belly patch.
    ellipse(d, 512, 800, 125, 105, fill=FUR_LIGHT)
    # Back paws splayed at the base.
    ellipse(d, 372, 878, 72, 44, fill=FUR)
    ellipse(d, 652, 878, 72, 44, fill=FUR)
    for cx in (372, 652):
        for dx in (-24, 0, 24):
            line(d, [(cx + dx, 872), (cx + dx, 906)], width=5,
                 fill=(180, 120, 70))
    # Front legs, paws together in front.
    ellipse(d, 452, 828, 46, 82, fill=FUR)
    ellipse(d, 572, 828, 46, 82, fill=FUR)
    ellipse(d, 452, 898, 46, 34, fill=FUR_LIGHT)
    ellipse(d, 572, 898, 46, 34, fill=FUR_LIGHT)
    for cx in (452, 572):
        for dx in (-16, 16):
            line(d, [(cx + dx, 892), (cx + dx, 918)], width=5,
                 fill=(180, 120, 70))


def draw_bandana(img):
    d = ImageDraw.Draw(img, "RGBA")
    # Draped triangle under the chin.
    rounded_poly(d, [(368, 606), (656, 606), (512, 700)], fill=BANDANA)
    # Fold highlight along the top edge.
    line(d, bezier([(368, 606), (512, 626), (656, 606)]), width=10,
         fill=BANDANA_DARK)
    # White polka dots.
    for (x, y, r) in [(440, 632, 9), (512, 648, 10), (584, 632, 9),
                      (476, 668, 7), (548, 668, 7), (512, 682, 6)]:
        circle(d, x, y, r, fill=(255, 255, 255, 235))
    # Knot at the side.
    circle(d, 648, 612, 20, fill=BANDANA_DARK)
    circle(d, 648, 612, 12, fill=BANDANA)


def draw_ear(img, side):
    """One floppy ear on its own layer, rotated, then pasted.

    side: -1 for the puppy's left ear, +1 for the right ear.
    """
    layer = Image.new("RGBA", (SIZE * S, SIZE * S), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    cx = SIZE // 2 + side * 175
    # Long floppy ear: tall ellipse, slightly tilted outward.
    ellipse(ld, cx, 470, 62, 150, fill=EAR)
    ellipse(ld, cx + side * 6, 490, 38, 118, fill=EAR_INNER)
    layer = layer.rotate(side * -14, resample=Image.BICUBIC,
                         center=(sc(cx), sc(430)))
    img.paste(layer, (0, 0), layer)


def draw_head(img):
    d = ImageDraw.Draw(img, "RGBA")
    # Big round head.
    ellipse(d, 512, 430, 218, 198, fill=FUR)
    # Forehead tuft: three soft spikes on top.
    rounded_poly(d, [(470, 252), (492, 208), (508, 250)], fill=FUR)
    rounded_poly(d, [(500, 246), (524, 200), (540, 248)], fill=FUR)
    rounded_poly(d, [(530, 250), (552, 212), (566, 254)], fill=FUR)
    # Blush, soft and blurred.
    blush = Image.new("RGBA", (SIZE * S, SIZE * S), (0, 0, 0, 0))
    bd = ImageDraw.Draw(blush)
    ellipse(bd, 372, 512, 36, 20, fill=BLUSH + (110,))
    ellipse(bd, 652, 512, 36, 20, fill=BLUSH + (110,))
    blush = blush.filter(ImageFilter.GaussianBlur(sc(10)))
    img.paste(blush, (0, 0), blush)
    d = ImageDraw.Draw(img, "RGBA")
    # Cream muzzle.
    ellipse(d, 512, 528, 112, 72, fill=FUR_LIGHT)
    # Huge round eyes.
    for cx in (428, 596):
        circle(d, cx, 420, 50, fill=DARK)
        circle(d, cx - 16, 402, 17, fill=(255, 255, 255))
        circle(d, cx + 14, 438, 7, fill=(255, 255, 255, 220))
        # Tiny happy brow arc above each eye.
        arc(d, cx, 352, 34, 22, 200, 340, width=7, fill=(180, 120, 70))
    # Nose: soft rounded triangle.
    rounded_poly(d, [(478, 492), (546, 492), (512, 528)], fill=NOSE)
    circle(d, 496, 500, 8, fill=(255, 255, 255, 90))
    # Freckles on the muzzle.
    for (x, y) in [(452, 540), (470, 556), (574, 540), (554, 556),
                   (440, 522), (584, 522)]:
        circle(d, x, y, 4, fill=(160, 100, 60))
    # Smile: two arcs meeting under the nose, tongue peeking out.
    arc(d, 486, 548, 30, 26, 10, 170, width=8, fill=DARK)
    arc(d, 538, 548, 30, 26, 10, 170, width=8, fill=DARK)
    # Tongue below the smile.
    ellipse(d, 512, 592, 30, 24, fill=TONGUE)
    line(d, [(512, 572), (512, 606)], width=5, fill=(200, 90, 90))
    # Whiskers.
    for side in (-1, 1):
        for k, (y0, y1) in enumerate(((516, 508), (534, 534), (552, 560))):
            line(d, [(512 + side * 100, y0), (512 + side * 158, y1)],
                 width=4, fill=(150, 100, 60, 170))


def draw_bone(img):
    d = ImageDraw.Draw(img, "RGBA")
    cx, cy = 792, 884
    # Bone: bar with two knobs at each end.
    d.rounded_rectangle([sc(cx - 52), sc(cy - 16), sc(cx + 52), sc(cy + 16)],
                        radius=sc(16), fill=BONE,
                        outline=(200, 160, 110), width=sc(4))
    for (kx, ky) in [(cx - 52, cy - 12), (cx - 52, cy + 12),
                     (cx + 52, cy - 12), (cx + 52, cy + 12)]:
        circle(d, kx, ky, 16, fill=BONE)
        d.ellipse([sc(kx - 16), sc(ky - 16), sc(kx + 16), sc(ky + 16)],
                  outline=(200, 160, 110), width=sc(4))


def main():
    img = Image.new("RGBA", (SIZE * S, SIZE * S), (0, 0, 0, 0))
    draw_background(img)
    draw_tail(img)
    draw_body(img)
    draw_ear(img, -1)
    draw_ear(img, +1)
    draw_head(img)
    draw_bandana(img)
    draw_bone(img)
    img = img.convert("RGB")
    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
