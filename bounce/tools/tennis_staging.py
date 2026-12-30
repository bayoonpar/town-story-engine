"""Building blocks for the tennis series "Out!" (the ball, the call, things that vanish and come back). Used by examples/tennis*/make_plan.py.
`b` is always a plan_writer.B beat. On screen +x is on the LEFT (the camera looks from +y)."""
import plan_writer
import math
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


def hill_z(y):
    d = 1600 - (y + 46) ** 2
    return max(0.0, d ** 0.5 - 30) if d > 0 else 0.0


def dog(b, keys, scale=1.0, name="ace", show=0.0, hide=None, hops=True, wag=0.0, carry=None, carry_scale=1.0, carry_hide=None, ground=None, z0=0.0, reach=0.45):
    """Ace runs through keys [(t, x, y, yaw), ...] (yaw 0 faces the camera), hopping as he goes. wag > 0: he stays put and wiggles."""
    path, (t, end) = [], (keys[0][0], b.end + 0.1)
    i = 0
    while t <= end + 1e-6:
        k0 = max((k for k in keys if k[0] <= t + 1e-6), key=lambda k: k[0])
        nx = [k for k in keys if k[0] > t + 1e-6]
        if nx:
            u = (t - k0[0]) / (nx[0][0] - k0[0])
            x, y, yaw = (k0[j] + (nx[0][j] - k0[j]) * u for j in (1, 2, 3))
            run = abs(nx[0][1] - k0[1]) + abs(nx[0][2] - k0[2]) > 0.5
        else:
            (x, y, yaw), run = k0[1:4], False
        z = (0.55 * scale if i % 2 else 0.0) if run and hops else 0.0
        z += z0 + (ground(y) if ground else 0.0)
        path.append([round(t, 3), round(x, 3), round(y, 3), round(yaw + (wag * (-1) ** i if not run else 0), 2), round(z, 3), (-7 if i % 2 else 7) if run and hops else 0, scale])
        t, i = t + 0.13, i + 1
    kw = {} if hide is None else {"hide": round(hide, 3)}
    if carry:                                              # something in his mouth, turned to the camera
        cp = []
        for (tt, x, y, yaw, z, *_r) in path:
            a, r = math.radians(yaw), (2.7 + reach) * scale
            cp.append([tt, round(x - math.sin(a) * r, 3), round(y + math.cos(a) * r, 3), round(yaw * 0.25, 2), round(z + 1.75 * scale, 3), 0, carry_scale])
        ck = kw if carry_hide is None else {"hide": round(carry_hide, 3)}
        b.prop(carry, (cp[0][1], cp[0][2], cp[0][4]), name="carried", path=cp, scale=carry_scale, show=round(show, 3), **ck)
    return b.prop("ace_dog", (keys[0][1], keys[0][2], 0), name=name, path=path, scale=scale, show=round(show, 3), **kw)


def hearts(b, t, x, y, z=6.2, n=4, lib="tiny_heart"):
    for i in range(n):
        a, dx = t + 0.12 * i, (-0.9, 0.8, -0.3, 1.2, -1.3, 0.3)[i % 6]
        if a + 0.1 < b.end:
            b.prop(lib, (x + dx, y, z), name="heart", scale=0.5, show=round(a, 3), hide=round(min(b.end, a + 0.7), 3), path=[[round(a, 3), x + dx, y, 0, z, 0, 0.2], [round(a + 0.15, 3), x + dx, y, 0, z + 0.4, 0, 0.55], [round(a + 0.7, 3), x + dx * 1.3, y, 0, z + 1.9, 0, 0.4]])
    return b


def let(b, who, t, x, y=0.0, z=7.6, hide=None, size=1.1):
    """Somebody shouts "Let!"."""
    pose(b, who, max(0, t - 0.05), SHOUT, "scream")
    for i in range(2):                                     # two short rings behind the shouter: they never cover the sign or the next shot
        a = t + 0.12 * i
        if a < b.end - 0.1:
            b.prop("shout_ring", (x, y - 0.7, 4.4), name="ring", show=round(a, 3), hide=round(min(b.end, a + 0.3, (hide or 1e9) - 0.02), 3), path=[[round(a, 3), x, y - 0.7, 0, 4.4, 0, 0.5], [round(a + 0.3, 3), x, y - 0.7, 0, 4.5, 0, 2.6]])
    return b.sfx("punch", t, 0.9).sfx("whoosh", t, 1.0).sign("LET!", (x, y + 0.2, z), t, hide, size, BLUE)


def hopper(b, lib, keys, scale=1.0, h=0.9, step=0.16, name=None, show=0.0, yaw=0, z0=0.0, tilt=6):
    """A thing that comes hopping along by itself through keys [(t, x, y), ...]."""
    path, t, i = [], keys[0][0], 0
    while t <= b.end + 0.1:
        k0 = max((k for k in keys if k[0] <= t + 1e-6), key=lambda k: k[0])
        nx = [k for k in keys if k[0] > t + 1e-6]
        u = (t - k0[0]) / (nx[0][0] - k0[0]) if nx else 0
        x, y = (k0[j] + ((nx[0][j] - k0[j]) * u if nx else 0) for j in (1, 2))
        up = i % 2 if nx or i % 6 < 4 else 0
        path.append([round(t, 3), round(x, 3), round(y, 3), yaw + (tilt if i % 4 < 2 else -tilt), round(z0 + h * up, 3), 0, scale])
        t, i = t + step, i + 1
    return b.prop(lib, (keys[0][1], keys[0][2], z0), name=name or lib, path=path, scale=scale, show=round(show, 3))
