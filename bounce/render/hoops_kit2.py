"""Basketball kit for "Travelling", episodes 2 to 5 (episode 1: hoops_kit.py).

Props: clock_2000 / clock_0200 / clock_0010m / clock_0024 / clock_0010 / clock_0005 ... clock_0001 (the giant clock with other times), ball_mountain (a heap of
flat lost balls, 13 wide, 8 high), flat_ball, zeke_ball (writing: ZEKE), donut (4.6 wide, stands up), old_sock, mailbox, mailbox_flat, car_flat, big_moon (radius 15).
"""
import math
import random

import hoops_kit as H
from hoops_kit import ORANGE, SEAM

TIMES = {"clock_2000": "20:00", "clock_0200": "02:00", "clock_0010m": "00:10", "clock_0024": "0:24", "clock_0010": "0:10", "clock_0005": "0:05",
         "clock_0004": "0:04", "clock_0003": "0:03", "clock_0002": "0:02", "clock_0001": "0:01"}


def _clock(text):
    def f(k):
        H._clock(k, text, "#ff2b2b")
    return f


def flat_ball(k):
    """No air: a saggy pancake."""
    k.sphere(0.95, (0, 0, 0.3), "#d9712a", scale=(1.0, 1.0, 0.36), rough=0.75)
    k.sphere(0.5, (0.1, 0.1, 0.56), "#b85a1c", scale=(1.0, 0.8, 0.22), rough=0.8)
    k.torus(0.93, 0.035, (0, 0, 0.3), SEAM, seg=30, ring=6)


def ball_mountain(k):
    rng = random.Random(11)
    cols = (ORANGE, "#d9712a", "#e58a3c", "#c9621f", "#f2a24a", "#8fb7e8", "#e25b5b")
    k.sphere(1.0, (0, 0, -0.4), "#a8501a", scale=(6.0, 4.4, 7.2), rough=0.9)
    for ring in range(9):
        z = 0.35 + ring * 0.92
        u = math.sqrt(max(0.0, 1 - ((z + 0.4) / 7.6) ** 2))
        n = max(1, int(2 * math.pi * 5.4 * u / 1.75))
        for i in range(n):
            a = 2 * math.pi * (i + 0.5 * (ring % 2)) / n + rng.uniform(-0.1, 0.1)
            r = rng.uniform(0.85, 1.15)
            p = (6.1 * u * math.cos(a), 4.5 * u * math.sin(a), z + rng.uniform(-0.15, 0.15))
            k.sphere(r, p, rng.choice(cols), scale=(1.0, 1.0, rng.uniform(0.5, 0.75)), rough=0.75)
    k.sphere(1.05, (0, 0.2, 7.7), ORANGE, scale=(1, 1, 0.6), rough=0.7)


def zeke_ball(k):
    import mini_kit2
    H.basketball(k, writing="ZEKE")
    mini_kit2._wrapped(k, "ZEKE", 0.5, 0.28, "#ffffff", r=0.75)


def donut(k):
    k.torus(1.55, 0.80, (0, 0, 2.35), "#d9a05b", rot=(90, 0, 0), seg=40, rough=0.8)
    k.torus(1.55, 0.72, (0, 0.17, 2.35), "#ff7fb6", rot=(90, 0, 0), seg=40, rough=0.35)
    rng = random.Random(3)
    for i in range(38):
        a, r = rng.uniform(0, 6.283), rng.uniform(1.15, 1.95)
        y = 0.17 + 0.72 * math.sqrt(max(0.05, 1 - ((r - 1.55) / 0.72) ** 2))
        k.box((0.26, 0.1, 0.1), (r * math.cos(a), y, 2.35 + r * math.sin(a)), rng.choice(("#ffffff", "#ffe14d", "#5cc8ff", "#7ee081")), rot=(0, rng.uniform(0, 180), 0), bevel=0.03)


def old_sock(k):
    c, d = "#e9e4cf", "#b9c26a"
    k.cyl(0.62, 2.6, (0, 0, 2.6), c, sides=24, rough=1.0, bevel=0.1)
    k.cyl(0.70, 0.5, (0, 0, 3.75), "#7fae4a", sides=24, rough=1.0, bevel=0.1)
    k.cyl(0.65, 0.22, (0, 0, 3.1), "#7fae4a", sides=24, rough=1.0, bevel=0)
    k.sphere(0.72, (0, 0.05, 1.0), c, rough=1.0)
    k.sphere(0.68, (0, 0.85, 0.72), c, scale=(0.95, 1.5, 0.95), rough=1.0)
    k.sphere(0.6, (0, 1.6, 0.66), "#7fae4a", scale=(1, 0.8, 0.95), rough=1.0)
    for p in ((0.35, 1.75, 1.0), (-0.45, 0.4, 1.35), (0.5, 0.2, 2.2)):
        k.sphere(0.24, p, d, rough=1.0)
    for i in range(3):                                                        # the smell
        for j in range(4):
            k.sphere(0.13, (-1.1 + 1.1 * i + 0.22 * math.sin(1.7 * j + i), 0.2, 4.5 + 0.42 * j), "#a3d13a", emit=0.5)


def mailbox(k):
    k.box((0.4, 0.4, 2.4), (0, 0, 1.2), "#8a5a33", bevel=0.05)
    k.box((1.5, 2.2, 1.0), (0, 0.1, 2.8), "#3b82f6", bevel=0.1)
    k.cyl(0.75, 2.2, (0, 0.1, 3.3), "#3b82f6", rot=(90, 0, 0), sides=24)
    k.box((1.1, 0.06, 0.14), (0, 1.22, 3.1), "#0f2f66", bevel=0)
    k.box((0.1, 0.5, 0.9), (0.85, 0.3, 3.5), "#ef4444", bevel=0.03)


def mailbox_flat(k):
    k.box((2.6, 3.2, 0.16), (0, 0, 0.1), "#3b82f6", bevel=0.04)
    k.box((0.9, 1.4, 0.12), (1.7, 0.6, 0.08), "#8a5a33", rot=(0, 0, 25), bevel=0.02)
    k.box((0.8, 0.5, 0.1), (-1.2, 1.4, 0.2), "#ef4444", rot=(0, 0, -20), bevel=0.02)
    for (x, y, r) in ((0.4, 2.2, 14), (-1.6, 2.4, -20), (1.5, 2.5, 40)):
        k.box((0.9, 0.6, 0.05), (x, y, 0.08), "#ffffff", rot=(0, 0, r), bevel=0)


def car_flat(k):
    k.box((4.6, 7.0, 0.3), (0, 0, 0.28), "#22c55e", bevel=0.12)
    k.box((3.4, 2.4, 0.16), (0, -0.2, 0.48), "#cfeaff", bevel=0.05)
    for sx in (-1, 1):
        for y in (-2.4, 2.4):
            k.cyl(0.95, 0.2, (sx * 2.7, y, 0.14), "#111827", sides=24, bevel=0.04)
        k.cyl(0.4, 0.08, (sx * 1.5, 3.3, 0.46), "#fff3b0", sides=20, bevel=0)


def big_moon(k):
    """The moon, far too close to the town (radius 15, origin = the centre)."""
    k.sphere(15, (0, 0, 0), "#d9dce8", rough=1.0, emit=0.55)
    rng = random.Random(5)
    for (u, v, r) in ((-0.35, 0.4, 3.4), (0.4, 0.3, 2.6), (0.05, -0.1, 3.9), (-0.55, -0.3, 2.3), (0.5, -0.45, 3.0), (-0.1, 0.72, 2.0), (-0.15, -0.68, 2.6), (0.72, 0.0, 1.8)):
        d = math.sqrt(max(0.05, 1 - u * u - v * v))
        k.sphere(r, (15 * u, 15 * d - 0.35 * r, 15 * v), "#b4b8ca", scale=(1, 0.42, 1), rough=1.0, emit=0.35)
        k.sphere(r * 0.7, (15 * u, 15 * d - 0.12 * r, 15 * v), "#a3a7bb", scale=(1, 0.42, 1), rough=1.0, emit=0.3)


PROPS = {f.__name__: f for f in (big_moon, flat_ball, ball_mountain, zeke_ball, donut, old_sock, mailbox, mailbox_flat, car_flat)}
PROPS.update({n: _clock(t) for n, t in TIMES.items()})
