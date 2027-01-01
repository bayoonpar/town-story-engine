"""Staging helpers for true stories played at normal size, without magic (examples/napkin/make_plan.py). Screen left = +x, the camera is at +y, yaw > 0 turns towards screen right."""
import plan_writer
from football_staging import KICK, KICK_BACK  # noqa: F401
from plan_writer import B as B_
from plan_writer import open_clip, save  # noqa: F401
from tennis_staging import T, ball, cycle, pose  # noqa: F401

UPS, HIPS = "both_arms_up", "hips"
CHEER = (UPS, {"arms.swing": [120, 120], "arms.raise": [-20, -20]})
CLAP = ({"arms.swing": [84, 84], "arms.raise": [10, 10]}, {"arms.swing": [84, 84], "arms.raise": [-22, -22]})
FIST = {"rarm.swing": 128, "rarm.raise": -18, "larm.swing": 20, "legs.swing": [0, 0], "legs.raise": [0, 0], "torso.pitch": 0, "head.nod": 0}
SITF = {"legs.swing": [84, 84], "legs.raise": [8, 8], "torso.pitch": 10, "arms.swing": [34, 34], "head.nod": 2}
TACKLE = {"lleg.swing": -80, "rleg.swing": 80, "torso.pitch": -6, "arms.swing": [-30, 50], "arms.raise": [30, 30]}
RUN = ({"lleg.swing": 58, "rleg.swing": -46, "larm.swing": -50, "rarm.swing": 60, "torso.pitch": 12}, {"lleg.swing": -46, "rleg.swing": 58, "larm.swing": 60, "rarm.swing": -50, "torso.pitch": 12})
HOLD_UP = {"arms.swing": [160, 160], "arms.raise": [-16, -16]}


def B(text, set_, **kw):
    return B_(text, set_, no_pit=True, **kw)


def put(b, who, x, y, yaw=0, face=None):
    b.at(**{who: (x, y, yaw)})
    return b.do(who, "face", 0, face=face) if face else b


def early(b, who, p, face):
    """Already in this pose in the first picture of the scene."""
    return b.do(who, "pose", -0.6, pose=p, keep=True, face=face, early=True)


def bounce(b, who, t, h=0.8, face=None):
    """A little jump for joy without dust."""
    b.do(who, "sink", t, to=-h, dur=0.11).do(who, "sink", t + 0.14, to=0, dur=0.13)
    return b.do(who, "face", t, face=face) if face else b


def pop(b, lib, x, y, z, t, s=1.0, yaw=0, name=None, hide=None, sound="ui_pop", loud=0.8):
    """A thing pops in at t: small, too big, right."""
    P = [[0, x, y, yaw, z, 0, 0.1 * s], [round(t, 3), x, y, yaw, z, 0, 0.3 * s], [round(t + 0.09, 3), x, y, yaw, z, 0, 1.2 * s], [round(t + 0.18, 3), x, y, yaw, z, 0, s], [round(max(b.end, t + 0.2) + 0.2, 3), x, y, yaw, z, 0, s]]
    P = [p for i, p in enumerate(P) if not i or p[0] > P[i - 1][0]]
    b.prop(lib, (x, y, z), name=name or lib, scale=s, yaw=yaw, show=round(t, 3), path=P, **({"hide": round(hide, 3)} if hide else {}))
    return b.sfx(sound, t, loud) if sound else b


def still(b, lib, x, y, z=0.0, s=1.0, yaw=0, name=None, **kw):
    return b.prop(lib, (x, y, z), name=name or lib, scale=s, yaw=yaw, **kw)


def cheer(b, *names, t0=0.0, t1=None, poses=CHEER, step=0.26, face="joy"):
    for i, n in enumerate(names):
        cycle(b, n, poses if i % 2 else poses[::-1], t0 + 0.04 * i, t1, step, face)
    return b


def only(b, t, first=(), then=()):
    """first are there until t, then the others."""
    for n in first:
        b.do(n, "hide", t)
    for n in then:
        b.do(n, "hide", 0).do(n, "show", t)
    return b


def soccer(b, *legs, scale=1.0, **kw):
    """The football: legs (t0, t1, (x, y, z), (x, y, z), arc height)."""
    return ball(b, *legs, lib="soccer_ball", r=0.62, scale=scale, **kw)


def dribble(b, who, x0, x1, y, t0, t1, face="furious", s=1.0, step=0.13):
    """who runs from x0 to x1 (towards screen right) with the ball at their feet; already running in the first picture."""
    put(b, who, x0, y, 52, face)
    early(b, who, RUN[0], face)
    b.do(who, "glide", t0, to=[x1, y], dur=t1 - t0)
    cycle(b, who, RUN[::-1], t0 + 0.06, t1, step, face)
    return soccer(b, (t0, t1, (x0 - 1.5 * s, y + 0.5, 0), (x1 - 1.5 * s, y + 0.5, 0), 0), scale=0.8)


def tackle(b, who, x0, x1, y, t, dur=0.4, face="scream"):
    """who slides in from the right of the screen, and misses."""
    put(b, who, x0, y, -52, "furious")
    early(b, who, TACKLE, face)
    return b.do(who, "glide", t, to=[x1, y], dur=dur, ease="out").sfx("step_grass", t, 0.8).sfx("whoosh", t, 0.5)


def kick(b, who, t, face="furious", loud=1.0):
    """The ball leaves the foot at t."""
    if t > 0.22:
        pose(b, who, t - 0.22, KICK_BACK, face)
    else:
        early(b, who, KICK_BACK, face)
    return pose(b, who, max(0.0, t - 0.04), KICK, "scream").sfx("punch", t, loud)


def words_at(default, heights):
    """Keep the spoken words off the faces: {scene number: height (0 top, 1 bottom) or [[from second, height], ...]}."""
    for i, bt in enumerate(plan_writer.beats):
        bt["words_at"] = heights.get(i, default)
