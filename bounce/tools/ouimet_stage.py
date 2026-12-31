"""Staging helpers for the true sports stories (examples/ouimet/make_plan.py). Screen left = +x, the camera is at +y.
Characters tools/ouimet_cast.py, things render/bag_kit.py. Everything of hoops_stage2 is here too (put, stride, fly, touch ...)."""
import hoops_stage2 as H2
from hoops_stage2 import *  # noqa: F401,F403
from hoops_stage2 import B as B_, H, open_clip, put, stride, touch  # noqa: F401
from hoops_stage2 import finish as _finish

LOT, TEE, GREEN, CLUB, SCHOOL = "town_lot", "golf_tee", "golf_green", "golf_club", "school_front"
RED, GOLD, WHITE = "#ff1f2e", "#facc15", "#ffffff"
GIANT = 3.4                                                # 18 studs high
H.CAST.update(harry="harry", ted="ted", francis="francis", eddie="eddie", expert="gary", lad="kai", boss1="mulligan", boss2="principal", boss3="doctor_suit",
              gus="gus", dot="dot", jo="jo", kit="kit", earl="earl", max="max")
H.CAST["boss3"] = "mayor_nohat"
H.SIZE.update(harry=GIANT, ted=GIANT, francis=0.98, eddie=0.52, expert=1.12, lad=0.95, boss1=1.25, boss2=1.25, boss3=1.25, gus=0.95, dot=0.95, jo=0.95, kit=0.95, earl=0.95, max=0.95)
SIZE = H.SIZE
HIPS, UPS = "hips", "both_arms_up"
CLAP = ({"arms.swing": [84, 84], "arms.raise": [10, 10]}, {"arms.swing": [84, 84], "arms.raise": [-22, -22]})
GRAB = {"arms.swing": [84, 84], "arms.raise": [-8, -8], "torso.pitch": 14}
STOP = {"larm.swing": 92, "rarm.swing": 92, "arms.raise": [40, 40], "torso.pitch": -4}
STRAP = {"rarm.swing": 34, "rarm.raise": -16, "larm.swing": 6}


def B(text, set_=TEE, **kw):
    return B_(text, set_, **kw)


def pose(b, who, t, p, face=None):
    return b.do(who, "pose", max(0.0, t), pose=p, keep=True, **({"face": face} if face else {}))


def cycle(b, who, poses, t0=0.0, t1=None, step=0.3, face=None):
    t, i, t1 = t0, 0, b.end - 0.05 if t1 is None else t1
    while t < t1:
        pose(b, who, t, poses[i % len(poses)], face)
        t, i = t + step, i + 1
    return b


def bag(b, who="eddie", s=1.0, **kw):
    """The big old golf bag on somebody's back: it goes where they go."""
    b.d.setdefault("props", []).append(dict(prop="bag_back", name="bag_" + who, pos=[*b.d["place"][who][:2], 0], wear=who, z=0.0, scale=s, **kw))
    return b


def slam(b, lib, x, y, t, s=1.0, h=26.0, T=0.26, loud=1.0, yaw=0, name=None, out=None):
    """Something heavy (a giant leg, a board) drops out of the sky and lands at t. out: it is lifted away again from that time."""
    P = []
    for i in range(7):
        u = i / 6
        q = t - T + T * u
        if q >= 0:
            P.append([q, x, y, yaw, h * (1 - u * u), 0, s])
    if not P or P[0][0] > 0:
        z0 = h * (1 - max(0.0, min(1.0, 1 + (0 - t) / T)) ** 2) if t - T < 0 else h
        P = [[0.0, x, y, yaw, z0, 0, s]] + P
    P += [[t + 0.06, x, y, yaw, 0.35 * s, 0, s], [t + 0.13, x, y, yaw, 0, 0, s]]
    if out is not None:
        P += [[out, x, y, yaw, 0, 0, s], [out + 0.3, x, y, yaw, 70, 0, s]]
    P.append([max(b.end, P[-1][0]) + 0.2] + P[-1][1:])
    P = [[round(p[0], 3)] + [round(v, 3) for v in p[1:]] for p in P]
    P = [p for i, p in enumerate(P) if not i or p[0] > P[i - 1][0]]
    b.prop(lib, (x, y, P[0][4]), name=name or lib, scale=s, yaw=yaw, path=P, **({"show": round(t - T, 3)} if t > T else {}))
    return b.fx("dust", t, x, y - 3.4 * s, 0.2, 0.5).sfx("whoosh", max(0, t - T), 0.8 * loud).sfx("thud", t, loud).sfx("metal_heavy", t, 0.35 * loud)


def pop(b, lib, x, y, z, t, s=1.0, yaw=0, name=None, hide=None, sound="ui_pop", loud=0.8):
    """Something pops in at t: small, too big, right."""
    P = [[0, x, y, yaw, z, 0, 0.1 * s], [round(t, 3), x, y, yaw, z, 0, 0.3 * s], [round(t + 0.09, 3), x, y, yaw, z, 0, 1.28 * s], [round(t + 0.18, 3), x, y, yaw, z, 0, s], [round(max(b.end, t + 0.2) + 0.2, 3), x, y, yaw, z, 0, s]]
    P = [p for i, p in enumerate(P) if not i or p[0] > P[i - 1][0]]
    b.prop(lib, (x, y, z), name=name or lib, scale=s, yaw=yaw, show=round(t, 3), path=P, **({"hide": round(hide, 3)} if hide else {}))
    return b.sfx(sound, t, loud).fx("sparkle", t, x, y + 0.8, z + 1.6 * s)


def finish(**kw):
    import plan_writer
    for b in plan_writer.beats:                            # the small caddie is filmed close up: dust balls would look like snowballs
        for a in b["do"]:
            if a["do"] == "hop":
                a["puff"] = 0
    _finish(**kw)
