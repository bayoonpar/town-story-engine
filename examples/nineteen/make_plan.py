"""Writes plan.json for "nineteen" (Golf Town, episode 3): python examples/nineteen/make_plan.py bounce/clips/nineteen"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from plan_writer import B, open_clip, rise, save  # noqa: E402

open_clip(sys.argv[1])
TB, HUB = "triplebogey", (-9, -10.5, 10.0)
CUP, CUP19 = (4, -1), (-5.5, 1.5)
CUPBOX, CUP19BOX = (4.0, -1.0, 0.0, 2.6, 2.6, 1.7), (-5.5, 1.5, 0.0, 2.6, 2.6, 1.7)
MUM = (0.5, -11.0)


def drop(t, start, cup=CUP, bounce=(1.4, 0.6)):
    b = (cup[0] + bounce[0], cup[1] + bounce[1], 0.04)
    return ((0, max(0.02, t - 0.5), start, start, 0), (max(0.02, t - 0.5), t - 0.1, start, b, 1.5),
            (t - 0.1, t + 0.08, b, (*cup, 0.05), 0.4), (t + 0.08, t + 0.24, (*cup, 0.05), (*cup, -1.6), 0))


def mill(b, speed=110, a0=20, hit=None):
    """The turning sails; hit = the moment they whack a ball (a sudden fast turn)."""
    p = [[0, *HUB[:2], 90, HUB[2], a0]]
    if hit is not None:
        a1 = a0 + speed * max(0.05, hit - 0.12)
        p += [[round(hit - 0.12, 3), *HUB[:2], 90, HUB[2], a1], [round(hit + 0.12, 3), *HUB[:2], 90, HUB[2], a1 + 120], [b.end + 0.1, *HUB[:2], 90, HUB[2], a1 + 120 + 300 * (b.end - hit)]]
    else:
        p.append([b.end + 0.1, *HUB[:2], 90, HUB[2], a0 + speed * b.end])
    return b.prop("windmill_sails", HUB, name="sails", path=p)


def nobody(b):
    return b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)


def nest(b, egg=None, show=0.0, hide=None):
    b.prop("big_nest", (0, -2.2, 0), name="nest")
    return b


# 0 ------------------------------------------------------------------ hook
b = B("In this town, if you make an albatross, you turn into one. Forever.", "golf_green")
for n, x, t, c in (("earl", -6, 0.25, "#ff8c2b"), ("dot", -9.8, 0.42, "#5ccf3a"), ("gus", -2.2, 0.6, "#3b82f6")):
    b.at(**{n: (x, 1.2 if n == "earl" else -2.0, 0)}).do(n, "pose", 0, pose="both_arms_up", face="joy", keep=True).do(n, "turkey", t, id="a_" + n)
    b.bird("a_" + n, "albatross:" + c, scale=1.05, scale_keys=[[t, 0.45], [t + 0.3, 1.0]], z_keys=[[t, 0], [t + 0.2, 0], [t + 0.7, 2.6 if n == "earl" else 1.0], [b.w(8), 0.4], [b.end, 0.2]], hover=0.15)
    b.fx("sparkle", t, x, 1.0, 3).sfx("whoosh", t, 0.6)
tb = b.w(7, 0.15)
b.ball(*drop(tb, (9.2, 2, 5)))
b.shot(0, (-6, -0.6, 0.2, 12.6, 4, 8.6), 0.48, 0, "ground", kick=0.25).shot(tb - 0.4, CUPBOX, 0.4, 20, "high", punch=tb + 0.1)
b.shot(b.w(8), (-6, -0.6, 0, 13, 4, 6.4), 0.42, 0, "ground").shot(b.w(12), (-6, 1.3, 1.9, 3.4, 3, 3.6), 0.52, 8, "chest").sfx("ui_drop", tb + 0.1).sfx("bird", b.w(8), 0.8)

# 1
b = B("My best friend Penny made one to save me.", "golf_tee4")
t = b.w(7)
b.at(penny=(0, -1.2, 0)).do("penny", "golf_swing", b.w(4, 0.05), face="pain").do("penny", "turkey", t, id="p")
b.ball((0, b.w(4, 0.05), (0, 1.1, 0.04), (0, 1.1, 0.04), 0), (b.w(4, 0.05), b.w(4, 0.6), (0, 1.1, 0.04), (-22, 3, 12), 2))
b.bird("p", "albatross", scale=1.05, scale_keys=[[t, 0.45], [t + 0.3, 1.0]], hover=0.12).fx("sparkle", t, 0, -0.6, 3).sfx("whoosh", t, 0.8)
b.sign("PENNY", (0, -1.4, 7.7), 0.05, b.w(4), 0.8).shot(0, (0, -0.8, 0, 7.4, 3, 8.4), 0.62, 6, kick=b.w(4, 0.05)).shot(b.w(6), (0, -0.8, 0, 9.6, 3, 6.6), 0.56, -8, "ground")

# 2
b = nest(B("Now she sleeps on my roof.", "chip_roof"))
b.bird("p", "albatross", at=[0, -2.0, 0], scale=1.0, hover=0.03, z_keys=[[0, 0.1], [b.end, 0.1]])
b.sign("Z z z", (-0.9, -2.0, 6.4), b.w(2), size=0.5).shot(0, (0.8, -2.2, -0.6, 10.5, 4, 8.2), 0.6, 10)

# 3
b = nest(B("She ate my homework.", "chip_roof"))
t = b.w(3, 0.05)
b.at(chip=(2.9, 0.6, 40)).do("chip", "face", 0, face="shock").do("chip", "shock", t + 0.08)
b.bird("p", "albatross", at=[-1.8, 0.4, -50], scale=0.95, pecks=[max(0.05, t - 0.12)], hover=0.04)
b.prop("homework", (0.8, 1.2, 2.7), scale=1.3, path=[[0, 1.0, 1.8, 0, 2.3, 70, 1.4], [t, 0.8, 1.8, 0, 2.2, 70, 1.4], [t + 0.16, -0.3, 1.6, 40, 1.9, 60, 0.1], [b.end, -0.6, 1.1, 40, -3, 60, 0.05]])
b.shot(0, (0.5, 0.5, 0, 8.6, 3, 6.0), 0.56, 0).sfx("ui_pop", t + 0.1, 0.9)

# 4
b = B("She ate my sandwich.", "cafeteria", (0, 1))
t = b.w(3, 0.08)
b.at(chip=(3.2, -0.6, 35)).do("chip", "face", 0, face="shock").do("chip", "pose", t + 0.1, pose="hands_on_head", face="scream", keep=True)
b.bird("p", "albatross", at=[-1.6, 0.2, -50], scale=0.95, pecks=[max(0.05, t - 0.12)], hover=0.04)
b.prop("sandwich", (0.8, 1.4, 2.4), scale=1.2, path=[[0, 1.2, 1.9, 0, 2.2, 20, 1.2], [t, 1.0, 1.9, 20, 2.1, 20, 1.2], [t + 0.16, -0.2, 1.6, 60, 1.9, 20, 0.1], [b.end, -0.5, 1.1, 60, -3, 0, 0.05]])
b.shot(0, (0.6, 0.2, 0, 8.4, 3, 6.0), 0.56, -6).sfx("ui_pop", t + 0.1, 0.9)

# 5
b = B("She ate the Mayor's hat.", "golf_club", (1, 1))
t = b.w(4)
b.at(mayor=(2.7, 0, 25)).do("mayor", "face", 0, face="smug").do("mayor", "shock", t + 0.12)
b.bird("p", "albatross", at=[-2.0, 0.4, -45], scale=1.25, pecks=[max(0.05, t - 0.1)], hover=0.04)
b.prop("mayor_hat", (2.7, 0, 5.1), scale=1.0, path=[[0, 2.7, 0, 0, 5.05, 0, 1.0], [t, 2.7, 0, 0, 5.05, 0, 1.0], [t + 0.2, -0.4, 1.1, 90, 4.1, 60, 0.15], [b.end, -0.4, 1.1, 90, -3, 60, 0.05]])
b.shot(0, (0.4, 0.2, 0, 8.8, 3, 7.0), 0.58, 0).sfx("whoosh", t, 0.6).sfx("ui_pop", t + 0.18, 0.9)

# 6
b = B("And there's only one cure.", "golf_club", (1, 1))
b.at(chip=(1.8, 0.4, 10)).do("chip", "face", 0, face="sad").do("chip", "point", b.w(3), xy=[1.0, 8]).do("chip", "face", b.w(3), face="smug")
b.bird("p", "albatross", at=[-3.0, -0.6, -25], scale=0.9, hover=0.05, pecks=[b.w(4)]).shot(0, (-0.4, 0, 0, 9.4, 3, 6.0), 0.52, 0).shot(b.w(3), "chip", "close", 8)

# 7
b = B("A hole in one turns every bird back.", "golf_green", (1, 0))
t1 = b.w(3, 0.1)
b.at(fogg=(-2.8, 1.0, 0), kit=(-8.2, 1.0, 0)).ball(*drop(t1, (12, 3, 6))).fx("confetti", t1 + 0.2, 4, -1, 1.5).sfx("ui_drop", t1 + 0.1).sfx("sparkle", t1 + 0.2, 0.7)
for k, (n, st) in enumerate((("fogg", "bird:#8c94a3:#3b82f6"), ("kit", "bird:#2dd4bf:#ffffff"))):
    t = b.w(6) + 0.1 * k
    b.bird(n, st, at=[-2.8 - 5.4 * k, 1.0, 0], hover=0.2, show=round(b.w(4), 3)).do(n, "unturkey", t, id=n).do(n, "pose", t + 0.05, pose="both_arms_up", face="joy", keep=True)
b.shot(0, CUPBOX, 0.36, 25, "high", punch=t1 + 0.1).shot(b.w(4, 0.05), (-5.5, 1.0, 0, 10, 3, 6.6), 0.5, 0)

# 8
b = B("But whoever hits it becomes a bird, too.", "golf_green", (0, 1))
t = b.w(6)
b.at(gus=(-5, 0, 0), wren=(-9.8, -2.4, -20)).do("gus", "golf_swing", b.w(2, 0.05), face="angry", until=t).do("gus", "turkey", t, id="g").do("wren", "face", 0, face="happy").do("wren", "shock", t + 0.1)
b.ball((0, b.w(2, 0.05), (-5, 2.3, 0.04), (-5, 2.3, 0.04), 0), (b.w(2, 0.05), b.w(2, 0.6), (-5, 2.3, 0.04), (-26, 5, 12), 2))
b.bird("g", "bird:#ff5a5a:#1e3a8a", scale=1.2, scale_keys=[[t, 0.45], [t + 0.3, 1.0]], hover=0.12).fx("sparkle", t, -5, 0.6, 3).sfx("whoosh", t, 0.8).sfx("bird", t + 0.2, 0.7)
b.shot(0, "gus", 0.44, 10, kick=b.w(2, 0.05)).shot(b.w(4, 0.1), (-6.8, -0.8, 0, 11.6, 3, 6.8), 0.48, 0, "ground")

# 9
b = B("Only par is safe.", "golf_green", (0, 1))
b.at(max=(-4.0, 0.0, 10)).do("max", "golf_swing", b.w(1, 0.1), putt=True, face="grin")
b.ball((0, b.w(1, 0.1), (-4.4, 2.2, 0.04), (-4.4, 2.2, 0.04), 0), (b.w(1, 0.1), b.end, (-4.4, 2.2, 0.04), (-11, 2.6, 0.04), 0))
b.sign("PAR = SAFE", (-4.4, 0.2, 7.6), b.w(2), size=0.72, color="#22c55e").sfx("ding", b.w(3), 0.8).shot(0, (-4.6, 0.8, 0, 7.6, 3, 8.2), 0.62, 6)

# 10
b = B("I saved my dad. Penny saved me. So who saves Penny?", "golf_club", (1, 1))
b.at(chip=(0.6, 0.2, 0), pops=(5.4, -0.3, 20)).do("chip", "face", 0, face="happy").do("pops", "pose", 0.05, pose="both_arms_up", face="joy", keep=True)
b.do("chip", "point", b.w(2), xy=[4.6, 0]).do("chip", "turn", b.w(4), yaw=40).do("chip", "face", b.w(7), face="sad")
b.bird("p", "albatross", at=[-4.4, -1.4, -35], scale=1.0, hover=0.08, pecks=[b.w(5), b.w(9)])
b.shot(0, (3.0, 0.1, 0, 9.0, 3, 6.2), 0.55, 0).shot(b.w(4), (-2.0, -0.4, 0, 9.4, 3, 6.0), 0.52, 0).shot(b.w(7), "chip", "close", 22).shot(b.w(9), (-4.4, -1.1, 1.6, 3.6, 3, 3.7), 0.52, -20)

# 11
b = B("Then the ground shook.", "golf_green", (0, 1))
b.at(kit=(-5.2, -1.0, 15), dot=(-0.6, -1.6, -10)).do("kit", "shock", b.w(2)).do("dot", "shock", b.w(2, 0.06)).do("kit", "face", b.w(2), face="scream").do("dot", "face", b.w(2, 0.06), face="scream")
for k, (x, y) in enumerate(((-8, 0), (-3, 1.6), (2, 0))):
    b.fx("dust", b.w(2) + 0.12 * k, x, y, 0)
b.sfx("thud", 0.05, 0.8).sfx("thud", b.w(2), 1.0).sfx("thud", b.w(3), 1.0).shot(0, (-3, -1.2, 0, 9.6, 3, 6.4), 0.55, 4, kick=b.w(2)).shot(b.w(3), "kit", "close", 10, kick=b.w(3))

# 12
b = nobody(B("Remember the Bogeyman and the Double Bogey?", "golf_green"))
b.bird("bm", "bogeyman:up:mad", at=[-2.4, -13, 0], scale=1.25, hide=round(b.w(5), 3), z_keys=[[0, 1.4], [0.15, 0]], pecks=[b.w(2, 0.2)])
b.bird("db", "doublebogey:up:mad", at=[-8.5, -13.5, 0], scale=1.3, show=round(b.w(3), 3), z_keys=[[b.w(3), -11], [b.w(5), 0]], pecks=[b.w(5, 0.15)])
b.shot(0, (-2.4, -13, 0, 9, 5, 11), 0.62, 6, "ground", kick=0.15).shot(b.w(4), (-8.5, -13.5, 0, 12.5, 5, 13), 0.64, -4, "ground", kick=b.w(5)).sfx("thud", 0.15, 0.8).sfx("thud", b.w(5), 0.9).fx("dust", b.w(4), -11, -11, 0).fx("dust", b.w(4, 0.1), -5, -11, 0)

# 13
b = nobody(B("Well, their mom found out.", "golf_green"))
b.prop("sand_pile", (-4.9, -10.6, 0), scale=0.95, name="s1").prop("sand_pile", (-9.1, -10.6, 0), scale=0.95, name="s2")
b.bird("tb", TB + ":down:mad:nobag", at=[-7, -19.0, 0], scale=1.55, z_keys=[[b.w(1), -17], [b.end - 0.1, 0]])
b.shot(0, (-7, -10.6, 0, 9.4, 4, 3.4), 0.4, 6).shot(b.w(2, 0.05), (-7, -16.5, 0, 14.5, 8, 17), 0.64, 0, "ground")
b.sfx("rise", 0.1, 0.8).sfx("thud", b.w(3), 1.0).fx("dust", b.w(2), -11, -15.5, 0).fx("dust", b.w(3), -3, -15.5, 0)

# 14
b = nobody(B("The Triple Bogey. Three heads. Six fists. One giant handbag.", "golf_green"))
P = [-7, -14.0, 0]
b.bird("t1", TB + ":down:mad", at=P, scale=1.45, z_keys=[[0, 1.6], [0.16, 0]], hide=round(b.w(5), 3)).bird("t2", TB + ":up:mad:nobag", at=P, scale=1.45, show=round(b.w(5), 3), hide=round(b.w(7), 3), z_keys=[[b.w(5), 0.8], [b.w(5, 0.15), 0]])
b.bird("t3", TB + ":down:mad", at=P, scale=1.45, show=round(b.w(7), 3), pecks=[b.w(9)])
b.sign("TRIPLE BOGEY", (-7, -12.6, 16.6), b.w(1), b.w(3), 1.1, "#ff5fa8").fx("dust", 0.16, -11, -11.5, 0).fx("dust", 0.18, -3, -11.5, 0).sfx("thud", 0.16, 1.0).sfx("thud", b.w(5, 0.15), 0.8)
b.shot(0, (-7, -14, 0, 15.5, 5, 18), 0.7, 0, "ground", kick=0.16).shot(b.w(3), (-7, -13.4, 8.2, 13, 4, 6.4), 0.42, 6).shot(b.w(5), (-7, -13.4, 0, 21, 5, 15), 0.52, -4, "ground", kick=b.w(5, 0.15))
b.shot(b.w(7), (0.4, -13, 1.0, 12, 5, 11), 0.55, 8, punch=b.w(9))

# 15
HX = 2.75 * 1.4
b = nobody(B('"You turned my boys into sand," said the first head.', "golf_green"))
b.prop("sand_pile", (-3.4, -9.0, 0), scale=0.9, name="s1").prop("sand_pile", (-9.8, -9.0, 0), scale=0.9, name="s2")
b.bird("tb", TB + ":down:mad:first", at=[-7, -14, 0], scale=1.4, hover=0.12).sfx("thud", 0.05, 0.5)
b.shot(0, (-7 + HX, -13.4, 8.0, 4.8, 4, 5.4), 0.5, 8).shot(b.w(3), (-7, -12, 0, 14.5, 7, 16), 0.62, 0, "ground").shot(b.w(6), (-7 + HX, -13.4, 8.0, 4.8, 4, 5.4), 0.5, -4)

# 16
b = B('"So I\'m taking your bird," said the second.', "golf_green")
b.at(chip=(-4.0, -4.0, 10)).do("chip", "face", 0, face="terror")
b.bird("tb", TB + ":reach:mad:second:nobag", at=[-7, -14, 0], scale=1.4, hover=0.12).bird("p", "albatross", at=[-7.6, -4.4, 10], scale=0.95, hover=0.08, pecks=[b.w(3)])
b.shot(0, (-7, -13.2, 8.8, 4.8, 4, 5.6), 0.5, 0).shot(b.w(4), (-6.0, -4.2, 0, 9.0, 3, 6.6), 0.5, 0, "ground")

# 17
b = nobody(B("The third head just burped.", "golf_green"))
t = b.w(4)
b.bird("t1", TB + ":down", at=[-7, -14, 0], scale=1.4, hide=round(t, 3), hover=0.1).bird("t2", TB + ":down:third", at=[-7, -14, 0], scale=1.4, show=round(t, 3), hover=0.3)
b.fx("dust", t + 0.03, -7 - HX, -11.2, 9.0).fx("dust", t + 0.14, -7 - HX, -10.2, 8.6).sfx("boing", t, 1.0).sfx("ui_error", t + 0.1, 0.5)
b.shot(0, (-7 - HX, -13.4, 7.8, 5.2, 4, 5.8), 0.5, -6, kick=t)

# 18
b = B("She stuffed Penny in her handbag", "golf_green")
t = b.w(5)
b.at(chip=(-1.2, -5.0, 20)).do("chip", "pose", 0.1, pose="both_arms_up", face="scream", keep=True)
b.bird("tb", TB + ":reach:mad:nobag", at=[-7, -14.5, 0], scale=1.4, hover=0.1)
b.prop("handbag_open", (-6.6, -6.2, 0), scale=1.35, name="bag1", hide=round(t, 3)).prop("handbag", (-6.6, -6.2, 0), scale=1.35, name="bag2", show=round(t, 3), path=[[0, -6.6, -6.2, 0, 0, 0, 1.35], [t, -6.6, -6.2, 0, 0, 0, 1.5], [t + 0.15, -6.6, -6.2, 0, 0, 0, 1.3], [b.end, -6.6, -6.2, 0, 0.1, 0, 1.35]])
b.bird("p", "albatross", at=[-6.6, -6.2, 0], scale=0.85, hide=round(t, 3), hover=0.1, z_keys=[[0, 6.0], [b.w(1), 6.0], [t, 0.6]])
b.shot(0, (-5.4, -6, 0, 9.4, 4, 9.6), 0.6, 0, "chest", kick=t).sfx("whoosh", b.w(1), 0.7).sfx("thud", t, 0.7)

# 18b
b = mill(nobody(B("and stomped off to hole nineteen.", "golf_19")))
b.bird("tb", TB + ":down:mad", at=[13, -1.6, 90], scale=1.1, walk=[[0.0, 1.0, -1.6]], speed=9)
for k in range(4):
    b.sfx("thud", 0.12 + 0.3 * k, 0.8).fx("dust", 0.12 + 0.3 * k, 12 - 2.8 * k, 0, 0)
b.shot(0, (6.2, -2.4, 0, 18, 5, 14), 0.54, 6, "ground")

# 19
b = mill(nobody(B("Nobody plays hole nineteen.", "golf_19")))
b.shot(0, (-5.5, -10, 0, 16, 8, 16), 0.6, 4, "chest").shot(b.w(2), (8, -7.6, 1.2, 7, 1.5, 5.4), "group", -8)

# 20
b = B("It has a giant windmill, and it hits back.", "golf_19")
t = b.w(7)
mill(nobody(b), 130, 10, t)
b.ball((0, t - 0.45, (3, 1, 9), (3, 1, 9), 0), (t - 0.45, t, (3, 1, 9), (-7.0, -9.7, 5.0), 1), (t, t + 0.42, (-7.0, -9.7, 5.0), (-3.2, 13, 9.0), 0), scale=1.7)
b.shot(0, (-9, -13, 0, 13, 6, 17), 0.72, 6, "ground").shot(b.w(4), (-9, -12, 3.0, 10, 5, 11), 0.62, -6, kick=t).sfx("wood_knock", t, 1.0).sfx("punch", t, 0.9).fx("impact", t, -7, -9.4, 5.4)

for who, line, sc, face in (("pops", "My dad tried. Whack.", 8, "smug"), ("teacher", "My teacher tried. Whack.", -8, "worried")):   # 21, 22
    b = B(line, "golf_19")
    ts = b.w(3, 0.05)
    hit = max(0.32, ts - 0.42)
    mill(b, 130, 40 if who == "pops" else 5, ts)
    b.at(**{who: (2.6, -3.0, 0)}).do(who, "golf_swing", hit, face=face)
    b.ball((0, hit, (2.6, -0.7, 0.34), (2.6, -0.7, 0.34), 0), (hit, ts, (2.6, -0.7, 0.34), (-7.0, -9.7, 5.0), 3.0), (ts, ts + 0.4, (-7.0, -9.7, 5.0), ((-3.0 if who == "pops" else -13), 13, 9.0), 0), scale=1.7)
    b.fx("impact", ts, -7, -9.4, 5.4).sfx("wood_knock", ts, 1.0).sfx("punch", ts, 0.9)
    b.shot(0, who, 0.45, sc, kick=hit).shot(ts - 0.16, (-9, -12, 2.0, 11, 5, 12), 0.62, -sc, kick=ts)

# 23
b = mill(B("One ball left.", "golf_19"))
b.at(chip=(4.4, -2.0, 25)).do("chip", "face", 0, face="sad").do("chip", "look", 0.1, turn=10, nod=16)
b.prop("golf_tee_peg", (1.4, -0.4, 0.05)).prop("golf_ball", (1.4, -0.4, 0.72), name="ball").shot(0, (1.4, -0.4, 0, 2.6, 2, 2.2), 0.4, 6).shot(b.w(1, 0.1), (3.0, -1.2, 0, 7.2, 3, 5.8), 0.54, 0)

# 24
b = mill(B("Then I saw the old sign.", "golf_19"))
b.at(chip=(3.4, -4.4, 10)).do("chip", "face", 0, face="sus").do("chip", "turn", b.w(2), yaw=-60).do("chip", "face", b.w(4), face="shock")
b.shot(0, (6.4, -6.2, 0, 11.6, 4, 7.4), 0.56, 4)

# 25
b = nobody(B("Hole nineteen. Par one.", "golf_19"))
b.shot(0, (8, -7.6, 4.0, 7, 1.5, 2.8), 0.36, 6).shot(b.w(2), (8, -7.6, 2.7, 6.4, 1.5, 2.6), 0.36, -6, punch=b.w(3)).sfx("ding", b.w(3), 0.6)

# 26
b = mill(B("And that's when I realized.", "golf_19"))
b.at(chip=(1.0, -1.0, 0)).do("chip", "face", 0, face="sus").do("chip", "face", b.w(4), face="grin").do("chip", "hop", b.w(4)).do("chip", "face", b.w(4, 0.04), face="grin")
b.sfx("ding", b.w(4), 0.9).fx("sparkle", b.w(4), 1.0, -0.6, 6.4).shot(0, "chip", "close", 8, punch=b.w(4))

# 27
b = (B("A hole in one on a par one isn't a birdie. It isn't an eagle. It's just par.", "golf_green"))
t1 = b.w(3, 0.1)
b.ball(*drop(t1, (12, 3, 6)))
b.bird("bi", "bird:#ffd23f:#1f8a4c", at=[-5, 1.0, 0], scale=1.1, show=round(b.w(8), 3), hide=round(b.w(11, 0.05), 3), hover=0.15)
b.bird("ea", "eagle", at=[-5, 1.0, 0], scale=1.1, show=round(b.w(11, 0.05), 3), hide=round(b.w(15), 3), hover=0.15)
b.sign("NOPE", (-5, 1.2, 7.8), b.w(10), b.w(11, 0.05), 0.8, "#ef4444").sign("NOPE", (-5, 1.2, 7.8), b.w(14), b.w(15), 0.8, "#ef4444").sfx("ui_error", b.w(10), 0.7).sfx("ui_error", b.w(14), 0.7)
b.at(chip=(-5, 1.0, 0)).do("chip", "hide", 0).do("chip", "show", b.w(15)).do("chip", "pose", b.w(15, 0.04), pose="both_arms_up", face="joy", keep=True).sign("PAR = SAFE", (-5, 1.2, 7.8), b.w(16), size=0.75, color="#22c55e").sfx("ding", b.w(17), 0.8)
b.shot(0, CUPBOX, 0.38, 20, "high", punch=t1 + 0.1).shot(b.w(8), (-5, 1.0, 0, 8.4, 3, 8.6), 0.6, 4, "ground").shot(b.w(11, 0.05), (-5, 1.0, 0, 8.4, 3, 8.6), 0.6, -8, "ground").shot(b.w(15), (-5, 1.0, 0.6, 7.6, 3, 8.0), 0.6, 0).sfx("ui_drop", t1 + 0.1)

# 28
b = mill(B("Only one problem.", "golf_19"))
b.at(chip=(1.0, -1.0, 0)).do("chip", "face", 0, face="grin").do("chip", "face", b.w(2), face="worried").shot(0, "chip", 0.62, -8, punch=b.w(2))

# 29
b = B("I'm the worst golfer in town.", "golf_tee")
b.at(chip=(0, -1.0, 0)).do("chip", "golf_swing", b.w(2, 0.1), miss=True, face="pain").do("chip", "fall", b.w(4), face="dizzy")
b.prop("golf_tee_peg", (0, 1.3, 0.03)).prop("golf_ball", (0, 1.3, 0.68), name="ball").shot(0, "chip", 0.44, 10, kick=b.w(4)).sfx("thud", b.w(4, 0.2), 0.8)

# 30
b = B("My shots always go backwards.", "golf_tee")
h, t = b.w(1, 0.1), b.w(4, 0.1)
b.at(chip=(-1.8, -0.6, 0), mayor=(4.4, -2.0, 10)).do("chip", "golf_swing", h, face="pain").do("mayor", "face", 0, face="smug").do("mayor", "shock", t).do("mayor", "face", t, face="dizzy")
b.ball((0, h, (-1.8, 1.7, 0.04), (-1.8, 1.7, 0.04), 0), (h, t, (-1.8, 1.7, 0.04), (4.3, -0.9, 4.3), 2.2), (t, t + 0.4, (4.3, -0.9, 4.3), (11, 3, 7), 1.5), scale=1.4)
b.fx("impact", t, 4.3, -0.7, 4.6).sfx("wood_knock", t, 1.0).shot(0, (1.3, -0.6, 0, 11.6, 3, 7.0), 0.47, 0, kick=t)

# 31
b = mill(B("So I turned around.", "golf_19"))
t = b.w(2)
b.at(chip=(1.6, -2.0, 60)).do("chip", "hold", 0, item="golf_club", arm="down").do("chip", "face", 0, face="determined").do("chip", "turn", t, yaw=-50).do("chip", "face", t + 0.1, face="smug")
b.prop("golf_tee_peg", (3.36, -0.52, 0.05)).prop("golf_ball", (3.36, -0.52, 0.72), name="ball").shot(0, (-2.8, -5, 0, 16, 6, 12), 0.48, 6).sfx("whoosh", t, 0.7)

# 32
b = nobody(B("The Triple Bogey swung her handbag.", "golf_19"))
t = b.w(3, 0.1)
b.bird("t1", TB + ":swing:mad", at=[MUM[0], MUM[1], 0], scale=1.15, hide=round(t, 3), z_keys=[[0, 0.9], [0.14, 0]], hover=0.1).bird("t2", TB + ":swung:mad", at=[MUM[0], MUM[1], 0], scale=1.15, show=round(t, 3), pecks=[t], hover=0.1)
b.sfx("thud", 0.14, 0.9).sfx("whoosh", t, 1.0).sfx("whoosh", t + 0.12, 0.8).fx("dust", 0.14, 0, -8.8, 0).shot(0, (MUM[0], -10.5, 0, 13.5, 5, 15), 0.66, 4, "ground", kick=0.14).shot(t - 0.02, (2.6, -8.6, 0, 11, 7, 11), 0.62, -8, "ground", kick=t + 0.05)

# 33
b = B("I closed my eyes and swung my club.", "golf_19")
h = b.w(5, 0.1)
b.at(chip=(1.6, -2.0, -40)).do("chip", "golf_swing", h).do("chip", "face", 0, face="terror").do("chip", "face", b.w(1), face="pain")
BALL0 = (1.6 + 1.48, -2.0 + 1.76, 0.3)
mill(b).prop("golf_tee_peg", (BALL0[0], BALL0[1], 0.05))
b.ball((0, h, BALL0, BALL0, 0), (h, h + 0.5, BALL0, (-1.5, -4, 11), 1), scale=1.4)
b.shot(0, "chip", "close", -26).shot(b.w(4), "chip", 0.44, -14, "ground", kick=h)

# 34
b = mill(B("The ball flew backwards.", "golf_19"))
b.at(chip=(3.6, -1.6, -35)).do("chip", "hold", 0, item="golf_club", arm="down").do("chip", "face", 0, face="pain").do("chip", "face", b.w(2), face="shock").do("chip", "turn", b.w(3), yaw=45)
b.ball((0, b.end, (5.4, 0.4, 3.0), (-8.4, -9.6, 4.2), 5.0), scale=1.7)
b.shot(0, "prop:ball", 0.12, 10).shot(b.w(2), (-2.4, -4.6, 0, 14, 6, 13), 0.62, 6, "ground").sfx("whoosh", 0.05, 0.9)

# 35
b = B("Right through the windmill.", "golf_19")
nobody(b)
ti = b.w(2, 0.05)
mill(b, 160, 50)
to = min(b.end - 0.2, ti + 0.28)
b.ball((0, ti, (-5.5, -4.0, 5.0), (-9, -10.8, 0.8), 0.6), (ti, ti + 0.1, (-9, -10.8, 0.8), (-9, -14, 0.8), 0), (ti + 0.1, to, (-9, -15, 9), (-9, -15, 13), 0), (to, b.end + 0.1, (-9, -15, 13), (-7.4, -13.5, 19), 0), scale=1.7)
b.fx("dust", ti, -9, -10, 0.6).fx("dust", to + 0.05, -9, -14.5, 15.5).sfx("ui_pop", to + 0.05, 1.0).sfx("wood_knock", ti, 0.7).shot(0, (-9, -13, 0, 14, 6, 20), 0.6, 4, "ground")

# 36
b = nobody(B("It bounced off one head. Two heads. Three heads.", "golf_19"))
s = 1.15
H = [(MUM[0] + 2.75 * s, -10.6, 10.9), (MUM[0], -10.2, 12.1), (MUM[0] - 2.75 * s, -10.6, 10.9)]
t = [b.w(3, 0.02), b.w(5, 0.02), b.w(7, 0.02)]
b.bird("tb", TB + ":up:mad:nobag", at=[MUM[0], MUM[1], 0], scale=s, pecks=t, hide=round(t[2] + 0.02, 3)).bird("tb2", TB + ":down:nobag", at=[MUM[0], MUM[1], 0], scale=s, show=round(t[2] + 0.02, 3), hover=0.4)
b.ball((0, t[0], (-6.5, -12, 17), H[0], 2.5), (t[0], t[1], H[0], H[1], 2.6), (t[1], t[2], H[1], H[2], 2.6), (t[2], b.end + 0.05, H[2], (-4.4, -4, 8), 1.5), scale=1.7)
for k in range(3):
    b.fx("impact", t[k], H[k][0], H[k][1] + 0.6, H[k][2]).sfx("boing", t[k], 0.9).sfx("wood_knock", t[k], 0.8)
b.shot(0, (MUM[0], -10.6, 5.0, 13.5, 4, 11), 0.6, 0, kick=t[0]).shot(t[1] - 0.2, (MUM[0], -10.4, 7.2, 7.4, 4, 8.0), 0.55, 6, kick=t[1]).shot(t[2] - 0.2, (MUM[0] - 3.0, -10.6, 6.6, 6.4, 4, 7.6), 0.55, -8, kick=t[2])

# 37
b = B("And plop. Hole in one!", "golf_19")
t = b.w(1, 0.08)
mill(b)
b.prop("golf_flag", (*CUP19, 0.03))
b.at(chip=(2.4, -1.4, 0)).do("chip", "jump", b.w(2, 0.1), height=2.2).do("chip", "pose", b.w(2), pose="both_arms_up", face="joy", keep=True)
b.ball(*drop(t, (-3.2, -6, 6), CUP19, (0.6, -0.9))).fx("confetti", b.w(2), 2.4, -1, 5).fx("confetti", b.w(4), 2.4, -1, 6).sfx("ui_drop", t + 0.1, 1.0).sfx("ui_confirm", b.w(2, 0.05), 0.9)
b.sign("HOLE IN ONE!", (2.4, -1.6, 9.4), b.w(2), size=0.7).shot(0, CUP19BOX, 0.38, 14, "high", punch=t + 0.1).shot(b.w(2), (2.4, -1.4, 0, 8.6, 3, 10), 0.64, 0, "ground")

# 38
b = mill(B("I checked my arms. No feathers.", "golf_19", not_shown={"feathers": "he has none: he looks at his plain arms"}))
b.at(chip=(1.0, -1.0, 0)).do("chip", "pose", 0.05, pose={"arms.raise": [80, 80]}, face="worried", keep=True).do("chip", "look", b.w(1), turn=30, nod=8).do("chip", "look", b.w(3), turn=-30, nod=8)
b.do("chip", "hop", b.w(5)).do("chip", "face", b.w(5, 0.04), face="joy").sfx("ding", b.w(5), 0.7).shot(0, "chip", 0.46, 0).shot(b.w(4), "chip", "close", 8)

# 39
b = B("The handbag popped open, and out fell Penny.", "golf_19", not_shown={"fell": "she drops out of the bag as a bird and lands sitting, facing us"})
t, u = b.w(2), b.w(6)
b.at(penny=(-0.6, 0.8, 0)).do("penny", "unturkey", u, id="p").do("penny", "sit", u + 0.02, on="floor").do("penny", "face", u + 0.1, face="dizzy").do("penny", "wave", b.w(7, 0.12), face="joy")
b.prop("handbag", (0.6, -2.6, 0), scale=1.45, name="b1", hide=round(t, 3), path=[[0, 0.6, -2.6, 0, 0, 0, 1.45], [t - 0.12, 0.6, -2.6, 0, 0, 0, 1.3], [t, 0.6, -2.6, 0, 0, 0, 1.6]]).prop("handbag_open", (0.6, -2.6, 0), scale=1.45, name="b2", show=round(t, 3))
b.bird("p", "albatross", at=[-0.6, 0.8, 0], scale=0.95, show=round(t, 3), z_keys=[[t, 3.0], [t + 0.35, 5.6], [u, 0.8]], hover=0.05)
b.fx("confetti", t, 0.6, -2, 5).fx("dust", u, -0.6, 1.4, 1).fx("sparkle", u, -0.6, 1.4, 3).sfx("ui_pop", t, 1.0).sfx("whoosh", t, 0.7).sfx("thud", u + 0.3, 0.8)
b.shot(0, (0.2, -1.4, 0, 9.0, 4, 10.4), 0.64, 0, "ground", kick=t).shot(b.w(5), (-0.4, 0, 0, 8.4, 4, 6.6), 0.54, 8)

# 40
b = mill(nobody(B("The Triple Bogey sat down and cried.", "golf_19")))
t = b.w(4)
M = [MUM[0], -9.5, 0]
b.bird("t1", TB + ":down:nobag", at=M, scale=1.15, hide=round(t, 3)).bird("t2", TB + ":sit:cry:nobag", at=M, scale=1.15, show=round(t, 3), z_keys=[[t, 1.6], [t + 0.14, 0]], hover=0.12)
for x in (-4, 0, 5):
    b.fx("dust", t + 0.14, x, -6.0, 0)
b.sfx("thud", t + 0.14, 1.0).sfx("sad", b.w(6), 0.8).shot(0, (MUM[0], -9, 0, 14, 5, 14), 0.64, 4, "ground", kick=t + 0.14).shot(b.w(5, 0.05), (MUM[0], -8.6, 4.6, 11, 4, 7), 0.5, -6)

# 41
b = nobody(B('"I just miss my boys," she said.', "golf_19"))
b.bird("tb", TB + ":sit:cry:nobag:second", at=M, scale=1.15, hover=0.14).shot(0, (MUM[0], -8.8, 5.8, 5.4, 4, 5.4), 0.5, 4)

# 42
b = B("So I gave her two buckets of sand.", "golf_19")
t = b.w(4)
b.at(chip=(5.8, -2.8, 40)).do("chip", "pose", b.w(2), pose="both_arms_up", face="happy", hold=0.4).do("chip", "face", b.w(4), face="happy")
b.bird("tb", TB + ":sit:cry:nobag", at=[-1.0, -9.5, 0], scale=1.1, hover=0.1)
for k, x in enumerate((1.6, -2.2)):
    q = t + 0.14 * k
    b.prop("bucket_sand", (x, -2.6, 0), scale=1.15, name="k%d" % k, path=[[0, 4.4, -1.8, 0, 3.4, 0, 0.9], [max(0.05, q - 0.28), 4.4, -1.8, 0, 4.4, 0, 1.0], [q, x, -2.6, 0, 0.05, 0, 1.15], [q + 0.1, x, -2.6, 0, 0.4, 0, 1.15], [q + 0.2, x, -2.6, 0, 0.05, 0, 1.15]])
    b.sfx("thud", q, 0.6)
b.shot(0, (1.8, -5.0, 0, 12.5, 6, 10.4), 0.52, 0).shot(b.w(5, 0.1), (-0.3, -2.4, 0, 6.8, 3, 3.6), 0.42, 8, "chest")

# 43
b = nobody(B("She hugged them, and her boys popped right back up.", "golf_19"))
t = b.w(6)
b.bird("t1", TB + ":sit:hug:nobag", at=[-1.0, -9.8, 0], scale=1.15, pecks=[b.w(1)], hide=round(t, 3)).bird("t2", TB + ":up:nobag", at=[-1.0, -12.0, 0], scale=1.15, show=round(t, 3), z_keys=[[t, 0], [t + 0.2, 1.4], [t + 0.42, 0]])
for k, x in enumerate((0.7, -2.7)):
    b.prop("bucket_sand", (x, -5.0, 2.4), scale=1.15, name="k%d" % k, hide=round(t, 3)).fx("dust", t + 0.05 * k, x * 2.4, -5.0, 1).fx("confetti", t, x * 2, -5, 4)
b.bird("bm", "bogeyman:up", at=[3.9, -5.4, 0], scale=0.85, show=round(t, 3), z_keys=[[t, -6], [t + 0.2, 2.4], [t + 0.42, 0]]).bird("db", "doublebogey:up", at=[-5.2, -5.8, 0], scale=0.8, show=round(t, 3), z_keys=[[t, -7], [t + 0.25, 2.4], [t + 0.5, 0]])
b.sfx("ui_pop", t, 1.0).sfx("whoosh", t, 0.8).sfx("thud", t + 0.45, 0.8).shot(0, (-1.0, -7.4, 0, 11, 6, 11), 0.6, 4).shot(t - 0.04, (-0.9, -8.5, 0, 17, 8, 15), 0.43, 0, "ground", kick=t)

# 44
b = nobody(B('"Say sorry," she said.', "golf_19"))
b.bird("tb", TB + ":down:first:nobag", at=[-1.0, -12.0, 0], scale=1.15, pecks=[0.05]).bird("bm", "bogeyman:down", at=[3.9, -5.4, 0], scale=0.85, pecks=[b.w(1)]).bird("db", "doublebogey:down", at=[-5.2, -5.8, 0], scale=0.8, pecks=[b.w(1, 0.08)])
b.sign("SORRY!", (3.9, -4.8, 7.6), b.w(1, 0.1), size=0.7).sign("SORRY!", (-5.2, -4.8, 8.4), b.w(1, 0.2), size=0.7).shot(0, (-0.9, -8.5, 0, 16.5, 8, 14.5), 0.43, 0, "ground")

# 45
b = mill(B('Then Penny whispered, "Chip? I left something on your roof."', "golf_19", not_shown={"roof": "the next line shows it"}))
b.at(penny=(2.6, -0.8, 38), chip=(-1.8, -0.8, -35)).do("penny", "pose", 0.1, pose={"rarm.swing": 78, "rarm.twist": 30, "torso.roll": -7}, face="sus", hold=b.w(4)).do("chip", "face", 0, face="happy").do("chip", "face", b.w(5), face="sus").do("penny", "face", b.w(4), face="worried").do("chip", "face", b.w(9), face="shock")
b.shot(0, (0.4, -0.8, 0, 8.6, 3, 6.2), 0.55, 0).shot(b.w(3), "penny", "close", 20).shot(b.w(6), "chip", "close", -18)

# 46
b = nest(B("It was an egg. A really big egg.", "chip_roof"))
b.at(chip=(3.7, 0.6, 25), penny=(-3.7, 0.6, -25)).do("chip", "face", 0, face="shock").do("penny", "face", 0, face="worried").do("chip", "shock", b.w(6))
b.prop("big_egg", (0, -2.2, 0.35), scale=1.45, name="egg", path=[[0, 0, -2.2, 0, 0.35, 0, 1.2], [0.15, 0, -2.2, 0, 0.35, 0, 1.45], [b.w(5), 0, -2.2, 0, 0.35, 4, 1.45], [b.w(6), 0, -2.2, 0, 0.35, -4, 1.45], [b.end, 0, -2.2, 0, 0.35, 0, 1.45]])
b.fx("sparkle", b.w(3), 0, -0.4, 6).sfx("ding", b.w(3), 0.6).shot(0, (0, -2.2, 0, 6.0, 3, 6.0), 0.6, 0).shot(b.w(4), (0, -1.0, 0, 11, 4, 8), 0.46, 0, "ground")

# 47
b = nobody(nest(B("And it went crack.", "chip_roof")))
t = b.w(3)
b.prop("big_egg", (0, -2.2, 0.35), scale=1.45, name="e1", hide=round(t, 3), path=[[0, 0, -2.2, 0, 0.35, 0, 1.45], [t * 0.35, 0, -2.2, -8, 0.35, 5, 1.45], [t * 0.7, 0, -2.2, 8, 0.35, -5, 1.45], [t, 0, -2.2, 0, 0.35, 0, 1.5]])
b.prop("big_egg_cracked", (0, -2.2, 0.35), scale=1.45, name="e2", show=round(t, 3)).fx("impact", t, 0, 0.2, 4).sfx("wood_knock", t, 1.0).sfx("plate", t, 0.6).shot(0, (0, -2.0, 1.0, 5.6, 3, 5.6), 0.58, 0, kick=t, punch=t)

# 48
b = nest(B("Follow for Episode 4.", "chip_roof"))
b.at(chip=(3.7, 0.4, 10), penny=(-3.7, 0.4, -10)).do("chip", "face", 0, face="shock").do("penny", "face", 0, face="shock").do("chip", "wave", b.w(1))
b.prop("big_egg_cracked", (0, -2.2, 0.35), scale=1.45, name="egg", path=[[0, 0, -2.2, 0, 0.35, 0, 1.45]] + [[round(0.25 * k, 2), 0, -2.2, 6 * (-1) ** k, 0.35, 3 * (-1) ** k, 1.45] for k in range(1, int(b.end / 0.25) + 1)])
b.sign("FOLLOW!", (0, -1.6, 9.6), 0.0, b.w(2), 0.95).sign("EPISODE 4", (0, -1.6, 9.6), b.w(2), size=0.95).fx("confetti", b.w(2), 0, -1, 8).sfx("ui_confirm", b.w(2), 0.7)
b.shot(0, (0, -1.0, 0, 12, 3, 10.8), 0.55, 0, amount=0.2)

save(dict(chip="chip", penny="penny", pops="pops", mayor="mulligan", fogg="fogg", teacher="teacher", earl="earl", dot="dot", gus="gus", wren="wren", kit="kit", max="max"), ["buddy", "jo"])
