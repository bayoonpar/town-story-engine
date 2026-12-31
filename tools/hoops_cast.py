"""Characters of the basketball series "Travelling": sleeveless shirts with numbers, and headbands.

    python tools/hoops_cast.py                 (re)build all of them
"""
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402

rgb = P.rgb
_top, _hat = P.paint_top, P.hat
MINE = {
    "zeke": dict(role="the only kid in town who can't bounce a ball (narrator of Travelling): shirt number 0", height=0.78, skin="#A9764F",
                 hair="theo", fringe=0.36, hat=dict(kind="headband", color="#ffffff", stripe="#ff7a1a"),
                 top=dict(kind="jersey", color="#7c3aed", trim="#ffd21f", number="0"),
                 bottom=dict(kind="shorts", color="#7c3aed", shoes="#ff7a1a", socks="#ffffff", cut=-0.3)),
    "zeke_dad": dict(role="Zeke's dad (basketball shirt number 10)", height=1.2, skin="#A9764F", hair="kai",
                     hat=dict(kind="headband", color="#ffd21f", stripe="#ffffff"),
                     top=dict(kind="jersey", color="#ff7a1a", trim="#ffffff", number="10"),
                     bottom=dict(kind="shorts", color="#ff7a1a", shoes="#ffffff", socks="#ffffff", cut=-0.3)),
    "stretch": dict(role="Stretch, the giant from the moon in Travelling (drawn 4 times as big; in the end he is a kid)", height=1.0, skin="#f0b98d",
                    hair="jax", hat=dict(kind="headband", color="#e11d2e", stripe="#ffffff"),
                    top=dict(kind="jersey", color="#e11d2e", trim="#ffffff", number="1"),
                    bottom=dict(kind="shorts", color="#e11d2e", shoes="#e11d2e", socks="#ffffff", cut=-0.3)),
}


def digits(text, u, v, size):
    """True where (u, v), both about -1..1, falls on the number."""
    im = Image.new("L", (400, 400), 0)
    f = ImageFont.truetype(os.path.join(P.ROOT, "assets", "fonts", FONT), int(400 * size))
    ImageDraw.Draw(im).text((200, 200), text, font=f, fill=255, anchor="mm")
    a = np.asarray(im)
    i, j = ((1 - v) * 200).astype(int).clip(0, 399), ((u + 1) * 200).astype(int).clip(0, 399)
    return a[i, j] > 128


FONT = "Montserrat-900.ttf"


def paint_top(part, x, y, z, n, S):
    t = S["top"]
    if t["kind"] != "jersey":
        return _top(part, x, y, z, n, S)
    skin, base, trim = rgb(S["skin"]), rgb(t["color"]), rgb(t["trim"])
    if part == "arm":
        out = np.tile(skin, (len(x), 1))
        out[np.abs(y + 0.55) < 0.07] = trim                                 # a sweatband
        return out
    out = np.tile(base, (len(x), 1))
    ax = np.abs(x)
    if abs(n[2]) > 0.5:
        deep = 0.55 if n[2] < 0 else 0.78                                   # neck: front lower than the back
        neck = (ax / 0.42) ** 2 + ((1.0 - y) / (1.0 - deep)) ** 2
        out[neck < 1.45] = trim
        out[neck < 1.0] = skin
        side = (y > 0.35) & (ax > 0.86 - 0.12 * (y - 0.35))
        out[(y > 0.3) & (ax > 0.80 - 0.12 * (y - 0.35))] = trim
        out[side] = skin
        out[digits(t["number"], -x if n[2] < 0 else x, (y + 0.22) / 1.0, 0.52)] = rgb("#ffffff")
    elif abs(n[0]) > 0.5:
        out[np.abs(z) < 0.16] = trim
        out[y > 0.3] = trim
        out[y > 0.38] = skin
    if n[1] > 0.5:
        out[:] = np.where((ax < 0.42)[:, None], skin, base)
    return out


def hat(h):
    if h["kind"] != "headband":
        return _hat(h)
    R = 0.80
    ring = lambda r, a, b: P._shell([P._ring(r - 0.12, r - 0.12, a), P._ring(r, r, a), P._ring(r, r, b), P._ring(r - 0.12, r - 0.12, b), P._ring(r - 0.12, r - 0.12, a)])  # noqa: E731
    return [P._acc("headband", ring(R, 0.26, 0.50), h["color"]), P._acc("headband stripe", ring(R + 0.015, 0.345, 0.415), h["stripe"])]


P.paint_top, P.hat = paint_top, hat
P.CAST.update(MINE)
if __name__ == "__main__":
    for q in sys.argv[1:] or MINE:
        P.build(q)
