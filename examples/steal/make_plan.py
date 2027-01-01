"""Writes plan.json for the basketball episode "Steal":  python examples/steal/make_plan.py bounce/clips/steal

zeke = the narrator (brand new shoes, always on the left), zeke2 = the other one (moon dust on his shoes, always on the right), shade = the thief.
The clue is there from the first second: the thief turns into the Zeke with the new shoes."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import hoops_stage as H  # noqa: E402
from hoops_stage2 import *  # noqa: E402,F401,F403
from hoops_stage2 import B as B_  # noqa: E402
from real_stage import early, words_at  # noqa: E402
from tennis_staging import T, cycle  # noqa: E402

open_clip(sys.argv[1])
H.CAST.update(zeke="zeke_new", zeke2="zeke_moon", shade="thief_zeke")
SIZE.update(zeke2=SIZE["zeke"], shade=SIZE["zeke"])
CUP = (0, -15.1, 10.0)                                     # the middle of the rim (radius 1.25)
DIN, GOLD_ = "dining_room", "#facc15"
TUG = {"arms.swing": [84, 84], "arms.raise": [-8, -8], "torso.pitch": -10}
THROW0 = {"arms.swing": [150, 150], "arms.raise": [-14, -14], "torso.pitch": -8}
THROW = {"arms.swing": [104, 104], "arms.raise": [-10, -10], "torso.pitch": 14}
ONE = {"rarm.swing": 168, "rarm.raise": 4, "larm.swing": 0, "larm.raise": 4}
HEAD = "hands_on_head"


def B(text, set_=TOWN, look="dusk", **kw):
    return B_(text, set_, look=look, **kw) if look else B_(text, set_, **kw)


def clock(b, lib, **kw):
    return b.prop(lib, (0, -30, 0), name=kw.pop("name", lib), **kw)


def tick(b, lib, n=2):
    clock(b, lib)
    for i in range(n):
        b.sfx("wood_knock", 0.05 + 0.45 * i, 1.0)
    return b.shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=0.05)


def pose(b, who, t, p, face=None):
    return b.do(who, "pose", t, pose=p, keep=True, **({"face": face} if face else {}))


def blink(b, who, times):
    """Fades in and out: gone at every even time, back at every odd one."""
    for i, t in enumerate(times):
        b.do(who, "show" if i % 2 else "hide", t)
    return b


def swap(b, t, old, new):
    return b.do(old, "hide", t).do(new, "hide", 0).do(new, "show", t)


def tug(b, t0, t1, a="zeke", c="zeke2", x=1.75, y=0.0, lib="zeke_ball", to=0.0):
    """Both pull at the ball."""
    put(b, a, x, y, 48); put(b, c, -x, y, -48)
    early(b, a, TUG, "furious"); early(b, c, TUG, "scream")
    P, t, k = [], 0.0, 0
    while t < t1:
        s = 0.34 if k % 2 else -0.34
        P.append([round(t, 3), s, y + 0.95, 0, 2.45, 10 * s, 1.0])
        for q, side in ((a, 1), (c, -1)):
            b.do(q, "pose", t, pose={"torso.pitch": -18 if (k % 2) == (side > 0) else -2}, keep=True)
        t, k = t + 0.17, k + 1
    return P


def hug(b, x, y, t=0.0, who="zeke2", look=True):
    """Dad hugs him from behind: both faces to us."""
    put(b, "dad", x, y - 1.45, 0, "happy"); put(b, who, x, y, 0, "joy")
    early(b, "dad", {"arms.swing": [58, 58], "arms.raise": [-24, -24], "torso.pitch": 0, "head.nod": 2}, "happy")
    early(b, who, {"arms.swing": [30, 30], "arms.raise": [10, 10], "head.nod": -8}, "joy")
    return touch(b, (who, "dad"))


# ------------------------------------------------------------------ 1 the rule
b = B("In this town, if they steal your ball, they become you.", look=None)
s, c, m = 0.5, 0.72, T(b, "become")                       # the ball and the face are both gone in the first second
P = [[0, -0.9, 0.95, 0, 2.45, 0, 1.0]] + [[round(0.22 + p[0], 3)] + p[1:] for p in tug(b, 0.22, s - 0.22, a="shade", c="zeke2") if 0.22 + p[0] < s]
b.d["place"]["shade"] = [4.3, 0, 48]                      # he rushes in and grabs it
b.do("shade", "glide", 0, to=[1.75, 0], dur=0.22).do("shade", "face", 0, face="evil").fx("dust", 0.05, 3.8, 0.4, 0.3, 0.6).sfx("punch", 0.22, 0.9)
put(b, "zeke", 1.75, 0, 48, "evil")
P += [[round(s + 0.12, 3), 1.15, 1.2, 0, 2.7, 0, 1.0], [round(b.end + 0.1, 3), 1.15, 1.25, 0, 2.4, 0, 1.0]]
b.prop("zeke_ball", P[0][1:3] + [P[0][4]], name="ball", path=P)
pose(b, "zeke2", s + 0.05, {"arms.swing": [84, 84], "arms.raise": [20, 20], "torso.pitch": 8}, "scream")
pose(b, "shade", s + 0.05, dict(H.HUG_BALL, **{"torso.pitch": 0}), "evil"); early(b, "zeke", H.HUG_BALL, "evil")
swap(b, c, "shade", "zeke")
b.do("zeke", "turn", c + 0.1, yaw=12).do("zeke2", "face", c + 0.1, face="terror")
pose(b, "zeke2", c + 0.14, HEAD, "terror")
b.do("zeke", "face", m, face="smug").do("zeke", "look", m, turn=-30, nod=0)
poof(b, c, 1.75, 0.2)
b.sfx("whoosh", 0.0, 0.9).sfx("punch", s, 0.9).sfx("ui_glitch", c, 0.9).sfx("thud", m, 0.7)
b.shot(0, (0, 0, -0.6, 7.6, 3, 6.6), 0.62, 0, "chest", kick=0.1).shot(c - 0.06, (0.2, 0, -0.6, 7.2, 3, 6.4), 0.62, 0, "chest", punch=m)

b = B("And you disappear. Forever.", look=None)
d, f = T(b, "disappear"), T(b, "forever")
put(b, "zeke", 1.75, 0, 8, "evil"); held(b, "zeke", lib="zeke_ball")
put(b, "zeke2", -1.75, 0, -8, "terror"); early(b, "zeke2", {"arms.swing": [70, 70], "arms.raise": [24, 24], "head.nod": 16}, "terror")
blink(b, "zeke2", [d, d + 0.08, d + 0.18, d + 0.24, d + 0.32, d + 0.37, d + 0.42])
b.fx("sparkle", d + 0.42, -1.75, 0.6, 2.6).sfx("ui_glitch", d, 0.9).sfx("ui_pop", d + 0.42, 0.9)
b.sign("FOREVER", (1.75, -0.6, 6.0), f - 0.04, None, 0.6, RED).sfx("thud", f, 1.0).do("zeke", "face", f, face="smug")
b.shot(0, (0, 0, -0.6, 7.6, 3, 6.4), 0.62, 0, "chest", punch=d).shot(f - 0.06, (1.75, 0, 0.6, 4.4, 3, 6.0), 0.66, 0, "chest", punch=f)

# ------------------------------------------------------------------ 2 last night
b = B("Last night, somebody stole mine.", "bedroom", look="hall_night")
s = T(b, "stole")
put(b, "zeke2", -8.6, -3.6, 0, "sleep").do("zeke2", "sleep", 0, on="bed")
put(b, "shade", -3.3, -0.4, 10, "evil")
early(b, "shade", {"arms.swing": [60, 60], "torso.pitch": 26, "head.nod": -14}, "evil")
b.prop("zeke_ball", (-3.6, 1.3, 0.75), name="ball floor", hide=round(s, 3))
held(b, "shade", t0=s, lib="zeke_ball", show=round(s, 3))
pose(b, "shade", s + 0.02, {"torso.pitch": 0, "head.nod": 0}, "smug")
b.do("shade", "look", s + 0.25, turn=26, nod=0)
b.sign("Z Z Z", (-7.6, -4.0, 7.0), 0.05, size=0.7, color=WHITE)
b.sfx("snore", 0.05, 0.7).sfx("whoosh", s, 0.9).sfx("ui_glitch", s + 0.1, 0.5).shot(0, (-5.6, -1.8, -0.6, 8.2, 4, 7.8), 0.62, 0, "high", punch=s)

b = B("Now there's another me.", DIN, look=None)
a = T(b, "another")
put(b, "zeke", 1.75, 0, 10, "shock").do("zeke", "look", 0.05, turn=40, nod=0); put(b, "zeke2", -1.75, 0, -10, "smug")
pose(b, "zeke", a, HEAD, "scream"); pose(b, "zeke2", a, "hips", "smug")
b.sign("ME", (1.75, -0.4, 5.6), 0.03, None, 0.6, GOLD_).sign("ME?", (-1.75, -0.4, 5.6), a, None, 0.6, RED)
b.sfx("ui_question", 0.05, 0.7).sfx("boing", a, 0.8).shot(0, (0, 0, -0.8, 7.4, 3, 7.6), 0.64, 0, "chest", punch=a)


def table(b, *who):
    for n, k in who:
        put(b, n, -8 + 4 * (k - 1), -10, 0, "joy").do(n, "sit", -0.9, on="chair%d" % k)
    return b


b = B("He's eating my breakfast.", DIN, look=None, not_shown={"eating": "he spoons up the cereal"})
m = T(b, "breakfast")
table(b, ("zeke2", 2)); b.prop("cereal_bowl", (-3.2, -7.2, 3.09), name="bowl", scale=0.85)
cycle(b, "zeke2", ({"rarm.swing": 124, "rarm.raise": -30, "head.nod": 14, "larm.swing": 40}, {"rarm.swing": 64, "rarm.raise": -10, "head.nod": 2, "larm.swing": 40}), 0.02, None, 0.16, "joy")
b.sign("MY BREAKFAST", (-4, -10.6, 7.9), m, None, 0.5, RED).sfx("glass_tink", 0.1, 0.8).sfx("glass_tink", 0.45, 0.8).sfx("ui_error", m, 0.7)
b.shot(0, (-4, -9.4, 1.6, 6.4, 3, 7.0), 0.64, 0, "chest", punch=m)
b = B("With my dad.", DIN, look=None)
m = T(b, "dad")
table(b, ("zeke2", 2), ("dad", 1)); b.prop("cereal_bowl", (-3.2, -7.2, 3.09), name="bowl", scale=0.85)
touch(b, ("zeke2", "dad"))
cycle(b, "dad", ({"torso.pitch": -8, "head.nod": -12, "arms.swing": [40, 40]}, {"torso.pitch": 6, "head.nod": 4, "arms.swing": [60, 60]}), 0.02, None, 0.14, "joy")
cycle(b, "zeke2", ({"torso.pitch": -8, "head.nod": -12}, {"torso.pitch": 6, "head.nod": 4}), 0.06, None, 0.14, "joy")
b.sfx("ui_drop", m, 0.8).shot(0, (-6.0, -9.4, 1.4, 8.6, 3, 7.4), 0.62, 0, "chest", punch=m)

b = B("And when the buzzer goes, I'm gone.")
z, i, g = T(b, "buzzer"), T(b, "i'm"), T(b, "gone")
clock(b, "clock_0001", hide=round(z, 3)); clock(b, "shot_clock_zero", show=round(z, 3))
put(b, "zeke", 0, 0.4, 0, "terror"); early(b, "zeke", {"arms.swing": [72, 72], "arms.raise": [26, 26], "head.nod": 14}, "terror")
blink(b, "zeke", [g - 0.14, g - 0.07, g + 0.03, g + 0.09, g + 0.16, g + 0.2, g + 0.28])
b.fx("sparkle", g + 0.28, 0, 1.2, 2.6)
b.sfx("fire_alarm", z, 0.8).sfx("ui_glitch", g - 0.1, 0.9).sfx("ui_pop", g + 0.28, 0.8)
b.shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", kick=z).shot(i - 0.05, (0, 0.4, -0.4, 5.0, 3, 5.6), 0.62, 0, "chest", punch=g)

# ------------------------------------------------------------------ 3 the chase
b = B("I had one minute.")
tick(b, "clock_0100", 2)
b = B("So I chased him to the court.")
e = b.end + 0.1
put(b, "zeke2", 2.4, -1.4, 54, "scream"); put(b, "zeke", 6.6, 0.8, 54, "furious")
t2 = stride(b, "zeke2", (-5.0, -1.4), 0.0, e, 0.14, 46); held(b, "zeke2", track=t2, lib="zeke_ball")
stride(b, "zeke", (-0.6, 0.8), 0.0, e, 0.14, 46, arms=True)
b.sfx("whoosh", 0.05, 0.8).sfx("rise", 0.1, 0.5).shot(0, (1.4, -0.4, -0.8, 9.6, 4, 7.0), 0.56, 0, "chest", punch=T(b, "chased")).shot(b.end * 0.55, (-2.4, -0.4, -0.8, 9.6, 4, 7.0), 0.56, 0, "chest")
b = B("I grabbed the ball.")
g = T(b, "grabbed")
P = tug(b, 0, b.end + 0.2)
b.prop("zeke_ball", P[0][1:3] + [P[0][4]], name="ball", path=P)
b.sfx("punch", g, 1.0).sfx("squeak", g + 0.2, 0.6).sfx("squeak", g + 0.45, 0.6).shot(0, (0, 0, -0.6, 7.2, 3, 6.0), 0.62, 0, "chest", kick=g)
b = B('And he screamed, "Give me back my face!"', not_shown={"give": "he points at the face he wants back"})
s, g, f = T(b, "screamed"), T(b, "give"), T(b, "face")
P = tug(b, 0, g - 0.1)
b.prop("zeke_ball", P[0][1:3] + [P[0][4]], name="ball", path=P, hide=round(g - 0.05, 3))
b.do("zeke2", "turn", g - 0.05, yaw=-16)
pose(b, "zeke2", g, {"arms.swing": [96, 96], "arms.raise": [44, 44], "head.nod": -6, "torso.pitch": 6}, "scream")
pose(b, "zeke2", f, {"rarm.swing": 96, "rarm.raise": 62, "larm.swing": 12, "larm.raise": 10}, "scream")
b.do("zeke", "face", s, face="shock")
b.sfx("rise", 0.1, 0.6).sfx("thud", g, 0.9).sfx("ui_error", f, 0.7).shot(0, (0, 0, -0.6, 7.2, 3, 6.0), 0.62, 0, "chest", punch=s).shot(g - 0.05, (-1.75, 0, 0.9, 4.0, 3, 4.6), 0.6, 0, "chest", kick=g)

# ------------------------------------------------------------------ 4 the first twist
b = B("Wait. He thinks I'm the thief?")
h, t = T(b, "he"), T(b, "thief")
put(b, "zeke", 1.75, 0.3, 0, "shock"); put(b, "zeke2", -1.75, 0, -26, "furious")
early(b, "zeke", {"arms.swing": [30, 30], "arms.raise": [20, 20]}, "shock")
early(b, "zeke2", {"rarm.swing": 92, "rarm.raise": 50}, "furious")
b.do("zeke", "look", h, turn=36, nod=0).do("zeke", "look", t - 0.1, turn=0, nod=0)
pose(b, "zeke", t, {"rarm.swing": 62, "rarm.raise": -46, "larm.swing": 20, "larm.raise": 30}, "shock")
b.sign("THE THIEF?", (0.9, -0.4, 6.0), t, None, 0.44, RED)
b.sfx("ui_scratch", 0.0, 1.0).sfx("ui_question", h, 0.5).sfx("thud", t, 1.0).shot(0, (1.75, 0.3, 1.2, 3.6, 3, 4.0), 0.6, 0, "chest", punch=0.05).shot(h - 0.06, (0, 0, -0.6, 7.6, 3, 7.4), 0.64, 0, "chest", punch=t)


def three(b, face="happy", dadface="sus", x=2.55, p="hips"):
    """Dad between the two of them."""
    put(b, "dad", 0, -1.7, 0, dadface); put(b, "zeke", x, 0.3, 8, face); put(b, "zeke2", -x, 0.3, -8, face)
    for q in ("zeke", "zeke2"):
        early(b, q, p, face)
    return b


b = B("My dad couldn't tell us apart.")
c, u = T(b, "couldn't"), T(b, "apart")
three(b)
b.do("dad", "look", 0.06, turn=-34, nod=18).do("dad", "look", c + 0.14, turn=34, nod=18).do("dad", "look", u - 0.14, turn=-34, nod=18)
pose(b, "dad", u, HEAD, "dizzy")
b.sign("?", (0, -2.2, 8.9), u - 0.05, None, 1.1, GOLD_).sfx("ui_question", c, 0.7).sfx("boing", u, 0.8).shot(0, (0, -0.6, -1.0, 9.4, 4, 10.6), 0.68, 0, "chest", punch=u)
b = B("So he asked us a question.")
q_ = T(b, "question")
three(b, "worried", "neutral", p={"arms.swing": [6, 6]})
for q, s_ in (("zeke", -1), ("zeke2", 1)):
    b.do(q, "look", 0.05, turn=20 * s_, nod=-16)
pose(b, "dad", 0.1, ONE, "sus")
b.sfx("ui_question", q_, 0.9).shot(0, (0, -0.6, -1.0, 9.0, 4, 9.6), 0.68, 0, "chest", punch=q_)
b = B('"What did I say before the big shot?"')
k, g = T(b, "before"), T(b, "big")
put(b, "dad", 0, 0, 0, "sus"); early(b, "dad", "hips", "sus")
pose(b, "dad", k, THROW0, "furious"); pose(b, "dad", g, THROW, "scream")
b.prop("zeke_ball", (0, 1.5, 7.6), name="ball", show=round(k, 3), path=[[0, 0, 1.0, 0, 7.4, 0, 1], [round(g, 3), 0, 1.0, 0, 7.4, 0, 1], [round(g + 0.3, 3), 0.4, 4.4, 0, 9.6, 200, 1], [round(g + 0.5, 3), 0.6, 7.0, 0, 12.0, 300, 1]])
b.sfx("whoosh", g, 0.9).shot(0, (0, 0, 2.2, 5.0, 3, 5.0), 0.6, 0, "chest").shot(k - 0.05, (0, 0, -0.8, 6.0, 3, 9.8), 0.66, 0, "chest", punch=g)
b = B('We both said, "Just let it go."')
j, g = T(b, "just"), T(b, "go")
put(b, "zeke", 1.75, 0, 6, "happy"); put(b, "zeke2", -1.75, 0, -6, "happy")
for q, s_ in (("zeke", 1), ("zeke2", -1)):
    b.do(q, "look", 0.05, turn=14 * s_, nod=0)
    pose(b, q, j, {"arms.swing": [136, 136], "arms.raise": [10, 10]}, "joy")
    b.do(q, "look", g + 0.05, turn=46 * s_, nod=0).do(q, "face", g + 0.05, face="shock")
b.sfx("ding", j, 0.8).sfx("ui_glitch", g + 0.05, 0.6).shot(0, (0, 0, -0.6, 7.2, 3, 6.8), 0.62, 0, "chest", punch=j)

# ------------------------------------------------------------------ 5 one shot each
b = B("So we got one shot each.")
o = T(b, "one")
put(b, "zeke", 1.75, 0, 0, "furious"); put(b, "zeke2", -1.75, 0, 0, "furious")
for q in ("zeke", "zeke2"):
    early(b, q, {"arms.swing": [6, 6]}, "furious"); pose(b, q, o, ONE, "furious")
b.sign("1 SHOT EACH", (0, -1.0, 6.9), o, None, 0.54, GOLD_).sfx("ding", o, 0.9).shot(0, (0, 0, -0.8, 7.4, 3, 8.4), 0.66, 0, "chest", punch=o)
b = B("Miss it, and you're the fake.")
f = T(b, "fake")
b.sign("MISS = FAKE", (0, -14.0, 15.6), f - 0.2, None, 0.72, RED)
b.fx("sparkle", 0.1, 0, -13, 11).sfx("ui_question", 0.05, 0.6).sfx("thud", f, 1.0).shot(0, (CUP[0], CUP[1], 6.6, 9.0, 3, 11.6), 0.66, 0, "ground", punch=f)


def throws(b, who, t, face="furious", x=0.0):
    """who throws the ball up, towards us, at t."""
    put(b, who, x, 0, 0, face); early(b, who, THROW0, face)
    pose(b, who, t, THROW, "scream")
    return fly(b, "zeke_ball", [(0, x, 0.75, 5.1), (max(0.02, t - 0.02), x, 0.75, 5.1), (t + 0.12, x, 2.4, 6.6), (t + 0.26, x, 4.6, 7.4), (t + 0.4, x, 7.0, 7.6)], "ball", hide=round(t + 0.4, 3)).sfx("whoosh", t, 0.9)


def rim(b, t, name="ball2", side=1, show=0.0):
    """The ball comes down on the rim at t and jumps away to the side."""
    x, y, z = CUP
    return fly(b, "zeke_ball", [(max(0.0, t - 0.24), side * 3.4, y + 4.4, z + 5.4), (t, side * 1.25, y + 0.5, z + 0.85), (t + 0.12, side * 2.4, y + 1.6, z + 2.4), (t + 0.3, side * 4.4, y + 3.4, z + 1.6), (t + 0.5, side * 6.4, y + 5.4, z - 2.4)],
               name, show=round(max(show, t - 0.24), 3)).fx("impact", t, side * 1.2, y + 1.4, z + 0.6).sfx("metal", t, 1.0)


b = B("The other me missed.")
m = T(b, "missed")
throws(b, "zeke2", 0.16); rim(b, m + 0.08, side=-1)
b.sfx("crowd_gasp", m + 0.1, 0.8).shot(0, (0, 0, -0.4, 5.2, 3, 7.4), 0.64, 0, "chest").shot(m - 0.16, (-0.6, CUP[1], 6.4, 9.0, 4, 9.0), 0.58, 0, "ground", kick=m + 0.08)


def bonk(b, who, t, x=0.0, y=0.0, z=3.3, side=1, face="dizzy"):
    """The ball hits who in the face at t and bounces off."""
    b.prop("zeke_ball", (side * 5, 3, 7), name="ball", path=[[0, x + side * 3.4, y + 3.4, 0, z + 3.0, 0, 1], [round(t, 3), x + 0.15 * side, y + 1.35, 0, z + 0.1, 200, 1], [round(t + 0.14, 3), x - side * 0.9, y + 2.4, 0, z + 1.9, 300, 1],
                                                            [round(t + 0.34, 3), x - side * 2.2, y + 3.6, 0, z + 1.6, 420, 1], [round(t + 0.6, 3), x - side * 3.8, y + 4.8, 0, 0.75, 500, 1]])
    pose(b, who, t, {"torso.pitch": -24, "head.nod": -24, "arms.swing": [66, 66], "arms.raise": [44, 44]}, face)
    return b.fx("impact", t, x, y + 1.3, z + 0.1).sfx("punch", t, 1.0).sfx("boing", t, 0.8)


b = B("He hit the Mayor.")
h = T(b, "hit")
put(b, "mayor", 0, 0, 0, "smug"); early(b, "mayor", "hips", "smug")
bonk(b, "mayor", h + 0.06, z=4.7, side=-1).shot(0, (0, 0, -0.4, 5.6, 3, 9.0), 0.66, 0, "chest", kick=h + 0.06)
b = B("Then I missed.")
m = T(b, "missed")
throws(b, "zeke", 0.1); rim(b, m + 0.06, side=1, show=m - 0.1)
b.shot(0, (0, 0, -0.4, 5.2, 3, 7.4), 0.64, 0, "chest").shot(m - 0.1, (0.6, CUP[1], 6.4, 9.0, 4, 9.0), 0.58, 0, "ground", kick=m + 0.06)
b = B("I hit me.")
h = T(b, "hit")
put(b, "zeke2", -1.75, 0.3, -6, "shock"); put(b, "zeke", 1.75, 0, 20, "shock"); early(b, "zeke", HEAD, "scream")
bonk(b, "zeke2", h + 0.03, x=-1.75, y=0.3, z=3.2, side=1).shot(0, (0, 0, -0.6, 7.2, 3, 6.4), 0.62, 0, "chest", kick=h + 0.03)

# ------------------------------------------------------------------ 6 the shoes
b = B("Twenty-four seconds.")
tick(b, "clock_0024", 2)
b = B("Then Dad looked at our shoes.")
l, s = T(b, "looked"), T(b, "shoes")
three(b, "worried", "neutral", p={"arms.swing": [6, 6], "arms.raise": [6, 6]})
b.do("dad", "look", l, turn=-26, nod=12).do("dad", "look", s, turn=26, nod=12).do("dad", "face", l, face="sus").do("dad", "face", s + 0.25, face="shock")
pose(b, "dad", l, {"torso.pitch": 10, "arms.swing": [20, 20]}, "sus")
for q in ("zeke", "zeke2"):
    b.do(q, "look", s, turn=0, nod=32).do(q, "face", s + 0.3, face="shock")
b.sfx("ui_question", l, 0.7).sfx("rise", s, 0.6).shot(0, (0, -0.6, -1.0, 9.0, 4, 9.6), 0.68, 0, "chest", punch=l).shot(s - 0.04, (0, 0, -1.5, 8.0, 4, 6.2), 0.6, 0, "chest", punch=s + 0.3)


def feet(b, who, t, x=0.0):
    """First the shoes, then at t the whole boy."""
    put(b, who, x, 0, 0, "shock")
    return b.shot(0, (x, 0, -1.9, 2.4, 2, 2.6), 0.62, 0, "chest", punch=0.05).shot(t, (x, 0, -0.5, 4.4, 2, 6.6), 0.64, 0, "chest", punch=t + 0.05)


b = B("His were covered in moon dust.")
c, m = T(b, "covered"), T(b, "moon")
feet(b, "zeke2", m)
early(b, "zeke2", {"arms.swing": [4, 4], "arms.raise": [24, 24]}, "shock")
for i, t in enumerate((c, c + 0.34, m + 0.1)):
    s_ = "lleg" if i % 2 else "rleg"
    b.do("zeke2", "pose", t - 0.1, pose={s_ + ".swing": 26}, keep=True).do("zeke2", "pose", t, pose={s_ + ".swing": 0}, keep=True).fx("dust", t, -0.5 if i % 2 else 0.5, 0.9, 0.05, 0.22).sfx("hit_soft", t, 0.8)
b.sign("MOON DUST", (0, -0.6, 5.7), m, None, 0.5, WHITE).sfx("sparkle", m, 0.8)
b = B("Mine were brand new.")
n = T(b, "brand")
feet(b, "zeke", T(b, "new"))
early(b, "zeke", {"arms.swing": [4, 4], "arms.raise": [24, 24]}, "shock")
b.fx("sparkle", n, 1.0, 0.0, 1.5).sign("BRAND NEW", (0, -0.6, 5.7), T(b, "new"), None, 0.5, GOLD_).sfx("ding", n, 1.0)

# ------------------------------------------------------------------ 7 but I remember it
b = B("But I went to the moon.", MOON, look=None)
m = T(b, "moon")
put(b, "zeke", 0, 0, 0, "joy"); held(b, "zeke", lib="dad_ball")
b.do("zeke", "sink", 0.05, to=-1.6, dur=0.34).do("zeke", "sink", 0.45, to=0, dur=0.36).fx("sparkle", m, 0, 0, 6).sfx("whoosh", 0.05, 0.6).sfx("rise", 0.05, 0.5)
b.shot(0, (-1.2, -1, -0.6, 7.0, 3, 9.4), 0.64, 0, "ground", punch=m)
b = B("I remember it.")
r = T(b, "remember")
put(b, "zeke", 0, 0, 0, "worried"); early(b, "zeke", {"arms.swing": [20, 20]}, "worried")
pose(b, "zeke", r, HEAD, "terror")
b.sfx("ui_glitch", r, 0.7).shot(0, (0, 0, 1.0, 3.8, 3, 4.4), 0.6, 0, "chest", punch=r)
b = B("I saved my dad.", MOON, look=None)
ride(b, (3.2, -2.8), (-0.4, 0.8), 0.0, b.end + 0.1, 34, 0.22, 0.44, face="joy", kid="joy", sink=-4.1)
b.sfx("ui_confirm", T(b, "saved"), 0.8).shot(0, (0.8, -1, -0.8, 7.6, 4, 11.0), 0.68, 0, "ground", punch=T(b, "dad"))
b = B("Didn't I?")
put(b, "zeke", 0, 0, 0, "cry"); early(b, "zeke", {"arms.swing": [10, 10], "head.nod": 6}, "cry")
b.sfx("ui_question", 0.1, 0.8).shot(0, (0, 0, 1.3, 3.2, 3, 3.6), 0.58, 0, "chest", punch=0.1)
b = B("Dad let go of my hand.")
l, g = T(b, "let"), T(b, "go")
put(b, "zeke", 1.9, 0.2, 0, "worried"); put(b, "dad", -1.75, 0, 0, "sad")
early(b, "zeke", {"larm.swing": 0, "larm.raise": 46, "rarm.swing": 6}, "worried"); early(b, "dad", {"rarm.swing": 0, "rarm.raise": 24, "larm.swing": 4}, "sad")
b.do("zeke", "look", 0.05, turn=-26, nod=-10).do("dad", "look", g, turn=-30, nod=10)
pose(b, "dad", g, {"rarm.raise": 2}, "sad").do("dad", "glide", g, to=[-2.7, -0.6], dur=0.5)
b.do("zeke", "face", g + 0.05, face="cry")
touch(b, ("zeke", "dad"), t1=round(g + 0.5, 2))
b.sfx("ui_drop", g, 1.0).shot(0, (-0.2, 0, -0.8, 7.8, 3, 9.0), 0.66, 0, "chest", punch=g)

# ------------------------------------------------------------------ 8 the name
b = B("Ten seconds.")
tick(b, "clock_0010", 2)
b = B("I looked at the ball.")
l = T(b, "looked")
put(b, "zeke", 0, 0, 0, "cry"); held(b, "zeke", lib="zeke_ball")
b.do("zeke", "look", l, turn=0, nod=26).do("zeke", "face", l, face="worried").sfx("sparkle", l, 0.5).shot(0, (0, 0.4, -0.4, 4.8, 3, 5.6), 0.62, 0, "chest", punch=l)


def ball_close(b, first, then, t, face0, face1):
    """The ball big in front, my face above it."""
    put(b, "zeke", 0, -0.2, 0, face0); early(b, "zeke", dict(H.HUG_BALL, **{"head.nod": 14}), face0)
    b.prop(first, (0, 1.9, 2.0), name="ball a", scale=1.25, hide=round(t, 3)); b.prop(then, (0, 1.9, 2.0), name="ball b", scale=1.25, show=round(t, 3))
    return b.do("zeke", "face", t + 0.05, face=face1).sfx("ui_scratch", t - 0.05, 1.0).sfx("cloth", t, 1.0).shot(0, (0, 1.0, 0.2, 3.9, 3, 4.6), 0.66, 0, "chest", punch=t)


b = B("My name was peeling off.")
ball_close(b, "zeke_ball", "peel_ball", T(b, "peeling"), "worried", "shock")
b = B("And there was another name under it.")
n = T(b, "another")
ball_close(b, "peel_ball", "peel_ball2", n, "shock", "terror").sfx("rise", 0.05, 0.9).sfx("thud", n, 1.0)
b = B("Three. Two. One.")
t2, t1 = T(b, "two"), T(b, "one")
clock(b, "clock_0003", hide=round(t2, 3)); clock(b, "clock_0002", show=round(t2, 3), hide=round(t1, 3)); clock(b, "clock_0001", show=round(t1, 3))
for q in (0.02, t2, t1):
    b.sfx("wood_knock", q, 1.0)
b.sfx("rise", 0.05, 0.9).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=0.05).shot(t2 - 0.01, (0, -30, 16.0, 22, 2, 12), 0.45, 0, "chest", punch=t2).shot(t1 - 0.01, (0, -30, 16.4, 21, 2, 11), 0.48, 0, "chest", kick=t1)

# ------------------------------------------------------------------ 9 who am I
b = B("My dad hugged him.", not_shown={"hugged": "Dad has both arms round him"})
h = T(b, "hugged")
hug(b, 0, 0.6)
b.fx("sparkle", h, 0, 1.4, 6.4).sfx("sparkle", h, 0.8).shot(0, (0, 0, -0.6, 5.8, 3, 8.4), 0.64, 0, "chest", punch=h)
b = B("Not me.")
m = T(b, "me")
put(b, "zeke", 0, 0, 0, "cry"); early(b, "zeke", {"arms.swing": [8, 8], "head.nod": 8}, "cry")
b.sfx("ui_drop", m, 1.0).shot(0, (0, 0, 0.6, 4.0, 3, 4.6), 0.6, 0, "chest", punch=m)
b = B("So if he's the real Zeke, who am I?")
r, w, i = T(b, "real"), T(b, "who"), T(b, "i")
hug(b, -3.6, -4.4)
put(b, "zeke", 1.3, 0.8, 0, "cry"); put(b, "shade", 1.3, 0.8, 0, "shock")
early(b, "zeke", {"arms.swing": [64, 64], "arms.raise": [10, 10], "head.nod": 18}, "cry"); early(b, "shade", {"arms.swing": [64, 64], "arms.raise": [10, 10]}, "shock")
b.do("zeke", "look", 0.05, turn=-24, nod=0).do("zeke", "look", w - 0.1, turn=0, nod=16).do("zeke", "look", i, turn=0, nod=0).do("zeke", "face", w, face="terror")
b.do("shade", "hide", 0).do("dad", "hide", w - 0.05).do("zeke2", "hide", w - 0.05)          # he is alone now
g = [i + 0.45, i + 0.53, i + 0.72, i + 0.82, i + 0.98, i + 1.12, i + 1.24]                 # he flickers into the thief, and stays him
for k, t in enumerate(g):
    b.do("zeke", "show" if k % 2 else "hide", t).do("shade", "hide" if k % 2 else "show", t)
    b.sfx("ui_glitch", t, 0.5)
b.sfx("ui_question", w, 0.8).sfx("rise", i, 0.8).sfx("fire_alarm", g[-1], 0.5).sfx("thud", g[-1], 1.0)
b.shot(0, (-0.6, -1.4, -0.8, 8.6, 6, 8.4), 0.62, 0, "chest", punch=r).shot(w - 0.05, (1.3, 0.8, -0.2, 4.6, 3, 6.0), 0.58, 0, "chest", punch=i)

words_at(0.84, {})
finish(extras=("buddy", "earl"))
