"""Building blocks for the football episodes (the red card, the vanishing, the ball, the ground that opens...).
Used by examples/{two_yellows,offside_trap,penalties,full_time}/make_plan.py; `b` is always a plan_writer.B beat.
"""
import plan_writer
from plan_writer import B, open_clip, save  # noqa: F401  (the plan scripts import them from here)

PITCH, EMPTY, GARDEN, LOST, GATE, WHITE = "foot_pitch", "foot_empty", "foot_garden", "foot_lost", "foot_gate", "foot_white"
RED, GOLD, BLUE, WHT = "#ff1f2e", "#facc15", "#38bdf8", "#f8fafc"
CARD_UP = {"rarm.swing": 166, "rarm.raise": -4, "head.nod": -4}
OPEN_ARMS = {"arms.swing": [84, 84], "arms.raise": [34, 34]}
FINGER = {"rarm.swing": 168, "rarm.raise": 6, "head.tilt": 8, "larm.swing": 0, "larm.twist": 0, "larm.raise": 6}
OFFER = {"rarm.swing": 78, "head.nod": 6}
SHOUT = {"arms.swing": [150, 150], "arms.raise": [-24, -24], "torso.pitch": 10, "head.nod": -8}
KICK_BACK = {"rleg.swing": -48, "larm.swing": 50, "rarm.swing": -40, "torso.pitch": 8}
KICK = {"rleg.swing": 84, "larm.swing": -30, "rarm.swing": 70, "torso.pitch": -14}
LAUGH = ({"torso.pitch": -16, "head.nod": -14, "arms.swing": [30, 30]}, {"torso.pitch": 12, "head.nod": 6, "arms.swing": [44, 44]})
SWAY = ({"arms.swing": [160, 160], "arms.raise": [-52, 12], "torso.roll": 9}, {"arms.swing": [160, 160], "arms.raise": [12, -52], "torso.roll": -9})


def faces(b, **who):
    for n, f in who.items():
        b.do(n, "face", 0, face=f)
    return b


def pose(b, who, t, p, face=None):
    return b.do(who, "pose", t, pose=p, keep=True, **({"face": face} if face else {}))


def cycle(b, who, poses, t0=0.0, t1=None, step=0.42, face="joy"):
    t, i, t1 = t0, 0, b.end - 0.1 if t1 is None else t1
    while t < t1:
        pose(b, who, t, poses[i % len(poses)], face)
        t, i = t + step, i + 1
    return b


def card(b, who, t, face=None, item="yellow_card", loud=0.5):
    """who whips a card out and holds it up (stand at yaw 0 to -30, or it is seen edge-on)."""
    b.do(who, "hold", t, item=item, arm="down")
    pose(b, who, max(0, t - 0.04), CARD_UP, face).sfx("whoosh", max(0, t - 0.05), 0.6)
    return b.sfx("ref_whistle", t, loud) if loud else b


def puff(b, t, x, y, s=1.0, z=0.0, lib="red_puff", life=0.62):
    b.prop(lib, (x, y, z), name="puff", show=round(t, 3), hide=round(t + life, 3),
           path=[[round(t + a * life / 0.62, 3), x, y, 0, z + h, 0, k * s] for a, h, k in ((0, 0, 0.45), (0.08, 0, 1.08), (0.2, 0.1, 1.0), (0.42, 0.7, 0.85), (0.62, 1.6, 0.12))])
    return b.fx("sparkle", t, x, y + 1.5, z + 3 * s).sfx("punch_light", t, 0.8).sfx("ui_pop", t + 0.02, 0.9)


def gone(b, who, t, x, y, s=1.0, z=0.0):
    b.do(who, "hide", t)
    return puff(b, t, x, y, s, z)


def become(b, old, new, t, x, y, s=1.0, face="evil", lib="black_puff", life=0.5):
    """old turns into new inside a puff: both must be placed at the same spot."""
    b.do(old, "hide", t + 0.08).do(new, "show", t + 0.08).do(new, "face", t + 0.08, face=face)
    return puff(b, t, x, y, s, lib=lib, life=life)


def swallow(b, who, t, dur=0.4):
    """The ground opens under who."""
    b.do(who, "face", t, face="terror")
    pose(b, who, t, {"arms.swing": [165, 165], "arms.raise": [20, 20]}, "scream")
    b.do(who, "sink", t, to=8.5, dur=dur)
    x, y = b.d["place"][who][:2]
    for d in b.d["do"]:                                                       # it opens where who walked to
        if d["who"] == who and "to" in d and isinstance(d["to"], list) and d["at"] < t:
            x, y = d["to"]
    b.do(who, "hide", t + dur + 0.05)
    b.prop("pit", (x, y, 0), name="hole", show=round(t, 3))
    return b.fx("dust", t, x, y, 0.3).sfx("thud", t, 1.0).sfx("whoosh", t + 0.05, 1.0)


def fly(b, lib, *legs, show=0.0, hide=None, scale=1.0, spin=700, yaw=0, name="ball", face_up=False):
    """A ball (or any prop): legs (t0, t1, (x, y, z), (x, y, z), arc height); z = height of its underside. spin 0 = the face stays put."""
    path = []
    for (a, e, p, q, h) in legs:
        n = max(2, int((e - a) * 24))
        for i in range(n + 1):
            u = i / n
            t = a + (e - a) * u
            if path and t <= path[-1][0]:
                continue
            path.append([round(t, 3)] + [round(p[k] + (q[k] - p[k]) * u, 3) for k in (0, 1)] + [yaw, round(p[2] + (q[2] - p[2]) * u + 4 * h * u * (1 - u) + 0.72 * scale, 3),
                         round(-spin * (t - e) % 360, 1) if p != q else 0.0])
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop(lib, legs[0][2], name=name, path=path, show=round(show, 3), scale=scale, **kw)


def still(b, lib, x, y, z=0.0, **kw):
    return fly(b, lib, (0, b.end + 0.1, (x, y, z), (x, y, z), 0), **kw)


def fans(b, x, y, lib="fans", phase=0, yaw=0, name="singers"):
    n = int(b.end / 0.22) + 2
    return b.prop(lib, (x, y, 0), name=name, path=[[round(i * 0.22, 3), x, y, yaw, 0.75 if (i + phase) % 2 else 0.0] for i in range(n)])


def gate(b, y=-22.0, open_at=None, swing=100, dur=0.8, x=0.0):
    """The golden gate; its leaves swing towards us from open_at."""
    b.prop("gate_frame", (x, y, 0), name="gate")
    for sx in (-1, 1):
        shut = 0 if sx < 0 else 180
        kw = {}
        if open_at is not None:
            kw["path"] = [[0, x + sx * 4.4, y, shut, 0, 0], [round(open_at, 3), x + sx * 4.4, y, shut, 0, 0], [round(open_at + dur, 3), x + sx * 4.4, y, shut - sx * swing, 0, 0],
                          [round(max(b.end, open_at + dur) + 0.1, 3), x + sx * 4.4, y, shut - sx * swing, 0, 0]]
        b.prop("gate_leaf", (x + sx * 4.4, y, 0), name="leaf", yaw=shut, **kw)
    return b


def rings(b, t, x, y, z=4.3, n=4, size=4.4):
    for i in range(n):
        a = t + 0.18 * i
        if a < b.end - 0.05:
            b.prop("shout_ring", (x, y, z), name="ring", show=round(a, 3), hide=round(min(b.end, a + 0.45), 3),
                   path=[[round(a, 3), x, y, 0, z, 0, 0.5], [round(a + 0.45, 3), x, y + 0.6, 0, z + 0.2, 0, size]])
    return b.sfx("punch", t, 0.9).sfx("whoosh", t, 1.0)


def kick_ball(b, who, t, face="furious"):
    pose(b, who, max(0, t - 0.35), KICK_BACK, face)
    return pose(b, who, t - 0.05, KICK, "scream").sfx("punch", t, 1.0)


def ending(b, holders=(), item="yellow_card"):
    for n in holders:
        b.do(n, "hold", 0, item=item, arm="down")
        pose(b, n, 0, CARD_UP, "evil")
    return b.sfx("ui_confirm", b.w(2) if len(b.times) > 2 else 0.1, 0.7)


def finish(cast, extras=("ben", "zoe")):
    for bt in plan_writer.beats:                                              # a box must fit the tall frame's width too
        fr = {"prop:" + f["name"]: f["size"] for f in bt.get("frames", [])}
        for sh in bt["shots"]:
            if isinstance(sh["on"], str) and sh["on"] in fr and not isinstance(sh["size"], str):
                w, _d, h = fr[sh["on"]]
                sh["size"] = round(min(sh["size"], 0.56 * h / w), 3)
    save(cast, list(extras))
