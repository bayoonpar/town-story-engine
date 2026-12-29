"""Writes plan.json for "finale" (Golf Town, episode 5): python examples/finale/make_plan.py bounce/clips/finale"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import plan_writer  # noqa: E402
from plan_writer import B, open_clip, save  # noqa: E402

open_clip(sys.argv[1])
CUP18 = (-5.0, 0.8)                                       # the cup on golf_peak
WIDE = {"arms.swing": [128, 128], "arms.twist": [14, 14], "torso.pitch": -8}
WINGS = {"arms.raise": [84, 84]}
RED, GREEN, PINK, WHITE, GOLD = "#ef4444", "#22c55e", "#ff9db5", "#ffffff", "#facc15"


def nobody(b):
    return b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)


def ease(keys, t):
    if t <= keys[0][0]:
        return keys[0][1]
    for (a, p), (c, q) in zip(keys, keys[1:]):
        if a <= t <= c:
            u = (t - a) / max(1e-6, c - a)
            return p + (q - p) * u * u * (3 - 2 * u)
    return keys[-1][1]


def lifted(b, prop, x, y, keys, s=1.0, yaw=0, spin=0.0, name=None, x2=None):
    """A prop that moves up / down with the same ease as a creature's z_keys."""
    n = max(2, int(b.end * 24))
    path = [[round(b.end * i / n, 3), x + ((x2 - x) * i / n if x2 is not None else 0), y, round(yaw + spin * i / n, 1), round(ease(keys, b.end * i / n), 3), 0, s] for i in range(n + 1)]
    return b.prop(prop, (x, y, keys[0][1]), name=name or prop, scale=s, path=path)


def pop(b, prop, pos, t, s=1.0, yaw=0, name=None, hide=None):
    """A prop pops in at t (small, too big, right)."""
    x, y, z = pos
    kw = dict(hide=round(hide, 3)) if hide else {}
    return b.prop(prop, pos, name=name or prop, scale=s, show=round(t, 3), path=[[0, x, y, yaw, z, 0, 0.1 * s], [t, x, y, yaw, z, 0, 0.3 * s], [t + 0.1, x, y, yaw, z, 0, 1.3 * s], [t + 0.2, x, y, yaw, z, 0, s], [b.end + 0.1, x, y, yaw, z, 0, s]], **kw)


def condor(b, look="", at=(0, -9, 0), s=2.2, id="co", flap=1.6, **kw):
    return b.bird(id, "condor" + look, at=list(at), scale=s, flap=flap, **kw)


def nest(b, x=3.0, y=-9.0, s=2.3, loot=True):
    b.prop("big_nest", (x, y, 0), scale=s, name="nest")
    if loot:                                              # what she has taken so far, behind the nest
        b.prop("school_mini", (16.5, -19, 0), scale=0.9, yaw=-22, name="loot_school").prop("pizza_shop", (-12.5, -18, 0), scale=0.85, yaw=22, name="loot_pizza")
    return b


# 0 ------------------------------------------------------------------ hook
b = B("In this town, if you take an egg, its mom takes everything. Forever.", "golf_green")
g, m, e = 0.42, b.w(8), b.w(10)
b.at(gus=(-5.0, 0.6, 0)).do("gus", "pose", 0, pose="both_arms_up", face="joy", keep=True).do("gus", "face", 0, face="joy").do("gus", "face", g - 0.1, face="scream").do("gus", "fly", g, h=17, dur=0.6)
lifted(b, "big_egg", -5.0, 0.9, [[0, 5.3], [g, 5.3], [g + 0.45, 24]], 0.8)
condor(b, ":open", (-5.0, -5.6, 0), 2.0, id="c1", hide=round(m - 0.02, 3), z_keys=[[0, 15], [g, 3.4], [g + 0.55, 26]])
condor(b, ":open", (-5.0, -9.0, 0), 2.6, id="c2", show=round(m - 0.02, 3), hide=round(e - 0.04, 3), hover=0.4)
condor(b, "", (-5.0, -15.0, 0), 2.3, id="c3", show=round(e - 0.04, 3), z_keys=[[e, 9], [b.end, 13]], hover=0.3, flap=2.5)
for n, x, y, d in (("dot", 1.0, -1.4, 0.0), ("kit", -10.8, -0.6, 0.14), ("max", -5.4, 1.4, 0.3)):
    b.at(**{n: (x, y, 0)}).do(n, "pose", max(0.05, e - 0.3), pose="both_arms_up", face="scream", keep=True).do(n, "face", 0, face="shock").do(n, "face", e - 0.1, face="scream").do(n, "fly", e + 0.05 + d, h=15 + 2 * d, dur=1.1)
    b.do(n, "hide", 0).do(n, "show", m)
for k, (pr, x, y, s, d) in enumerate((("golf_cart", -1.6, -5.0, 1.0, 0.1), ("golf_flag", -8.8, -4.0, 0.9, 0.22), ("school_mini", -5.0, -11.0, 0.8, 0.0), ("ball_pile", -12.0, -5.0, 0.9, 0.3))):
    lifted(b, pr, x, y, [[0, 0], [e + d, 0], [e + d + 1.2, 17 if pr != "school_mini" else 9.5]], s, spin=70 if pr != "school_mini" else 12, name="up%d" % k)
b.sign("MOM", (-5.0, -5.5, 19.5), m, e - 0.04, 1.4, RED).fx("dust", g, -5, 0, 0.5).fx("dust", e + 0.05, -2, -4, 0.5).fx("dust", e + 0.1, -8, -4, 0.5).sfx("whoosh", 0.05, 1.0).sfx("bird", g, 0.9).sfx("whoosh", e, 1.0).sfx("bird", m, 1.0).sfx("thud", b.w(12), 0.9)
b.shot(0, (-5.0, -2, 0, 10.5, 5, 13), 0.6, 0, "ground", kick=g).shot(m - 0.02, (-5.0, -6, 7.4, 9, 4, 11.5), 0.6, 0, "ground", punch=m + 0.05).shot(e - 0.04, (-5.0, -6, 0, 15, 8, 23), 0.62, 0, "ground", kick=b.w(12))

# 1
b = B("And my best friend Penny took a condor's egg.", "golf_peak")
t = b.w(5)
nest(b, 0, -7.5, 2.0, loot=False)
b.at(penny=(0, -2.2, 0)).do("penny", "pose", 0.02, pose="both_arms_up", face="grin", keep=True).do("penny", "face", 0, face="grin").do("penny", "hop", t).do("penny", "face", b.w(7), face="happy")
b.prop("big_egg", (0, -4, 2), name="egg", scale=0.75, path=[[0, 0, -7.0, 0, 2.6, 0, 0.75], [t - 0.35, 0, -6.6, 0, 2.8, 0, 0.75], [t - 0.12, 0, -4, 0, 6.6, 40, 0.75], [t + 0.08, 0, -1.8, 0, 5.25, 0, 0.75], [b.end + 0.1, 0, -1.8, 0, 5.25, 0, 0.75]])
condor(b, "", (0, -17.5, 0), 2.6, z_keys=[[0, -16], [b.w(6), -16], [b.w(7, 0.3), 0]], hover=0.2)
b.sfx("sparkle", t, 0.8).sfx("rise", b.w(6), 0.9).fx("sparkle", t, 0, -1.4, 7).shot(0, (0, -3.2, 0, 8.6, 4, 8.4), 0.56, 6, punch=t).shot(b.w(6, 0.05), (0, -9, 0, 14, 8, 16.5), 0.62, 0, "ground", kick=b.w(7, 0.28))

# 2
b = B("On Monday, the condor took our school.", "park")
t = b.w(4)
b.at(ben=(5.6, 1.4, 20), mia=(-5.6, 1.4, -20)).do("ben", "face", 0, face="shock").do("mia", "face", 0, face="shock").do("ben", "look", t, turn=0, nod=-22).do("mia", "look", t, turn=0, nod=-22)
S0 = 1.05
lifted(b, "school_mini", 0, -12, [[0, -1.6], [t + 0.02, -1.6], [b.end + 0.2, 10]], S0, name="school")
condor(b, "", (0, -12.4, 0), 2.2, z_keys=[[0, 22], [t, 9.0 * S0 - 1.8], [t + 0.02, 9.0 * S0 - 1.8], [b.end + 0.2, 9.0 * S0 + 9.8]], flap=2.6)
b.sign("MONDAY", (0, 0.4, 7.2), b.w(1), t, 0.9).fx("dust", t + 0.04, -5, -8, 0.5).fx("dust", t + 0.06, 5, -8, 0.5).fx("dust", t + 0.1, 0, -7.6, 0.5).sfx("thud", t, 1.0).sfx("whoosh", t + 0.1, 1.0).shot(0, (0, -7, 0, 17, 8, 22), 0.64, 0, "ground", kick=t + 0.03).shot(b.w(5, -0.04), "prop:school", 0.5, 8, "ground")

# 3
b = B("Nobody minded.", "park")
b.prop("mud", (0, -11, 0.05), scale=2.6, name="hole").at(ben=(4.8, 0.0, 0), mia=(0, 1.8, 0), kai=(-4.8, 0.0, 0))
for i, n in enumerate(("ben", "mia", "kai")):
    b.do(n, "face", 0, face="joy").do(n, "pose", 0.03, pose="both_arms_up", face="joy", keep=True).do(n, "jump", 0.05 + 0.1 * i, height=1.8)
b.at(teacher=(-9.4, -2.8, 10)).do("teacher", "face", 0, face="sob").do("teacher", "pose", 0, pose="hands_on_head", face="sob", keep=True)
b.fx("confetti", 0.1, 0, 0, 7).sfx("ui_confirm", 0.05, 0.9).shot(0, (-2.0, 0, 0, 15, 3, 8.6), 0.5, 0, kick=0.1)

# 4
b = B("On Tuesday, she took the pizza shop.", "park")
t = b.w(3)
b.at(dot=(5.0, 1.4, 20), kit=(-5.0, 1.4, -20)).do("dot", "face", 0, face="shock").do("kit", "face", 0, face="shock").do("dot", "pose", t + 0.1, pose="hands_on_head", face="scream", keep=True).do("kit", "pose", t + 0.16, pose="hands_on_head", face="scream", keep=True)
lifted(b, "pizza_shop", 0, -12, [[0, -1.6], [t + 0.02, -1.6], [b.end + 0.1, 8.5]], 1.1, name="pizza")
condor(b, "", (0, -13.4, 0), 2.2, z_keys=[[0, 24], [t, 9.4], [t + 0.02, 9.4], [b.end + 0.1, 19.5]], flap=2.6)
b.sign("TUESDAY", (0, 0.4, 7.2), b.w(1), t, 0.9).fx("dust", t + 0.04, -4, -8, 0.5).fx("dust", t + 0.06, 4, -8, 0.5).sfx("thud", t, 1.0).sfx("whoosh", t + 0.1, 1.0).shot(0, (0, -7, 0, 17, 8, 24), 0.64, 0, "ground", kick=t + 0.03)

# 5
b = B("Everybody cried.", "park", (0, 1))
for i, (n, x, y, p) in enumerate((("dot", 4.2, 0.0, "hands_on_face"), ("mayor", 0, 1.2, "hands_on_head"), ("kit", -4.2, 0.0, "hands_on_head"))):
    b.at(**{n: (x, y, 0)}).do(n, "face", 0, face="sob").do(n, "pose", 0.04 * i, pose=p, face="sob", keep=True)
b.prop("pizza_slice", (0, 3.0, 0.1), scale=1.0, name="pizza_slice").sfx("ui_error", 0.1, 0.7).shot(0, (0, 0.4, 0, 11.4, 3, 7.4), 0.54, 0, punch=b.w(1))

# 6
b = B("Then she took my dad.", "golf_tee")
t = b.w(2)
b.at(pops=(0, 0.4, 0)).do("pops", "hold", 0, item="golf_club", arm="down").do("pops", "face", 0, face="smug").do("pops", "pose", t - 0.05, pose="both_arms_up", face="scream", keep=True).do("pops", "fly", t, h=15, dur=0.5)
condor(b, ":open", (0, -4.4, 0), 2.1, z_keys=[[0, 17], [t, 3.6], [b.end, 24]], flap=2.6)
b.sfx("whoosh", max(0.02, t - 0.15), 1.0).sfx("bird", t, 0.9).fx("dust", t, 0, 0.6, 0.3).shot(0, (0, -2, 0, 11, 5, 14.5), 0.62, 0, "ground", kick=t)

# 7
b = nobody(nest(B("She just wanted her baby back.", "golf_peak"), 0, -5.0, 2.0, loot=False))
condor(b, ":cry", (0, -12.5, 0), 2.5, hover=0.1, pecks=[b.w(1)], flap=0.6)
b.prop("egg_shell", (0, -4.4, 1.0), scale=1.5, name="shell").sfx("bird", 0.05, 0.6).shot(0, (0, -8, 0, 13.5, 6, 16), 0.62, 0, "ground").shot(b.w(3), (0, -9, 8.0, 7.6, 4, 7.4), 0.56, -8, "ground", punch=b.w(4))

# 8
b = nobody(B("But her baby got turned into a duck.", "golf_green"))
t = b.w(4)
b.bird("ck", "chick", at=[-5, -2.4, 0], scale=1.7, hide=round(t, 3), hover=0.08, pecks=[0.1]).bird("td", "duck:teal", at=[-5, -2.0, 0], scale=0.95, show=round(t, 3), scale_keys=[[t, 0.4], [t + 0.12, 1.4], [t + 0.26, 1.0]], z_keys=[[t, 0], [t + 0.14, 2.2], [t + 0.4, 0]], hover=0.05)
b.sign("BABY", (-5, -1.6, 9.4), 0.05, t, 0.8, PINK).fx("dust", t, -5, -0.6, 1).fx("dust", t + 0.04, -6.4, -1, 2).fx("sparkle", t, -5, -0.6, 4).sfx("ui_pop", t, 1.0).sfx("quack", b.w(7), 1.0).shot(0, (-5, -2, 0, 9.2, 4, 10.6), 0.6, 0, "ground", kick=t).shot(b.w(6), (-5, -2, 0, 4.8, 3, 4.6), 0.52, 8)

# 9
b = B("So I held him up.", "golf_club")
t = b.w(2)
b.at(chip=(0, 0.6, 0)).do("chip", "face", 0, face="worried").do("chip", "pose", 0.02, pose="both_arms_up", face="happy", keep=True).bird("td", "duck:teal", at=[0, 0.9, 0], scale=0.72, z_keys=[[0, 5.5], [t - 0.1, 5.5], [t + 0.12, 7.6], [t + 0.3, 5.45]], hover=0.04)
condor(b, "", (0, -10.5, 0), 2.6, hover=0.3).sfx("whoosh", t, 0.7).shot(0, (0, -4, 0, 13.5, 6, 16.5), 0.62, 0, "ground", punch=t)

# 10
b = B('"Quack," he said.', "golf_club")
b.at(chip=(0, 0.6, 0)).do("chip", "face", 0, face="grin").do("chip", "pose", 0, pose="both_arms_up", face="grin", keep=True).bird("td", "duck:teal", at=[0, 0.9, 0], scale=0.72, z_keys=[[0, 5.45], [0.12, 6.2], [0.28, 5.45]], hover=0.04)
b.sign("QUACK", (0, 1.4, 9.3), 0.02, size=0.6, color=WHITE).sfx("quack", 0.02, 1.0).shot(0, (0, 0.9, 3.4, 5.0, 3, 6.4), 0.56, 6, punch=0.05)

# 11
b = nobody(B("She didn't understand.", "golf_club"))
condor(b, "", (0, -10.5, 0), 2.6, hover=0.15).sign("?", (0, -6, 16.4), b.w(1), size=1.4, color=WHITE).sfx("ui_question", b.w(1), 0.9).shot(0, (0, -7.5, 7.4, 8.6, 4, 10.6), 0.58, -10, "ground", punch=b.w(2))

# 12
b = B("But there's one secret rule.", "golf_club", (0, 1))
b.at(chip=(0, 0.6, 0)).do("chip", "face", 0, face="sus").do("chip", "look", b.w(1), turn=-20, nod=0).do("chip", "pose", b.w(3), pose="think", face="smug", keep=True).do("chip", "face", b.w(3), face="smug")
b.sign("SECRET RULE", (0, 0.2, 7.2), b.w(3), size=0.62).sfx("ding", b.w(3), 0.9).fx("sparkle", b.w(3), 0, 1.2, 6.6).shot(0, "chip", "close", 8).shot(b.w(3, -0.03), (0, 0.6, 0, 6.8, 3, 8.2), 0.56, -4)

# 13
b = B("Everybody gets one mulligan.", "golf_club")
t = b.w(2)
for i, (n, x, y) in enumerate((("chip", 0, 1.0), ("penny", 3.6, 0.2), ("mayor", -3.6, 0.2))):
    b.at(**{n: (x, y, 0)}).do(n, "face", 0, face="happy").do(n, "hold", t + 0.08 * i, item="mulligan").do(n, "face", t + 0.1 * i, face="joy").fx("sparkle", t + 0.08 * i, x, y + 1.8, 4.0)
b.sign("1 EACH", (0, 0.2, 7.6), b.w(3), size=0.8).sfx("sparkle", t, 0.9).sfx("ding", b.w(3), 0.8).shot(0, (0, 0.6, 0, 10.6, 3, 8.4), 0.54, 0, punch=b.w(3))

# 14
b = B("One do-over, for your whole life.", "golf_club")
b.prop("mulligan", (0, 2.0, 3.0), name="mulligan", scale=2.2, path=[[0, 0, 2.0, -200, 2.4, 0, 0.6], [0.3, 0, 2.0, 12, 3.0, 0, 2.5], [0.42, 0, 2.0, -8, 2.9, 0, 2.2], [b.end + 0.1, 0, 2.0, 10, 3.0, 0, 2.35]])
b.at(chip=(0, -1.4, 0)).do("chip", "face", 0, face="shock").do("chip", "face", b.w(2), face="happy").fx("sparkle", 0.3, 0, 2.4, 5).fx("sparkle", 0.7, 0.8, 2.4, 4).sfx("whoosh", 0.02, 0.7).sfx("ding", 0.3, 0.9).shot(0, (0, 1.6, 2.6, 5.4, 2, 4.4), 0.54, 0, punch=0.32)

# 15
b = B("The Mayor used his on a haircut.", "golf_club", (0, 1))
t = b.w(6, 0.24)
b.at(mayor=(0, 0.4, 0)).do("mayor", "face", 0, face="terror").do("mayor", "pose", 0.03, pose="hands_on_face", face="terror", hold=b.w(2) - 0.1).do("mayor", "hold", b.w(2), item="mulligan", until=t).do("mayor", "face", b.w(2), face="sob").do("mayor", "face", t, face="smug")
b.prop("mohawk", (0, 0.4, 5.15), scale=1.15, name="mohawk", hide=round(t, 3)).fx("sparkle", t, 0, 1.0, 5.6).fx("dust", t, 0, 1.0, 5).sfx("ui_error", 0.03, 0.8).sfx("ui_pop", t, 1.0).sfx("sparkle", t, 0.7).shot(0, (0, 0.4, 2.0, 5.2, 3, 5.6), 0.56, 8, punch=0.05).shot(b.w(6, -0.04), (0, 0.4, 0, 6, 3, 8), 0.56, -6)

# 16
b = B("Penny used hers on a sneeze.", "golf_club", (0, 1))
t = b.w(5, 0.05)
b.at(penny=(1.8, 0.4, -25), chip=(-2.6, 0.2, 25)).do("penny", "hold", 0, item="mulligan", until=t).do("penny", "face", 0, face="pain").do("penny", "look", 0.05, turn=0, nod=-24).do("penny", "pose", t, pose={"torso.pitch": 26, "head.nod": 22, "arms.swing": [-30, -30]}, face="pain", keep=True).do("chip", "face", 0, face="happy").do("chip", "shock", t).do("chip", "backwards", t + 0.02, dist=2.0, dur=0.3)
b.sign("ACHOO!", (0, 1.4, 7.4), t, size=0.95, color=GREEN).fx("dust", t, 0.4, 1.6, 4).fx("dust", t + 0.04, -0.8, 1.8, 3.6).fx("impact", t, 0.4, 1.4, 4).sfx("whoosh", t, 1.0).sfx("punch", t, 0.7).shot(0, "penny", "close", 6).shot(b.w(3), (-1.2, 0.3, 0, 9.4, 3, 8.4), 0.54, 0, kick=t)

# 17
b = B("My dad never used his. He was saving it.", "golf_peak")
nest(b, 0, -4.0, 1.75, loot=False)
b.at(pops=(0, -4.0, 0)).do("pops", "face", 0, face="neutral").do("pops", "hold", b.w(2), item="mulligan").do("pops", "face", b.w(2), face="happy").do("pops", "nod", b.w(4)).do("pops", "look", b.w(6), turn=12, nod=14).do("pops", "face", b.w(7), face="love").fx("sparkle", b.w(2), 0, -2.4, 4.6)
b.sfx("sparkle", b.w(2), 0.8).shot(0, (0, -3.4, 0, 8.4, 4, 7.4), 0.54, 0, punch=b.w(2)).shot(b.w(5), (0, -3.8, 2.4, 4.6, 3, 4.2), 0.55, 8)

# 18
b = B("Then the whole town tried to help.", "golf_club")
for n, x, d in (("chip", 0, 0), ("penny", 4.4, 0.14), ("mayor", -4.4, 0.14), ("kit", 8.6, 0.28), ("gus", -8.6, 0.28)):
    b.at(**{n: (x, -5.5 - 8 * d, 0)}).do(n, "run", 0.02 + d, to=[x, 1.8 - abs(x) * 0.42]).do(n, "face", 0, face="angry").do(n, "pose", b.w(6, 0.05), pose=WIDE, face="angry", keep=True)
b.bird("bm", "bogeyman:up:mad", at=[7.4, -14.5, 0], scale=1.0, walk=[[0.0, 7.0, -7.4]], speed=7).bird("tb", "triplebogey:up:mad:nobag", at=[0, -17.0, 0], scale=1.0, walk=[[0.0, 0, -9.6]], speed=7).bird("db", "doublebogey:up:mad", at=[-7.4, -14.5, 0], scale=0.9, walk=[[0.0, -7.0, -7.4]], speed=7)
b.sfx("rise", 0.05, 0.8).sfx("thud", 0.4, 0.8).sfx("thud", 0.8, 0.8).shot(0, (0, -4, 0, 17, 6, 12.6), 0.62, 0, "ground").shot(b.w(5), (0, -2, 0, 14, 6, 14), 0.62, 0, "ground", kick=b.w(6))

FOE = (-13.0, -8.0, 0)
# 19
b = nobody(B("The Bogeyman threw sand.", "golf_green"))
t = b.w(2)
b.bird("b1", "bogeyman:up:mad", at=[0.4, -4.4, 55], scale=1.0, hide=round(t, 3), hover=0.05).bird("b2", "bogeyman:reach:mad", at=[0.0, -4.4, 60], scale=1.0, show=round(t, 3), pecks=[t], hover=0.05)
b.prop("sand_pile", (0.4, -3.8, 8), name="sand", scale=0.55, hide=round(t + 0.36, 3), path=[[0, 0.4, -3.6, 0, 9.0, 0, 0.6], [t, 0.4, -3.6, 0, 9.0, 0, 0.6], [t + 0.18, -5.4, -4.6, 60, 10.4, 60, 0.7], [t + 0.35, -11.2, -5.6, 120, 8.6, 120, 0.75], [b.end + 0.3, -11.2, -5.6, 120, 8.6, 120, 0.75]])
condor(b, "", FOE[:2] + (-28,), 1.8, z_keys=[[0, 1.2], [t + 0.34, 1.2], [t + 0.46, 2.6], [b.end, 1.4]], hover=0.2)
for i in range(4):
    b.fx("dust", t + 0.35 + 0.03 * i, -11.2 - 0.7 * i, -4.8, 7.0 + 0.8 * (i % 2))
b.sfx("whoosh", t, 1.0).sfx("hit_soft", t + 0.35, 1.0).shot(0, (-6.4, -6, 0, 18.5, 6, 13.6), 0.62, 0, "ground", kick=t + 0.35)

# 20
b = nobody(B("The Double Bogey threw punches.", "golf_green"))
hits = [b.w(3), b.w(3, 0.24), b.w(4, 0.16), b.w(4, 0.42)]
edges = [0.0] + [x for h in hits for x in (h, h + 0.12)] + [b.end + 0.2]
for i, (p0, p1) in enumerate(zip(edges, edges[1:])):       # wind up, punch, wind up, punch...
    kw = {} if p0 == 0 else dict(show=round(p0, 3))
    b.bird("d%d" % i, "doublebogey:%s:mad" % ("reach" if i % 2 else "up"), at=[-3.4 - 0.9 * (i % 2), -6.4, 66], scale=1.0, hide=round(p1, 3), hover=0.0, **kw)
condor(b, "", FOE[:2] + (-28,), 1.8, z_keys=[[0, 0.4]] + [[h + (0.1 if k % 2 else 0), z] for h in hits for k, z in ((0, 0.4), (1, 2.4))], hover=0.1)
for h in hits:
    b.fx("impact", h, -8.6, -4.6, 5.6).sfx("punch", h, 0.8)
b.shot(0, (-8.0, -6, 0, 17, 6, 13.6), 0.62, 0, "ground", kick=hits[0]).shot(b.w(4, 0.04), (-8.0, -6, 1.5, 14, 6, 11.5), 0.62, 14, "ground", kick=hits[2])

# 21
b = nobody(B("The Triple Bogey threw her handbag.", "golf_green"))
t = b.w(3)
g = b.w(5, 0.12)
b.bird("t1", "triplebogey:swing:mad", at=[1.0, -5.0, 50], scale=0.95, hide=round(t, 3), hover=0.05).bird("t2", "triplebogey:reach:mad:nobag", at=[0.6, -5.0, 55], scale=0.95, show=round(t, 3), hover=0.05, pecks=[t])
b.prop("handbag", (-3, -4.0, 5), name="handbag", scale=1.0, show=round(t, 3), hide=round(g, 3), path=[[0, -3, -3.6, 0, 6, 0, 1.0], [t, -3, -3.6, 0, 6, 0, 1.0], [(t + g) / 2, -7.4, -4.2, 120, 11.0, 90, 0.9], [g - 0.03, -11.4, -5.0, 240, 8.8, 180, 0.7], [g + 0.2, -11.6, -5.4, 240, 8.6, 180, 0.2]])
condor(b, ":open", FOE[:2] + (-28,), 1.8, id="c1", hide=round(g, 3), z_keys=[[0, 0.6], [g, 0.6]], hover=0.1)
condor(b, "", FOE[:2] + (-28,), 1.8, id="c2", show=round(g, 3), z_keys=[[g, 0.6], [g + 0.12, 1.6], [g + 0.26, 0.6]])
b.sign("GULP", (-12.0, -4, 12.4), g, size=0.8, color=RED).sfx("whoosh", t, 1.0).sfx("ui_pop", g, 1.0).shot(0, (-6.0, -6, 0, 18.5, 6, 14.4), 0.62, 0, "ground", kick=g)

# 22
b = nobody(B("The condor took all three.", "golf_green"))
t = b.w(2)
condor(b, "", (-5, -13, 0), 2.7, z_keys=[[0, 18], [t, 11.0], [b.end + 0.2, 26]], flap=2.6)
for i, (n, st, x, s) in enumerate((("bm", "bogeyman:up", 1.2, 0.95), ("tb", "triplebogey:up:nobag", -5.0, 0.95), ("db", "doublebogey:up", -11.4, 0.85))):
    b.bird(n, st, at=[x, -9.4 + (0.8 if i != 1 else 0), 0], scale=s, z_keys=[[0, 0], [t + 0.04 * i, 0], [b.end + 0.2, 13.5]], hover=0.05)
b.fx("dust", t, 0, -7, 0.5).fx("dust", t, -10, -7, 0.5).sfx("whoosh", t, 1.0).sfx("bird", 0.05, 0.9).sign("3 FOR 3", (-5, -6, 1.6), b.w(4), size=0.9, color=RED).shot(0, (-5, -9, 0, 18.5, 8, 24), 0.64, 0, "ground", kick=t)

# 23
b = B("And that's when I realized.", "golf_club", (0, 1))
b.at(chip=(0, 0.6, 0)).do("chip", "face", 0, face="sad").do("chip", "face", b.w(4), face="shock").do("chip", "hop", b.w(4)).fx("sparkle", b.w(4), 0, 1.4, 6.4).sfx("ding", b.w(4), 0.9).shot(0, "chip", "close", 8, punch=b.w(4))

# 24
b = B("Nobody here speaks condor.", "golf_club")
b.at(chip=(0, 1.0, 0), penny=(3.7, 0.2, 0), mayor=(-3.7, 0.2, 0))
for i, n in enumerate(("penny", "chip", "mayor")):
    b.do(n, "face", 0, face="sus").do(n, "pose", b.w(i), pose="shrug", face="worried", keep=True)
condor(b, ":open", (0, -13.5, 0), 2.0, hover=0.3, pecks=[b.w(3)]).sign("SQUAWK!", (0, -8, 13.8), b.w(3), size=0.9, color=RED).sfx("bird", b.w(3), 0.9).shot(0, (0, -4, 0, 11.6, 6, 15), 0.62, 0, "ground")

# 25
b = nobody(B("Only a condor does.", "golf_club"))
condor(b, ":open", (0, -10.5, 0), 2.6, hover=0.4).sign("SQUAWK!", (0, -5.4, 16.6), b.w(2), size=1.1, color=RED).sfx("bird", b.w(2), 1.0).shot(0, (0, -7, 7.2, 8.6, 4, 11), 0.58, 8, "ground", punch=b.w(2))

# 26
b = B("Hole eighteen. Par five.", "golf_18")
b.at(chip=(2.0, -4.4, 0)).do("chip", "face", 0, face="shock").do("chip", "point", b.w(1), xy=[7, -7]).do("chip", "face", b.w(3), face="worried").sfx("wood_knock", b.w(1), 0.8).sfx("wood_knock", b.w(3), 0.9).shot(0, (5.0, -6, 0, 9.8, 4, 7.6), 0.52, 0, punch=b.w(3))

# 27
b = B("The longest hole in town.", "golf_18")
b.at(chip=(3.0, -0.4, 30)).do("chip", "face", 0, face="worried").do("chip", "point", b.w(1), xy=[-3, -30]).do("chip", "face", b.w(1), face="terror").sfx("rise", 0.05, 0.8).shot(0, (-0.6, -0.4, 0, 9.4, 3, 11.0), 0.56, 0, "high", amount=0.2)

# 28
b = B("And a hole in one on a par five is called a condor.", "golf_18")
t = b.w(12)
b.at(chip=(0, 0.6, 0)).do("chip", "face", 0, face="sus").do("chip", "pose", b.w(2), pose="think", face="sus", hold=0.9).do("chip", "shock", t).do("chip", "face", t, face="terror")
b.sign("HOLE IN ONE", (0, 0.0, 8.6), b.w(2), b.w(9), 0.66).sign("+ PAR 5", (0, 0.0, 7.2), b.w(7), b.w(9), 0.66, WHITE).sign("CONDOR", (0, -3.0, 16.4), t, size=1.2, color=RED)
condor(b, "", (0, -9.5, 0), 2.1, z_keys=[[0, 26], [b.w(9), 26], [t + 0.06, 2.6]], hover=0.2, show=round(b.w(9) - 0.05, 3)).sfx("ding", b.w(2), 0.7).sfx("ding", b.w(7), 0.8).sfx("whoosh", b.w(9), 1.0).sfx("thud", t, 1.0).shot(0, (0, 0.4, 0, 7.6, 3, 9.6), 0.56, 0).shot(b.w(9), (0, -4, 0, 12.5, 6, 17.5), 0.62, 0, "ground", kick=t + 0.04)

# 29
b = B("Make one, and you turn into one. Forever.", "golf_18")
b.at(chip=(0, 0.4, 0)).do("chip", "face", 0, face="worried").do("chip", "look", b.w(2), turn=0, nod=20).do("chip", "face", b.w(4), face="shock").do("chip", "look", b.w(7), turn=0, nod=0).do("chip", "face", b.w(7), face="terror")
b.prop("big_shadow", (0, 0.4, 0.05), name="shadow", scale=1.0, path=[[0, 0, -0.6, 0, 0.05, 0, 0.1], [b.w(2), 0, -0.6, 0, 0.05, 0, 0.15], [b.w(5), 0, -0.6, 0, 0.05, 0, 1.05], [b.end + 0.1, 0, -0.6, 0, 0.05, 0, 1.15]])
b.sfx("rise", b.w(2), 0.9).sfx("thud", b.w(7), 0.9).shot(0, (0, 0, 0, 8.6, 5, 6.6), 0.55, 0, "high").shot(b.w(7, -0.03), "chip", "close", 0, punch=b.w(7))

# 30
b = B('"Chip, don\'t do it," said Penny.', "golf_18")
b.at(chip=(-2.2, -0.6, -30), penny=(7.0, -0.2, 90)).do("chip", "hold", 0, item="golf_club", arm="down").do("chip", "face", 0, face="sad").do("penny", "run", 0.0, to=[2.0, -0.4]).do("penny", "face", 0, face="terror").do("penny", "turn", b.w(4), yaw=45).do("penny", "pose", b.w(3), pose={"arms.swing": [80, 80], "arms.twist": [10, 10]}, face="worried", keep=True).do("penny", "face", b.w(3), face="worried")
b.shot(0, (0.6, -0.4, 0, 10, 3, 7), 0.52, 0)

# 31
b = B('"You\'ll never turn back."', "golf_18")
b.at(penny=(2.0, -0.4, 20)).do("penny", "face", 0, face="teary").do("penny", "nod", b.w(1)).do("penny", "face", b.w(3), face="cry").shot(0, "penny", "close", 6)

# 32
b = B('"I know," I said.', "golf_18")
b.at(chip=(-2.2, -0.6, -12)).do("chip", "hold", 0, item="golf_club", arm="down").do("chip", "face", 0, face="neutral").do("chip", "nod", 0.08).shot(0, "chip", "close", -4)

# 33
b = B("I closed my eyes and swung.", "golf_18")
h = b.w(5, 0.04)
b.at(chip=(0, -1.4, 0)).do("chip", "golf_swing", h).do("chip", "face", 0, face="angry").do("chip", "face", b.w(1), face="pain").prop("golf_tee_peg", (0, 0.9, 0.03))
b.ball((0, h, (0, 0.9, 0.3), (0, 0.9, 0.3), 0), (h, h + 0.5, (0, 0.9, 0.3), (10, 0, 7), 2), scale=1.4).shot(0, "chip", "close", 6).shot(b.w(3), (0, -0.4, 0, 7.4, 4, 7), 0.55, 0, "ground", kick=h)

# 34
b = B("The ball went backwards.", "golf_18")
b.at(chip=(-2.4, -0.8, 0)).do("chip", "hold", 0, item="golf_club", arm="down").do("chip", "face", 0, face="pain").do("chip", "face", b.w(2), face="shock").do("chip", "turn", b.w(2), yaw=-35)
b.ball((0, b.end, (-1.0, 1.4, 2.4), (9.0, 1.0, 5.4), 3.4), scale=1.7).sfx("whoosh", 0.03, 0.9).shot(0, "prop:ball", 0.12, 10).shot(b.w(2, -0.05), (1.8, 0, 0, 11, 3, 9), 0.55, 0)

# 35
b = nobody(B("Splash.", "golf_tee4"))
P, t = (-22.0, -5.2), 0.1
b.ball((0, t, (-20.6, -4.4, 6), (*P, 0.4), 0), (t, t + 0.1, (*P, 0.4), (*P, -1.6), 0), scale=2.0).prop("frog", (-18.0, -2.0, 0.1), scale=0.9, yaw=20, name="frog", path=[[0, -18.4, -1.0, 20, 0.1, 0, 0.9], [t, -18.4, -1.0, 20, 0.1, 0, 0.9], [t + 0.14, -18.2, -1.0, 20, 2.0, 0, 0.9], [t + 0.3, -18.0, -1.0, 20, 0.1, 0, 0.9]])
b.prop("splash", (*P, 0.05), name="splash", scale=2.0, path=[[0, *P, 0, 0.05, 0, 0.05], [t, *P, 0, 0.05, 0, 0.5], [t + 0.12, *P, 0, 0.05, 0, 2.1], [b.end + 0.1, *P, 0, 0.05, 0, 1.7]]).sfx("ui_drop", t, 1.0).sfx("whoosh", t, 0.7).shot(0, (-20.8, -4, 0, 9.4, 4, 8.6), 0.56, 0, kick=t)

# 36
b = B("So I pulled out my mulligan.", "golf_18")
t = b.w(2, 0.1)
b.at(chip=(0, 0.4, 0)).do("chip", "face", 0, face="sad").do("chip", "look", 0.02, turn=0, nod=16).do("chip", "hold", t, item="mulligan").do("chip", "look", t, turn=0, nod=0).do("chip", "face", t, face="smug").do("chip", "hop", b.w(5)).fx("sparkle", t, -1, 2.4, 4.0).fx("sparkle", b.w(5), -1, 2.4, 4.4).sfx("sparkle", t, 1.0).sfx("ding", b.w(5), 0.9).shot(0, "chip", 0.5, 8, punch=t).shot(b.w(4), (-0.4, 1.4, 2.2, 4.8, 3, 4.4), 0.56, -6, punch=b.w(5))

# 37
b = B("One do-over. One ball. One swing.", "golf_18")
t = b.w(2, -0.03)
b.at(chip=(0, -1.4, 0)).do("chip", "face", 0, face="angry").do("chip", "golf_swing", b.end + 0.1)
b.prop("mulligan", (0, 2.0, 3.0), name="mulligan", scale=2.0, hide=round(t, 3), path=[[0, 0, 2.6, -160, 2.6, 0, 0.8], [b.w(1), 0, 2.6, 8, 2.8, 0, 2.2], [t, 0, 2.6, -6, 2.8, 0, 2.0]]).prop("golf_tee_peg", (0, 0.9, 0.03)).prop("golf_ball", (0, 0.9, 0.7), name="ball", scale=1.0)
b.fx("sparkle", b.w(1), 0, 3.0, 5).sfx("ding", b.w(1), 0.9).sfx("wood_knock", b.w(3), 0.7).sfx("rise", b.w(4), 0.9).shot(0, (0, 2.4, 2.4, 5.2, 2, 4.2), 0.54, 0, punch=b.w(1)).shot(t, (0, 0.9, 0, 2.6, 2, 2.4), 0.4, 14, "high", punch=b.w(3)).shot(b.w(4, -0.03), (0, -0.8, 0, 6.6, 3, 6.6), 0.55, -6, "ground")

# 38
b = nobody(B("It flew up, and up, and the condor ate it.", "golf_sky"))
t = b.w(8)
b.ball((0, t, (3.0, 1.0, -7), (-0.6, -1.2, 9.6), 0), (t, t + 0.08, (-0.6, -1.2, 9.6), (-0.4, -4, 9.0), 0), scale=2.2)
b.d["props"][-1]["hide"] = round(t + 0.06, 3)
condor(b, ":open", (-0.6, -7.0, 0), 2.3, id="c1", hide=round(t + 0.04, 3), z_keys=[[0, 26], [b.w(5), 24], [t, -1.0]], flap=2.2)
condor(b, "", (-0.6, -7.0, 0), 2.3, id="c2", show=round(t + 0.04, 3), z_keys=[[t, -1.0], [b.end, -2.2]], flap=2.2)
for i, (x, y, z, q) in enumerate(((-9, -12, 8, 1.0), (9, -11, 2, 0.9), (-7, -16, -6, 1.2), (8, -18, 18, 1.2), (-9, -14, 24, 1.0))):
    b.prop("cloud", (x, y, z), name="cloud%d" % i, scale=q, path=[[0, x, y, 0, z + 12, 0, q], [t, x, y, 0, z - 6, 0, q], [b.end + 0.1, x, y, 0, z - 6, 0, q]])
b.sfx("wood_knock", 0.02, 1.0).sfx("whoosh", 0.05, 1.0).sfx("bird", b.w(7), 0.9).sfx("ui_pop", t, 1.0).shot(0, (1.0, -3, -6, 13, 6, 20), 0.62, 0, "ground", kick=t).shot(b.w(7), (-0.6, -4, 2.4, 11.5, 6, 13), 0.62, 0, "ground", kick=t)

# 39
b = nobody(B("Gulp.", "golf_sky"))
condor(b, ":nice", (0, -7.0, 0), 2.3, z_keys=[[0, -3.0], [0.1, -1.4], [0.24, -2.6]], flap=2.2).sign("GULP", (0, -2.6, 11.2), 0.02, size=1.0, color=GREEN).sfx("ui_drop", 0.02, 1.0).shot(0, (0, -4.5, 3.8, 7.6, 4, 9.2), 0.57, 8, "ground", punch=0.05)


def captives(b, pops=True):
    if pops:
        b.at(pops=(8.6, -2.6, -10)).do("pops", "face", 0, face="shock")
    return b.bird("bm", "bogeyman", at=[-9.8, -11.5, -15], scale=0.75, hover=0.03)


# 40
b = captives(nest(B("She flew all the way back to her nest, right next to hole eighteen.", "golf_peak")))
t = b.w(8)
condor(b, "", (3.0, -9.6, 0), 2.1, z_keys=[[0, 28], [t, 1.6], [t + 0.12, 1.2], [b.end, 1.4]], flap=2.2, pecks=[b.w(11)])
b.prop("golf_flag", (*CUP18, 0.03), name="flag").sfx("whoosh", 0.05, 0.9).sfx("whoosh", 0.5, 0.8).sfx("thud", t, 1.0).fx("dust", t, 3, -5, 2).fx("dust", t, 7, -6, 2).sfx("ding", b.w(12), 0.8).shot(0, (2.2, -7, 0, 17, 8, 20), 0.62, 0, "ground", kick=t).shot(b.w(9), (-0.8, -4, 0, 15, 8, 14.4), 0.6, -8, punch=b.w(12))

# 41
b = nobody(nest(B("And then she burped.", "golf_peak")))
t = b.w(3)
condor(b, "", (3.0, -9.6, 0), 2.1, id="c1", hide=round(t, 3), z_keys=[[0, 1.4], [t - 0.12, 0.8], [t, 1.8]], flap=1.0)
condor(b, ":open", (3.0, -9.6, 0), 2.1, id="c2", show=round(t, 3), z_keys=[[t, 1.8], [t + 0.12, 2.6], [b.end, 1.6]], flap=1.0)
b.ball((0, t, (2.6, -4.6, 10.2), (2.6, -4.6, 10.2), 0), (t, b.end, (2.6, -4.2, 10.2), (-2.4, -0.6, 7.0), 2.4), scale=2.0, show=round(t, 3)).sign("BUUURP!", (2.4, -3.4, 15.2), t, size=1.2, color=GREEN).fx("dust", t, 2.4, -3.6, 9.4).fx("dust", t + 0.05, 1.4, -3.2, 9.8).sfx("ui_scratch", t, 1.0).sfx("quack", t, 0.7).shot(0, (1.6, -6, 5.2, 11.6, 5, 11.6), 0.6, 0, "ground", kick=t)

# 42
b = nobody(B("Plop.", "golf_peak"))
b.ball((0, 0.1, (CUP18[0] + 1.2, CUP18[1] - 1.0, 4), (*CUP18, 0.05), 0), (0.1, 0.24, (*CUP18, 0.05), (*CUP18, -1.6), 0), scale=1.25).prop("golf_flag", (*CUP18, 0.03), name="flag").sfx("ui_drop", 0.08, 1.0).fx("sparkle", 0.12, CUP18[0], CUP18[1] + 0.4, 1).shot(0, (*CUP18, 0, 2.6, 2.6, 1.8), 0.38, 14, "high", punch=0.1)

# 43
b = B("Hole in one!", "golf_18")
b.at(chip=(2.6, 0.2, 0), penny=(-2.6, 0.2, 0))
for n in ("chip", "penny"):
    b.do(n, "face", 0, face="joy").do(n, "pose", 0, pose="both_arms_up", face="joy", keep=True).do(n, "jump", 0.03, height=2.0)
b.sign("HOLE IN ONE!", (0, -0.4, 9.6), 0.0, size=0.9).fx("confetti", 0.03, 0, 1, 7).fx("confetti", 0.08, 3, 0, 7).sfx("ui_confirm", 0.0, 1.0).shot(0, (0, 0.2, 0, 9.6, 3, 11), 0.58, 0, "ground", punch=0.08)

# 44
b = B("I grew feathers.", "golf_18")
t = b.w(2)
b.at(chip=(0, 0.4, 0)).do("chip", "face", 0, face="happy").do("chip", "pose", 0, pose=WINGS, face="shock", keep=True).do("chip", "face", t, face="shock").do("chip", "look", t, turn=-30, nod=0)
pop(b, "feather_arms", (0, 0.4, 0), t).fx("sparkle", t, 1.8, 1.2, 4).fx("sparkle", t, -1.8, 1.2, 4).sfx("ui_pop", t, 1.0).sfx("cloth", t, 0.8).shot(0, (0, 0.4, 0, 7.8, 3, 6.6), 0.55, 0, punch=t)

# 45
b = B("I grew wings.", "golf_18")
t = b.w(2)
b.at(chip=(0, 0.4, 0)).do("chip", "face", 0, face="shock").do("chip", "pose", 0, pose=WINGS, face="shock", keep=True).do("chip", "face", t, face="terror").do("chip", "hop", t)
b.prop("feather_arms", (0, 0.4, 0), name="feather_arms", scale=1.0)
pop(b, "big_wings", (0, 0.4, 0), t).fx("dust", t, 3, 0, 4).fx("dust", t, -3, 0, 4).sfx("whoosh", t, 1.0).sfx("ui_pop", t, 1.0).shot(0, (0, 0.2, 0, 13.4, 3, 11), 0.58, 0, "ground", kick=t)

# 46
b = B("I grew a really big beak.", "golf_18")
t, u = b.w(4), b.w(5, 0.12)
b.at(chip=(0, 0.4, -14)).do("chip", "face", 0, face="terror").do("chip", "pose", 0, pose=WINGS, face="terror", keep=True).do("chip", "turkey", u, id="kc")
b.prop("nose_beak", (0.14, 0.95, 4.35), name="nose_beak", yaw=-14, scale=1.0, show=round(b.w(2), 3), hide=round(u, 3), path=[[0, 0.14, 0.95, -14, 4.35, 0, 0.1], [b.w(2), 0.14, 0.95, -14, 4.35, 0, 0.25], [b.w(3), 0.14, 0.95, -14, 4.35, 0, 0.5], [t, 0.14, 0.95, -14, 4.35, 0, 0.7], [t + 0.1, 0.14, 0.95, -14, 4.35, 0, 1.15], [b.end, 0.14, 0.95, -14, 4.35, 0, 1.0]])
b.prop("feather_arms", (0, 0.4, 0), name="feather_arms", yaw=-14, hide=round(u, 3))
b.bird("kc", "condor:kid", at=[0, 0.0, -14], scale=1.25, scale_keys=[[u, 0.5], [u + 0.12, 1.25], [u + 0.25, 1.0]], hover=0.15, flap=1.8).fx("dust", u, 0, 1.4, 3).fx("dust", u + 0.03, 2, 1, 2).sfx("boing", t, 0.8).sfx("whoosh", u, 0.9).shot(0, (0.1, 0.9, 3.1, 3.6, 3, 2.8), 0.5, 16, punch=t).shot(t + 0.2, (0, 0.2, 0, 10, 4, 9.6), 0.56, 0, "ground", kick=u)

MOM, KID = (5.0, -9.0, 25), (-6.0, -4.6, -30)
# 47
b = nest(B("I flew up to her nest, and in perfect condor, I said,", "golf_peak"), 5.0, -9.0, 2.0)
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)
t = b.w(5, 0.15)
condor(b, "", MOM, 1.8, hover=0.12, z=1.0).bird("kc", "condor:kid", at=[*KID[:2], KID[2]], scale=1.4, z_keys=[[0, 15], [t, 0.3], [t + 0.12, 0]], hover=0.08, flap=2.4)
b.sfx("whoosh", 0.05, 0.9).sfx("thud", t, 0.8).fx("dust", t, -6, -3, 0.4).shot(0, (-0.4, -6, 0, 17.5, 7, 17), 0.62, 0, "ground", kick=t).shot(b.w(6), (-6.0, -3.6, 2.2, 6.6, 3, 6.4), 0.54, -8, punch=b.w(8))

# 48
b = nobody(nest(B('"That duck is your baby."', "golf_peak"), 5.0, -9.0, 2.0))
condor(b, "", MOM, 1.8, hover=0.12, z=1.0).bird("kc", "condor:kid:open", at=[*KID[:2], KID[2]], scale=1.4, hover=0.15, pecks=[b.w(1)], flap=1.4).bird("td", "duck:teal", at=[-0.6, -1.4, 0], scale=0.85, hover=0.05, pecks=[b.w(3)])
b.sign("SQUAWK SQUAWK", (-5.0, -1.6, 9.6), 0.03, size=0.62, color=WHITE).sfx("bird", 0.03, 1.0).sfx("bird", b.w(3), 0.8).shot(0, (-0.4, -5, 0, 17, 7, 14), 0.6, 0, "ground", punch=b.w(4))

# 49
b = nobody(nest(B("She looked at him.", "golf_peak"), 0, -10.0, 2.0))
condor(b, "", (0, -8.0, 0), 2.3, id="c1", hide=round(b.w(2), 3), hover=0.08, pecks=[0.05], flap=0.6)
condor(b, ":nice", (0, -8.0, 0), 2.3, id="c2", show=round(b.w(2), 3), hover=0.08, flap=0.6).sfx("ui_question", b.w(1), 0.7).shot(0, (0, -5.5, 6.6, 7.4, 4, 7.6), 0.56, 0, "ground", punch=b.w(2))

# 50
b = nobody(nest(B("He looked at her.", "golf_peak"), 0, -10.0, 2.0))
condor(b, ":nice", (0, -7.0, 0), 2.3, hover=0.05, flap=0.6).bird("td", "duck:teal", at=[0, -0.4, 0], scale=0.8, z_keys=[[0, 0], [b.w(1), 0], [b.w(1, 0.12), 0.6], [b.w(1, 0.26), 0]], hover=0.03).shot(0, (0, -3.5, 0, 11.5, 6, 14.4), 0.62, 0, "ground", punch=b.w(1))

# 51
b = nobody(nest(B('"Mama?" he said.', "golf_peak"), 0, -10.0, 2.0))
b.bird("td", "duck:teal", at=[0, -0.4, 0], scale=0.8, z_keys=[[0, 0], [0.12, 1.0], [0.28, 0]], hover=0.03).sign("MAMA?", (0, 0.2, 4.7), 0.02, size=0.52, color=PINK).sfx("quack", 0.02, 1.0).shot(0, (0, -0.2, 0, 4.4, 3, 5.4), 0.55, 6, punch=0.05)

# 52
b = nobody(nest(B("She hugged him with both wings.", "golf_peak"), 0, -11.0, 2.0))
t = b.w(1, 0.02)
condor(b, ":cry:nice", (0, -6.0, 0), 2.2, id="c1", hide=round(t, 3), hover=0.05, flap=1.0).bird("c2", "condor:hug:cry", at=[0, -6.0, 0], scale=2.2, show=round(t, 3), hover=0.18, scale_keys=[[t, 0.94], [t + 0.12, 1.06], [t + 0.26, 1.0]])
b.bird("td", "duck:teal", at=[0, -2.0, 0], scale=0.95, z_keys=[[0, 0.2], [t, 0.4], [t + 0.16, 4.0], [b.end, 4.0]], hover=0.08).fx("confetti", t, 0, -2, 9).fx("sparkle", t, 1.8, -1, 8).fx("sparkle", b.w(4), -2, -1, 8).sfx("cloth", t, 1.0).sfx("sparkle", t, 0.9).sfx("quack", b.w(4), 0.8).shot(0, (0, -4, 0, 12.4, 5, 14.4), 0.6, 0, "ground").shot(b.w(3), (0, -3.6, 3.2, 8.2, 4, 9.6), 0.58, 8, punch=b.w(4))

# 53
b = B("Then she put everything back.", "park")
t = b.w(4)
b.at(teacher=(-3.0, 1.6, -10), ben=(5.0, 1.2, 15), mia=(8.4, 0.4, 15)).do("teacher", "face", 0, face="joy").do("teacher", "pose", 0.05, pose="both_arms_up", face="joy", keep=True).do("ben", "face", 0, face="sob").do("mia", "face", 0, face="cry").do("ben", "pose", t, pose="hands_on_head", face="sob", keep=True).do("mia", "pose", t + 0.05, pose="hands_on_face", face="sob", keep=True)
lifted(b, "school_mini", 0, -12, [[0, 9], [t, -1.6], [b.end + 0.1, -1.6]], S0, name="school")
condor(b, ":nice", (0, -12.4, 0), 2.2, z_keys=[[0, 9.0 * S0 + 8.8], [t, 9.0 * S0 - 1.8], [b.end, 9.0 * S0 + 1.5]], flap=2.4)
b.fx("dust", t, -5, -8, 0.5).fx("dust", t, 5, -8, 0.5).sfx("whoosh", 0.05, 0.8).sfx("thud", t, 1.0).shot(0, (1.6, -7, 0, 18, 8, 22), 0.62, 0, "ground", kick=t)

# 54
b = B("The pizza shop first.", "park", (0, 1))
t = b.w(3)
for i, (n, x, y) in enumerate((("dot", 5.0, 0.8), ("mayor", 0.0, 2.6), ("kit", -5.0, 0.8))):
    b.at(**{n: (x, y, 0)}).do(n, "face", 0, face="joy").do(n, "pose", 0.02, pose="both_arms_up", face="joy", keep=True).do(n, "jump", max(0.04, t - 0.1) + 0.06 * i, height=1.7)
lifted(b, "pizza_shop", 0, -12, [[0, 9], [t, -1.6], [b.end + 0.1, -1.6]], 1.1, name="pizza")
b.sign("#1", (0, -5.0, 13.6), t, size=1.1).fx("confetti", t, 0, 0, 8).fx("dust", t, -4, -8, 0.5).fx("dust", t, 4, -8, 0.5).sfx("thud", t, 1.0).sfx("ui_confirm", t, 0.8).shot(0, (0, -5, 0, 14, 8, 16.5), 0.62, 0, "ground", kick=t)

# 55
b = B("But I was still a condor.", "golf_club")
b.bird("kc", "condor:kid", at=[0, -2.0, 0], scale=1.35, hover=0.06, flap=0.6, pecks=[b.w(5)]).at(penny=(5.2, 0.6, 30)).do("penny", "face", 0, face="sad").do("penny", "look", b.w(3), turn=0, nod=-10).bird("td", "duck:teal", at=[-4.4, 0.8, -20], scale=0.7, hover=0.04)
b.sfx("ui_error", b.w(5), 0.7).shot(0, (0.4, -0.6, 0, 13.6, 5, 9.4), 0.55, 0)

# 56
b = nobody(B("And I was all out of mulligans.", "golf_club"))
t = b.w(6)
b.bird("kc", "condor:kid:cry", at=[0, -1.6, 0], scale=1.35, hover=0.06, flap=0.6)
b.sign("MULLIGANS: 1", (0, 0.8, 9.0), 0.0, b.w(4), 0.66).sign("MULLIGANS: 0", (0, 0.8, 9.0), b.w(4), size=0.66, color=RED).prop("mulligan", (-2.6, 2.6, 3), name="mulligan", scale=1.0, path=[[0, -2.4, 2.4, 0, 5.4, 0, 1.0], [0.3, -3.0, 2.6, 40, 3.8, 30, 1.0], [0.6, -2.2, 2.8, -20, 2.0, -20, 1.0], [0.9, -2.7, 3.0, 10, 0.3, -80, 1.0], [b.end + 0.1, -2.7, 3.0, 10, 0.25, -88, 1.0]])
b.sfx("ui_error", b.w(4), 0.8).shot(0, (-0.4, -0.4, 0, 8.6, 4, 10), 0.56, 0, punch=b.w(4))

# 57
b = B("Then my dad reached into his pocket.", "golf_club")
t = b.w(3)
b.bird("kc", "condor:kid", at=[-3.2, -1.6, -22], scale=1.3, hover=0.06, flap=0.6).at(pops=(3.0, 0.4, 14)).do("pops", "face", 0, face="happy").do("pops", "pose", t, pose={"rarm.swing": -14, "rarm.twist": 30, "rarm.raise": 16, "head.nod": 12}, face="sus", keep=True).do("pops", "hold", b.w(6), item="mulligan").do("pops", "face", b.w(6), face="love").fx("sparkle", b.w(6), 2.4, 2.6, 4.2)
b.sfx("cloth", t, 0.9).sfx("sparkle", b.w(6), 1.0).sfx("ding", b.w(6, 0.1), 0.9).shot(0, (-0.2, -0.4, 0, 12, 4, 9), 0.55, 0).shot(t - 0.03, (2.8, 0.8, 0.6, 5.6, 3, 5.6), 0.55, 6, punch=b.w(6))

# 58
b = B('"I was saving this," he said. "For you."', "golf_club")
t = b.w(6)
b.at(pops=(3.0, 0.4, 30)).do("pops", "face", 0, face="happy").do("pops", "hold", 0, item="mulligan").do("pops", "face", b.w(3), face="love").do("pops", "nod", t).bird("kc", "condor:kid:cry", at=[-3.4, -1.0, -28], scale=1.3, hover=0.08, flap=0.8, pecks=[t]).fx("sparkle", b.w(3), 2.2, 2.6, 4.4).sfx("sparkle", b.w(3), 0.8).shot(0, "pops", 0.55, 10).shot(t - 0.03, (-0.2, -0.2, 0, 12, 4, 9), 0.55, 0)

# 59
b = B("Poof!", "golf_club")
t = 0.06
b.at(chip=(-2.8, 0.2, -20), pops=(3.0, 0.4, 30)).do("chip", "unturkey", t, id="kc").do("chip", "face", t, face="shock").do("chip", "hop", t + 0.03).do("pops", "face", 0, face="joy").bird("kc", "condor:kid", at=[-2.8, -0.2, -28], scale=1.3)
for i in range(5):
    b.fx("dust", t, -4.4 + 0.8 * i, 1.2, 1 + 1.1 * (i % 3))
b.fx("confetti", t, -2.8, 1, 5).sfx("ui_pop", t, 1.0).sfx("sparkle", t, 1.0).shot(0, (0, 0, 0, 11, 4, 8.4), 0.54, 0, "ground", kick=t)

# 60
b = B("Two arms. No feathers.", "golf_club", (0, 1), not_shown={"feathers": "that is the point: they are gone"})
b.at(chip=(0, 0.4, 0)).do("chip", "pose", b.w(1, -0.1), pose={"arms.swing": [84, 84], "arms.twist": [-6, -6]}, face="shock", keep=True).do("chip", "face", 0, face="shock").do("chip", "pose", b.w(2), pose="both_arms_up", face="joy", keep=True).do("chip", "face", b.w(2), face="joy").do("chip", "jump", b.w(3), height=1.4).sfx("ui_confirm", b.w(2), 0.9).fx("confetti", b.w(3), 0, 1, 6).shot(0, "chip", 0.52, 8).shot(b.w(2, -0.03), (0, 0.4, 0, 6.4, 3, 8.4), 0.56, -4, "ground")

# 61
b = B("One big hug.", "golf_club", (0, 1))
b.at(pops=(1.5, 0.5, 90), chip=(-1.5, 0.5, -90)).do("pops", "face", 0, face="joy").do("chip", "face", 0, face="joy").do("pops", "hug", 0.1, to="chip").fx("sparkle", 0.15, 0, 1.4, 6).shot(0, (0, 0.5, 0, 7.4, 3, 6.8), 0.56, 0, punch=0.15)

# 62
b = B("So on Sunday, my dad and I played one more round.", "golf_tee")
b.at(chip=(5.0, 0.2, 90), pops=(8.4, -0.4, 90)).do("chip", "hold", 0, item="golf_club", arm="down").do("pops", "hold", 0, item="golf_putter", arm="down").do("chip", "walk", 0.0, to=[-1.8, 0.2]).do("pops", "walk", 0.0, to=[1.8, -0.2]).do("chip", "turn", b.w(7), yaw=-12).do("pops", "turn", b.w(7), yaw=12).do("chip", "face", 0, face="happy").do("pops", "face", 0, face="happy").do("chip", "face", b.w(8), face="joy").do("pops", "face", b.w(8), face="joy")
condor(b, ":nice", (-6.5, -20, 0), 1.7, z_keys=[[0, 9], [b.end, 10.5]], hover=0.4, flap=1.8).bird("td", "duck:teal", at=[-6.5, -17.0, 0], scale=0.8, z_keys=[[0, 18.4], [b.end, 19.9]], hover=0.4)
b.sign("SUNDAY", (0.4, -1.0, 7.4), b.w(2), b.w(7), 0.8).sfx("bird", b.w(4), 0.5).shot(0, (1.4, 0, 0, 11.6, 4, 8.4), 0.52, 0).shot(b.w(6), (-1.6, -4, 0, 12.5, 8, 16), 0.6, 0, "ground")

# 63
b = B("I closed my eyes and swung.", "golf_tee")
h = b.w(5, 0.04)
b.at(chip=(-2.0, -1.9, 0), pops=(4.4, -2.4, 15)).do("pops", "face", 0, face="happy").do("pops", "face", h + 0.05, face="shock").do("chip", "golf_swing", h).do("chip", "face", 0, face="happy").do("chip", "face", b.w(1), face="pain").prop("golf_tee_peg", (-2.0, 0.4, 0.03))
b.ball((0, h, (-2.0, 0.4, 0.3), (-2.0, 0.4, 0.3), 0), (h, h + 0.5, (-2.0, 0.4, 0.3), (9, 1, 8), 2), scale=1.4).shot(0, "chip", "close", 6).shot(b.w(3), (0.6, -1.4, 0, 10.6, 4, 7.4), 0.54, 0, "ground", kick=h)

# 64
b = B("The ball went backwards.", "golf_tee")
b.at(chip=(-3.0, -1.4, 0), pops=(3.4, -2.6, 0)).do("chip", "hold", 0, item="golf_club", arm="down").do("chip", "face", 0, face="pain").do("chip", "face", b.w(2), face="shock").do("chip", "turn", b.w(2), yaw=-35).do("pops", "face", 0, face="shock").do("pops", "look", 0.1, turn=20, nod=-14)
b.ball((0, b.end, (-1.6, 1.4, 2.4), (8.6, 1.0, 5.0), 3.6), scale=1.7).sfx("whoosh", 0.03, 0.9).shot(0, "prop:ball", 0.12, -10).shot(b.w(2, -0.05), (0.8, -0.6, 0, 12, 4, 9), 0.55, 0)

# 65
b = B("It hit the Mayor.", "golf_tee")
t = b.w(1, 0.06)
b.at(mayor=(0, 0.4, 0)).do("mayor", "pose", 0, pose="hips", face="smug", keep=True).do("mayor", "face", 0, face="smug").do("mayor", "face", t, face="dizzy").do("mayor", "fall_back", t + 0.06)
b.ball((0, t, (-5, 1.6, 7), (0, 1.3, 5.3), 0.6), (t, b.end + 0.2, (0, 1.3, 5.3), (5, 3, 9), 2), scale=1.7).fx("impact", t, 0, 1.5, 5.2).sfx("wood_knock", t, 1.0).sfx("thud", t + 0.4, 0.9).shot(0, (0, 0.4, 0, 7.4, 4, 7.6), 0.55, -8, kick=t)

# 66
b = B("Follow for Season 2.", "golf_green")
b.at(chip=(-5, 1.6, 0), penny=(-0.4, -0.2, 6), pops=(-9.6, -0.2, -6), mayor=(-12.6, -2.6, -8), teacher=(2.6, -2.6, 8))
for i, (n, f) in enumerate((("chip", "joy"), ("penny", "joy"), ("pops", "happy"), ("teacher", "happy"))):
    b.do(n, "face", 0, face=f).do(n, "pose", 0.05 + 0.05 * i, pose="both_arms_up" if i < 2 else "wave", face=f, keep=True)
b.do("chip", "jump", b.w(2), height=1.5).do("mayor", "face", 0, face="dizzy")
condor(b, ":nice", (-5, -14, 0), 2.1, hover=0.2, flap=1.4).bird("td", "duck:teal", at=[-5, -11.6, 0], scale=0.85, z_keys=[[0, 12.0], [b.end, 12.0]], hover=0.2)
b.bird("bm", "bogeyman:up", at=[4.2, -10.5, 8], scale=0.8, hover=0.05).bird("db", "doublebogey:up", at=[-14.4, -10.5, -8], scale=0.72, hover=0.05)
b.sign("FOLLOW!", (-5, -1.0, 8.6), 0.0, b.w(2), 0.95).sign("SEASON 2", (-5, -1.0, 8.6), b.w(2), size=0.95).fx("confetti", 0.1, -5, 0, 10).fx("confetti", b.w(2), -9, 0, 10).fx("confetti", b.w(2, 0.1), -1, 0, 10).sfx("ui_confirm", b.w(2), 0.9).sfx("quack", b.w(3), 0.8).shot(0, (-5, -5, 0, 15.5, 8, 17.5), 0.62, 0, amount=0.2)

for bt in plan_writer.beats:                              # a box must fit the tall frame's width too
    fr = {"prop:" + f["name"]: f["size"] for f in bt.get("frames", [])}
    for sh in bt["shots"]:
        if sh["on"] in fr and not isinstance(sh["size"], str):
            w, _d, h = fr[sh["on"]]
            sh["size"] = round(min(sh["size"], 0.56 * h / w), 3)

save({n: n for n in ("chip", "penny", "pops", "teacher", "dot", "gus", "kit", "max", "ben", "mia", "kai")} | dict(mayor="mulligan"), ["buddy", "jo"])
