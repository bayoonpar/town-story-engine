"""Staging helpers for the swimming series "Sink or Swim" (examples/swim1 ... swim5/make_plan.py). Screen left = +x, the camera is at +y.
The pool is x -14..14, y -34..-4; the water is at z -0.3. Poses of the strokes: swim_poses.py. Props and sets: render/swim_kit.py."""
import math

import mini_stage
import plan_writer
from mini_stage import finish as _finish, open_clip, put  # noqa: F401
from plan_writer import B as _B
from swim_poses import BACK, BACK_UP, CRAWL, DOGGY, FLOAT_STAR, FLY, FROG, KICK, SINK  # noqa: F401
from tennis_staging import T, cycle, dog as _dog, faces, hearts, hopper, pose, shake  # noqa: F401
from football_staging import puff as _puff

POOL, MOON, HUT, BOTTOM, UNDER, LOT = "swim_pool", "swim_moon", "swim_hut", "swim_bottom", "swim_deep", "town_lot"
RED, GOLD, GREEN, BLUE, WHT, ORANGE = "#ff2b3d", "#facc15", "#3ee06a", "#38bdf8", "#f8fafc", "#ff7a1a"
FINGER = {"rarm.swing": 168, "rarm.raise": -6, "head.tilt": 8}
POINT_US = {"rarm.swing": 96, "rarm.raise": 6, "torso.pitch": 6}
UP = {"arms.swing": [168, 168], "arms.raise": [-14, -14]}
SHOUT = {"arms.swing": [150, 150], "arms.raise": [-24, -24], "torso.pitch": 10, "head.nod": -8}
FLEX = {"arms.swing": [30, 30], "arms.raise": [92, 92]}
HOLD_JAR = {"arms.swing": [78, 78], "arms.raise": [-12, -12]}
CARRY = {"arms.swing": [84, 84], "arms.raise": [-6, -6], "torso.pitch": -4}
SIZE = dict(milo=0.78, bare=0.78, kai=0.96, tkai=0.42, baby=0.42, jax=0.95, guard=1.15, real=1.15, gran=1.0, kidgran=0.7, mia=0.85, ben=0.85, zoe=0.85, baker=1.0, postman=1.0, mayor=1.0, teacher=1.05)
CAST = dict(milo="milo_swim", bare="milo_bare", kai="kai_swim", tkai="kai_swim", baby="kai_baby", jax="jax_swim", guard="lifeguard", real="guard_real", gran="gran_swim",
            kidgran="gran_swim", mia="mia", ben="ben", zoe="zoe", baker="lunchlady", postman="fogg", mayor="mayor", teacher="teacher")


def B(text, set_, **kw):
    b = _B(text, set_, no_pit=True, **kw)
    if set_ in (POOL, MOON) and not kw.pop("dry", False):
        water(b, set_)
    return b


def water(b, set_=POOL, keys=None, z=-0.3):
    """The pool is full; keys [(t, z), ...] = it goes up or down."""
    keys = keys or [(0, z), (b.end + 0.1, z)]
    b.d["props"] = [p for p in b.d.get("props", []) if p.get("name") != "h2o"]
    n = max(2, int(b.end / 0.25))
    P = []
    for i in range(n + 1):
        t = (b.end + 0.1) * i / n
        P.append([round(t, 3), round(0.35 * math.sin(1.7 * t), 3), round(0.3 * math.sin(1.3 * t + 1), 3), 0, round(at_(keys, t) + 0.05 * math.sin(3.1 * t), 3)])
    return b.prop("pool_water" if set_ == POOL else "pool_water_night", (0, 0, z), name="h2o", path=P)


def at_(keys, t):
    for a, c in zip(keys, keys[1:]):
        if a[0] <= t <= c[0]:
            return a[1] + (c[1] - a[1]) * (t - a[0]) / max(1e-6, c[0] - a[0])
    return keys[0][1] if t < keys[0][0] else keys[-1][1]


def splash(b, t, x, y, s=1.0, z=-0.4, loud=0.9, life=0.6):
    """A crown of water that jumps up at t."""
    b.prop("splash", (x, y, z), name="splash", show=round(max(0, t), 3), hide=round(max(0, t) + life, 3),
           path=[[round(max(0, t) + a * life / 0.6, 3), x, y, 0, z + h, 0, round(k * s, 3)] for a, h, k in ((0, 0, 0.35), (0.09, 0, 1.1), (0.22, 0.1, 1.25), (0.42, -0.4, 0.95), (0.6, -1.6, 0.3))])
    if t < 0:
        return b
    b.sfx("splash", t, loud)
    return b.sfx("thud", t, 0.6 * loud) if s > 1.2 else b


def foam(b, pts, s=1.0, show=0.0, hide=None, z=-0.25, name="foam"):
    """White water that goes with a swimmer: pts [(t, x, y), ...]."""
    P, t, i = [], pts[0][0], 0
    end = min(b.end + 0.1, pts[-1][0] + 0.01) if hide is None else hide
    while t <= max(end, pts[0][0] + 0.1):
        x, y = at_([(p[0], p[1]) for p in pts], t), at_([(p[0], p[2]) for p in pts], t)
        P.append([round(t, 3), round(x, 3), round(y, 3), round(40 * i % 360, 1), z, 0, round(s * (1.12 if i % 2 else 0.88), 3)])
        t, i = t + 0.09, i + 1
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop("foam", (pts[0][1], pts[0][2], z), name=name, path=P, scale=s, show=round(show, 3), **kw)


def swim(b, who, stroke, p, q=None, t0=0.0, t1=None, depth=1.5, step=0.3, yaw=0, face="grin", wash=1.0, loud=0.3):
    """`who` swims `stroke` (a list of poses) from p to q (x, y)."""
    t1 = b.end + 0.05 if t1 is None else t1
    q = q or p
    s = SIZE.get(who, 1.0)
    b.d["place"][who] = [p[0], p[1], yaw, depth * s]
    b.do(who, "face", 0, face=face)
    if q != p:
        b.do(who, "glide", t0, to=list(q), dur=round(t1 - t0, 3))
    k, t = 0, -step * 0.6
    while t < t1:
        pose(b, who, t, stroke[k % len(stroke)])
        if k % 2 == 0 and t >= 0 and loud and t < b.end:
            b.sfx("splash", t, loud)
        k, t = k + 1, t + step
    if wash:
        foam(b, [(0, *p), (t0, *p), (t1, *q)] if t0 > 0 else [(0, *p), (t1, *q)], wash * s)
    return b


def rise(b, who, t, up, dur=0.45):
    """`who` shoots up out of the water (up = how high the feet end)."""
    return b.do(who, "sink", t, to=-up, dur=dur)


def winged(b, who, t=None, scale=1.0, flap=3.6, z=0.0, lib="bfly_wings"):
    """Butterfly wings on somebody's back; t = they burst out then."""
    kw = {} if t is None else {"from": round(t, 3), "pop": round(t, 3), "show": round(t, 3)}
    b.prop(lib, (0, 0, 0), name="wings_" + who, wear=who, lift=True, scale=scale, flap=flap, z=z, **kw)
    if t is not None:
        x, y = b.d["place"][who][:2]
        b.sfx("whoosh", t, 1.0).sfx("sparkle", t + 0.03, 0.9)
    return b


def flyer(b, lib, pts, scale=1.0, show=0.0, hide=None, bob=0.35, rate=2.2, flap=5.0, name=None):
    """A butterfly person flies through pts [(t, x, y, z[, yaw]), ...]."""
    P, t = [], pts[0][0]
    pts = [tuple(p) + ((0,) if len(p) == 4 else ()) for p in pts]
    while t <= b.end + 0.1:
        v = [at_([(p[0], p[j]) for p in pts], t) for j in (1, 2, 3, 4)]
        P.append([round(t, 3), round(v[0] + 0.5 * bob * math.sin(2 * math.pi * rate * 0.5 * t), 3), round(v[1], 3), round(v[3], 2), round(v[2] + bob * math.sin(2 * math.pi * rate * t), 3), 0, scale])
        t += 1 / 12
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop(lib, pts[0][1:4], name=name or lib, path=P, scale=scale, show=round(show, 3), flap=flap, **kw)


def mover(b, lib, pts, scale=1.0, spin=0.0, name=None, show=0.0, hide=None, wob=0.0):
    """Anything along pts [(t, x, y, z[, yaw[, pitch[, scale]]]), ...] in straight lines; wob = it trembles."""
    P = []
    pts = [tuple(p) + (0, 0, scale)[len(p) - 4:] for p in pts]
    if pts[-1][0] < b.end + 0.1:
        pts.append((round(b.end + 0.1, 3),) + pts[-1][1:])
    t = pts[0][0]
    n = max(1, int((pts[-1][0] - t) * 24)) if spin or wob or len(pts) > 2 else len(pts) - 1
    for i in range(n + 1):
        q = t + (pts[-1][0] - t) * i / n
        v = [at_([(p[0], p[j]) for p in pts], q) for j in range(1, 7)]
        P.append([round(q, 3), round(v[0], 3), round(v[1], 3), round(v[3] + spin * (q - t) + (wob if i % 2 else -wob), 2), round(v[2], 3), round(v[4], 2), round(v[5], 3)])
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop(lib, pts[0][1:4], name=name or lib, path=P, scale=pts[0][6], show=round(show, 3), **kw)


def dog(b, keys, lib="milo_dog", scale=1.0, **kw):
    """Milo (or somebody else) as a dog: see tennis_staging.dog."""
    kw.setdefault("name", "dog")
    _dog(b, keys, scale, **kw)
    next(p for p in reversed(b.d["props"]) if p["prop"] == "ace_dog")["prop"] = lib
    return b


def dog_spot(keys, t, scale=1.0, up=3.7, fwd=1.35):
    """Where the top of the dog's head is at t: (x, y, z)."""
    x, y, yaw = (at_([(k[0], k[j]) for k in keys], t) for j in (1, 2, 3))
    a = math.radians(yaw)
    return x - math.sin(a) * fwd * scale, y + math.cos(a) * fwd * scale, up * scale


def poof(b, t, x, y, z=0.0, s=1.0):
    """Somebody turns into something: a white puff with sparks."""
    _puff(b, t, x, y, s, z, lib="magic_puff", life=0.55)
    return b.sfx("boing", t, 0.5)


def bubble(b, x, y, z, t=0.0, up=9.0, s=1.0, dur=2.4):
    return mover(b, "bubbles", [(t, x, y, z, 0, 0, s), (t + dur, x + 0.6, y, z + up, 90, 0, s * 1.2)], name="bubbles", show=t, hide=min(b.end, t + dur))


def walk(b, who, to, t0, t1, step=0.26, lift=28, sound="step_concrete"):
    """A steady walk in a straight line, face to the camera side (arms free for something else)."""
    b.do(who, "glide", t0, to=list(to), dur=round(t1 - t0, 3))
    k, t = 0, t0
    while t < t1 - 0.03:
        s = 1 if k % 2 else -1
        b.do(who, "pose", t, pose={"lleg.swing": lift * s, "rleg.swing": -lift * s}, keep=True).sfx(sound, t + step * 0.6, 0.55)
        k, t = k + 1, t + step
    return b.do(who, "pose", t1, pose={"legs.swing": [0, 0]}, keep=True)


def sizes(b, **kw):
    """Somebody is bigger or smaller in this beat only: sizes(b, milo=0.7)."""
    b.d.setdefault("sizes", dict(SIZE)).update(kw)
    return b


def touch(b, *pairs, t0=-1, t1="end"):
    for x, y in pairs:
        b.d.setdefault("contacts", []).append([x, y, t0, t1])
    return b


def bang(b, t, text, x, y, z, size=1.0, color=RED, hide=None):
    return b.sign(text, (x, y, z), t, hide, size, color).sfx("thud", t, 0.9)


def finish(**kw):
    mini_stage.BIG.clear()
    mini_stage.BIG.update(SIZE)
    for bt in plan_writer.beats:
        ps = bt.get("props", [])
        for i, p in enumerate(ps):                       # a splash that began before the cut starts at 0
            if p.get("path") and p["path"][0][0] < 0:
                p["path"] = [k for k in p["path"] if k[0] >= 0]
    _finish(cast=CAST, extras=("max", "dot"), **kw)


def arc(b, lib, *legs, scale=1.0, name=None, show=0.0, hide=None, end=None):
    """Something that jumps: legs (t0, t1, (x, y, z), (x, y, z), height, yaw0, yaw1, pitch0, pitch1); stays where it lands."""
    P = []
    for (a, e, p, q, h, y0, y1, r0, r1) in legs:
        n = max(2, int(round((e - a) * 24)))
        for i in range(n + 1):
            u = i / n
            t = round(a + (e - a) * u, 3)
            if P and t <= P[-1][0]:
                continue
            P.append([t] + [round(p[k] + (q[k] - p[k]) * u, 3) for k in (0, 1)] + [round(y0 + (y1 - y0) * u, 2), round(p[2] + (q[2] - p[2]) * u + 4 * h * u * (1 - u), 3), round(r0 + (r1 - r0) * u, 2), scale])
    if P[-1][0] < b.end:
        P.append([round(b.end + 0.1, 3)] + P[-1][1:])
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop(lib, legs[0][2], name=name or lib, path=P, scale=scale, show=round(show, 3), **kw)
