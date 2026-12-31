"""Writes plan.json for "One Length, One Year", episode 3 of the swimming series:
    python examples/swim3/make_plan.py bounce/clips/swim3
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from swim_staging import *  # noqa: E402,F403

open_clip(sys.argv[1])


def wave(b, x, y, t0, t1, y1, s=1.0, name="wave", hide=None):
    """The machine's wave rolls from (x, y) to y1."""
    n = max(2, int((t1 - t0) * 12))
    P = [[round(t0 + (t1 - t0) * i / n, 3), x, round(y + (y1 - y) * i / n, 3), 0, round(-1.2 + 0.35 * math.sin(i * 0.9), 3), 0, s] for i in range(n + 1)]
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop("big_wave", (x, y, -1.2), name=name, path=P, scale=s, show=round(t0, 3), **kw)


# ------------------------------------------------------------------ the rule
b = B("In this town, if you swim backstroke, you go back. One length, one year.", POOL)
g, o, n, y = T(b, "go"), T(b, "one"), T(b, "one", 0, 2), T(b, "year")
faces(b, gran="joy")
swim(b, "gran", BACK_UP, (3.6, -7.2), (-0.2, -6.4), 0, 1.15, step=0.15, yaw=26, face="joy", wash=1.1, loud=0.35, depth=0.9)
b.do("gran", "shrink", 0.4, to=0.66, dur=0.4)
for i in range(4):
    splash(b, 0.05 + 0.26 * i, 5.8 - 1.2 * i, -10.2, 1.2 - 0.12 * i, loud=0.7 if i == 0 else 0.35)
poof(b, 1.1, -0.2, -8.0, 0.2, 0.8)
b.sfx("fall", 0.4, 0.8).sfx("rise", 0.0, 0.5)
c = 1.22
b.do("gran", "hide", c)
faces(b, kidgran="shock").at(kidgran=(0, -8.2, 0, 1.0)).do("kidgran", "hide", 0).do("kidgran", "show", c)
pose(b, "kidgran", c, {"arms.swing": [90, 90], "arms.raise": [10, 10], "head.nod": 16}, "shock")
pose(b, "kidgran", o - 0.05, UP, "joy")
b.do("kidgran", "hop", n)
foam(b, [(c, 0, -8.2), (b.end, 0, -8.2)], 0.8, show=c, name="foam2")
b.sign("PART 3", (1.2, -10.4, 4.6), 0.6, c, 0.6, GOLD)
b.sign("1 LENGTH", (0, -9.6, 6.5), o, n - 0.03, 0.66, BLUE).sign("-1 YEAR", (0, -9.6, 6.5), n, None, 0.72, GOLD)
b.sfx("ding", o, 0.7).sfx("ding", n, 0.9).sfx("sparkle", c, 0.8)
b.shot(0, (1.4, -6.9, -0.5, 5.6, 3, 3.6), 0.52, 0, "high", kick=0.4, amount=0.1).shot(c, (0, -8.2, -0.5, 5.8, 3, 7.6), 0.62, 0, "chest", punch=n)
b = B("My grandma did sixty. Now she's in my class.", "school_hall")
s, n, c_ = T(b, "sixty"), T(b, "now"), T(b, "class")
faces(b, kidgran="joy", mia="shock", ben="shock", gran="grin").at(kidgran=(0, 0, 0), mia=(3.0, -1.4, -30), ben=(-3.0, -1.4, 30), gran=(0, 0, 0))
pose(b, "gran", 0, FLEX, "grin").do("gran", "hide", n - 0.05).do("kidgran", "hide", 0).do("kidgran", "show", n - 0.05)
for q in ("mia", "ben"):
    b.do(q, "hide", 0).do(q, "show", n - 0.05)
b.sign("60 LENGTHS", (0, -0.8, 7.6), s, n - 0.05, 0.62, GOLD).sfx("ding", s, 0.8)
cycle(b, "kidgran", ({"arms.swing": [160, 20], "arms.raise": [0, 30], "torso.roll": 8}, {"arms.swing": [20, 160], "arms.raise": [30, 0], "torso.roll": -8}), n, b.end - 0.05, 0.2, "joy")
b.do("kidgran", "hop", n + 0.1).do("kidgran", "hop", c_)
b.sfx("sparkle", n, 0.7).sfx("boing", n + 0.1, 0.5).sfx("boing", c_, 0.5)
b.shot(0, (0, 0, 0, 5.6, 3, 8.6), 0.6, 0).shot(n - 0.05, (0, -0.4, 0, 8.6, 3, 6.4), 0.6, 0, punch=c_)

# ------------------------------------------------------------------ a dog's life
b = B("And me? I'm Jax's dog.", "driveway")
j = T(b, "jax's")
faces(b, jax="smug").at(jax=(-2.8, -0.4, 14))
pose(b, "jax", 0, {"larm.swing": 60, "larm.raise": 20, "rarm.swing": 10}, "smug")
dog(b, [(0, 1.7, 0.7, 10), (b.end, 1.7, 0.7, 10)], scale=1.3, hops=False)
b.prop("dog_lead", (-1.5, 1.6, 3.0), name="lead", scale=0.86).do("jax", "face", j, face="evil")
b.sfx("ui_drop", 0.1, 0.7).sfx("bark", j, 0.6).shot(0, (1.7, 1.4, 1.0, 4.4, 3, 4.6), 0.56, 0).shot(j - 0.1, (-0.4, 0, 0, 8.4, 3, 7.0), 0.62, 0, punch=j + 0.3)
b = B("He makes me sit. He makes me fetch. He makes me wear a bow tie.", "driveway", not_shown={"sit": "the dog sits down on the word"})
s, f0, f, w0, t = T(b, "sit"), T(b, "he", 0, 2), T(b, "fetch"), T(b, "he", 0, 3), T(b, "bow")
faces(b, jax="smug").at(jax=(-3.0, -0.6, 24))
pose(b, "jax", 0.02, {"rarm.swing": 96, "rarm.raise": -8}, "angry").do("jax", "point", s, to=[2.0, 0.6]) if False else pose(b, "jax", 0.02, {"larm.swing": 100, "larm.raise": 6}, "angry")
arc(b, "milo_dog", (0, s, (1.9, 0.6, 0), (1.9, 0.6, 0), 0, -10, -10, 0, 0), (s, s + 0.16, (1.9, 0.6, 0), (1.9, 0.2, -0.75), 0.2, -10, -10, 0, 26), scale=1.3, name="dog", hide=f0 - 0.04)
b.sfx("thud", s, 0.8)
pose(b, "jax", f0 - 0.04, {"larm.swing": 170, "larm.raise": 10}, "joy")
pose(b, "jax", f - 0.12, {"larm.swing": 50, "larm.raise": 20, "torso.pitch": 10}, "joy")
arc(b, "tennis_ball", (f0 - 0.04, f - 0.14, (-1.6, 0.6, 5.0), (-1.6, 0.6, 5.0), 0, 0, 0, 0, 0), (f - 0.14, w0, (-1.6, 0.6, 5.0), (12, 2.0, 0.6), 3.4, 0, 0, 0, 600), scale=1.8, name="ball", show=f0 - 0.04, hide=w0 - 0.03)
dog(b, [(f0 - 0.04, 0.6, 1.0, -60), (f - 0.05, 0.6, 1.0, -60), (w0, 7.4, 1.6, -80)], scale=1.3, name="dog2", show=f0 - 0.04, hide=w0 - 0.03)
b.sfx("whoosh", f - 0.1, 0.9).sfx("bark", f, 0.9)
b.prop("milo_dog_bow", (0.4, 1.0, 0), name="dog3", scale=1.5, show=round(w0 - 0.03, 3), path=[[round(w0 - 0.03, 3), 0.4, 1.0, 40, 0, 0, 1.5], [round(t - 0.05, 3), 0.4, 1.0, 40, 0, 0, 1.5], [round(t + 0.12, 3), 0.4, 1.0, -6, 0, 0, 1.5], [round(b.end + 0.1, 3), 0.4, 1.0, -6, 0, 0, 1.5]])
b.do("jax", "face", t, face="joy").sfx("ding", t, 0.9).sfx("sparkle", t + 0.05, 0.8).fx("sparkle", t, 2.6, 3, 5).fx("sparkle", t + 0.1, -1.6, 3, 4)
b.shot(0, (-0.4, 0, 0, 8.6, 3, 7.2), 0.6, 0, punch=s).shot(f0 - 0.04, (1.2, 0, 0, 10.4, 3, 8.6), 0.62, 0, punch=f).shot(w0 - 0.03, (0.2, 1.4, 0.4, 5.2, 3, 5.8), 0.6, 0, punch=t)
b = B("The worst part? I was starting to like it.", "driveway")
i_, l = T(b, "i"), T(b, "like")
b.prop("milo_dog_bow", (0, 0.6, 0), name="dog", scale=1.6, path=[[round(k / 8, 3), 0, 0.6, (9 if k % 2 else -9) if k / 8 > i_ else 0, 0.35 if k % 2 and k / 8 > i_ else 0, 0, 1.6] for k in range(int(b.end * 8) + 2)])
b.prop("tennis_ball", (2.9, 2.0, 0.7), name="ball", scale=1.6)
hearts(b, i_, 0, 1.6, 6.6, 4)
hearts(b, l, -0.4, 1.6, 6.6, 4)
b.sfx("ui_question", 0.1, 0.6).sfx("sparkle", i_, 0.8).sfx("bark", l, 0.9).shot(0, (0, 1.4, 2.2, 4.2, 3, 4.2), 0.56, 0).shot(i_ - 0.05, (0.4, 0.8, 0, 7.4, 3, 7.6), 0.6, 0, punch=l)

# ------------------------------------------------------------------ the idea
b = B("But my brother was still a butterfly. And I had an idea.", MOON)
s, a, i_ = T(b, "still"), T(b, "and"), T(b, "idea")
flyer(b, "fly_kai_sad", [(0, -1.0, 1.2, 3.6, 10), (a, 0.4, 1.2, 3.2, -10)], 1.3, flap=2.6, bob=0.25, rate=1.1, hide=a - 0.05)
dog(b, [(a - 0.05, 0, 0.6, 24), (i_ - 0.05, 0, 0.6, 24), (i_ + 0.08, 0, 0.6, 0), (b.end, 0, 0.6, 0)], scale=1.6, show=a - 0.05, hops=False)
b.prop("bulb", (0, 0.2, 8.2), name="bulb") if False else b.sign("!", (0, -0.4, 8.2), i_, None, 1.3, GOLD)
b.sfx("ui_drop", s, 0.6).sfx("ding", i_, 1.1).sfx("bark", i_ + 0.1, 0.8).fx("sparkle", i_, 2.4, 1, 7).fx("sparkle", i_ + 0.08, -2.4, 1, 6)
b.shot(0, (-0.3, 1.2, 2.6, 5.2, 3, 5.0), 0.56, 0, amount=0.3).shot(a - 0.05, (0, 0.6, 0.2, 5.8, 3, 8.4), 0.6, 0, "chest", punch=i_)
b = B("One year ago, I wasn't a dog. And he wasn't a butterfly.", POOL, not_shown={"dog": "a year ago: he is a boy", "butterfly": "a year ago: his brother is a boy"})
i_, h = T(b, "i"), T(b, "he")
faces(b, milo="joy", kai="grin").at(milo=(1.9, -0.6, 0), kai=(-1.9, -0.8, 0))
b.do("milo", "wave", i_, face="joy").do("milo", "hop", i_ + 0.3)
pose(b, "kai", h, FLEX, "grin").do("kai", "hop", h + 0.2)
b.sign("1 YEAR AGO", (0, -1.4, 7.6), 0, None, 0.68, WHT)
b.sfx("ui_confirm", 0.02, 0.7).sfx("sparkle", 0.05, 0.6).sfx("boing", i_ + 0.3, 0.4).sfx("boing", h + 0.2, 0.4)
b.shot(0, (0, -0.7, 0, 7.2, 3, 9.0), 0.62, 0, amount=0.2, punch=h)
b = B("So that night, he held on tight. And I swam one length, on my back.", MOON)
h, a, o, k = T(b, "held"), T(b, "and"), T(b, "one"), T(b, "back")
c = a - 0.04


def floatdog(t0, t1, p, q, name, **kw):
    P, n = [], int((t1 - t0) * 10)
    for i in range(n + 1):
        t, u = t0 + (t1 - t0) * i / n, i / n
        P.append([round(t, 3), round(p[0] + (q[0] - p[0]) * u, 3), round(p[1] + (q[1] - p[1]) * u, 3), round(64 + 4 * (-1) ** i, 1), round(1.9 + 0.16 * math.sin(3 * t), 3), 180, 1.4])
    b.prop("milo_dog", (p[0], p[1], 1.9), name=name, path=P, scale=1.4, **kw)
    return b.prop("fly_kai", (p[0], p[1], 1.5), name="kai_" + name, scale=0.95, flap=1.5, path=[[r[0], round(r[1] - 0.2, 3), round(r[2] + 0.3, 3), 0, round(r[4] - 0.35, 3), 0, 0.95] for r in P], **kw)


floatdog(0, c, (1.8, -7.6), (0.6, -7.6), "d1", hide=round(c, 3))
foam(b, [(0, 1.4, -7.6), (c, 0.2, -7.6)], 0.9, hide=c, name="f1")
floatdog(c, b.end + 0.05, (4.6, -8.0), (-3.6, -7.8), "d2", show=round(c, 3))
foam(b, [(c, 4.6, -8.0), (b.end, -3.6, -7.8)], 1.0, show=c, name="f2")
for i in range(6):
    splash(b, a + 0.3 * i, 6.6 - 1.4 * i, -11.0, 0.9, loud=0.35)
b.sfx("squeak", h, 0.6).sfx("splash", 0.1, 0.4).sfx("sparkle", o, 0.5)
b.shot(0, (0.8, -7.4, -0.3, 6.4, 3, 4.8), 0.56, 0, "chest").shot(c, (0.4, -8, -0.3, 8.6, 3, 5.4), 0.58, 0, "chest", move="hold")
b = B("Poof! I was me again. Just a bit smaller.", MOON)
m, j, s = T(b, "me"), T(b, "just"), T(b, "smaller")
faces(b, milo="joy", kai="joy").at(milo=(1.5, -8.4, 0, 1.2), kai=(-1.7, -8.8, 0, 1.6))
sizes(b, milo=0.74)
sizes(b, kai=0.84)
pose(b, "milo", 0, UP, "joy")
pose(b, "kai", 0, UP, "joy")
poof(b, 0, 0, -10.0, 0.4, 1.3)
splash(b, 0.0, 3.8, -10, 1.2)
splash(b, 0.05, -4.0, -10, 1.2, loud=0.4)
foam(b, [(0, 1.5, -8.4), (b.end, 1.5, -8.4)], 0.7, name="f1")
foam(b, [(0, -1.7, -8.8), (b.end, -1.7, -8.8)], 0.8, name="f2")
b.do("milo", "look", j, turn=0, nod=8).do("milo", "face", j, face="shock")
pose(b, "milo", j, {"arms.swing": [70, 70], "arms.raise": [10, 10]}, "shock").do("kai", "look", j, turn=40, nod=10)
b.do("milo", "shrink", s, to=0.62, dur=0.3).sfx("sparkle", m, 1.0).sfx("fall", s, 0.7).shot(0, (0, -8.6, -0.5, 7.4, 3, 6.6), 0.6, 0, kick=0.02).shot(j - 0.05, (1.5, -8.4, 0.0, 3.4, 3, 3.6), 0.54, 0, punch=s)

# ------------------------------------------------------------------ waves
b = B("But the lifeguard had found us.", MOON)
l, f = T(b, "lifeguard"), T(b, "found")
faces(b, guard="evil").at(guard=(0, -0.8, 0)).do("guard", "hold", 0, item="bug_net", arm="down")
pose(b, "guard", 0, {"rarm.swing": 150, "rarm.raise": 14}, "evil")
b.do("guard", "face", f, face="evil").do("guard", "nod", f).sfx("thud", l, 1.1).sfx("ui_error", f, 0.7).sfx("rise", 0.2, 0.5)
b.shot(0, (0, -0.8, 0.2, 6.6, 3, 9.4), 0.62, 0, "ground", punch=f)
b = B("He pulled the big lever. Waves!", MOON)
p, l, w = T(b, "pulled"), T(b, "lever"), T(b, "waves")
faces(b, guard="evil").at(guard=(3.2, -1.2, -40))
b.prop("wave_lever", (0, -1.8, 0), name="lever", hide=round(w - 0.05, 3))
b.prop("lever_arm", (0, -0.9, 2.2), name="arm", hide=round(w - 0.05, 3), path=[[0, 0, -0.9, 90, 2.2, 30, 1.0], [round(p, 3), 0, -0.9, 90, 2.2, 30, 1.0], [round(l + 0.05, 3), 0, -0.9, 90, 2.2, -46, 1.0], [round(b.end + 0.1, 3), 0, -0.9, 90, 2.2, -46, 1.0]])
pose(b, "guard", 0, {"arms.swing": [120, 120], "arms.raise": [-6, -6], "torso.pitch": 4}, "evil")
pose(b, "guard", p, {"arms.swing": [80, 80], "torso.pitch": -14}, "furious")
wave(b, 0, -24, w - 0.05, b.end + 0.1, -11, 1.0)
b.do("guard", "hide", w - 0.05)
b.sfx("metal", p + 0.1, 0.9).sfx("fire_alarm", l, 0.35).sfx("water_rush", w - 0.05, 1.2).sfx("whoosh", w, 1.0)
b.shot(0, (1.3, -1.4, 0, 9.0, 3, 7.2), 0.6, 0, punch=l).shot(w - 0.05, (0, -10, -0.6, 10, 8, 7.4), 0.66, 0, "chest", kick=w)
b = B("They pushed Kai back. And back. Two lengths.", MOON)
a, t = T(b, "and"), T(b, "two")


def swept(b, who, t0, t1, p, q, size0, face="scream", yaw=20, depth=0.7):
    """`who` lies on the back, pushed along by a wave."""
    b.d["place"][who] = [p[0], p[1], yaw, depth]
    faces(b, **{who: face})
    sizes(b, **{who: size0})
    b.do(who, "glide", t0, to=list(q), dur=round(t1 - t0, 3))
    cycle(b, who, (BACK[0], BACK[1]), -0.1, t1, 0.16, face)
    return foam(b, [(t0, *p), (t1, *q)], 1.0 * size0 + 0.2, show=t0, hide=t1, name="fo_" + who)


swept(b, "kai", 0, b.end, (4.4, -8.6), (-3.6, -7.6), 0.84, yaw=60)
wave(b, 0, -14.6, 0, b.end, -12.0)
sizes(b, milo=0.64)
faces(b, milo="scream").at(milo=(3.4, -2.4, 160))
pose(b, "milo", 0, UP, "scream")
b.sfx("water_rush", 0, 0.9).sfx("whoosh", a, 0.9).sign("-2", (-1.0, -9.4, 7.6), t, None, 1.1, GOLD).sfx("ding", t, 0.8)
b.shot(0, (0.6, -8.6, -0.4, 9.6, 4, 7.0), 0.58, 0, "chest", move="hold", punch=t)
b = B("He was ten. Six lengths. Six. Eleven lengths. A baby.", MOON)
t, s1, s2, e, bb = T(b, "ten"), T(b, "six"), T(b, "six", 0, 2), T(b, "eleven"), T(b, "baby")
faces(b, kai="shock", baby="cry").at(kai=(0, -7.8, 0, 1.2), baby=(0, -7.6, 0, -0.1))
sizes(b, kai=0.80)
b.do("kai", "shrink", s1 + 0.1, to=0.60, dur=0.25).do("kai", "sink", s1 + 0.1, to=0.9, dur=0.2)
pose(b, "kai", 0, {"arms.swing": [60, 60], "arms.raise": [50, 50], "head.nod": 14}, "shock")
pose(b, "kai", s1, UP, "scream")
b.do("kai", "hide", e + 0.22).do("baby", "hide", 0).do("baby", "show", e + 0.22)
pose(b, "baby", e, {"arms.swing": [150, 150], "arms.raise": [-20, -20]}, "cry").do("baby", "hop", bb)
foam(b, [(0, 0, -7.7), (b.end, 0, -7.7)], 0.85)
wave(b, 0, -13.4, 0, b.end + 0.1, -11.6)
b.sign("10", (0, -9.0, 6.6), t, s2 - 0.03, 1.1, GOLD).sign("6", (0, -9.0, 6.6), s2, e + 0.2, 1.1, GOLD).sign("0", (0, -9.0, 6.6), e + 0.22, None, 1.1, RED)
poof(b, e + 0.16, 0, -7.0, 0.0, 0.6)
b.sfx("ding", t, 0.9).sfx("fall", s1 + 0.1, 0.8).sfx("ding", s2, 0.9).sfx("fall", e, 0.9).sfx("ding", bb, 0.9).sfx("water_rush", 0, 0.5)
b.shot(0, (0, -7.8, -0.4, 5.6, 3, 7.6), 0.6, 0, "chest", punch=t).shot(s1 - 0.04, (0, -7.8, -0.4, 5.4, 3, 7.2), 0.6, 0, "chest", punch=s2).shot(e + 0.1, (0, -7.7, -0.4, 4.6, 3, 7.0), 0.58, 0, "chest", punch=bb)
b = B("One more, and he wouldn't be born yet.", MOON)
n, y = T(b, "wouldn't"), T(b, "yet")
faces(b, baby="cry").at(baby=(2.6, -7.2, 10, 0.1)).do("baby", "glide", 0, to=[-2.2, -6.8], dur=round(b.end, 3))
pose(b, "baby", 0, {"arms.swing": [150, 150], "arms.raise": [-20, -20]}, "cry")
foam(b, [(0, 2.6, -7.2), (b.end, -2.2, -6.8)], 0.7)
wave(b, 0, -13.0, 0, b.end + 0.1, -9.6, 1.05)
b.sign("-1 ?", (0, -8.0, 7.6), n, None, 1.1, RED)
b.sfx("ui_error", n, 0.9).sfx("rise", 0.2, 0.9).sfx("water_rush", 0, 0.8).shot(0, (0, -7.6, -0.4, 8.0, 4, 8.4), 0.6, 0, "chest", kick=n)
b = B("I can't swim. So I did the only thing I could.", MOON)
s, o, c_ = T(b, "so"), T(b, "only"), T(b, "could")
c = o - 0.04
sizes(b, milo=0.70)
faces(b, milo="terror").at(milo=(0, -2.4, 0))
pose(b, "milo", 0, {"arms.swing": [140, 140], "arms.raise": [-10, -10]}, "terror")
shake(b, "milo", 0.1, s - 0.1, 3, 0.07, "terror")
pose(b, "milo", s, FLEX, "furious")
b.do("milo", "backwards", o, dist=0.6).do("milo", "glide", o + 0.12, to=[0, -9.4], dur=0.78).do("milo", "sink", o + 0.12, to=-4.4, dur=0.34).do("milo", "sink", o + 0.5, to=3.4, dur=0.42).do("milo", "hide", o + 0.98)
pose(b, "milo", o + 0.1, {"arms.swing": [176, 176], "torso.pitch": 20}, "scream")
pose(b, "milo", o + 0.5, {"arms.swing": [178, 178], "torso.pitch": 100, "legs.swing": [0, 0]}, "scream")
splash(b, o + 0.86, 0, -9.4, 1.6)
splash(b, o + 0.92, 2.6, -9.8, 0.8, loud=0.3)
splash(b, o + 0.94, -2.6, -9.8, 0.8, loud=0.3)
b.sfx("squeak", s, 0.9).sfx("whoosh", o + 0.1, 1.0).shot(0, (0, -2.4, 1.0, 3.6, 3, 3.4), 0.52, 0).shot(s - 0.05, (0, -2.4, 0.2, 5.0, 3, 4.8), 0.56, 0, punch=s + 0.1).shot(c, (0, -7, -0.4, 6.6, 5, 9.4), 0.62, 0, "chest")
b = B("I pulled the plug.", UNDER)
p, g = T(b, "pulled"), T(b, "plug")
sizes(b, milo=0.70)
faces(b, milo="furious").at(milo=(4, -5.0, 0, -4.0))
pose(b, "milo", 0, {"arms.swing": [20, 20], "arms.raise": [0, 0], "legs.swing": [20, -10], "torso.pitch": 10}, "furious")
b.do("milo", "sink", p, to=-6.4, dur=0.5)
pose(b, "milo", p, {"arms.swing": [60, 60], "legs.swing": [40, 40], "torso.pitch": -10}, "furious")
arc(b, "big_plug", (0, p + 0.12, (4, -4.6, 0), (4, -4.6, 0), 0, 0, 0, 0, 0), (p + 0.12, g + 0.2, (4, -4.6, 0), (4, -4.2, 3.0), 0.6, 0, 0, 0, 0), scale=0.75, name="plug")
bubble(b, 6.2, -4.4, 1.0, 0.0)
bubble(b, 1.6, -4.4, 2.0, 0.1, s=0.8)
bubble(b, 4.4, -4.8, 0.4, g, s=1.4)
b.sfx("bubbles", 0.0, 0.9).sfx("metal", p, 0.6).sfx("plug_pop", g, 1.3).sfx("water_rush", g + 0.05, 1.0)
b.shot(0, (4, -4.6, 0, 6.4, 3, 9.2), 0.6, 0, "chest", kick=g)
b = B("Round and round and down it went.", MOON)
d = T(b, "down")
c = b.end
water(b, MOON, [(0, -0.3), (d, -1.4), (c + 0.1, -4.6)])
P = []
for i in range(int(c * 12) + 3):
    t = i / 12
    P.append([round(t, 3), 0, -9.5, round(-420 * t, 1), round(at_([(0, -0.1), (d, -1.2), (c + 0.2, -4.4)], t), 3), 0, 1.25])
b.prop("whirl", (0, -9.5, -0.1), name="whirl", path=P, scale=1.25)
faces(b, baby="scream").at(baby=(3.8, -9.5, 0, -0.1))
sizes(b, baby=0.55)
for i in range(1, int(c / 0.14) + 2):
    t = 0.14 * i
    r = 3.8 - 2.0 * t / c
    a_ = -5.6 * t
    b.do("baby", "glide", t - 0.14, to=[round(r * math.cos(a_), 2), round(-9.5 + r * math.sin(a_) * 0.8, 2)], dur=0.14)
b.do("baby", "sink", d, to=4.4, dur=round(c - d, 3))
pose(b, "baby", 0, UP, "scream")
b.sfx("water_rush", 0, 1.3).sfx("rise", 0.1, 0.5).sfx("bubbles", d, 1.0)
b.shot(0, (0, -9.0, -1.0, 8.6, 6, 5.0), 0.6, 0, "high", amount=0.4)
b = B("And I caught my brother.", BOTTOM)
k = T(b, "caught")
sizes(b, milo=0.70)
faces(b, milo="scream", baby="scream").at(milo=(0, 1.0, 0), baby=(0, 2.0, 0, -11.0)).do("baby", "sink", 0, to=-1.5, dur=round(k + 0.1, 3))
touch(b, ("milo", "baby"))
pose(b, "milo", 0, {"arms.swing": [150, 150], "arms.raise": [-10, -10], "head.nod": -24}, "scream")
pose(b, "baby", 0, UP, "scream")
pose(b, "milo", k + 0.08, CARRY, "joy")
pose(b, "baby", k + 0.1, {"arms.swing": [30, 30], "arms.raise": [30, 30], "legs.swing": [60, 60]}, "happy")
b.do("baby", "sink", k + 0.12, to=-0.55, dur=0.12)
b.sfx("whoosh", 0, 0.8).sfx("boing", k + 0.08, 0.9).sfx("ding", k + 0.12, 0.8).fx("sparkle", k + 0.1, 1.6, 2, 4).fx("sparkle", k + 0.15, -1.6, 2, 4)
b.shot(0, (0, 1.2, 0, 5.6, 3, 8.0), 0.62, 0, "chest", punch=k + 0.1)

# ------------------------------------------------------------------ the deep end
b = B("Then it was quiet. The pool was empty.", BOTTOM)
q, p, e = T(b, "quiet"), T(b, "pool"), T(b, "empty")
sizes(b, milo=0.70)
faces(b, milo="worried", baby="happy").at(milo=(0, 1.0, 0), baby=(0, 2.0, 0, -0.55))
touch(b, ("milo", "baby"))
pose(b, "milo", 0, CARRY, "worried")
pose(b, "baby", 0, {"arms.swing": [30, 30], "arms.raise": [30, 30], "legs.swing": [60, 60]}, "happy")
b.do("milo", "look", p, turn=40, nod=0).do("milo", "look", e, turn=-40, nod=0)
for i in range(3):
    b.sfx("ui_drop", 0.3 + 0.8 * i, 0.25)
b.shot(0, (0, 1.4, 0, 4.6, 3, 5.0), 0.54, 0).shot(p - 0.05, (0, -4, 0, 14, 8, 11), 0.66, 0, "high")
b = B("And at the bottom of the deep end, something opened its eyes.", BOTTOM, look="pooldark")
d, s, o, y = T(b, "deep"), T(b, "something"), T(b, "opened"), T(b, "eyes")
sizes(b, milo=0.70)
faces(b, milo="terror", baby="shock").at(milo=(1.8, 1.8, 0), baby=(1.8, 2.8, 0, -0.55))
touch(b, ("milo", "baby"))
pose(b, "milo", 0, CARRY, "worried")
pose(b, "baby", 0, {"arms.swing": [30, 30], "arms.raise": [30, 30], "legs.swing": [60, 60]}, "shock")
b.do("milo", "face", s, face="terror").do("milo", "look", d, turn=-30, nod=0)
E = [[round(o, 3), -1.6, -9.0, 0, 5.4, 0, 0.05], [round(o + 0.14, 3), -1.6, -9.0, 0, 4.4, 0, 1.25], [round(o + 0.75, 3), -1.6, -9.0, 0, 4.4, 0, 1.25], [round(o + 0.8, 3), -1.6, -9.0, 0, 5.4, 0, 0.05], [round(o + 0.92, 3), -1.6, -9.0, 0, 4.4, 0, 1.3],
     [round(b.end + 0.1, 3), -1.5, -5.4, 0, 4.6, 0, 1.55]]
b.prop("croc_eyes", (-1.6, -9.0, 4.4), name="eyes", show=round(o, 3), path=E)
b.prop("swim_croc_shut", (-1.4, -20.0, -0.4), name="croc") if False else None
shake(b, "milo", y + 0.1, b.end, 3, 0.07, "scream")
b.sfx("ui_question", d, 0.4).sfx("thud", o, 1.4).sfx("ui_glitch", o + 0.8, 0.7).sfx("rise", y, 1.0).sfx("thud", y + 0.4, 1.0).sfx("thud", y + 1.0, 1.2)
b.shot(0, (1.4, 2.0, 0.2, 4.8, 3, 5.0), 0.56, 0).shot(s - 0.05, (0, -4, 0, 9.6, 8, 9.4), 0.64, 0, "chest", kick=o, amount=0.35).shot(y + 0.75, (-0.4, -4, 0.2, 10.4, 8, 9.4), 0.64, 0, "chest", kick=y + 0.8, amount=0.3)
finish()
