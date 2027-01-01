"""Staging helpers for the plain true stories (examples/true2 ...): no magic, only what happened. Screen left = +x, the camera is at +y.
Sets and props: render/true_kit2.py; people: tools/true_cast2.py. Everything of true_stage is here too, the swimming of swim_staging is SS."""
import math

import true_stage as T1
from true_stage import *  # noqa: F401,F403
from true_stage import B as B_, H, pose, put
import swim_staging as SS

OLY, HOTEL, TOWNPOOL, UNDER, ROAD = "true_olympic", "true_hotel", "swim_pool", "swim_deep", "race_road"
PEOPLE = dict(eric=0.95, shorts=0.95, boss=1.05, coach=1.1, lred=0.95, lblue=0.95, kid1=0.82, kid2=0.78, kid3=0.82, runner=0.95, mia=0.85, ben=0.85, zoe=0.85)
H.CAST.update(eric="eric", shorts="eric_shorts", boss="eric_coach", coach="pool_coach", lred="lane_red", lblue="lane_blue", kid1="team_1", kid2="team_2", kid3="team_3", runner="bare_runner",
              mia="mia", ben="ben", zoe="zoe")
H.SIZE.update(PEOPLE)
SS.SIZE.update(PEOPLE)
BLOCK_Y, BLOCK_Z = -105.6, 2.2
PIN = (0.994, 0.62, 8.685)                                        # Equatorial Guinea on africa_map
SHRUG = {"arms.swing": [52, 52], "arms.raise": [40, 40], "larm.twist": -30, "rarm.twist": 30, "head.tilt": 8}
READY = {"torso.pitch": 52, "arms.swing": [66, 66], "head.nod": -40, "lleg.swing": 14, "rleg.swing": -12}
DIVE = {"torso.pitch": 84, "arms.swing": [176, 176], "arms.raise": [-10, -10], "head.nod": -40, "legs.swing": [-4, -4]}
PANT = {"torso.pitch": 26, "arms.swing": [34, 34], "head.nod": -14}
WORRY = {"arms.swing": [152, 152], "arms.raise": [-36, -36], "torso.pitch": 6}
STAND = {"arms.swing": [6, 6], "arms.raise": [8, 8], "legs.swing": [0, 0], "torso.pitch": 0}


CLEAR = {"haze": None}                                            # no mist in the big hall


def B(text, set_, look=None, roof=True, **kw):
    if set_ == OLY and look is None:
        look = CLEAR
    b = B_(text, set_, look, **kw)
    lib = {OLY: "oly_water", HOTEL: "hotel_water", TOWNPOOL: "pool_water"}.get(set_)
    if lib:
        P = []
        for i in range(int(b.end / 0.25) + 2):
            t = 0.25 * i
            P.append([t, 0, 0, 0, round(-0.3 + 0.05 * math.sin(3.1 * t), 3)])
        b.prop(lib, (0, 0, -0.3), name="h2o", path=P)
    if set_ == OLY:
        b.prop("sydney_sign", (0, -111.5, 20.0), name="sign", scale=0.72)
        if roof:                                                  # a number = the roof goes away then (for a view from high up)
            b.prop("oly_roof", (0, 0, 0), name="roof", **({} if roof is True else {"hide": round(b.w(int(roof)) - 0.04, 3)}))
    return b


def swim(b, who, stroke, p, q=None, step=0.3, face="grin", t1=None, depth=1.5, wash=1.0, loud=0.3, yaw=0):
    return SS.swim(b, who, stroke, p, q, 0, t1, depth, step, yaw, face, wash, loud)


def on_block(b, who, x, face, p=STAND):
    b.d["place"][who] = [x, BLOCK_Y, 0, -BLOCK_Z]
    pose(b, who, 0, p, face)
    return b


def dive(b, who, t, x, y1=-98.5, T=0.5, face="scream", s=1.2):
    """Off the block and into the water."""
    pose(b, who, t, DIVE, face)
    b.do(who, "glide", t, to=[x, y1], dur=T).do(who, "sink", t, to=-BLOCK_Z - 1.5, dur=round(0.4 * T, 3)).do(who, "sink", t + 0.45 * T, to=3.4, dur=round(0.55 * T, 3))
    b.sfx("whoosh", t, 0.7)
    return SS.splash(b, t + 0.86 * T, x, y1 + 1.2, s)


def cheer(b, who, t, k=0, step=0.26):
    """Jumps up and down with both arms up."""
    n = 0
    while t < b.end:
        pose(b, who, t, {"arms.swing": [170, 170], "arms.raise": [-20 - 8 * ((n + k) % 2)] * 2, "torso.roll": 5 if (n + k) % 2 else -5}, "joy")
        b.do(who, "sink", t, to=-0.7 if (n + k) % 2 else 0.0, dur=round(step * 0.9, 3))
        t, n = t + step, n + 1
    return b


def drop_pin(b, at, t):
    """The pin lands on the map (the map stands at `at`)."""
    x, y, z = at[0] + PIN[0], at[1] + PIN[1], at[2] + PIN[2]
    P = [[round(t - 0.24 + 0.04 * i, 3), x, round(y + 3.0 * (1 - i / 6), 3), 0, round(z + 9 * (1 - (i / 6) ** 1.5), 3), 0, 1.25] for i in range(7)]
    P += [[round(t + 0.07, 3), x, y, 0, z, 9, 1.4], [round(t + 0.15, 3), x, y, 0, z, 0, 1.25], [round(b.end + 0.1, 3), x, y, 0, z, 0, 1.25]]
    b.prop("map_pin", (x, y, z), name="pin", path=P, scale=1.25, show=round(t - 0.24, 3))
    return b.sfx("whoosh", t - 0.2, 0.6).sfx("wood_knock", t, 0.9).sfx("ui_pop", t, 0.7)


def finish(**kw):
    for bt in SS.plan_writer.beats:
        first = []
        for k in bt.get("do", []):                                # already in the pose on the first frame, not standing up first
            if k["do"] == "pose" and not isinstance(k["at"], str) and k["at"] <= 0.001:
                k["at"], k["now"] = 0.0, True
                if k.get("face"):
                    first.append({"who": k["who"], "do": "face", "at": 0.0, "face": k["face"]})
        bt["do"] = first + bt.get("do", [])
        for p in bt.get("props", []):
            if p.get("path") and p["path"][0][0] < 0:
                p["path"] = [k for k in p["path"] if k[0] >= 0]
    T1.finish(**kw)
