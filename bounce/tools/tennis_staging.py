"""Building blocks for the tennis series "Out!" (the ball, the call, things that vanish and come back). Used by examples/tennis*/make_plan.py.
`b` is always a plan_writer.B beat. On screen +x is on the LEFT (the camera looks from +y)."""
import plan_writer
from football_staging import *  # noqa: F401,F403
from football_staging import cycle, faces, finish, fly, pose, puff as _puff, rings  # noqa: F401

COURT, WHITE_COURT, EMPTY_COURT, NIGHT, FIRST, HOME, HILL = ("tennis_court", "tennis_white", "tennis_empty", "tennis_night", "tennis_first", "tennis_home", "tennis_hill")
YEL, RED, GREEN, WHT, BLUE, PINK = "#e4ff3a", "#ff2b3d", "#3ee06a", "#f8fafc", "#38bdf8", "#ff5fa8"
SAFE = {"arms.swing": [8, 8], "arms.raise": [84, 84], "torso.pitch": -4}              # "in!": both arms flat out
OUT_ARM = {"rarm.swing": 20, "rarm.raise": 95, "head.nod": -6}
UP_HAND = {"rarm.swing": 172, "rarm.raise": -4}
READY = {"rarm.swing": 62, "larm.swing": 40, "torso.pitch": 8}
BACK = {"larm.swing": 150, "rarm.swing": -70, "torso.pitch": 10}
TOP = {"larm.swing": 40, "rarm.swing": 170, "torso.pitch": 0}
THRU = {"larm.swing": -20, "rarm.swing": 58, "torso.pitch": -16}
LOOK_DOWN = {"head.nod": 26, "torso.pitch": 8}
BROLLY = {"arms.swing": [150, 150], "arms.raise": [-10, -10]}


def T(b, word, off=0.0, nth=1):
    """When a word of the line is said (seconds from the beat's start): T(b, "bakery")."""
    n = 0
    for i, w in enumerate(b.d["text"].split()):
        if w.strip('".,!?').lower() == word.lower():
            n += 1
            if n == nth:
                return b.w(i, off)
    raise ValueError("%r is not in %r" % (word, b.d["text"]))


def ball(b, *legs, lib="tennis_ball", scale=1.6, r=0.45, show=0.0, hide=None, spin=800, name="ball", yaw=0):
    """legs (t0, t1, (x, y, z), (x, y, z), arc height); z = height of the ball's underside."""
    path = []
    for (a, e, p, q, h) in legs:
        n = max(2, int((e - a) * 24)) if p != q else 1
        for i in range(n + 1):
            u, t = i / n, a + (e - a) * i / n
            if path and t <= path[-1][0]:
                continue
            path.append([round(t, 3)] + [round(p[k] + (q[k] - p[k]) * u, 3) for k in (0, 1)]
                        + [yaw, round(p[2] + (q[2] - p[2]) * u + 4 * h * u * (1 - u) + r * scale, 3), round(-spin * (t - e) % 360, 1) if p != q else 0.0])
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop(lib, legs[0][2], name=name, path=path, show=round(show, 3), scale=scale, **kw)


def rest(b, lib, x, y, z=0.0, **kw):
    return b.prop(lib, (x, y, z), name=kw.pop("name", lib), **kw)


def swing(b, who, t, face="furious", loud=0.9):
    """A big overhead hit; the ball leaves the racket at t."""
    if t > 0.3:
        pose(b, who, t - 0.38, BACK, face)
    pose(b, who, max(0, t - 0.09), TOP, "scream")
    pose(b, who, t + 0.05, THRU)
    return b.sfx("racket_hit", t, loud).sfx("whoosh", max(0, t - 0.1), 0.5)


def holds(b, who, item="racket", until=None):
    return b.do(who, "hold", 0, item=item, arm="down", **({} if until is None else {"until": round(until, 3)}))


def puff(b, t, x, y, s=1.0, z=0.0, life=0.62):
    return _puff(b, t, x, y, s, z, lib="out_puff", life=life)


def out(b, t, x, y, z=8.0, size=1.3, hide=None, text="OUT!", color=RED):
    """The call, written large."""
    return b.sign(text, (x, y, z), t, hide, size, color).sfx("thud", t, 0.8)


def lose(b, lib, x, y, t, s=2.4, z=0.0, n=1, **kw):
    """A thing (or a building) is there, then it is not."""
    b.prop(lib, (x, y, 0), name=kw.pop("name", lib), hide=round(t + 0.06, 3), **kw)
    puff(b, t, x, y + 2.0, s, z)
    return b.fx("dust", t, x, y + 3, 0.4)


def back(b, lib, x, y, t, scale=1.0, yaw=0, z=0.0, **kw):
    """It pops up again: too big for a moment, then right."""
    keys = [[t, 0.05], [t + 0.1, 1.16], [t + 0.2, 0.94], [t + 0.3, 1.0], [b.end + 0.1, 1.0]]
    b.prop(lib, (x, y, z), name=kw.pop("name", lib), show=round(t, 3), path=[[round(a, 3), x, y, yaw, z, 0, round(k * scale, 3)] for a, k in keys if a <= b.end + 0.1], **kw)
    b.fx("sparkle", t + 0.05, x - 3, y + 5, 5).fx("sparkle", t + 0.15, x + 3, y + 5, 3).fx("dust", t, x, y + 4, 0.4)
    return b.sfx("ui_pop", t, 1.0).sfx("boing", t + 0.02, 0.5)


def bob(b, lib, x, y, z=0.0, amp=0.5, step=0.2, yaw=0, scale=1.0, t0=0.0, **kw):
    n = int((b.end - t0) / step) + 2
    return b.prop(lib, (x, y, z), name=kw.pop("name", lib), scale=scale,
                  path=[[round(t0 + i * step, 3), x, y, yaw, z + (amp if i % 2 else 0), 0, scale] for i in range(n)], **kw)


def jumpers(b, names, t0, t1=None, step=0.42, face="joy"):
    """Several people jumping for joy, not all at once."""
    for k, n in enumerate(names):
        t = t0 + 0.07 * k
        pose(b, n, max(0, t - 0.05), "both_arms_up", face)
        while t < (t1 or b.end) - 0.3:
            b.do(n, "hop", t, face=face)
            t += step
    return b


def part(b, n, x=0.0, y=-1.0, z=9.2, t=0.0, hide=None):
    return b.sign("PART %d" % n, (x, y, z), t, hide, 0.9, GOLD)


GOLD = "#facc15"


def shake(b, who, t0=0.0, t1=None, amp=4, step=0.1, face=None):
    return cycle(b, who, ({"torso.roll": amp}, {"torso.roll": -amp}), t0, t1, step, face)


def number(b, who, n, t=0.0, color=GOLD, size=1.0):
    """The number over somebody's head (they must stand still)."""
    x, y = b.d["place"][who][:2]
    return b.sign(str(n), (x, y, b.d.get("_nz", {}).get(who, 7.2)), t, None, size, color)
