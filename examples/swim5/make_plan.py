"""Writes plan.json for "Your Own Way", episode 5 (the last) of the swimming series:
    python examples/swim5/make_plan.py bounce/clips/swim5
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from swim_staging import *  # noqa: E402,F403

open_clip(sys.argv[1])
BIG = 3.6                                 # Grandma, when she picks big
GY = -19.0
GD = 7.2                                  # she stands this deep: the water comes up to her waist


def rider(b, who, x, y, d, face="happy", yaw=0, t0=0.0):
    """`who` (baby) rides on somebody in the water."""
    faces(b, **{who: face})
    b.at(**{who: (x, y, yaw, d)})
    return pose(b, who, -0.4, {"arms.swing": [40, 40], "arms.raise": [50, 50], "legs.swing": [84, 84], "legs.raise": [16, 16]}, face)


def star(b, who, x, y, d, face="happy", yaw=0):
    """Lying on the back like a star."""
    faces(b, **{who: face})
    b.at(**{who: (x, y, yaw, d)})
    pose(b, who, -0.6, FLOAT_STAR, face)
    return b


# ------------------------------------------------------------------ the rule
b = B("In this town, if you swim freestyle, you turn into anything you like.", MOON)
y, a = T(b, "you", 0, 2), T(b, "anything")
c = y - 0.05
sizes(b, gran=BIG)
faces(b, gran="joy").at(gran=(0, GY, 0, 20.0)).do("gran", "sink", 0, to=GD, dur=0.6)
pose(b, "gran", 0, UP, "joy")
pose(b, "gran", 0.55, {"arms.swing": [150, 150], "arms.raise": [30, 30]}, "joy")
for i, (x, yy, s_, t) in enumerate(((0, -24, 4.4, 0.0), (-8.2, -18, 3.0, 0.08), (8.2, -18, 3.0, 0.12), (-5.0, -13, 1.6, 0.2), (5.0, -13, 1.6, 0.26))):
    splash(b, t, x, yy, s_, loud=1.0 if i == 0 else 0.4, life=0.9)
b.sfx("rise", 0, 0.7).sfx("water_rush", 0, 1.2).sfx("thud", 0.3, 1.3).sfx("thud", 0.55, 1.1)
b.sign("FINALE", (0, -9, 13.6), 0.7, c, 1.3, GOLD)
# anything: wings, a dog, a crocodile, a fish
faces(b, mia="joy").at(mia=(2.7, -8.2, 0, 0.8)).do("mia", "hide", 0).do("mia", "show", c)
winged(b, "mia", c + 0.02, 1.1)
b.do("mia", "sink", c + 0.1, to=-2.6, dur=0.5)
arc(b, "milo_dog", (c + 0.1, c + 0.75, (-0.4, -9.0, -2.2), (-0.8, -8.0, -1.4), 3.4, 14, 14, 24, -6), scale=1.15, name="dog", show=c + 0.1)
arc(b, "jax_fish", (a, a + 0.8, (-5.6, -8.6, -0.6), (-1.6, -7.4, -0.6), 4.2, -80, -80, 30, -30), scale=0.9, name="fish", show=a, hide=a + 0.8)
splash(b, c + 0.05, 3.4, -9.4, 1.0, loud=0.5)
splash(b, c + 0.12, -0.6, -10, 1.0, loud=0.5)
splash(b, a, -5.4, -9.4, 0.9, loud=0.5)
b.sfx("sparkle", c, 0.8).sfx("bark", c + 0.3, 0.7).sfx("ding", a, 0.7)
b.shot(0, (0, GY, -0.6, 17, 6, 18.5), 0.66, 0, "chest", kick=0.1, amount=0.08).shot(c, (0, -9, -0.5, 9.4, 6, 9.0), 0.62, 0, "chest", punch=a)
b = B("My grandma picked big.", MOON)
g = T(b, "big")
sizes(b, gran=BIG, milo=0.78)
faces(b, gran="grin").at(gran=(0, GY, 0, GD))
pose(b, "gran", 0, {"arms.swing": [30, 30], "arms.raise": [96, 96]}, "grin")
pose(b, "gran", g - 0.08, FLEX, "joy").do("gran", "nod", g)
splash(b, g, -7, -15, 2.6, loud=0.7)
splash(b, g + 0.05, 7, -15, 2.6, loud=0.4)
b.sfx("thud", g, 1.4).sfx("boing", g, 0.6).shot(0, (0, GY, 1.0, 13.5, 6, 13.0), 0.62, 0, "ground", kick=g, amount=0.35)

# ------------------------------------------------------------------ sinking, and floating
b = B("But I didn't know that yet. I was busy sinking.", UNDER)
i_, s = T(b, "i", 0, 2), T(b, "sinking")
faces(b, bare="scream", baby="shock").at(bare=(0.6, -3.0, 16, -11.0), baby=(-1.9, -2.6, -10, -12.6))
sizes(b, bare=0.70)
b.do("bare", "sink", 0, to=-4.6, dur=round(b.end, 3)).do("baby", "sink", 0, to=-7.4, dur=round(b.end, 3))
cycle(b, "bare", SINK, -0.2, b.end, 0.24, "scream")
cycle(b, "baby", ({"arms.swing": [150, 120], "legs.swing": [20, -20]}, {"arms.swing": [120, 150], "legs.swing": [-20, 20]}), -0.2, b.end, 0.2, "shock")
for k_, (x, z, t) in enumerate(((1.6, 10, 0.0), (-2.6, 9, 0.2), (0.8, 7, 0.9), (-1.0, 6, 1.4))):
    bubble(b, x, -3.6, z, t, up=8, s=0.8)
b.sfx("bubbles", 0.05, 1.0).sfx("bubbles", 0.9, 0.9).sfx("fall", i_, 0.5).sfx("ui_drop", s, 0.7)
b.shot(0, (-0.4, -3, 9.0, 7.0, 3, 8.0), 0.6, 0, "chest", move="hold").shot(i_ - 0.05, (-0.4, -3, 5.4, 6.0, 3, 6.4), 0.6, 0, "chest", move="hold")
b = B("Kai always told me, don't fight the water. Lie back, and float.", POOL)
d, l, f = T(b, "don't"), T(b, "lie"), T(b, "float")
c = l - 0.05
faces(b, kai="grin", milo="worried").at(kai=(-1.9, -8.0, 16, 2.2), milo=(2.4, -2.8, 150))
foam(b, [(0, -1.9, -8.0), (c, -1.9, -8.0)], 0.8, hide=c)
pose(b, "kai", 0, {"rarm.swing": 100, "rarm.raise": 20, "larm.swing": 30, "larm.raise": 30}, "grin").do("kai", "nod", d)
pose(b, "kai", d + 0.5, {"arms.swing": [60, 60], "arms.raise": [70, 70]}, "happy")
CAST["skai"], SIZE["skai"] = "kai_swim", 0.96
star(b, "skai", 0, -8.0, 0.75, "happy").do("skai", "hide", 0).do("skai", "show", c).do("kai", "hide", c)
b.sfx("splash", l, 0.4).sfx("sparkle", f, 0.6).sign("1 YEAR AGO", (0, -10.4, 6.6), 0.0, c, 0.6, WHT)
b.shot(0, (0.2, -6, -0.4, 8.4, 5, 6.4), 0.6, 0, "chest", punch=d).shot(c, (0, -7.6, -0.6, 6.4, 5, 3.4), 0.56, 0, "high", amount=0.35)
b = B("So I floated. Like a star. With a baby on my tummy.", MOON)
s, y_ = T(b, "star"), T(b, "baby")
sizes(b, bare=0.78, baby=0.5)
star(b, "bare", 1.0, -8.6, 3.4, "worried", yaw=-58).do("bare", "sink", 0, to=0.55, dur=0.5).do("bare", "face", 0.5, face="happy")
rider(b, "baby", -0.4, -7.8, 2.0, "shock").do("baby", "sink", 0, to=-0.62, dur=0.5).do("baby", "face", y_, face="joy")
touch(b, ("bare", "baby"))
splash(b, 0.12, 0, -9.6, 1.0, loud=0.5)
b.sfx("bubbles", 0, 0.7).sfx("sparkle", s, 0.7).sfx("ding", y_, 0.6).fx("sparkle", s, 3, -8, 2).fx("sparkle", s + 0.1, -3, -8, 2)
b.shot(0, (0, -8.0, -0.6, 6.0, 4, 3.4), 0.54, 0, "high", amount=0.3, punch=y_)
b = B("And the water washed off the paint. Freestyle.", UNDER)
w, f = T(b, "washed"), T(b, "freestyle")
c = f - 0.12
b.prop("old_sign_free", (0, -13.4, 2.0), name="sign", hide=round(c, 3)).prop("old_sign_style", (0, -13.4, 2.0), name="sign2", show=round(c, 3))
for i in range(5):
    bubble(b, -5.5 + 2.4 * i, -11.8, 2.4, w + 0.16 * i, up=6, s=0.9, dur=1.1)
b.sfx("water_rush", w - 0.1, 0.8).sfx("bubbles", w, 0.8).sfx("sparkle", c, 1.1).sfx("ding", f, 0.9).fx("sparkle", c, 3.6, -11.6, 4).fx("sparkle", c + 0.1, -3.6, -11.6, 4)
b.shot(0, (0, -13.2, 1.6, 12.6, 2, 10.6), 0.62, 0, "chest").shot(c - 0.5, (0, -13.0, 2.2, 11.0, 2, 4.6), 0.6, 0, "chest", punch=f)
b = B("Swim it your own way. So I did.", MOON)
o, s = T(b, "own"), T(b, "so")
sizes(b, baby=0.5)
faces(b, bare="shock").at(bare=(0, -7.6, 0, 1.7))
foam(b, [(0, 0, -7.6), (b.end, 0, -7.6)], 0.7)
pose(b, "bare", 0, {"arms.swing": [40, 40], "arms.raise": [40, 40]}, "shock")
b.do("bare", "face", s, face="angry")
pose(b, "bare", s, FLEX, "grin")
b.sfx("ui_question", 0.05, 0.4).sfx("ding", o, 0.6).sfx("boing", s, 0.7).shot(0, (0, -7.4, -0.4, 4.4, 3, 4.6), 0.54, 0, "chest", punch=s)

# ------------------------------------------------------------------ the worst swimming in the world
b = B("I kicked like a frog. I splashed like a dog.", MOON, not_shown={"frog": "he kicks like one", "dog": "he splashes like one"})
k, i_, s = T(b, "kicked"), T(b, "i", 0, 2), T(b, "splashed")
c = i_ - 0.04
swim(b, "bare", FROG, (3.0, -8.4), (0.2, -7.2), 0, c, step=0.22, yaw=-16, face="grin", wash=1.0, loud=0.5, depth=1.1)
CAST["bare2"], SIZE["bare2"] = "milo_bare", 0.78
b.do("bare", "hide", c)
swim(b, "bare2", DOGGY, (1.6, -8.0), (-1.4, -7.0), c, b.end, step=0.11, yaw=-14, face="scream", wash=0, loud=0.3, depth=1.1)
b.do("bare2", "hide", 0).do("bare2", "show", c)
foam(b, [(c, 1.6, -8.0), (b.end, -1.4, -7.0)], 1.0, show=c, name="f2")
for i in range(7):
    if c + 0.18 * i < b.end - 0.1:
        splash(b, c + 0.18 * i, (3.4, -3.6, 2.2, -2.4)[i % 4], (-9.0, -8.4)[i % 2], (1.2, 1.0, 1.4)[i % 3], loud=0.5)
b.sfx("boing", k, 0.6).sfx("bark", s, 0.4)
b.shot(0, (1.0, -7.6, -0.5, 7.0, 4, 4.8), 0.56, 0, "chest").shot(c, (0, -7.4, -0.5, 7.0, 4, 5.4), 0.56, 0, "chest", punch=s)
b = B("It was the worst swimming in the world. And it worked!", MOON)
w, a, k = T(b, "worst"), T(b, "and"), T(b, "worked")
faces(b, bare="scream", ben="shock", zoe="shock").at(bare=(0, -8.2, 0, 1.0), ben=(-3.8, -2.6, -160), zoe=(4.0, -2.6, 160))
SILLY = (dict(FROG[0]), {"torso.pitch": -50, "arms.swing": [170, 20], "arms.raise": [20, 80], "legs.swing": [60, -20]}, {"torso.pitch": 40, "torso.roll": 30, "arms.swing": [90, 90], "arms.raise": [90, 20]}, {"torso.pitch": 0, "torso.roll": -30, "arms.swing": [176, 90], "arms.raise": [30, 90], "legs.raise": [50, 10]})
cycle(b, "bare", SILLY, -0.1, a - 0.1, 0.17, "scream")
foam(b, [(0, 0, -8.2), (b.end, 0, -8.2)], 1.0)
for i in range(6):
    splash(b, 0.05 + 0.22 * i, (3.0, -2.8, 1.8, -3.6)[i % 4], (-9.6, -9.0)[i % 2], 1.1, loud=0.5)
pose(b, "bare", a, UP, "joy")
b.do("bare", "sink", a, to=-1.4, dur=0.35).do("ben", "hide", a - 0.05).do("zoe", "hide", a - 0.05)
for i in range(5):
    b.fx("sparkle", a + 0.12 * i, (2.4, -2.4, 1.4, -1.6, 0)[i], -7.0, 2 + 1.1 * i)
splash(b, k, 0, -9.4, 1.6)
b.sfx("crowd_gasp", w, 0.6).sfx("rise", a, 0.8).sfx("sparkle", k, 1.1)
b.shot(0, (0, -6.4, -0.4, 9.4, 5, 6.0), 0.6, 0, "chest").shot(a - 0.05, (0, -8.2, -0.4, 5.6, 3, 6.6), 0.6, 0, "chest", punch=k)
b = B("I could be anything. So I picked me.", MOON)
a, s, m = T(b, "anything"), T(b, "so"), T(b, "me")
c = s - 0.04
q = [0.0, round(c * 0.52, 3), c]
faces(b, bare="joy").at(bare=(0, -1.0, 0))
b.do("bare", "hide", 0).do("bare", "show", c)
snap_ = [("milo_dog", 1.4, -1.0), ("jax_fish", 1.4, -1.0)]
for i, (lib, s_, yy) in enumerate(snap_):
    z = 2.4 if lib == "jax_fish" else 0
    b.prop(lib, (0, yy, z), name="any%d" % i, scale=s_, show=q[i], hide=round(q[i + 1] - 0.01, 3), path=[[q[i], 0, yy, -20, z, 0, s_ * 0.5], [round(q[i] + 0.1, 3), 0, yy, -20, z, 0, s_ * 1.1], [round(q[i + 1], 3), 0, yy, -14, z, 0, s_]])
    b.sfx("ui_pop", q[i], 0.9)
poof(b, c, 0, -2.4, 0, 1.0)
pose(b, "bare", c, "both_arms_up", "joy").do("bare", "hop", m, face="joy")
b.sfx("sparkle", c, 1.0).sfx("ding", m, 0.9).shot(0, (0, -1, 0, 6.4, 4, 6.4), 0.6, 0, "chest", move="hold").shot(c, (0, -1, 0, 5.0, 3, 5.6), 0.58, 0, "chest", punch=m)
b = B('"Swim it your own way!" I shouted. Kai picked twelve.', MOON)
o, k, t = T(b, "own"), T(b, "kai"), T(b, "twelve")
c = k - 0.06
faces(b, bare="joy", baby="happy", kai="joy").at(bare=(0, -1.0, 0), baby=(0, -7.8, 0, -0.1), kai=(0, -7.8, 0, 1.4))
pose(b, "bare", 0, SHOUT, "joy").do("bare", "hop", o, face="joy").do("bare", "hide", c).do("baby", "hide", 0).do("baby", "show", c).do("baby", "hide", t).do("kai", "hide", 0).do("kai", "show", t)
sizes(b, baby=0.5)
rings = [b.prop("shout_ring", (0, -1.7, 3.6), name="ring", show=round(q_, 3), hide=round(q_ + 0.34, 3), path=[[round(q_, 3), 0, -1.7, 0, 3.6, 0, 0.5], [round(q_ + 0.34, 3), 0, -1.7, 0, 3.7, 0, 2.8]]) for q_ in (0.1, 0.45, 0.8)]
foam(b, [(c, 0, -7.8), (b.end, 0, -7.8)], 0.9, show=c)
poof(b, t - 0.04, 0, -9.4, 0.2, 0.9)
splash(b, t, 3.2, -9.4, 1.1)
pose(b, "kai", t, FLEX, "grin")
b.sign("12", (0, -9.8, 7.0), t, None, 1.1, GOLD)
b.sfx("punch", 0.05, 0.7).sfx("ding", t, 1.0).sfx("sparkle", t, 0.8).shot(0, (0, -1, 0.2, 5.4, 3, 5.0), 0.56, 0, "chest", kick=0.05).shot(c, (0, -7.8, -0.4, 5.4, 3, 7.6), 0.6, 0, "chest", punch=t)
b = B("And Grandma picked big. She scooped up everybody.", MOON)
g, s, e = T(b, "big"), T(b, "scooped"), T(b, "everybody")
c = T(b, "she") - 0.05
sizes(b, gran=BIG, baker=0.8, postman=0.8, teacher=0.8, mayor=0.8, real=0.85, mia=0.7)
faces(b, gran="joy").at(gran=(0, GY, 0, GD + 6))
b.do("gran", "sink", 0.02, to=GD, dur=0.45)
pose(b, "gran", 0, {"arms.swing": [30, 30], "arms.raise": [90, 90]}, "joy")
pose(b, "gran", c, {"arms.swing": [58, 58], "arms.raise": [6, 6], "torso.pitch": 6}, "grin")
pose(b, "gran", s + 0.1, {"arms.swing": [84, 84], "arms.raise": [6, 6], "torso.pitch": 0}, "joy")
splash(b, 0.05, -7, -15, 2.8)
splash(b, 0.1, 7, -15, 2.8, loud=0.4)
UPZ = -5.5
for i, (n, x, yy) in enumerate((("baker", 6.6, -9.6), ("postman", 4.3, -9.2), ("teacher", -4.3, -9.2), ("mayor", -6.6, -9.6), ("mia", 5.4, -11.6), ("real", -5.4, -11.8))):
    b.d["place"][n] = [x, yy, 0, 3.0]
    b.do(n, "hide", 0).do(n, "show", c).do(n, "sink", s + 0.02 * i, to=UPZ, dur=0.5)
    faces(b, **{n: "shock"})
    b.do(n, "face", e, face="joy")
    pose(b, n, e, UP, "joy")
b.sfx("thud", g, 1.3).sfx("water_rush", s, 1.0).sfx("rise", s, 0.9).sfx("crowd_cheer", e, 0.9)
b.shot(0, (0, GY, 0.4, 14.5, 6, 13.6), 0.62, 0, "chest", kick=0.3, amount=0.2).shot(c, (0, -13, 0, 16.0, 6, 13.0), 0.66, 0, "chest", punch=e)

# ------------------------------------------------------------------ the man in the chair
b = B("Then the man in the chair fell in. And he can't swim.", MOON)
c_, f, a, n = T(b, "chair"), T(b, "fell"), T(b, "and"), T(b, "can't")
c = f - 0.06
faces(b, guard="shock").at(guard=(18, -11.0, 0)).do("guard", "sit", -0.9, on="chair")
shake(b, "guard", 0.2, c, 6, 0.09, "scream")
CAST["guard2"], SIZE["guard2"] = "lifeguard", 1.15
b.do("guard", "hide", c)
faces(b, guard2="scream").at(guard2=(2.6, -10.0, -10, -9.0)).do("guard2", "hide", 0).do("guard2", "show", c).do("guard2", "sink", c, to=3.0, dur=0.42).do("guard2", "sink", a, to=2.6, dur=0.3)
b.do("guard2", "glide", c, to=[0, -8.6], dur=0.42)
cycle(b, "guard2", ({"arms.swing": [176, 120], "arms.raise": [10, 50], "legs.swing": [40, -30]}, {"arms.swing": [120, 176], "arms.raise": [50, 10], "legs.swing": [-30, 40]}), c, b.end, 0.13, "scream")
splash(b, c + 0.34, 0, -11.4, 2.2)
for i in range(4):
    splash(b, a + 0.2 * i, (3, -3)[i % 2], -9.4, 1.0, loud=0.4)
foam(b, [(a - 0.1, 0, -8.6), (b.end, 0, -8.6)], 1.1, show=a - 0.1)
b.sfx("wood_knock", 0.2, 0.8).sfx("crowd_gasp", c, 0.8).sfx("fall", c, 0.7).sfx("ui_drop", n, 0.7)
b.shot(0, (18, -11, 1.0, 8.6, 4, 11.0), 0.62, -18, "chest").shot(c, (0.4, -9, -0.4, 8.4, 4, 8.4), 0.6, 0, "chest", kick=c + 0.36, punch=n)
b = B('So I held his hand. "Lie back," I said. "I\'ve got you."', MOON)
h, l, g = T(b, "held"), T(b, "lie"), T(b, "got")
c = l - 0.05
faces(b, bare="worried", guard="scream").at(bare=(2.9, -7.8, -40, 1.0), guard=(-1.2, -8.4, 30, 2.6))
foam(b, [(0, 0.4, -8.4), (c, 0.4, -8.4)], 1.1, hide=c)
pose(b, "bare", 0, {"rarm.swing": 88, "rarm.raise": -10}, "happy")
pose(b, "guard", 0, {"larm.swing": 90, "larm.raise": -4, "rarm.swing": 150}, "scream").do("guard", "face", h + 0.2, face="teary")
CAST["guard2"], SIZE["guard2"] = "lifeguard", 1.15
star(b, "guard2", 0.3, -8.8, 1.0, "worried").do("guard2", "hide", 0).do("guard2", "show", c).do("guard", "hide", c).do("guard2", "face", g, face="happy")
b.do("bare", "glide", c, to=[2.9, -10.6], dur=0.02).do("bare", "turn", c, yaw=-20).do("bare", "look", c, turn=0, nod=16)
touch(b, ("bare", "guard"), ("bare", "guard2"), ("guard", "guard2"))
b.sfx("sparkle", h + 0.1, 0.6).sfx("splash", c, 0.4).sfx("sparkle", g, 0.8)
b.shot(0, (0.8, -8, -0.4, 7.4, 4, 5.6), 0.58, 0, "chest", punch=h).shot(c, (0.6, -8.8, -0.6, 7.4, 5, 4.6), 0.56, 0, "high", amount=0.3, punch=g)
b = B("Nobody laughed.", MOON)
l = T(b, "laughed")
faces(b, kai="happy", ben="happy", zoe="happy").at(ben=(3.0, -1.2, -8), kai=(0, -0.8, 0), zoe=(-3.0, -1.2, 8))
for n in ("ben", "kai", "zoe"):
    b.do(n, "nod", l)
b.sfx("ui_confirm", l, 0.5).shot(0, (0, -1, 0.6, 8.2, 3, 5.6), 0.58, 0, "chest", amount=0.3)
b = B("Now he has lessons every Monday. With me.", POOL)
l, m, w = T(b, "lessons"), T(b, "monday"), T(b, "with")
c = w - 0.05
swim(b, "guard", KICK, (2.2, -9.8), (0.4, -8.0), 0, b.end, step=0.2, yaw=0, face="grin", wash=1.1, loud=0.35, depth=1.5)
mover(b, "float_board", [(0, 2.2, -7.2, -0.7, 0, 80), (b.end, 0.4, -5.4, -0.7, 0, 80)], 0.95, name="board", wob=1.5)
faces(b, milo="joy").at(milo=(-3.4, -2.2, 0)).do("milo", "hop", l, face="joy")
pose(b, "milo", 0, {"larm.swing": 96, "larm.raise": 10}, "joy")
b.prop("lane_float", (5.0, -8.4, -0.4), name="duck", path=[[round(i / 6, 3), 5.0, -8.4, 10 * (-1) ** i, -0.4 + 0.15 * (i % 2), 0, 1.0] for i in range(int(b.end * 6) + 3)])
b.prop("gold_whistle", (-3.4, -1.3, 2.4), name="whistle", scale=1.0)
pose(b, "milo", c, UP, "joy")
b.sign("MONDAY", (0.4, -10.8, 6.8), m, c, 0.7, GOLD).sfx("ref_whistle", 0.1, 0.6).sfx("ding", m, 0.7)
b.shot(0, (-0.8, -6, -0.4, 11.0, 5, 7.0), 0.6, 0, "chest", punch=l).shot(c, (-3.4, -2.2, 0.2, 4.6, 3, 4.6), 0.54, 0, "chest", punch=w)
b = B("Jax picked the fastest fish in the world. He only got the fish part.", POOL)
f, h, o, f2 = T(b, "fastest"), T(b, "he"), T(b, "only"), T(b, "fish", 0, 2)
c = h - 0.05
faces(b, jax="smug").at(jax=(0, -1.2, 0))
pose(b, "jax", 0, FLEX, "smug").do("jax", "hop", f, face="joy").do("jax", "hide", c - 0.2)
poof(b, c - 0.24, 0, -0.4, 0, 1.2)
b.prop("fish_bowl", (0, 0.4, 0), name="bowl", scale=1.0, show=round(c, 3))
P = []
for i in range(int((b.end - c) * 12) + 3):
    t = c + i / 12
    a_ = 0.9 * (t - c) * 2.0
    P.append([round(t, 3), round(1.0 * math.sin(a_), 3), round(1.3 + 0.4 * math.cos(a_), 3), round(-60 * math.cos(a_), 1), round(2.4 + 0.12 * math.sin(4 * t), 3), 0, 0.85])
b.prop("jax_fish", (0, 0.4, 2.4), name="fish", path=P, scale=0.85, show=round(c, 3))
b.sfx("ding", f, 0.6).sfx("sparkle", c - 0.2, 0.9).sfx("bubbles", c, 0.9).sfx("ui_drop", f2, 0.8).sfx("bubbles", f2, 0.7)
b.shot(0, (0, -1.2, 0, 5.4, 3, 6.4), 0.58, 0, "ground", punch=f).shot(c, (0, 0.4, 0, 6.6, 4, 5.8), 0.56, 0, "chest", punch=f2)

# ------------------------------------------------------------------ rain
b = B("But last night, it rained. And rained. And rained.", LOT, look="poolnight")
r1, r2, r3 = T(b, "rained"), T(b, "rained", 0, 2), T(b, "rained", 0, 3)
for i in range(2):
    b.prop("rain_curtain", (0, -2, 0), name="rain%d" % i, path=[[round(k / 6 + (0.0833 if i else 0), 3), (1.5 if i else 0), -2 - 3 * i, 0, (0 if (k + i) % 2 else -9), 0, 1.0] for k in range(int(b.end * 6) + 3)])
b.prop("town_water", (0, 0, -0.5), name="flood", path=[[round(i / 8, 3), 0, 0, 0, round(at_([(0, -0.4), (r2, 0.2), (r3, 0.9), (b.end + 0.2, 1.7)], i / 8), 3)] for i in range(int(b.end * 8) + 3)])
b.prop("lane_float", (-2.0, 1.0, 0), name="duck", scale=1.3, path=[[round(i / 8, 3), round(-3.0 + 0.3 * i, 2), 1.0, 12 * (-1) ** (i // 2), round(at_([(0, -0.6), (r2, 0.0), (r3, 0.7), (b.end + 0.2, 1.5)], i / 8) + 0.12 * (i % 2), 3), 0, 1.3] for i in range(int(b.end * 8) + 3)], show=round(r2, 3))
for q_, g_ in ((r1, 0.7), (r2, 0.9), (r3, 1.1)):
    b.sfx("water_rush", q_, g_).sfx("thud", q_, 0.6 * g_)
b.shot(0, (0, -8, 0, 20, 8, 14), 0.64, 0, "chest", punch=r2, amount=0.3).shot(r3 - 0.05, (0, 0, 0, 9.0, 6, 6.6), 0.6, 0, "chest")
b = B("This morning, I opened my window.", LOT)
o, w = T(b, "opened"), T(b, "window")
b.prop("house_window", (0, 0, 0), name="house")
faces(b, bare="happy").at(bare=(0, -1.6, 0, -1.6))
b.do("bare", "face", w + 0.1, face="shock").do("bare", "look", w + 0.1, turn=0, nod=2)
pose(b, "bare", o, {"arms.swing": [60, 60], "arms.raise": [70, 70]}, "joy")
pose(b, "bare", w + 0.1, "hands_on_head", "shock")
b.prop("town_water", (0, 0, 0.9), name="flood")
b.sfx("bird_0", 0.1, 0.6).sfx("wood_knock", o, 0.8).sfx("splash", w, 0.5).shot(0, (0, 0, 1.2, 7.8, 3, 7.0), 0.62, 0, "chest", punch=w)
b = B("The whole town was a pool. And everybody was doing the butterfly.", LOT)
p, a, f = T(b, "pool"), T(b, "and"), T(b, "butterfly")
c = a - 0.05
W = 1.9
b.prop("town_water", (0, 0, W), name="flood", path=[[round(i / 4, 3), round(0.4 * math.sin(i * 0.5), 3), 0, 0, round(W + 0.06 * math.sin(i * 1.1), 3)] for i in range(int(b.end * 4) + 3)])
who = (("mayor", 0.0, -3.0), ("teacher", 4.4, -7.0), ("baker", -4.4, -7.0), ("mia", 7.6, -11.0), ("postman", -8.6, -11.5), ("ben", 1.8, -12.0))
wings_t = f + 0.35
for i, (n, x, yy) in enumerate(who):
    s_ = SIZE[n]
    faces(b, **{n: "joy"})
    b.d["place"][n] = [x, yy - 3.4, 0, 0.9 * s_ - W]
    b.do(n, "glide", 0, to=[x, yy], dur=round(b.end - 0.9, 3))
    k_, t = i % 3, -0.3 + 0.07 * i
    while t < wings_t + 0.05 * i:
        pose(b, n, t, FLY[k_ % 3])
        k_, t = k_ + 1, t + 0.24
    wt = wings_t + 0.05 * i
    pose(b, n, wt, {"torso.pitch": 0, "head.nod": 0, "arms.swing": [20, 20], "arms.raise": [100, 100], "legs.swing": [0, 0], "legs.raise": [4, 4]}, "scream")
    b.do(n, "sink", wt, to=round(-W - 1.2, 2), dur=0.4)
    winged(b, n, wt, 1.1, lib=("bfly_wings", "bfly_blue")[i % 2])
    foam(b, [(0, x, yy - 3.4), (b.end - 0.9, x, yy)], 1.0 * s_, z=W + 0.05, name="fo%d" % i)
b.d["sfx"] = [q_ for q_ in b.d["sfx"] if q_[0] not in ("whoosh", "sparkle")]
b.sfx("whoosh", wings_t, 1.2).sfx("sparkle", wings_t + 0.05, 1.0).sfx("crowd_gasp", wings_t + 0.3, 0.9).sfx("thud", wings_t, 1.2).sfx("rise", f, 0.9)
for i in range(6):
    b.sfx("splash", 0.1 + 0.36 * i, 0.5)
b.shot(0, (0, -9, 0.6, 17, 8, 13), 0.66, 0, "high", amount=0.3, punch=p).shot(c, (0, -4, 1.6, 9.6, 6, 6.2), 0.6, 0, "chest").shot(wings_t - 0.1, (0, -6, 1.6, 14.5, 6, 12.0), 0.64, 0, "chest", kick=wings_t, amount=0.25)
finish()
