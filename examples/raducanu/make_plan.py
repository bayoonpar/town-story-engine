"""Writes plan.json for the true story "The Flight Home" (Emma Raducanu, 2021):  python examples/raducanu/make_plan.py bounce/clips/raducanu
No magic: everybody is normal size. The court is seen from the side: Emma plays from the left (+x), the others from the right (-x)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import plan_writer  # noqa: E402
from tennis_staging import *  # noqa: E402,F401,F403
from plan_writer import B as B_  # noqa: E402

open_clip(sys.argv[1])
BIG, OUT, SQ, EXAM, ROOM = "big_court", "outer_court", "city_square", "exam_hall", "change_room"
CAST = dict(emma="emma", emma2="emma", cut="emma_cut", band="emma_band", pupil="emma_exam", ace="medal_ace", rival="rival", umpire="principal", medic="doctor", teacher="teacher",
            one="wren", two="mia", three="jo", kit="kit", gus="gus", dot="dot", earl="earl", max="max", nora="tess", theo="theo", kai="kai", ivy="ivy", ben="ben")
GOLD, WHT, RED, GREEN = "#facc15", "#ffffff", "#ff2b3d", "#3ee06a"
SLIDE = {"lleg.swing": -82, "rleg.swing": 78, "torso.pitch": 10, "rarm.swing": 58, "rarm.raise": 26, "larm.swing": -40, "larm.raise": 34, "head.nod": -14}
KNEEL = {"lleg.swing": -82, "rleg.swing": 78, "torso.pitch": 6, "arms.swing": [26, 26], "head.nod": -10}
SITF = {"legs.swing": [84, 84], "legs.raise": [6, 6], "torso.pitch": -4}
UPS, HIPS = "both_arms_up", "hips"
CHEER = (UPS, {"arms.swing": [120, 120], "arms.raise": [-20, -20]})
CLAP = ({"arms.swing": [84, 84], "arms.raise": [10, 10]}, {"arms.swing": [84, 84], "arms.raise": [-22, -22]})
FIST = {"rarm.swing": 128, "rarm.raise": -18, "larm.swing": 20}


def B(text, set_=BIG, **kw):
    return B_(text, set_, no_pit=True, **kw)


def put(b, who, x, y, yaw=0, face=None):
    b.at(**{who: (x, y, yaw)})
    return b.do(who, "face", 0, face=face) if face else b


def bounce(b, who, t, h=0.8, face=None):
    """A little jump for joy without dust."""
    b.do(who, "sink", t, to=-h, dur=0.11).do(who, "sink", t + 0.14, to=0, dur=0.13)
    return b.do(who, "face", t, face=face) if face else b


def pop(b, lib, x, y, z, t, s=1.0, yaw=0, name=None, hide=None, sound="ui_pop", loud=0.8):
    P = [[0, x, y, yaw, z, 0, 0.1 * s], [round(t, 3), x, y, yaw, z, 0, 0.3 * s], [round(t + 0.09, 3), x, y, yaw, z, 0, 1.2 * s], [round(t + 0.18, 3), x, y, yaw, z, 0, s], [round(max(b.end, t + 0.2) + 0.2, 3), x, y, yaw, z, 0, s]]
    P = [p for i, p in enumerate(P) if not i or p[0] > P[i - 1][0]]
    b.prop(lib, (x, y, z), name=name or lib, scale=s, yaw=yaw, show=round(t, 3), path=P, **({"hide": round(hide, 3)} if hide else {}))
    return b.sfx(sound, t, loud)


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


def early(b, who, p, face):
    """Already in this pose in the first picture of the scene."""
    return b.do(who, "pose", -0.6, pose=p, keep=True, face=face, early=True)


def slide(b, who, x0, x1, y, t0, dur, face="scream"):
    put(b, who, x0, y, 40, face)
    early(b, who, SLIDE, face)
    b.do(who, "glide", t0, to=[x1, y], dur=dur, ease="out")
    return holds(b, who)


# ------------------------------------------------------------------ 1 the rule
b = B("In this town, if you lose, you fly home.")
c, f = T(b, "lose") - 0.08, T(b, "fly")
slide(b, "emma", 8.6, 5.9, 0.6, 0.0, 0.85)
ball(b, (0.0, 0.42, (-4.0, 0.4, 5.0), (4.3, 2.4, 1.6), 0.6), (0.42, c, (4.3, 2.4, 1.6), (-9.0, 0.0, 7.0), 1.0), hide=c)
b.sfx("squeak", 0.02, 0.9).sfx("whoosh", 0.0, 0.8).sfx("racket_hit", 0.42, 1.0).sfx("crowd_gasp", 0.1, 0.9)
pose(b, "emma", c, KNEEL, "worried").do("emma", "look", c + 0.1, turn=0, nod=-14).do("emma", "face", f, face="shock")
still(b, "rule_screen", 6.6, -9.0, show=round(c, 3))
b.sfx("thud", c, 0.8).sfx("ui_error", f, 0.7)
b.shot(0, (6.2, 0.8, -1.4, 6.4, 3, 6.2), 0.68, 0, "chest", kick=0.42).shot(c, (6.6, -5, -3.6, 11.4, 6, 18.0), 0.8, 0, "chest", punch=f)

b = B("And this girl has already booked her flight.", SQ)
k, f = T(b, "booked"), T(b, "flight")
put(b, "emma", 1.4, 0, 0, "happy")
still(b, "suitcase", -1.8, 0.4, s=0.9)
pose(b, "emma", 0.05, {"rarm.swing": 30, "rarm.raise": 24}, "happy").do("emma", "face", k, face="joy")
b.prop("flight_ticket", (0, -0.8, 7.0), name="ticket", scale=1.0, show=round(k, 3), path=[[0, 0, -0.8, 0, 7, 0, 0.2], [round(k, 3), 0, -0.8, -20, 7.0, 0, 0.3], [round(k + 0.12, 3), 0, -0.8, 8, 7.0, 0, 1.15], [round(k + 0.24, 3), 0, -0.8, 0, 7.0, 0, 1.0], [round(b.end + 0.2, 3), 0, -0.8, 0, 7.0, 0, 1.0]])
b.sfx("ding", k, 0.8).sfx("whoosh", f - 0.1, 0.6)
b.shot(0, (0, 0, -1.4, 7.0, 3, 8.2), 0.66, 0, "chest").shot(k - 0.03, (0, 0, -2.0, 8.0, 3, 13.0), 0.72, 0, "chest", punch=k)

# ------------------------------------------------------------------ 2 who she is
b = B("She's eighteen.", OUT)
e = T(b, "eighteen")
put(b, "emma", 5.0, 0, 8, "happy")
holds(b, "emma")
pose(b, "emma", 0.03, HIPS, "smug")
b.sign("18", (5.0, -0.6, 7.0), e, None, 1.6, GOLD).sfx("ui_confirm", e, 0.9).shot(0, (5.0, 0, 0.6, 5.0, 3, 8.4), 0.66, 0, "chest", punch=e)
b = B("Four months ago, she was sitting her school exams.", EXAM)
s = T(b, "sitting")
still(b, "exam_desk", 0, 0.9, name="desk0")
for n, seat, x, y in (("pupil", "desk", 0, -1.2), ("nora", "desk_l", 5.25, -1.2), ("kai", "desk_r", -5.25, -1.2), ("theo", "back_l", 5.25, -8.1), ("ivy", "back_m", 0, -8.1), ("ben", "back_r", -5.25, -8.1)):
    put(b, n, x, y, 0, "worried")
    b.do(n, "sit", -0.9, on=seat).do(n, "look", 0, turn=0, nod=20)
    cycle(b, n, ({"rarm.swing": 62, "rarm.raise": -14, "torso.pitch": 8}, {"rarm.swing": 70, "rarm.raise": -4, "torso.pitch": 8}), 0.05 * (x > 0), None, 0.16, "worried")
put(b, "teacher", 9.0, -3.6, -30, "blank")
b.do("teacher", "walk", 0.0, to=[3.2, -4.4])
b.do("pupil", "look", s, turn=0, nod=-4).do("pupil", "face", s, face="shock")
b.sign("4 MONTHS AGO", (0, -4.0, 13.4), 0.05, s - 0.05, 1.1, GOLD).sfx("ui_question", 0.05, 0.5).sfx("ui_scratch", 0.4, 0.6).sfx("ui_scratch", 1.2, 0.6).sfx("ui_drop", s, 0.6)
b.shot(0, (0, -2, -2.4, 13.0, 6, 16.8), 0.78, 0, "chest").shot(s - 0.04, (0, -0.4, -0.8, 6.4, 4, 8.2), 0.68, 0, "chest", punch=s)

b = B("She's number one hundred and fifty in the world.", SQ)
h, f = T(b, "hundred") + 0.1, T(b, "fifty")
A = (("three", 4.3, "2"), ("one", 0, "1"), ("two", -4.3, "3"))
C = (("dot", 3.8, "149"), ("emma", 0, "150"), ("gus", -3.8, "151"))
only(b, h, [a[0] for a in A], [a[0] for a in C])
for n, x, num in A:
    put(b, n, x, -0.6 if x else 0.2, 0, "smug")
    pose(b, n, 0.02, HIPS if x == 0 else "arms_crossed", "smug")
    b.sign(num, (x, -1.0, 7.0), 0.02, h, 1.1 if x else 1.5, GOLD)
for n, x, num in C:
    put(b, n, x, -0.8 if x else 0.4, 0, "blank" if x else "happy")
    b.sign(num, (x, -1.2, 7.0 if x else 7.6), h if x else f, None, 0.8 if x else 1.35, WHT if x else GOLD)
b.do("emma", "wave", f, face="joy").sfx("ui_confirm", 0.05, 0.6).sfx("ding", f, 0.9)
b.shot(0, (0, 0, -1.4, 11.6, 3, 11.8), 0.68, 0, "chest").shot(h, (0, 0, -1.4, 10.8, 3, 11.8), 0.68, 0, "chest", punch=f)


def gate(b, ticks=0, open_at=None):
    still(b, "entry_gate", 0, -8.0)
    for sx, yaw in ((1, 180), (-1, 0)):
        x = 4.95 * sx
        kw = {}
        if open_at is not None:
            kw["path"] = [[0, x, -8.0, yaw, 0, 0, 1], [round(open_at, 3), x, -8.0, yaw, 0, 0, 1], [round(open_at + 0.22, 3), x, -8.0, yaw + 95 * sx, 0, 0, 1], [round(b.end + 0.2, 3), x, -8.0, yaw + 95 * sx, 0, 0, 1]]
        still(b, "gate_door", x, -8.0, yaw=yaw, name="door%d" % sx, **kw)
    for i in range(ticks):
        still(b, "tick", 3.6 - 3.6 * i, -6.8, 9.6, name="tick%d" % i)


b = B("She has to win three matches, just to get in.", SQ)
w, g = T(b, "three"), T(b, "get")
gate(b)
put(b, "emma", 1.6, -1.0, 0, "worried").do("emma", "look", 0.2, turn=20, nod=-16).do("emma", "look", g, turn=0, nod=0).do("emma", "face", g, face="worried")
holds(b, "emma")
pose(b, "emma", g, "shrug", "worried")
b.sign("WIN 3 TO GET IN", (0, -6.6, 14.0), w, g - 0.04, 1.35, RED).sfx("thud", w, 0.9).sfx("metal", 0.1, 0.6)
b.shot(0, (0, -5, -1.4, 15.0, 6, 17.6), 0.76, 0, "ground").shot(w - 0.04, (0, -5, -3.0, 14.0, 6, 20.0), 0.8, 0, "ground", kick=w).shot(g - 0.03, (1.6, -1, -0.8, 5.4, 3, 7.4), 0.64, 0, "chest")

# ------------------------------------------------------------------ 3 the earphones
b = B("Minutes before the first one, she loses her earphones.", ROOM)
l, e = T(b, "loses"), T(b, "earphones")
put(b, "emma", 0, -0.8, 0, "worried")
b.prop("kit_bag", (0, 1.4, 0), name="bag", path=[[0, 0, 1.4, 0, 0, 0, 1], [0.3, 0, 1.4, 0, 0.5, 0, 1], [0.5, 0, 1.4, 6, 1.4, -70, 1], [0.8, 0, 1.4, -6, 1.7, -84, 1], [1.1, 0, 1.4, 6, 1.5, -80, 1], [round(e - 0.05, 3), 0, 1.4, 0, 1.5, -80, 1]], hide=round(e - 0.04, 3))
for i, (lib, x) in enumerate((("tennis_ball", 2.4), ("towel", -2.6), ("tennis_ball", -1.0), ("tennis_ball", 3.6))):
    t = 0.55 + 0.17 * i
    b.prop(lib, (0, 2, 1.5), name="fell%d" % i, show=t, path=[[t, x * 0.3, 2.0, 0, 1.6, 0, 1], [t + 0.16, x * 0.75, 2.4, 30, 2.2, 90, 1], [t + 0.34, x, 2.8, 60, 0.45 if lib == "tennis_ball" else 0, 0, 1], [round(b.end + 0.2, 3), x * 1.1, 2.8, 60, 0.45 if lib == "tennis_ball" else 0, 0, 1]])
    b.sfx("hit_soft", t + 0.3, 0.6)
pose(b, "emma", 0.1, {"arms.swing": [70, 70], "torso.pitch": 18}, "worried")
cycle(b, "emma", ({"arms.swing": [84, 60], "torso.pitch": 18}, {"arms.swing": [60, 84], "torso.pitch": 18}), 0.4, l, 0.14, "worried")
pose(b, "emma", l, "hands_on_head", "scream")
pop(b, "ear_case", 0, 1.9, 0.5, e, 0.95, sound="ui_drop")
b.sign("EMPTY!", (0, -1.6, 7.0), e + 0.12, None, 1.2, RED)
b.sign("MINUTES TO GO", (0, -2.0, 7.4), 0.05, l, 0.95, GOLD).sfx("ui_question", 0.05, 0.6)
b.shot(0, (0, 0, -1.4, 8.4, 4, 10.4), 0.7, 0, "chest").shot(l - 0.03, (0, 0, -0.6, 6.6, 4, 8.0), 0.66, 0, "chest", kick=l).shot(e - 0.04, (0, 0, -0.4, 6.0, 4, 8.8), 0.68, 0, "chest", punch=e)
b = B("So she tells herself, win this, and you can buy new ones.", ROOM)
w, y, n = T(b, "win"), T(b, "buy"), T(b, "new")
put(b, "emma", 0, -4.7, 0, "sad").do("emma", "sit", -0.9, on="bench").do("emma", "look", 0, turn=0, nod=14).do("emma", "look", 0.5, turn=0, nod=0).do("emma", "face", 0.55, face="worried")
put(b, "emma2", 0, 0, 0, "furious")
only(b, w - 0.03, ["emma"], ["emma2"])
holds(b, "emma2")
pose(b, "emma2", w, FIST, "furious").do("emma2", "face", y, face="joy")
b.sign("WIN = NEW ONES", (0, -1.4, 10.6), y, None, 1.0, GOLD)
pop(b, "earphones", 0, -1.0, 6.6, y, 1.3, sound="ding")
b.sfx("ui_drop", 0.05, 0.6).sfx("punch_light", w, 0.8).sfx("sparkle", n, 0.7)
b.shot(0, (0, -4.4, -0.6, 6.0, 3, 7.0), 0.64, 0, "chest").shot(w - 0.03, (0, 0, -0.6, 5.4, 3, 7.4), 0.66, 0, "chest", kick=w).shot(y - 0.03, (0, 0, -2.0, 7.4, 3, 14.0), 0.74, 0, "chest", punch=n)


# ------------------------------------------------------------------ 4 win, win, win
def point(b, me, you, t, set_x=4.0, speed=0.24, mine="furious", drop=None):
    """me hits the ball at t, it is past you a moment later."""
    put(b, me, set_x, 0.2, 40, mine)
    put(b, you, -set_x, -0.4, -40, "worried")
    holds(b, me), holds(b, you, until=drop)
    swing(b, me, t, mine)
    t0 = max(0.0, t - 0.3)
    legs = [(t0, t, (-set_x, 1.0, 4.0), (set_x - 1.3, 1.6, 5.6), 1.2)] if t - t0 > 0.05 else []
    ball(b, *legs, (t, t + speed, (set_x - 1.3, 1.6, 5.6), (-set_x + 1.8, 1.6, 0.2), 0.3), (t + speed, t + speed * 2, (-set_x + 1.8, 1.6, 0.2), (-set_x - 7, 1.2, 4.6), 0.4), scale=1.3)
    pose(b, you, t + speed * 0.7, {"rarm.swing": 100, "rarm.raise": 30, "torso.pitch": 16, "lleg.swing": -30, "rleg.swing": 30}, "scream")
    return b


for i, (line, you) in enumerate((("She wins.", "one"), ("And again.", "two"), ("And again.", "three"))):
    b = B(line, OUT)
    t = 0.2
    point(b, "emma", you, t)
    b.sign("%d" % (i + 1), (3.6 if i == 1 else 0, -4.0, 10.0), 0.02, None, 2.8, GOLD).sfx("ding", t + 0.16, 0.8)
    if i == 0:
        b.shot(0, (0, 0.2, -1.4, 11.4, 4, 13.6), 0.72, 0, "chest", kick=t)
    elif i == 1:
        b.shot(0, (3.6, 0, -1.2, 6.8, 4, 13.6), 0.72, 0, "chest", kick=t)
    else:
        b.shot(0, (0, 0.2, -1.4, 11.4, 4, 13.6), 0.72, 0, "chest", kick=t)
b = B("She's in!", SQ)
i = T(b, "in")
gate(b, 3, open_at=0.04)
put(b, "emma", 0, -9.4, 0, "joy")
pose(b, "emma", 0.02, UPS, "joy")
b.do("emma", "glide", 0.06, to=[0, -3.4], dur=0.42)
bounce(b, "emma", i, 1.0, "joy")
b.sign("SHE'S IN!", (0, -6.6, 14.0), i, None, 1.6, GREEN).sfx("metal", 0.03, 0.8).sfx("crowd_cheer", 0.05, 0.9).sfx("ding", i, 0.9)
b.shot(0, (0, -6, -1.4, 14.0, 6, 18.4), 0.78, 0, "ground", punch=i)
b = B("So much for that flight.", SQ)
f = T(b, "flight")
b.prop("big_plane", (16, -26, 16), name="plane", scale=0.95, path=[[0, 13, -26, 0, 14.5, 0, 0.95], [round(b.end + 0.2, 3), -13, -26, 0, 21.0, 0, 0.95]])
put(b, "emma", 1.5, 0, 0, "happy").do("emma", "look", 0.1, turn=0, nod=-22).do("emma", "wave", 0.15, face="joy").do("emma", "look", f, turn=0, nod=0)
pose(b, "emma", f + 0.05, "shrug", "smug")
still(b, "suitcase", -1.8, 0.4, s=0.9)
b.sfx("whoosh", 0.0, 1.0).sfx("rise", 0.1, 0.5).shot(0, (0, -2, -2.4, 9.0, 5, 15.0), 0.76, 0, "ground")

# ------------------------------------------------------------------ 5 the champion, and no set lost
b = B("Then she beats the Olympic champion.")
t, o = T(b, "beats"), T(b, "olympic")
point(b, "emma", "ace", t, drop=o - 0.05)
b.do("ace", "turn", o - 0.04, yaw=-8)
pose(b, "ace", o, "hands_on_head", "shock")
b.sign("OLYMPIC CHAMPION", (-4.0, -1.4, 7.6), o, None, 0.72, GOLD).sfx("crowd_cheer", t + 0.2, 0.9).sfx("ui_drop", o, 0.7)
b.shot(0, (0, 0.2, -1.4, 11.4, 4, 13.6), 0.72, 0, "chest", kick=t).shot(o - 0.04, (-4.0, 0, -0.8, 7.6, 3, 9.4), 0.68, 0, "chest", punch=o)
b = B("Nobody can take a single set off her.")
s = T(b, "single")
still(b, "sets_screen", 6.4, -8.0)
put(b, "emma", 6.4, -1.0, 0, "happy")
holds(b, "emma")
pose(b, "emma", 0.05, "arms_crossed", "smug").do("emma", "face", s + 0.3, face="joy")
b.sign("0", (3.2, -7.0, 8.7), 0.02, None, 1.5, WHT)
N = ("6", "12", "18")
for i, n in enumerate(N):
    a = 0.05 + i * (s + 0.2) / 2
    b.sign(n, (3.2, -7.0, 11.4), a, 0.05 + (i + 1) * (s + 0.2) / 2 if i < 2 else None, 1.5, GOLD).sfx("wood_knock", a, 0.7)
b.sfx("ding", s + 0.25, 0.8).shot(0, (6.4, -5, -2.0, 11.6, 6, 16.4), 0.78, 0, "chest").shot(s, (6.4, -5, -1.0, 11.4, 6, 14.6), 0.78, 0, "chest", punch=s + 0.25)

# ------------------------------------------------------------------ 6 the final
b = B("Now it's the final.")
f = T(b, "final")
put(b, "emma", 3.8, -2.6, 0, "worried"); put(b, "rival", -3.8, -2.6, 0, "worried")
holds(b, "emma"), holds(b, "rival")
b.do("emma", "walk", 0.0, to=[3.4, 0.6]).do("rival", "walk", 0.0, to=[-3.4, 0.6])
b.sign("THE FINAL", (0, -5.0, 11.0), f, None, 1.5, GOLD).sfx("thud", f, 0.9).sfx("crowd_cheer", 0.0, 1.0).shot(0, (0, -1, -1.4, 12.4, 4, 14.4), 0.74, 0, "chest", kick=f)
b = B("She's one game from winning.")
o, w = T(b, "one"), T(b, "winning")
still(b, "score_53", 6.4, -8.0)
put(b, "emma", 6.4, -1.0, 0, "furious")
holds(b, "emma")
pose(b, "emma", o, FIST, "furious")
b.sign("1 GAME TO GO", (6.4, -6.6, 14.4), o, None, 1.25, RED).sfx("rise", 0.05, 0.9).sfx("thud", o, 0.7)
b.shot(0, (6.4, -5, -2.0, 11.6, 6, 18.0), 0.8, 0, "chest", punch=o)
b = B("And she slides.")
s = T(b, "slides")
slide(b, "emma", 8.8, 5.6, 0.6, 0.05, 0.75)
ball(b, (0.0, 0.5, (-3.0, 0.4, 5.4), (3.6, 2.4, 1.2), 0.5), (0.5, 0.8, (3.6, 2.4, 1.2), (-1.0, 3.0, 0.1), 0.2), scale=1.3)
b.sfx("squeak", 0.08, 1.0).sfx("crowd_gasp", s, 1.0).sfx("bodyfall", s + 0.15, 0.9).shot(0, (6.2, 0.8, -1.4, 6.6, 3, 6.2), 0.68, 14, "chest", kick=s)
b = B("Her knee is bleeding.")
k, d = T(b, "knee"), T(b, "bleeding")
put(b, "cut", 5.4, 0, 0, "cry")
pose(b, "cut", 0, {"torso.pitch": 26, "arms.swing": [30, 30], "arms.raise": [16, 16], "head.nod": -20, "legs.raise": [8, 8]}, "worried").do("cut", "face", d, face="cry")
b.sfx("ui_error", k, 0.6).shot(0, (5.4, 0.2, -0.6, 5.0, 3, 6.6), 0.66, 0, "chest", punch=k).shot(d - 0.03, (5.4, 0.2, -0.1, 3.0, 2, 3.0), 0.62, 0, "chest", kick=d)
b = B("The match stops.")
s = T(b, "stops")
put(b, "umpire", 0, -11.9, 0, "worried").do("umpire", "sit", -0.9, on="chair")
pose(b, "umpire", 0, {"arms.swing": [20, 20]}, "worried")
pose(b, "umpire", s - 0.08, UP_HAND, "scream")
b.sign("STOP", (0, -12.6, 13.4), s, None, 1.5, RED).sfx("ref_whistle", s - 0.05, 0.7).sfx("thud", s, 0.8).shot(0, (0, -11.9, 2.0, 5.4, 3, 12.6), 0.72, 0, "chest", kick=s)
b = B("Everybody waits.")
w = T(b, "waits")
for n, x, y, p in (("earl", 9.9, -0.6, "arms_crossed"), ("dot", 6.4, 0.0, "hands_on_head"), ("gus", 2.9, -0.6, "hands_on_head")):
    put(b, n, x, y, 0, "worried")
    pose(b, n, 0.04, p, "worried")
    b.do(n, "look", w - 0.1, turn=16, nod=0).do(n, "look", w + 0.25, turn=-16, nod=0)
b.sign("...", (6.4, -1.0, 7.6), w - 0.1, None, 1.3, WHT).sfx("ui_question", w - 0.1, 0.6).shot(0, (6.4, 0, -1.2, 9.6, 3, 10.6), 0.68, 0, "chest", amount=0.3)
b = B("They patch it up.")
p = T(b, "patch")
for n in ("cut", "band"):
    put(b, n, 7.0, -0.2, 38, "worried")
    early(b, n, dict(SITF, **{"arms.swing": [-14, -14], "arms.raise": [14, 14]}), "worried")
only(b, p + 0.12, ["cut"], ["band"])
b.do("band", "face", p + 0.12, face="happy")
still(b, "court_bench", 7.0, -0.6, yaw=0)
put(b, "medic", 3.0, 1.0, -50, "worried")
early(b, "medic", {"legs.swing": [-80, 64], "arms.swing": [60, 60], "torso.pitch": 20}, "worried")
cycle(b, "medic", ({"legs.swing": [-80, 64], "arms.swing": [66, 50], "torso.pitch": 22}, {"legs.swing": [-80, 64], "arms.swing": [50, 66], "torso.pitch": 22}), 0.06, None, 0.12, "happy")
b.sfx("cloth", 0.05, 0.9).sfx("ui_pop", p + 0.12, 0.9).shot(0, (5.0, 0.6, -0.8, 7.0, 3, 6.8), 0.64, 0, "chest", punch=p + 0.12)
b = B("She walks back.")
put(b, "band", 9.4, -2.6, 0, "furious")
holds(b, "band")
b.do("band", "walk", 0.0, to=[7.4, 1.6], stop=False).do("band", "face", 0.02, face="furious")
b.sfx("crowd_cheer", 0.05, 0.8).sfx("rise", 0.0, 0.8).shot(0, (8.0, 0, -0.8, 5.6, 4, 8.0), 0.66, 0, "ground")
b = B("She serves. Ace!")
s, a = T(b, "serves"), T(b, "ace")
hit = a - 0.1
put(b, "band", 4.4, 0.2, 40, "furious")
holds(b, "band")
swing(b, "band", hit, "furious", 1.0)
put(b, "rival", -4.0, -0.4, -30, "worried")
holds(b, "rival")
pose(b, "rival", a + 0.02, {"rarm.swing": 100, "rarm.raise": 30, "torso.pitch": 16, "lleg.swing": -30, "rleg.swing": 30}, "scream")
ball(b, (0.0, hit, (3.0, 1.4, 3.6), (3.1, 1.6, 6.2), 2.4), (hit, a + 0.14, (3.1, 1.6, 6.2), (-2.4, 1.8, 0.1), 0.1), (a + 0.14, a + 0.36, (-2.4, 1.8, 0.1), (-13, 1.6, 4.0), 0.3), scale=1.3)
b.sign("ACE!", (0, -4.4, 10.4), a, None, 2.6, GOLD).sfx("crowd_cheer", a, 1.0).sfx("thud", a, 1.0)
b.shot(0, (4.0, 0.4, -0.8, 5.6, 4, 9.4), 0.68, 0, "ground").shot(a - 0.12, (0, 0.2, -0.4, 11.8, 4, 12.6), 0.72, 0, "ground", kick=a)

# ------------------------------------------------------------------ 7 the count and the name
b = B("Ten matches. Twenty sets. She won every single one.")
m, tw, s, w, e = 0.02, T(b, "twenty"), T(b, "sets"), T(b, "she"), T(b, "every")
put(b, "band", 6.4, 0, 0, "joy")
pose(b, "band", 0.02, "hands_on_head", "shock").do("band", "face", tw, face="joy")
cycle(b, "band", CHEER, tw, None, 0.3, "joy")
b.sign("10 MATCHES", (6.4, -1.4, 8.6), m, tw - 0.02, 0.98, WHT).sign("20 SETS", (6.4, -1.4, 8.6), tw, w - 0.1, 1.4, WHT)
still(b, "sets_screen", 6.4, -8.0, show=round(w - 0.1, 3))
b.sign("20", (3.2, -7.0, 11.4), w - 0.08, None, 1.5, GOLD).sign("0", (3.2, -7.0, 8.7), e, None, 1.5, WHT)
b.sfx("ding", m, 0.8).sfx("ding", tw, 0.9).sfx("thud", w - 0.08, 0.8).sfx("ding", e, 1.0).sfx("crowd_cheer", 0.0, 0.8)
b.shot(0, (6.4, 0, -1.2, 7.6, 3, 11.2), 0.7, 0, "chest", punch=m).shot(tw - 0.02, (6.4, 0, -1.6, 8.4, 3, 12.0), 0.7, -18, "ground", punch=tw).shot(w - 0.1, (6.4, -5, -2.0, 11.6, 6, 16.4), 0.78, 0, "chest", punch=e)
CR = (("gus", 12.4, -3.4), ("dot", 8.9, -5.6), ("max", 3.9, -5.6), ("kit", 0.9, -3.4))


def trophy(b, x, y=0.3, z=5.4, s=0.74, t=None):
    P = [[0, x, y, 0, z, 0, s], [round(b.end + 0.2, 3), x, y, 0, z, 0, s]] if t is None else [[0, x, y, 0, z, 0, s], [round(t, 3), x, y, 0, z, 0, s], [round(t + 0.12, 3), x, y, 0, z + 0.7, 0, s * 1.08], [round(t + 0.3, 3), x, y, 0, z, 0, s], [round(b.end + 0.2, 3), x, y, 0, z, 0, s]]
    return b.prop("silver_cup", (x, y, z), name="cup", scale=s, path=P)


HOLD = {"arms.swing": [160, 160], "arms.raise": [-16, -16]}
b = B("And this really happened.")
r = T(b, "really")
put(b, "band", 6.4, 0, 0, "joy")
pose(b, "band", 0.02, HOLD, "joy")
trophy(b, 6.4, t=r)
for n, x, y in CR:
    put(b, n, x, y, 0, "joy")
cheer(b, *[c[0] for c in CR])
b.sign("TRUE STORY", (6.4, -3.0, 12.0), r, None, 1.25, RED).sfx("thud", r, 1.0).sfx("crowd_cheer", 0.0, 0.9).fx("confetti", 0.1, 6.4, 0, 9)
b.shot(0, (6.4, -1, -2.0, 10.4, 5, 15.2), 0.76, 0, "ground", kick=r)
b = B("Emma Raducanu. Twenty twenty-one.")
e, n, y = 0.03, T(b, "raducanu"), T(b, "twenty")
put(b, "band", 6.4, 0.6, 0, "happy")
pose(b, "band", 0.02, HIPS, "happy").do("band", "face", y, face="joy")
for q, x, yy in CR:
    put(b, q, x, yy, 0, "joy")
cheer(b, *[c[0] for c in CR], poses=CLAP, step=0.16, face="happy")
b.sign("EMMA", (6.4, -0.8, 12.9), e, None, 1.2, GOLD).sign("RADUCANU", (6.4, -0.8, 11.0), n, None, 1.2, GOLD).sign("US OPEN 2021", (6.4, -0.8, 9.0), y, None, 1.0, WHT)
b.fx("confetti", 0.05, 6.4, 0, 9).sfx("ui_confirm", n, 0.9).sfx("ding", y, 1.0).sfx("crowd_cheer", 0.05, 0.8)
b.shot(0, (6.4, -0.4, -2.0, 9.4, 4, 16.0), 0.76, 0, "chest", punch=y)

# ------------------------------------------------------------------ 8 the question
b = B("So, would you have booked that flight?", SQ)
k, f = T(b, "booked"), T(b, "flight")
end = f + 0.55
put(b, "band", 0.4, 0, 0, "happy")
still(b, "suitcase", -2.8, 0.2, s=0.9)
b.prop("flight_ticket", (2.5, 1.1, 3.0), name="ticket", scale=0.42, yaw=0, show=0)
pose(b, "band", 0.03, {"larm.swing": 84, "larm.raise": 30, "rarm.swing": 10}, "worried")
b.do("band", "look", k, turn=0, nod=0).do("band", "face", f, face="smug")
pose(b, "band", f, {"larm.swing": 84, "larm.raise": 30, "rarm.swing": 60, "rarm.raise": 50}, "smug")
b.do("band", "face", end + 0.1, face="happy")
bounce(b, "band", end + 0.9, 0.6, "joy")
b.prop("big_plane", (16, -40, 14), name="plane", scale=0.8, show=round(end, 3), path=[[0, 24, -44, 0, 13, 0, 0.8], [round(end, 3), 24, -44, 0, 13, 0, 0.8], [round(b.end + 0.2, 3), -24, -44, 0, 17.0, 0, 0.8]])
b.sfx("ui_question", 0.1, 0.7).sfx("ding", f, 0.7).sfx("whoosh", end + 0.2, 0.5)
b.shot(0, (0, 0, -1.2, 9.0, 3, 9.6), 0.66, 0, "chest", punch=k).shot(end, (0, 0, -2.0, 9.4, 3, 12.6), 0.7, 0, "chest")

# the spoken words stay off the faces: a height per scene (0 top, 1 bottom), or [[from this second, height], ...]
WORDS = {0: [[0, 0.78], [0.86, 0.68]], 5: 0.84, 6: [[0, 0.75], [1.9, 0.86]], 7: 0.80, 11: 0.61, 13: [[0, 0.75], [0.83, 0.86]], 14: 0.66, 16: 0.72, 18: 0.66, 19: 0.72, 21: 0.86, 22: 0.66, 23: 0.72,
         24: [[0, 0.75], [1.8, 0.67]], 26: 0.84}
for i, bt in enumerate(plan_writer.beats):
    bt["words_at"] = WORDS.get(i, 0.76)
used = {n for bt in plan_writer.beats for n in bt["place"]}
finish({k: v for k, v in CAST.items() if k in used}, ("buddy", "zoe"))
