"""Writes plan.json for the TRUE story "The Shrinking Team" (Leicester City, champions at 5000-1 in 2016):
    python examples/leicester/make_plan.py bounce/clips/leicester
The people are made up. Screen left = +x, the camera is at +y. The team is purple, the giants are orange.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import mini_stage  # noqa: E402
from football_staging import *  # noqa: E402,F403
from football_staging import B, GOLD, LAUGH, OPEN_ARMS, cycle, faces, fans, fly, open_clip, pose  # noqa: E402

open_clip(sys.argv[1])
P, SNOW, ROOM, RINK, TOWN, KITCHEN = "lei_pitch", "lei_snow", "lei_lounge", "lei_rink", "town_lot", "box_kitchen"
TEAM = ("benny", "danny", "tansy", "pia", "bo")
CAST = {n: n for n in TEAM + ("sid", "gwen", "keeper", "mia", "kai", "ben", "zoe", "grandma", "lunchlady", "fogg", "referee", "skate_last", "skate_1", "skate_2", "skate_3", "skate_4")}
CAST["coach"] = "pe_teacher"
FEAR = {"arms.swing": [165, 165], "arms.raise": [20, 20], "head.nod": -16}
SEARCH = ({"rarm.swing": 148, "rarm.twist": 34, "head.turn": -34, "head.nod": -8}, {"rarm.swing": 148, "rarm.twist": 34, "head.turn": 34, "head.nod": -8})
CHEER = ({"arms.swing": [168, 168], "arms.raise": [-12, -12], "arms.twist": [0, 0], "head.nod": -8}, {"arms.swing": [138, 138], "arms.raise": [-2, -2], "arms.twist": [0, 0], "head.nod": 0})
SHIVER = ({"arms.swing": [72, 80], "arms.twist": [62, 58], "torso.roll": 3}, {"arms.swing": [72, 80], "arms.twist": [62, 58], "torso.roll": -3})
SKATE = ({"larm.swing": 60, "rarm.swing": -50, "lleg.swing": -34, "rleg.swing": 22, "torso.pitch": -24}, {"larm.swing": -50, "rarm.swing": 60, "lleg.swing": 22, "rleg.swing": -34, "torso.pitch": -24})
WOBBLE = ({"larm.raise": 96, "rarm.raise": 52, "torso.roll": 13, "lleg.raise": 20}, {"larm.raise": 52, "rarm.raise": 96, "torso.roll": -13, "rleg.raise": 20})


def size(b, **who):
    b.d.setdefault("sizes", {}).update(who)
    return b


def mates(b, *names):
    """These people may touch: they are squeezed together on purpose."""
    b.d.setdefault("contacts", []).extend([x, y, -1, "end"] for i, x in enumerate(names) for y in names[i + 1:])
    return b


def bump(b, who, t, h=0.9):
    """The ground shakes: who is thrown up a little (without the white dust balls of a hop)."""
    b.d["no_pit"] = True
    return b.do(who, "sink", t, to=-h, dur=0.1).do(who, "sink", t + 0.13, to=0, dur=0.12)


def cheer(b, *names, t0=0.0, t1=None, face="joy", step=0.24):
    for i, n in enumerate(names):
        cycle(b, n, CHEER if i % 2 else CHEER[::-1], t0 + 0.03 * i, t1, step, face)
    return b


def sofa(b, face="happy", **over):
    """The whole team on one sofa: three on the seat, two on its back."""
    for n, on, x, y in (("danny", "sofa1", 4.0, -4.9), ("benny", "sofa2", 0, -4.9), ("bo", "sofa3", -4.0, -4.9), ("tansy", "back1", 2.0, -7.0), ("pia", "back2", -2.0, -7.0)):
        b.d["place"][n] = [x, y, 0]
        b.do(n, "sit", -0.9, on=on, face=over.get(n, face))
        b.d["do"][-1]["at"] = -0.9
        b.do(n, "face", 0, face=over.get(n, face))
    size(b, danny=0.92, bo=0.92, benny=1.05, tansy=0.92, pia=0.92)
    return mates(b, *TEAM)


def tv(b, lib, t0=0.0, t1=None):
    return b.prop(lib, (-9.6, -0.6, 0), name=lib, yaw=-60, show=round(t0, 3), **({} if t1 is None else {"hide": round(t1, 3)}))


def screen(b, t, k=0.62, **kw):
    """The camera looks straight at the television; the score stays above the caption."""
    return b.shot(t, (-9.6, -0.6, 0.6, 7.6, 3, 5.0), k, -60, amount=0.12, **kw)


# ------------------------------------------------------------------ the rule
b = B("In this town, if nobody believes in you, you shrink.", P)
s, h = b.w(9), 0.36
size(b, benny=0.62)
b.at(benny=(-1.2, 3.0, -6)).do("benny", "face", 0, face="terror")
pose(b, "benny", 0, FEAR, "scream")
bump(b, "benny", h + 0.02)
pose(b, "benny", b.w(3), {"arms.swing": [150, 150], "arms.raise": [18, 18], "head.nod": -14, "torso.pitch": 6}, "terror")
pose(b, "benny", s - 0.3, {"arms.swing": [84, 84], "arms.raise": [30, 30], "head.nod": 18}, "shock").do("benny", "shrink", s, to=0.27, dur=0.2)
L = lambda t, z: [round(t, 3), 0.6, -1.2, 0, z, 0]  # noqa: E731
b.prop("giant_leg", (0.6, -1.2, 0), name="boot", scale=1.35, path=[L(0, 6.0), L(h - 0.1, 3.4), L(h, 0), L(h + 0.07, 0.35), L(h + 0.14, 0), L(b.end + 0.1, 0)])
b.fx("dust", h, 1.4, 0.4, 0.2, 0.6).fx("dust", h, 3.4, -0.4, 0.2, 0.6).fx("impact", h, 1.0, 0.8, 0.4).sfx("whoosh", 0.0, 1.0).sfx("thud", h, 1.0).sfx("punch", h, 1.0).sfx("rise", s - 0.5, 0.6)
b.shot(0, (0, 0.6, 0, 8.4, 4, 7.8), 0.6, 0, "ground", kick=h, amount=0.08).shot(b.w(5), (-0.4, 0.8, 0, 7.0, 4, 7.4), 0.6, 14, "ground", punch=s, amount=0.25)

b = B("That boot is the other team.", P)
size(b, sid=2.4, gwen=2.4, benny=0.42)
b.at(sid=(3.0, -5, 10), gwen=(-7.4, -13, -10), benny=(-3.4, -4.4, 0))
cycle(b, "sid", LAUGH, 0.0, None, 0.24, "joy")
cycle(b, "gwen", LAUGH[::-1], 0.0, None, 0.24, "joy")
pose(b, "benny", 0.02, FEAR, "terror").sfx("roar", 0.05, 0.4).sfx("thud", b.w(4), 0.8)
b.shot(0, (0, -4, 0, 13, 6, 15), 0.64, 0, "ground", punch=b.w(4), amount=0.12)

b = B("My whole team fits in a shoe.", P, )
k = b.w(6)
b.prop("team_shoe", (-1.8, 0, 0), name="shoe", scale=1.5)
for i, (n, x, y, z) in enumerate((("benny", 0.0, 0.8, 3.3), ("danny", 1.75, 0.7, 3.1), ("bo", -1.75, 0.7, 3.1), ("tansy", 0.95, -0.9, 4.4), ("pia", -0.95, -0.9, 4.4))):
    b.at(**{n: (x, y, 0, 0.2)}).do(n, "face", 0, face="grin").do(n, "sink", 0.1 + 0.13 * i, to=-z, dur=0.2).do(n, "wave", 0.75 + 0.08 * i, face="joy").sfx("ui_pop", 0.1 + 0.13 * i, 0.8)
size(b, **{n: 0.46 for n in TEAM})
mates(b, *TEAM)
b.d["no_pit"] = True
b.sfx("squeak", 0.0, 0.7).sfx("boing", k, 0.6).shot(0, (-2.0, 0, 0, 13.6, 5, 8.5), 0.6, 0, amount=0.1).shot(b.w(4), (0, 0, 3.0, 6.8, 4, 5.0), 0.6, 0, punch=k)

# ------------------------------------------------------------------ bottom of the league, 5000-1
b = B("Last season, at Christmas, we were bottom of the league.", SNOW)
q = b.w(6)
b.prop("league_low", (2.4, -6, 0), name="table").prop("xmas_tree", (-6.0, -8, 0), name="tree").prop("snowfall", (0, 2, 0), name="snow", path=[[0, 0, 2, 0, 0, 0], [b.end + 0.1, 0.6, 2, 0, -9, 0]])
size(b, **{n: 0.62 for n in TEAM})
b.at(benny=(-3.4, -2.6, -12), pia=(-5.9, -3.2, -12))
for n in ("benny", "pia"):
    cycle(b, n, SHIVER, 0.0, None, 0.1, "sad")
b.do("benny", "face", q, face="cry").sfx("bell_ring", b.w(2), 0.6).sfx("ui_error", q, 0.9).sfx("thud", q, 0.6)
b.shot(0, (-0.8, -6, 0, 15.5, 5, 12.5), 0.66, 0, amount=0.2).shot(q - 0.04, (1.2, -5, 0, 12.4, 3, 6.4), 0.6, 0, punch=q + 0.02, amount=0.12)

b = B("Now our chances were five thousand to one.", P)
f = b.w(4)
O = lambda t, z: [round(t, 3), 0, -8, 0, z, 0]  # noqa: E731
b.prop("odds_board", (0, -8, 0), name="odds", scale=0.8, path=[O(0, 34), O(f - 0.18, 34), O(f, 3.2), O(f + 0.08, 3.7), O(f + 0.16, 3.2), O(b.end + 0.1, 3.2)])
size(b, benny=0.62, tansy=0.62, bo=0.62)
b.at(benny=(0, -1.6, 0), tansy=(3.0, -2.2, 10), bo=(-3.0, -2.2, -10))
for n in ("benny", "tansy", "bo"):
    b.do(n, "face", 0, face="worried").do(n, "face", f, face="shock")
    bump(b, n, f + 0.02)
    pose(b, n, f + 0.4, "hands_on_head", "shock")
b.fx("dust", f, 4.6, -7, 0.2, 0.6).fx("dust", f, -4.6, -7, 0.2, 0.6).sfx("whoosh", f - 0.2, 1.0).sfx("thud", f, 1.0).sfx("metal_heavy", f, 0.6).sfx("ui_error", b.w(7), 0.8)
b.shot(0, (0, -1.8, 0, 8.4, 3, 4.6), 0.56, 0, "ground").shot(f - 0.16, (0, -7, 0, 13.0, 4, 11.6), 0.68, 0, "ground", kick=f, amount=0.12)

b = B("Pop! I got even smaller.", P)
q = b.w(4)
size(b, benny=0.62)
b.at(benny=(0, 0, 0)).do("benny", "shrink", 0.05, to=0.34, dur=0.16).do("benny", "shrink", q, to=0.2, dur=0.16)
fly(b, "football", (0, b.end + 0.1, (1.35, -0.2, 0), (1.35, -0.2, 0), 0), scale=1.0, spin=0)
pose(b, "benny", 0.0, FEAR, "shock")
pose(b, "benny", b.w(1), {"arms.swing": [84, 84], "arms.raise": [30, 30], "head.nod": 14}, "scream")
b.sfx("ui_pop", 0.04, 1.0).sfx("ui_pop", q, 1.0).shot(0, (0.3, 0, 0, 3.9, 2, 3.9), 0.6, 0, "ground").shot(b.w(3), (0.5, 0, 0, 2.5, 2, 2.2), 0.56, 0, "ground", punch=q)

# ------------------------------------------------------------------ twist 1: giants never look down
b = B("But giants never look down.", P)
size(b, sid=2.4, gwen=2.4, benny=0.46, danny=0.46)
b.at(sid=(2.6, -5, 0), gwen=(-7.6, -12, 0), benny=(1.4, -2.4, 0), danny=(-2.6, -2.6, 0))
for i, n in enumerate(("sid", "gwen")):
    cycle(b, n, SEARCH if i else SEARCH[::-1], 0.0, None, 0.42, "sus")
b.do("benny", "wave", 0.05, face="grin").do("danny", "wave", 0.2, face="grin")
b.sfx("ui_question", 0.1, 0.8).sfx("sparkle", b.w(4), 0.6).shot(0, (0, -4, 0, 13, 6, 15.5), 0.66, 0, "ground", amount=0.2).shot(b.w(3), (-0.6, -2.5, 0, 6.6, 3, 4.6), 0.56, 0, "ground")

b = B("We ran right between their legs.", P)
m = b.w(3)
size(b, sid=3.0, **{n: 0.42 for n in TEAM})
b.at(sid=(0, 0, 0, 0.5))
pose(b, "sid", 0, {"legs.raise": [24, 24], "rarm.swing": 148, "rarm.twist": 34, "head.nod": -8}, "sus")
for i, (n, x) in enumerate((("benny", 0.0), ("danny", 1.4), ("tansy", -1.4), ("bo", 0.7), ("pia", -0.7))):
    y = -13.0 - 1.5 * i
    b.at(**{n: (x * 0.7, y, 0)}).do(n, "run", 0.0, to=[x * 2.0, y + 20.0]).do(n, "face", 0, face="joy")
b.d["contacts"] = [["sid", n, -1, "end"] for n in TEAM]
mates(b, *TEAM)
b.d["no_pit"] = True
b.sfx("whoosh", 0.1, 0.8).sfx("whoosh", m, 0.9).sfx("rise", 0.4, 0.5).shot(0, (0, 0, 0, 9.4, 5, 8.4), 0.62, 0, "ground", punch=m, amount=0.15)

b = B("Goal!", P)
size(b, keeper=1.5, benny=0.8)
b.at(keeper=(3.4, -18.4, 0), benny=(-1.2, -13.6, 0)).do("keeper", "face", 0, face="shock").do("benny", "jump", 0.04, height=2.0, face="joy")
pose(b, "keeper", 0, {"rarm.swing": 148, "rarm.twist": 34, "head.nod": -14}, "sus")
fly(b, "football", (0, 0.16, (-3.6, -14.0, 1.0), (-3.8, -21.4, 2.6), 0.5), (0.16, 0.6, (-3.8, -21.4, 2.6), (-3.8, -20.8, 0), 0), scale=1.2, spin=500)
b.sign("GOAL!", (0, -17.0, 9.6), 0.0, size=1.6, color=GOLD).fx("confetti", 0.02, 0, -16, 8).sfx("punch", 0.0, 0.9).sfx("crowd_cheer", 0.05, 0.9).shot(0, (0, -18, 0, 13.4, 4, 10), 0.64, 0, "ground")

b = B("Every time we won, somebody believed.", P)
e = b.w(5)
size(b, mia=0.95, kai=0.95, ben=0.95)
b.at(mia=(3.0, 0.4, 10), kai=(-3.0, 0.4, -10), ben=(0, -2.8, 0))
for sx in (1, -1):
    fans(b, sx * 7.4, -6.5, phase=sx, name="singers%d" % sx)
for n, dt in (("mia", 0.0), ("kai", 0.12), ("ben", 0.06)):
    pose(b, n, 0, "arms_crossed", "sus")
    b.do(n, "face", e + dt, face="joy")
    bump(b, n, e + dt, 1.2)
    cycle(b, n, CHEER, e + dt, None, 0.2, "joy")
b.fx("confetti", e, 2, 0, 8).fx("sparkle", e, 0, 0.6, 5.4).sfx("ding", e, 0.9).sfx("crowd_cheer", e, 0.7)
b.shot(0, (0, 0, 0, 9.2, 4, 6.4), 0.58, 0, "ground", amount=0.2).shot(e - 0.05, (0, -0.4, 0, 10.4, 4, 7.4), 0.62, 0, "ground", punch=e, amount=0.1)

b = B("And we grew.", P)
g = b.w(2)
size(b, benny=0.5, danny=0.45, tansy=0.45)
b.at(benny=(0, 0, 0), danny=(3.7, -1.2, 8), tansy=(-3.7, -1.2, -8))
for n in ("benny", "danny", "tansy"):
    b.do(n, "grow", g, to=0.98 if n == "benny" else 0.86, dur=0.24, gain=0.4)
cheer(b, "benny", "danny", "tansy")
b.sfx("rise", 0.0, 0.8).shot(0, (0, 0, 0, 8.6, 3, 5.6), 0.58, 0, "ground", punch=g + 0.1)

# ------------------------------------------------------------------ the pizza deal
b = B("Our coach made us a deal.", P)
d = b.w(5)
size(b, benny=0.72, danny=0.66, tansy=0.66, coach=1.15)
b.at(coach=(2.5, 0, 22), benny=(-1.7, 0.4, -22), danny=(-4.6, -1.0, -20), tansy=(-3.2, -4.4, -14))
b.do("coach", "face", 0, face="smug").do("coach", "look", 0.1, turn=-20, nod=14)
pose(b, "coach", d - 0.1, {"rarm.swing": 160, "rarm.raise": 6, "head.nod": 8}, "smug")
for n in ("benny", "danny", "tansy"):
    b.do(n, "face", 0, face="sus").do(n, "look", 0.05, turn=20, nod=-14).do(n, "face", d + 0.05, face="shock")
    bump(b, n, d + 0.05, 0.5)
b.sfx("ding", d, 0.8).shot(0, (-0.6, -0.6, 0, 10.8, 5, 7.0), 0.6, 0, "ground").shot(b.w(3), "coach", 0.86, 14, "chest", punch=d)

b = B("Let in no goals, and you get pizza.", P)
n0, z = b.w(2), b.w(7)
size(b, coach=1.0, benny=0.62, danny=0.58, tansy=0.58)
b.at(coach=(0, -15.6, 0), benny=(0, 0.6, 0), danny=(2.7, 0.0, 10), tansy=(-2.7, 0.0, -10))
pose(b, "coach", 0, {"arms.swing": [150, 150], "arms.raise": [-20, -20]}, "talk")
b.sign("0 GOALS", (0, -16.4, 8.6), n0, hide=b.w(4), size=1.2, color=GOLD).sfx("ui_confirm", n0, 0.8)
b.prop("big_pizza", (0, -3.0, 0), name="pizza", scale=1.15, show=b.w(5), path=[[b.w(5), 0, -3.0, 0, 16, -66], [z - 0.12, 0, -3.0, 0, 16, -66], [z + 0.06, 0, -3.0, 0, 4.6, -74], [z + 0.16, 0, -3.0, 0, 5.2, -70], [b.end + 0.1, 0, -3.0, 10, 5.0, -72]])
for n in ("benny", "danny", "tansy"):
    b.do(n, "face", 0, face="happy")
    pose(b, n, z + 0.03, OPEN_ARMS, "love")
b.fx("sparkle", z + 0.1, 2.4, -1, 7).fx("sparkle", z + 0.2, -2.4, -1, 5).sfx("whoosh", z - 0.1, 0.9).sfx("sparkle", z + 0.05, 0.9)
b.shot(0, (0, -17.4, 0, 13.4, 4, 10.4), 0.64, 0, "ground").shot(b.w(5), (0, -1.4, 0, 8.6, 5, 9.0), 0.64, 0, "ground", punch=z + 0.08)

b = B("So we let in none.", P)
k = b.w(2)
size(b, benny=0.78, danny=0.78, tansy=0.78, pia=0.78, bo=0.78)
for i, (n, x, y, up) in enumerate((("danny", 2.3, -17, 0), ("benny", 0, -16.8, 0), ("tansy", -2.3, -17, 0), ("pia", 1.2, -17.3, 3.75), ("bo", -1.2, -17.3, 3.75))):
    b.at(**{n: (x, y, 0, -up)})
    pose(b, n, 0, {"arms.swing": [100, 100], "arms.raise": [40, 40]}, "furious")
    b.do(n, "face", k, face="joy")
mates(b, *TEAM)
b.d["no_pit"] = True
fly(b, "football", (0, k, (6.0, -2.0, 7), (0.4, -14.6, 3.2), 1.0), (k, b.end + 0.1, (0.4, -14.6, 3.2), (-6.5, -7.0, 8.0), 1.5), scale=1.5, spin=500)
b.fx("impact", k, 0.3, -14.2, 4.4).sfx("punch", k, 1.0).sfx("boing", k + 0.03, 0.7).sfx("crowd_cheer", k + 0.1, 0.6).shot(0, (0, -17, 0, 13.0, 4, 9.4), 0.64, 0, "ground", kick=k)

b = B("Then he made us cook it ourselves.", KITCHEN)
c, o = b.w(4), b.w(6)
size(b, coach=1.1, benny=0.78, danny=0.74, tansy=0.74)
b.at(coach=(5.6, -0.6, 24), benny=(-0.9, 0.6, 0), danny=(2.0, 1.0, 14), tansy=(-3.9, 0.8, -14))
pose(b, "coach", 0, "arms_crossed", "smug")
for i, n in enumerate(("benny", "danny", "tansy")):
    b.prop("chef_hat", (0, 0, 0), name="hat_" + n, scale=0.98, wear=n, z=5.2 if n == "benny" else 4.95, lift=True)
    cycle(b, n, CHEER, 0.05 * i, None, 0.22, "worried" if n != "benny" else "scream")
P0 = [[round(i * 0.06, 3), -0.9, 0.8, 26 * math.sin(i * 0.5), 6.2 + 1.9 * abs(math.sin(i * 0.06 * 4.4)), -58 + 14 * math.sin(i * 0.37), 0.78] for i in range(int(b.end / 0.06) + 2)]
b.prop("big_pizza", (-0.9, 0.8, 7), name="pizza", scale=0.78, path=P0)
b.do("danny", "face", o, face="dizzy").do("tansy", "face", o, face="shock").sfx("plate", 0.05, 0.6).sfx("whoosh", c, 0.6).sfx("glass_tink", o, 0.6)
b.shot(0, (1.1, 0, 0, 13.2, 5, 9.8), 0.64, 0, amount=0.12).shot(c, (-0.9, 0.8, 1.0, 8.8, 4, 8.6), 0.62, 0, punch=o)

# ------------------------------------------------------------------ eye to eye
b = B("By spring, we were top of the league.", P)
q = b.w(4)
size(b, benny=1.1, pia=1.0, bo=1.0)
b.prop("league_top", (0, -6, 0), name="table")
b.at(benny=(0, -1.6, 0), pia=(4.2, -2.6, 10), bo=(-4.2, -2.6, -10))
cheer(b, "benny", "pia", "bo")
b.fx("confetti", q, 0, -5, 11).fx("sparkle", q, 3, -5, 9).fx("sparkle", q + 0.1, -3, -5, 9).sfx("ui_confirm", q, 1.0).sfx("bird", 0.1, 0.6)
b.shot(0, (0, -4, 0, 12.0, 5, 12.4), 0.7, 0, "ground").shot(q - 0.04, (0, -5.4, 6.6, 9.2, 1, 5.0), 0.6, 0, amount=0.3, punch=q)

b = B("Eye to eye with the giants.", P)
e = b.w(2)
size(b, benny=1.5, sid=2.35, mia=0.55, kai=0.55)
b.at(sid=(3.9, 0, 62), benny=(-3.9, 0, -62), mia=(1.3, 5.6, 0), kai=(-1.3, 5.6, 0)).do("benny", "grow", 0.08, to=2.4, dur=0.3, gain=0.6)
b.do("sid", "face", 0, face="shock").do("benny", "face", 0, face="smug").do("sid", "look", 0, turn=-14, nod=0)
pose(b, "sid", b.w(5), {"torso.pitch": 8, "head.nod": -4}, "worried")
pose(b, "benny", b.w(5), {"torso.pitch": -8, "head.nod": 2}, "smug")
cheer(b, "mia", "kai", face="shock")
b.sfx("rise", 0.05, 0.9).sfx("thud", b.w(5), 0.9).shot(0, (0, 0, 0, 18, 6, 15), 0.62, 0, "ground", amount=0.12).shot(e + 0.3, (0, 0, 8.4, 11.6, 5, 7.0), 0.58, 0, punch=b.w(5), amount=0.15)

# ------------------------------------------------------------------ twist 2: not even playing
b = B("Then came the night we could win it all.", TOWN, look="poolnight")
w = b.w(6)
b.prop("team_house", (0, -14, 0), name="house").prop("team_house_roof", (0, -14, 7.4), name="roof").prop("big_moon", (-15, -70, 30), name="moon", scale=0.8, path=[[0, -13, -70, 0, 14, 0], [0.8, -13, -70, 0, 32, 0], [b.end + 0.1, -13, -70, 0, 34, 0]])
b.prop("trophy", (0, -10, 15), name="cup", scale=1.6, show=w, path=[[w, 0, -9, -30, 14.5, 0, 0.2], [w + 0.12, 0, -9, 0, 15.6, 0, 2.0], [w + 0.22, 0, -9, 10, 15.4, 0, 1.7], [b.end + 0.1, 0, -9, 40, 15.8, 0, 1.75]])
size(b, benny=1.0, tansy=0.95)
b.at(benny=(1.8, 1.0, 0), tansy=(-2.2, 0.6, 0))
pose(b, "benny", 0, {"head.nod": 0}, "worried")
for n in ("benny", "tansy"):
    pose(b, n, w, {"arms.swing": [84, 84], "arms.raise": [34, 34], "head.nod": -16}, "shock")
b.fx("sparkle", w + 0.1, 3, -8, 18).fx("sparkle", w + 0.2, -3, -8, 16).sfx("bell_ring", 0.1, 0.7).sfx("sparkle", w, 1.0).shot(0, (0, -12, 0, 23, 12, 18), 0.7, 0, "ground", amount=0.2).shot(w - 0.04, (0, -8, 9, 11, 4, 12), 0.6, 0, amount=0.25)

b = B("And we weren't even playing.", ROOM)
sofa(b, "happy", benny="grin", bo="blank")
pose(b, "benny", b.w(2), {"arms.raise": [44, 44], "arms.twist": [-26, -26], "head.tilt": 14, "head.nod": -4}, "grin")
b.do("danny", "hold", 0, item="pizza_slice", arm="down")
pose(b, "danny", 0, {"rarm.swing": 110, "rarm.twist": 20}, "happy").sfx("ui_scratch", 0.0, 0.9).sfx("boing", b.w(4), 0.4)
b.shot(0, (0, -5.0, 1.0, 9.6, 4, 7.6), 0.6, 0, punch=b.w(4), amount=0.3)

b = B("We were at a teammate's house, watching TV.", ROOM)
v = b.w(6)
sofa(b, "happy", benny="joy")
for n in ("danny", "tansy"):
    b.do(n, "hold", 0, item="pizza_slice", arm="down")
    pose(b, n, 0.1, {"rarm.swing": 120, "rarm.twist": 24}, "happy")
for n in TEAM:
    b.do(n, "look", v, turn=26, nod=0)
b.do("bo", "wave", b.w(4), face="joy")
tv(b, "tv_00").sfx("crowd_sing", v, 0.35).sfx("ui_toggle", v, 0.8).shot(0, (-0.4, -4.8, 0, 14.6, 5, 9.4), 0.6, 0, amount=0.15).shot(v - 0.03, (-9.6, -0.6, 0.6, 7.6, 3, 5.0), 0.62, -60, amount=0.12)

b = B("If second place didn't win, we were champions.", ROOM)
c = b.w(7)
sofa(b, "worried")
tv(b, "tv_00")
for n in TEAM:
    b.do(n, "look", 0, turn=24, nod=0).do(n, "look", c - 0.1, turn=0, nod=-10).do(n, "face", c, face="love")
b.prop("trophy", (0, -3.6, 7.6), name="cup", scale=0.8, show=c, path=[[c, 0, -3.4, 0, 7.0, 0, 0.1], [c + 0.12, 0, -3.4, 0, 7.6, 0, 1.0], [c + 0.2, 0, -3.4, 10, 7.4, 0, 0.8], [b.end + 0.1, 0, -3.4, 60, 7.7, 0, 0.84]])
b.sfx("sparkle", c, 0.9).sfx("ui_question", b.w(2), 0.5).fx("sparkle", c + 0.1, 1.6, -2.6, 9)
screen(b, 0).shot(b.w(4), (0, -5.0, 1.2, 10.4, 4, 9.6), 0.62, 0, punch=c)

b = B("They were winning. Two nil.", ROOM)
n = b.w(3)
sofa(b, "shock")
tv(b, "tv_20")
for m_ in TEAM:
    b.do(m_, "look", 0, turn=24, nod=0)
    pose(b, m_, 0.05, {"arms.swing": [172, 172], "arms.raise": [8, 8], "head.nod": -4}, "shock")
b.sfx("crowd_gasp", 0.0, 0.9).sfx("ui_error", n, 0.9).sfx("thud", n, 0.6)
b.shot(0, (0, -5.0, 1.0, 9.4, 4, 7.6), 0.6, 0).shot(n - 0.03, (-9.6, -0.6, 2.2, 7.0, 3, 5.0), 0.62, -60, punch=n)

b = B("I started to shrink.", ROOM)
s = b.w(1)
sofa(b, "shock", benny="cry")
b.do("benny", "shrink", s, to=0.36, dur=0.5)
for n, t_ in (("danny", -34), ("bo", 34), ("tansy", -20), ("pia", 20)):
    b.do(n, "look", 0.05, turn=t_, nod=16)
pose(b, "benny", 0, {"arms.swing": [40, 40], "head.nod": 12}, "sob").sfx("ui_drop", s, 0.9).shot(0, (0, -4.9, 1.4, 8.0, 3, 5.6), 0.6, 0, punch=b.w(3), amount=0.4)

b = B("Then, goal! And another! Two all!", ROOM)
g1, g2, a2 = b.w(1), b.w(3), b.w(4)
sofa(b, "shock", benny="teary")
size(b, benny=0.4)
b.do("benny", "grow", g1, to=0.75, dur=0.2, gain=0.3).do("benny", "grow", g2, to=1.15, dur=0.2, gain=0.5)
for i, n in enumerate(TEAM):
    b.do(n, "face", g1, face="joy")
    cycle(b, n, CHEER if i % 2 else CHEER[::-1], g1 + 0.02 * i, None, 0.18, "joy")
tv(b, "tv_20", 0, g1)
tv(b, "tv_21", g1, g2 + 0.0)
tv(b, "tv_22", g2)
b.fx("confetti", g2, 0, -3, 9).sfx("punch", g1, 0.9).sfx("crowd_cheer", g1, 0.8).sfx("punch", g2, 1.0).sfx("crowd_cheer", g2, 1.0).sfx("ding", a2, 0.9)
screen(b, 0, punch=g1).shot(b.w(2), (0, -5.0, 0.8, 10.0, 4, 9.4), 0.64, 0, kick=g2).shot(a2 - 0.03, (-9.6, -0.6, 2.2, 7.0, 3, 5.0), 0.62, -60, punch=a2 + 0.02)

b = B("The whistle blew.", ROOM)
w = b.w(1)
sofa(b, "shock")
tv(b, "tv_end")
H = lambda t, z, k: [round(t, 3), -8.3, 0.4, 10 + 8 * math.sin(t * 40), z, 0, k]  # noqa: E731
b.prop("gold_whistle", (-8.3, 0.4, 2), name="whistle", scale=3.4, yaw=10, path=[H(0.04 * i, 1.2, 3.0 + 1.0 * min(1, 0.04 * i / (w + 0.1))) for i in range(int(b.end / 0.04) + 3)])
b.sfx("ref_whistle", w, 1.0).shot(0, (-9.0, -0.2, 0.8, 8.8, 3, 6.4), 0.62, -60, kick=w + 0.05, amount=0.3)

b = B("And we grew right through the roof.", TOWN, look="poolnight")
g, r = 0.12, 0.42
b.prop("team_house", (0, -14, 0), name="house").prop("big_moon", (-13, -70, 34), name="moon", scale=0.8)
shake = [[round(0.04 * i, 3), 0.16 if i % 2 else -0.16, -14, 0, 7.4 + 0.12 * (i % 2), 0] for i in range(int(r / 0.04))]
b.prop("team_house_roof", (0, -14, 7.4), name="roof", path=shake + [[r, 0, -14, 0, 7.5, 0], [r + 0.2, 1.5, -15, 14, 24, -16], [r + 0.45, 5, -18, 40, 44, -50], [r + 0.8, 9, -24, 90, 60, -120]])
for i, (n, x, y) in enumerate((("benny", 0, -10.6), ("danny", 5.6, -11.4), ("bo", -5.6, -11.4), ("tansy", 2.9, -16.6), ("pia", -2.9, -16.6))):
    b.at(**{n: (x, y, 0)}).do(n, "grow", g + 0.02 * i, to=(3.7 if n == "benny" else 3.0 if i < 3 else 3.5), dur=0.6, gain=0.3)
size(b, **{n: 0.9 for n in TEAM})
cheer(b, *TEAM, step=0.3)
mates(b, *TEAM)
size(b, mia=0.85, kai=0.85)
b.at(mia=(4.2, -1.6, 10), kai=(-4.2, -1.6, -10))
for n in ("mia", "kai"):
    b.do(n, "face", 0, face="sus").do(n, "face", r, face="shock")
    bump(b, n, r)
    pose(b, n, r + 0.05, FEAR, "shock")
b.fx("dust", r, 6, -8, 7.6, 0.8).fx("dust", r, -6, -8, 7.6, 0.8).fx("impact", r, 0, -7, 8).fx("confetti", r + 0.1, 0, -8, 16).sfx("rise", 0.0, 1.0).sfx("wood_knock", 0.1, 0.8).sfx("thud", r, 1.0).sfx("metal_heavy", r, 0.7).sfx("crowd_cheer", r + 0.1, 0.9)
b.shot(0, (0, -11, 0, 24, 12, 27), 0.72, 0, "ground", kick=r, amount=0.05)

# ------------------------------------------------------------------ champions
b = B("Champions!", TOWN, look="poolnight")
b.prop("team_house", (0, -14, 0), name="house").prop("trophy", (0, -7, 12), name="cup", scale=1.5, path=[[0, 0, -8.4, 0, 15.0, 0, 0.6], [0.14, 0, -8.4, 0, 19.4, 0, 2.6], [0.24, 0, -8.4, 10, 18.8, 0, 2.2], [b.end + 0.1, 0, -8.4, 30, 19.0, 0, 2.25]])
size(b, benny=3.5, danny=2.9, bo=2.9)
b.at(benny=(0, -11.0, 0), danny=(6.6, -12.6, 0), bo=(-6.6, -12.6, 0))
pose(b, "benny", 0, {"arms.swing": [160, 160], "arms.raise": [-16, -16], "head.nod": -8}, "joy")
cheer(b, "danny", "bo")
mates(b, "benny", "danny", "bo")
b.fx("confetti", 0.02, 0, -6, 26).fx("confetti", 0.1, 4, -6, 23).fx("confetti", 0.14, -4, -6, 23).sfx("ui_confirm", 0.0, 1.0).sfx("crowd_cheer", 0.0, 1.0).shot(0, (0, -9, 7.4, 17, 5, 22), 0.68, 0, "chest", kick=0.1, amount=0.1)

b = B("The first time ever, in a hundred and thirty-two years.", TOWN, look="poolnight")
y = b.w(6)
b.prop("big_moon", (-13, -70, 34), name="moon", scale=0.8)
size(b, benny=2.6, danny=2.2, tansy=2.2, mia=0.9, kai=0.9, grandma=0.95, lunchlady=1.0, fogg=1.0)
b.at(benny=(0, -5.0, 0), danny=(8.6, -13.5, 8), tansy=(-8.6, -13.5, -8), mia=(2.3, -0.6, 0), kai=(-2.3, -0.6, 0), grandma=(6.4, -1.0, 8), lunchlady=(-6.4, -1.0, -8))
cheer(b, "benny", "danny", "tansy", step=0.34)
cheer(b, "mia", "kai", "grandma", "lunchlady", step=0.2)
b.sign("132 YEARS!", (0, -3.0, 18.6), y - 0.05, size=1.45, color=GOLD).fx("confetti", 0.1, 0, 0, 9).fx("confetti", y, 0, -2, 20).fx("confetti", y + 0.1, 5, -2, 18).sfx("crowd_sing", 0.0, 0.5).sfx("ding", y, 1.0)
b.shot(0, (0, -2, 0, 14.6, 5, 9.0), 0.62, 0, "ground", amount=0.15).shot(y - 0.1, (0, -4, 0, 17, 6, 21), 0.7, 0, "ground", amount=0.08)

# ------------------------------------------------------------------ the reveal
b = B("And this really happened.", P)
r = b.w(2)
O = lambda t, z: [round(t, 3), 0, -7, 0, z, 0]  # noqa: E731
b.prop("reveal_board", (0, -7, 0), name="board", path=[O(0, 34), O(r - 0.2, 34), O(r, 3.4), O(r + 0.08, 4.0), O(r + 0.16, 3.4), O(b.end + 0.1, 3.4)])
size(b, benny=0.95)
b.at(benny=(0, -1.0, 0)).do("benny", "face", r, face="joy")
bump(b, "benny", r + 0.02)
pose(b, "benny", r + 0.35, OPEN_ARMS, "joy").do("benny", "face", 0, face="happy")
b.fx("dust", r, 5, -6, 0.2, 0.6).fx("dust", r, -5, -6, 0.2, 0.6).fx("sparkle", r + 0.2, 4, -5, 12).fx("sparkle", r + 0.3, -4, -5, 10).sfx("whoosh", r - 0.2, 0.9).sfx("thud", r, 1.0).sfx("ui_confirm", r + 0.1, 1.0)
b.shot(0, (0, -4, -2.6, 14.6, 5, 16.6), 0.72, 0, "ground", kick=r, amount=0.05)

b = B("Well, not the shrinking.", P)
s = b.w(3)
b.prop("reveal_board", (0, -7, 3.4), name="board")
size(b, benny=1.1)
b.at(benny=(0, 0.6, 0)).do("benny", "shrink", s - 0.05, to=0.4, dur=0.16).do("benny", "grow", s + 0.34, to=1.1, dur=0.16)
pose(b, "benny", 0, {"arms.raise": [44, 44], "arms.twist": [-26, -26], "head.tilt": 14, "head.nod": -4}, "grin").do("benny", "face", s, face="shock").do("benny", "face", s + 0.4, face="grin").sfx("ui_scratch", 0.0, 0.5).shot(0, (0, 0, 0, 5.2, 3, 6.0), 0.6, 0, "chest", punch=s)

b = B("Leicester City. Twenty sixteen.", P)
y = b.w(2)
b.prop("reveal_board", (0, -7, 3.4), name="board")
size(b, **{n: 0.95 for n in TEAM})
for n, x, yy in (("benny", 0, -2.0), ("danny", 3.9, -3.2), ("bo", -3.9, -3.2), ("tansy", 7.2, -4.6), ("pia", -7.2, -4.6)):
    b.at(**{n: (x, yy, 0)})
cheer(b, *TEAM)
b.fx("confetti", 0.05, 0, -4, 13).fx("confetti", y, 3, -4, 12).fx("confetti", y + 0.05, -3, -4, 12).sfx("ding", 0.0, 0.9).sfx("crowd_cheer", 0.05, 0.8).sfx("ding", y, 1.0)
b.shot(0, (0, -5, -2.6, 14.8, 5, 16.6), 0.72, 0, "ground", amount=0.05).shot(y - 0.05, (0, -6.8, 0.4, 14.4, 1, 13.6), 0.68, 0, punch=y, amount=0.12)

# ------------------------------------------------------------------ the tease
b = B("But how do you win Olympic gold from last place?", RINK)
g, l = b.w(6), b.w(8)
b.prop("gold_medal", (-9.0, -5.6, 0), name="medal", yaw=0, path=[[0, -9.0, -5.6, 0, 3.4, 0, 1.0], [g, -9.0, -5.6, 0, 3.4, 0, 1.0], [g + 0.1, -9.0, -5.6, 0, 3.6, 0, 1.4], [g + 0.22, -9.0, -5.6, 0, 3.4, 0, 1.2], [b.end + 0.1, -9.0, -5.6, 20, 3.4, 0, 1.2]])
for i, (n, x, yy) in enumerate((("skate_1", 3.0, -1.0), ("skate_2", 6.4, 1.6), ("skate_3", -0.6, 1.8), ("skate_4", 9.6, -1.2))):
    b.at(**{n: (x, yy, -78)}).do(n, "glide", 0, to=[x - 16, yy], dur=max(1.6, g + 0.4)).do(n, "face", 0, face="grin")
    cycle(b, n, SKATE if i % 2 else SKATE[::-1], 0.05 * i, g + 0.4, 0.26, "grin")
b.at(skate_last=(22.0, 1.0, -30)).do("skate_last", "glide", 0, to=[12.0, 1.0], dur=b.end)
cycle(b, "skate_last", WOBBLE, 0, None, 0.3, "worried")
b.sfx("ice_knock", 0.05, 0.5).sfx("whoosh", 0.05, 0.8).sfx("whoosh", 0.5, 0.6).sfx("sparkle", g, 1.0).sfx("squeak", l, 0.7).sfx("ui_question", l + 0.3, 0.8)
b.shot(0, (0, 0, 0, 12.4, 6, 8.0), 0.62, 0, "ground").shot(g - 0.05, (-9.0, -5.4, 2.4, 7.4, 2, 9.6), 0.6, 0, punch=g).shot(l - 0.05, "skate_last", 0.5, 0, "chest", amount=0.2, follow=True)

mini_stage.BIG.clear()
mini_stage.finish(cast=CAST, extras=("ben", "zoe"))
