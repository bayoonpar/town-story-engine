"""Props of the basketball episode "Steal": clock_0100 (the giant clock at 1:00), peel_ball (ZEKE is peeling off), peel_ball2 (only one letter left, ? ? ? under it)."""
import math

import hoops_kit as H
import sets_school as K


def _letter(k, ch, a, z, size, col, roll=0.0, off=0.0, r=0.75):
    """One letter on the ball at the angle a (positive = screen left); roll = tilted, off = hanging away from it."""
    rr = math.sqrt(max(0.05, r * r - z * z)) + 0.05 + off
    t = K.text(ch, (0, 0, 0), size, col)
    t.parent = k.root
    t.location = (-rr * math.sin(a), rr * math.cos(a), z)
    t.rotation_euler = (t.rotation_euler[0] - math.asin(max(-1, min(1, z / r))) * 0.9, math.radians(roll), t.rotation_euler[2] + a)


def clock_0100(k):
    H._clock(k, "1:00", "#ff2b2b")


def _under(k, text="???"):
    for i, ch in enumerate(text):
        _letter(k, ch, (i - 1) * 0.56, 0.22, 0.56, "#3b0764")


def peel_ball(k):
    H.basketball(k, writing="ZEKE")
    for (ch, a, z, roll, off) in (("Z", -0.72, 0.30, -6, 0.0), ("E", -0.24, 0.24, 16, 0.05), ("K", 0.28, 0.02, 38, 0.14), ("E", 0.80, -0.22, 64, 0.2)):
        _letter(k, ch, a, z, 0.5, "#ffffff", roll, off)
    for (a, z) in ((0.24, 0.36), (0.76, 0.26)):
        _letter(k, "?", a, z, 0.44, "#3b0764")


def peel_ball2(k):
    H.basketball(k, writing="???")
    _under(k)
    _letter(k, "Z", -0.95, -0.12, 0.42, "#ffffff", -58, 0.16)
    _letter(k, "E", 0.9, -0.34, 0.4, "#ffffff", 76, 0.18)


PROPS = {f.__name__: f for f in (clock_0100, peel_ball, peel_ball2)}
