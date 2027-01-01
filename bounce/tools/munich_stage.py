"""Staging helpers for the true story of Lasse Viren (examples/true4). Everything of rome_stage is here too. Screen left = +x, the camera is at +y.
Sets and props: bounce/parts/munich.md; people: tools/munich_cast.py."""
import rome_stage as R
from rome_stage import *  # noqa: F401,F403
from rome_stage import B_, CLEAR, H, SS, go, pose, put  # noqa: F401

STADIUM, FINLAND, CITY = "munich_track", "finland_snow", "montreal_road"
H.CAST.update(lasse="fall_runner", cop="lasse_police", star="munich_champ", yel="munich_run1", grn="munich_run2", pur="munich_run3", blu="rome_run1", flop="flop_jumper")
PEOPLE = dict(lasse=0.95, cop=0.95, star=0.95, yel=0.95, grn=0.95, pur=0.95, blu=0.95, flop=0.95)
H.SIZE.update(PEOPLE)
SS.SIZE.update(PEOPLE)
FLAT = {"torso.pitch": 90, "arms.swing": [168, 168], "arms.raise": [22, 22], "lleg.swing": -6, "rleg.swing": 6, "head.nod": -16}
PUSH = {"torso.pitch": 52, "arms.swing": [54, 54], "arms.raise": [10, 10], "head.nod": -58, "lleg.swing": -6, "rleg.swing": 6}


def B(text, set_=STADIUM, look="day", sign="munich_sign", **kw):
    b = B_(text, set_, CLEAR if set_ in (STADIUM, CITY) and look == "day" else look, **kw)
    if set_ == STADIUM and sign:
        b.prop(sign, (0, -103.5, 24.0), name="sign_stadium", scale=0.9)
    return b


def flat(b, who, x, y, face="pain", yaw=0):
    """Already lying face down on the track, the head toward us."""
    put(b, who, x, y, yaw, face)
    return pose(b, who, 0, FLAT, face)


def medals(b, spots, t, step=0.12, s=0.42):
    """Gold medals pop up one after another: spots [(x, y, z), ...]."""
    for i, (x, y, z) in enumerate(spots):
        q = round(max(0.0, t + step * i), 3)
        b.prop("gold_medal", (x, y, z), name="medal%d" % i, **({"show": q} if q > 0 else {}),
               path=[[q, x, y, 0, z, 0, 0.1], [round(q + 0.1, 3), x, y, 0, z, 0, 1.25 * s], [round(q + 0.2, 3), x, y, 0, z, 0, s], [round(max(b.end, q + 0.2) + 0.1, 3), x, y, 0, z, 0, s]])
        b.sfx("ding", q, 0.6)
    return b


def tape(b, t, y=0.0):
    """The ribbon across the track; it breaks at t and stays on the chest."""
    b.prop("tape", (0, y, 3.1), name="tape", scale=0.62, hide=round(t, 3))
    return b.prop("tape", (0, y + 1.9, 3.2), name="ribbon", scale=0.24, show=round(t, 3))
