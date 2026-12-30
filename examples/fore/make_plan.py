"""Writes plan.json for "fore" (Golf Town, episode 4): python examples/fore/make_plan.py bounce/clips/fore"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from plan_writer import B, open_clip, save  # noqa: E402

open_clip(sys.argv[1])
CUP19 = (-5.5, 1.5)
CAP = dict(kit="#22c55e", dot="#ff5fa8", gus="#3b82f6", earl="#ef4444", wren="#a855f7", teacher="#6b7280", jo="#f97316", buddy="#0ea5e9", ben="#ef4444", mia="#a855f7", kai="#22c55e", dex="#3b82f6")
CAPS = ["#ef4444", "#3b82f6", "#22c55e", "#a855f7", "#f97316", "#ff5fa8", "#ffffff", "#111827"]


def drop(t, start, cup, bounce=(0.6, -0.9)):
    b = (cup[0] + bounce[0], cup[1] + bounce[1], 0.04)
    return ((0, max(0.02, t - 0.5), start, start, 0), (max(0.02, t - 0.5), t - 0.1, start, b, 1.5),
            (t - 0.1, t + 0.08, b, (*cup, 0.05), 0.4), (t + 0.08, t + 0.24, (*cup, 0.05), (*cup, -1.6), 0))


def nobody(b):
    return b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)


def poof(b, who, t, x, y, yaw=0, s=1.0, quack=True, jump=1.5, **kw):
    """The person standing at (x, y) turns into a duck wearing their cap colour."""
    b.at(**{who: (x, y, yaw)}).do(who, "turkey", t, id="d_" + who)
    b.bird("d_" + who, "duck:" + CAP[who], at=[x, y, yaw], scale=s, scale_keys=[[t, 0.45], [t + 0.12, 1.2], [t + 0.24, 1.0]], z_keys=[[t, 0], [t + 0.14, jump], [t + 0.4, 0]], hover=0.05, **kw)
    if quack:
        b.sfx("quack", t + 0.2, 0.45)
    return b


def flock(b, spots, s=0.85, walk=None, **kw):
    for i, (x, y, yaw) in enumerate(spots):
        k = dict(at=[x, y, yaw], scale=s * (0.9 + 0.07 * (i % 4)), hover=0.05, pecks=[0.1 + 0.23 * (i % 5)], **kw)
        if walk:
            k["walk"] = [[0.0, x + walk[0], y + walk[1]]]
            k["speed"] = walk[2]
        b.bird("f%d" % i, "duck:" + CAPS[i % 8], **k)
    return b


def eat(b, prop, t, frm, beak, s0, name=None, spin=70, yaw=0):
    """A prop is sucked up into the chick's beak at time t."""
    return b.prop(prop, frm, name=name or prop, scale=s0, path=[[0, frm[0], frm[1], yaw, frm[2], 0, s0], [max(0.02, t - 0.18), frm[0], frm[1], yaw, frm[2], 0, s0], [t + 0.02, *beak[:2], yaw, beak[2], spin, s0 * 0.45], [t + 0.1, beak[0], beak[1] - 1, yaw, beak[2] - 0.5, spin, 0.03], [b.end + 0.1, beak[0], beak[1] - 1, yaw, -9, spin, 0.03]])


def chomp(b, at, scale, t, look="", **kw):
    """The chick: beak open until t, then shut."""
    b.bird("ck1", "chick:open" + look, at=at, scale=scale, hide=round(t + 0.06, 3), pecks=[max(0.03, t - 0.14)], **kw)
    return b.bird("ck2", "chick" + look, at=at, scale=scale, show=round(t + 0.06, 3), hover=0.12, **kw).sfx("ui_pop", t + 0.05, 1.0)


def lift(b, x, y, z0, z1, t, d, s=0.95):
    """The giant wing under someone who flies from z0 to z1 (same ease as the verb fly)."""
    p = [[0, x, y, 0, z0 - 0.02, 0, s]]
    for i in range(0, 9):
        u = i / 8
        p.append([round(t + d * u + 0.001, 3), x, y, 0, round(z0 + (z1 - z0) * (1 - (1 - u) ** 3), 3), 0, s])
    return b.prop("chick_wing", (x, y, z0), name="wing", scale=s, path=p + [[b.end + 0.2, x, y, 0, z1, 0, s]])


# 0 ------------------------------------------------------------------ hook
b = B('In this town, if someone yells "Fore!", you turn into a duck.', "golf_green")
for n, x, y, t in (("gus", -5.6, 1.0, 0.22), ("dot", -9.4, -1.2, 0.36), ("earl", -1.8, -1.2, 0.5)):
    poof(b, n, t, x, y, s=1.25, jump=3.4)
b.sign("FORE!", (-5.6, 0.6, 8.0), 0.0, b.w(5) - 0.05, 1.1, "#ef4444")
b.at(max=(8.6, 1.0, 0)).do("max", "face", 0, face="scream").do("max", "pose", b.w(5), pose={"arms.swing": [128, 128], "arms.twist": [14, 14], "torso.pitch": -8}, face="scream", keep=True).sign("FORE!", (8.6, 1.2, 6.7), b.w(6), b.w(7), 0.6, "#ef4444")
poof(b, "kit", b.w(8, 0.1), 15.2, 0.8, s=1.25).do("kit", "face", 0, face="shock")
b.shot(0, (-5.6, -0.4, 0, 12.4, 4, 9.0), 0.5, 0, "ground", kick=0.22).shot(b.w(5), "max", "close", 8, punch=b.w(6)).shot(b.w(7), (15.2, 0.8, 0, 6.4, 3, 6.2), 0.55, -6, "ground", kick=b.w(8, 0.1)).shot(b.w(11, -0.03), (-5.6, 1.3, 0.3, 4.4, 3, 4.8), 0.6, 8)
b.sfx("ui_error", b.w(6), 0.4).sfx("quack", b.w(11, 0.1), 0.8)

# 1
b = B("My bus driver heard it on Monday. Quack.", "school_front")
t = b.w(4)
b.prop("bus", (-7, -9.5, 0), name="bus")
poof(b, "earl", t, 0, 0, s=1.2, quack=False).do("earl", "wave", 0.05, face="happy")
b.sign("MONDAY", (0, 0.2, 7.4), b.w(6), size=0.75).sign("QUACK", (0, 1.4, 5.3), b.w(7), size=0.55, color="#ffffff").sfx("quack", b.w(7), 1.0)
b.shot(0, (0, -0.6, 0, 8.6, 3, 7.2), 0.6, 6, kick=t).shot(b.w(6), (0, 0.2, 0, 6.6, 3, 7.6), 0.6, -6, "ground", punch=b.w(7))

# 2
b = B("My whole class heard it on Tuesday. Quack, quack, quack.", "school_hall")
for i, (n, x) in enumerate((("ben", 3.9), ("mia", 0), ("kai", -3.9))):
    poof(b, n, b.w(3) + 0.12 * i, x, 0.4 - 0.8 * (i % 2), s=1.15, quack=False).do(n, "face", 0, face="happy")
    b.sign("QUACK", (x, 1.4, 5.0 + 0.5 * (i % 2)), b.w(7 + i), size=0.5, color="#ffffff").sfx("quack", b.w(7 + i), 0.9)
b.shot(0, (0, 0, 0, 13, 3, 6.4), 0.37, 6, kick=b.w(3)).shot(b.w(7, -0.05), (0, 0.4, 0, 12.5, 3, 6.0), 0.36, -8, "ground", kick=b.w(8))

# 3
b = B("But it only works if you hear it.", "golf_club", (0, 1))
t = b.w(3)
poof(b, "dot", t, -3.0, 0.2, 10, s=1.2)
b.at(kit=(2.8, 0.2, -10)).do("kit", "pose", 0.05, pose="hands_on_head", face="pain", keep=True).do("kit", "face", b.w(5), face="grin").sfx("ding", b.w(7), 0.5)
b.shot(0, (0, 0, 0, 10, 3, 7), 0.46, 0, kick=t).shot(b.w(5), "kit", "close", 12)

# 4
b = B("And I have the quietest voice in town.", "golf_club", (1, 1))
b.at(chip=(0, 0.6, 0)).do("chip", "face", 0, face="sad").do("chip", "wave", 0.35, face="talk").do("chip", "face", b.w(5), face="worried")
b.sign("hello?", (0, 1.4, 6.6), b.w(4), size=0.3, color="#ffffff").shot(0, "chip", 0.5, 8).shot(b.w(4), (0, 1.0, 2.8, 4.6, 3, 4.6), 0.55, -6, punch=b.w(4))

# 5
b = B("I ordered a pizza.", "driveway")
b.at(chip=(2.4, 0, -35), pizza_guy=(-2.8, 0, 35)).do("pizza_guy", "face", 0, face="happy").do("pizza_guy", "pose", 0, pose="hold_forward", keep=True).do("chip", "pose", b.w(2), pose="both_arms_up", face="joy")
b.prop("pizza_box", (-1.4, 1.5, 2.9), name="pizza", scale=1.0).shot(0, (-0.2, 0.2, 0, 9.4, 3, 6.4), 0.45, 0)

# 6
b = B("I got a shoe.", "driveway")
b.at(chip=(0, 0, 0)).do("chip", "pose", 0, pose="hold_forward", face="shock", keep=True).do("chip", "face", b.w(3, 0.15), face="sad")
b.prop("pizza_box_open", (0, 2.3, 2.45), name="box", scale=1.15).prop("shoe", (0, 2.4, 2.75), name="shoe", scale=1.05, show=round(b.w(2), 3), path=[[0, 0, 2.4, 25, 2.7, 0, 0.3], [b.w(2), 0, 2.4, 25, 2.7, 0, 0.6], [b.w(2, 0.14), 0, 2.4, 25, 3.3, 0, 1.3], [b.w(2, 0.28), 0, 2.4, 25, 2.75, 0, 1.1]])
b.shot(0, (0, 1.2, 2.0, 4.6, 3, 4.4), 0.6, 6, "high", punch=b.w(3)).sfx("ui_error", b.w(3), 0.6)

# 7
b = B("My teacher marks me absent every single day.", "cafeteria")
t = b.w(2)
b.at(teacher=(2.6, 0.6, -10), chip=(-2.6, -0.6, 10)).do("teacher", "hold", 0, item="scorecard").do("teacher", "face", 0, face="neutral").do("teacher", "nod", t).do("chip", "wave", 0.05, face="talk").do("chip", "face", b.w(4), face="sad")
b.sign("CHIP: ABSENT", (0, 0, 7.8), b.w(4), b.w(6), 0.5, "#ef4444").sfx("ui_error", b.w(4), 0.6).sign("I'm here!", (-2.6, 0.4, 6.4), b.w(1), b.w(4), size=0.26, color="#ffffff")
b.shot(0, (0, 0, 0, 10, 3, 8.4), 0.52, 0).shot(b.w(6), "chip", "close", 10)

# 8
b = B("Then the egg on my roof hatched.", "chip_roof")
t = b.w(6)
b.prop("big_nest", (0, -2.2, 0), name="nest").at(chip=(4.0, 0.6, 30)).do("chip", "face", 0, face="worried").do("chip", "shock", t)
b.prop("big_egg_cracked", (0, -2.2, 0.35), scale=1.4, name="egg", hide=round(t, 3), path=[[0, 0, -2.2, 0, 0.35, 0, 1.4]] + [[round(t * k / 6, 3), 0, -2.2, 7 * (-1) ** k, 0.35, 4 * (-1) ** k, 1.4 + 0.02 * k] for k in range(1, 7)])
b.prop("egg_shell", (0, -2.2, 0.35), scale=1.35, name="shell", show=round(t, 3)).bird("ck", "chick:shell:open", at=[0, -2.2, 0], scale=0.85, show=round(t, 3), z_keys=[[t, 0.4], [t + 0.14, 3.2], [t + 0.34, 1.0]])
b.fx("confetti", t, 0, -1.6, 4).fx("impact", t, 0, 0, 4).sfx("wood_knock", t * 0.33, 0.6).sfx("wood_knock", t * 0.66, 0.7).sfx("plate", t, 0.8).shot(0, (1.4, -1.0, 0, 9.4, 4, 8), 0.56, 0, kick=t)

# 9
b = nobody(B("Out came a baby bird.", "chip_roof"))
b.prop("big_nest", (0, -2.2, 0), name="nest").prop("egg_shell", (0, -2.2, 0.35), scale=1.35, name="shell")
b.bird("ck", "chick:shell", at=[0, -2.2, 0], scale=0.85, z_keys=[[0, 1.0], [b.w(3), 1.0], [b.w(3, 0.14), 2.0], [b.w(3, 0.3), 1.0]], pecks=[b.w(4)], hover=0.06).sfx("bird", b.w(3), 0.7).fx("sparkle", b.w(3), 0, -0.6, 5)
b.shot(0, (0, -1.6, 0.6, 5.2, 3, 5.6), 0.6, 6, punch=b.w(3))

# 10
b = B('It looked at me and said, "Mama?"', "chip_roof")
b.at(chip=(3.0, 0.4, 45)).do("chip", "face", 0, face="sus").do("chip", "shock", b.w(6, 0.1))
b.prop("big_nest", (-2.4, -2.2, 0), name="nest").bird("ck1", "chick:shell", at=[-1.8, 0, -40], scale=0.9, hide=round(b.w(6), 3), hover=0.06).bird("ck2", "chick:shell:open", at=[-1.8, 0, -40], scale=0.9, show=round(b.w(6), 3), z_keys=[[b.w(6), 0], [b.w(6, 0.12), 0.9], [b.w(6, 0.28), 0]])
b.sign("MAMA?", (-1.0, 0.4, 6.0), b.w(6), size=0.6, color="#ff9db5").sfx("bird", b.w(6), 0.9).shot(0, (-1.7, 0.3, 1.6, 4.4, 3, 3.6), 0.52, 14).shot(b.w(4), (0.3, 0.2, 0, 8.2, 3, 6.6), 0.45, 0, punch=b.w(6))

# 11
b = B("So I gave it my sandwich. It grew.", "chip_roof")
t, g = b.w(5), b.w(7)
b.at(chip=(4.0, 0.6, 45)).do("chip", "pose", 0, pose="hold_forward", face="happy", hold=t).do("chip", "shock", g + 0.05)
eat(b, "sandwich", t, (2.0, 1.8, 2.6), (-1.0, 0.7, 3.0), 1.2)
chomp(b, [-2.4, -0.4, -45], 0.95, t, scale_keys=[[g, 1.0], [g + 0.12, 2.0], [g + 0.24, 1.6]])
b.sfx("rise", g, 0.7).sfx("boing", g, 0.6).shot(0, (0.7, 0.3, 0, 9.0, 3, 6.0), 0.42, 0).shot(g - 0.08, (0.6, -0.2, 0, 10.4, 4, 8.6), 0.5, 0, "ground", kick=g)

# 12
b = B("I gave it a pizza. It grew again.", "driveway")
t, g = b.w(4), b.w(6)
b.at(chip=(5.0, 1.4, 35)).do("chip", "pose", 0, pose="hold_forward", face="worried", hold=t).do("chip", "shock", g + 0.05)
eat(b, "pizza_slice", t, (3.0, 2.8, 2.7), (-1.2, 0.6, 4.6), 3.2, name="pizza", spin=20)
chomp(b, [-3.0, -2.0, -40], 1.55, t, scale_keys=[[g, 1.0], [g + 0.12, 2.1], [g + 0.26, 1.75]])
b.sfx("rise", g, 0.8).sfx("boing", g, 0.7).fx("dust", g + 0.1, -3, 2, 0).shot(0, (0.4, 0, 0, 11.6, 4, 9), 0.56, 0).shot(g - 0.06, (0.2, -1.0, 0, 17, 6, 14), 0.6, 0, "ground", kick=g)

# 13
b = B("By Friday, it was taller than the golf club.", "golf_club")
b.at(chip=(6.0, -0.6, 15)).do("chip", "face", 0, face="shock").do("chip", "look", 0.1, turn=15, nod=-24)
b.bird("ck", "chick", at=[-2.0, -9.6, 0], scale=4.4, z_keys=[[0, 0.8], [0.14, 0]], hover=0.12, pecks=[b.w(4)]).sfx("thud", 0.14, 1.0).fx("dust", 0.14, -7, -4, 0).fx("dust", 0.16, 3, -4, 0)
b.sign("FRIDAY", (6.0, -0.4, 8.6), b.w(1), b.w(7), 0.9).shot(0, (0, -7, 0, 23, 6, 24), 0.7, 4, "ground", kick=0.14).shot(b.w(7), (-2.0, -5, 11, 12, 5, 11), 0.55, -8, "ground")

# 14
b = nobody(B("And it was still hungry.", "golf_club"))
b.bird("ck", "chick:open", at=[-2.0, -9.6, 0], scale=4.4, hover=0.35).sign("GRRRR", (-2.0, -1.8, 9.0), b.w(4), size=1.3, color="#f97316").sfx("rise", b.w(3), 0.9)
b.shot(0, (-2.0, -5, 8.4, 13, 5, 13), 0.58, 6, "ground", punch=b.w(4))

CK, CS = [0, -12.5, 0], 3.7
BEAK = (0, -4.6, 12.0)
for line, prop, frm, s0, idx in (("It ate the flag.", "golf_flag", (0, 1.0, 0.0), 1.0, 1), ("It ate the golf cart.", "golf_cart", (0, -1.0, 0.0), 0.95, 1)):   # 15, 16
    b = nobody(B(line, "golf_tee"))
    t = b.w(len(line.split()) - 1, 0.14 if prop == "golf_flag" else 0.06)
    eat(b, prop, t, frm, BEAK, s0, spin=40, yaw=0 if prop == "golf_flag" else 70)
    chomp(b, CK, CS, t)
    b.sfx("whoosh", t - 0.18, 0.8).fx("dust", t - 0.12, 0, 1.4, 0).shot(0, (0, -6, 0, 14, 6, 18), 0.66, 6 if prop == "golf_flag" else -6, "ground", kick=t)

# 17
b = B("Then it saw my dad.", "golf_tee")
b.at(pops=(2.6, -2.4, 0)).do("pops", "golf_swing", b.w(2), putt=True, face="smug").do("pops", "shock", b.w(4)).do("pops", "face", b.w(4), face="terror")
b.bird("ck", "chick", at=[-2.2, -12.0, 0], scale=CS, hover=0.15, pecks=[b.w(2)]).shot(0, "pops", 0.46, 8).shot(b.w(2), (-0.6, -5, 0, 14, 6, 18), 0.6, 0, "ground", punch=b.w(4)).sfx("rise", b.w(2), 0.6)

# 18
b = nobody(B('"Worm!" it said.', "golf_tee"))
b.bird("ck", "chick:open", at=[0, -12, 0], scale=CS, hover=0.4).sign("WORM!", (0, -3, 19.6), 0.02, size=1.6, color="#ff9db5").sfx("bird", 0.02, 1.0).shot(0, (0, -9, 9.0, 11, 5, 12.6), 0.62, 0, "ground", punch=0.05)

# 19
b = B("It dropped him in its giant nest.", "chip_roof")
t = b.w(4)
b.d["flying"] = {"pops": 9.0}
b.at(pops=(0, -2.2, 0)).do("pops", "pose", 0, pose="both_arms_up", face="scream", keep=True).do("pops", "face", 0, face="scream").do("pops", "land", t - 0.3, dur=0.34).do("pops", "face", t + 0.15, face="dizzy")
b.prop("big_nest", (0, -2.2, 0), scale=1.75, name="nest").bird("ck", "chick:open", at=[0, -18, 0], scale=4.2, z=-8.6, hover=0.2)
b.fx("dust", t + 0.05, 0, 0, 1.5).sfx("whoosh", t - 0.3, 0.8).sfx("thud", t + 0.04, 0.9).shot(0, (0, -6, 0, 12.5, 6, 14), 0.62, 0, kick=t + 0.04).shot(b.w(5, 0.05), (0, -1.6, 0, 10, 4, 6.6), 0.54, 8)

# 20
b = B("Then it grabbed Penny.", "golf_tee")
t = b.w(2)
b.at(penny=(0, 0.6, 0)).do("penny", "face", 0, face="happy").do("penny", "wave", 0, face="happy").do("penny", "fly", t, h=7.4, dur=0.3).do("penny", "pose", t, pose="both_arms_up", face="scream", keep=True).do("penny", "face", t + 0.05, face="scream")
b.bird("ck", "chick:open", at=[0, -10.5, 0], scale=CS, pecks=[max(0.02, t - 0.15)], hover=0.1).sfx("whoosh", t, 1.0).shot(0, (0, -4, 0, 12, 6, 17), 0.66, 0, "ground", kick=t).shot(b.w(3), (0, 0.6, 6.4, 5.6, 3, 7.4), 0.55, 8)

# 21
b = nobody(B('"Worm!"', "golf_tee"))
b.bird("ck", "chick:open", at=[0, -12, 0], scale=CS, hover=0.4).sign("WORM!", (0, -3, 19.6), 0.02, size=1.6, color="#ff9db5").sfx("bird", 0.02, 1.0).shot(0, (0, -9, 9.0, 11, 5, 12.6), 0.62, -10, "ground", punch=0.05)

# 22
b = B('So the Mayor ran out and yelled, "Fore!"', "golf_club")
t = b.w(7)
b.at(mayor=(9.5, 0.4, -90)).do("mayor", "run", 0.0, to=[0.6, 0.8]).do("mayor", "turn", b.w(5), yaw=0).do("mayor", "pose", b.w(6), pose={"arms.swing": [128, 128], "arms.twist": [14, 14], "torso.pitch": -8}, face="scream", keep=True).do("mayor", "face", b.w(6), face="scream")
b.sign("FORE!", (0.6, 1.4, 7.6), t, size=1.0, color="#ef4444").shot(0, (4.6, 0.4, 0, 12, 3, 7), 0.5, 10).shot(b.w(6), "mayor", 0.5, -4, "ground", punch=t)

# 23
b = B("But the chick was too tall to hear it.", "golf_club")
b.at(mayor=(6.0, -0.6, 15)).do("mayor", "pose", 0, pose={"arms.swing": [150, 150], "arms.twist": [14, 14], "torso.pitch": -14}, face="scream", keep=True).do("mayor", "face", 0, face="scream").do("mayor", "face", b.w(5), face="worried")
b.bird("ck", "chick", at=[-2.0, -9.6, 0], scale=4.4, hover=0.15).sign("FORE!", (6.0, -0.2, 7.8), 0.0, size=0.6, color="#ef4444").sign("?", (-2.0, -3, 24.0), b.w(6), size=1.6, color="#ffffff")
b.shot(0, (0, -7, 0, 23, 6, 24), 0.7, 0, "ground").shot(b.w(5), (-2.0, -6, 11, 12, 5, 14), 0.6, 10, "ground")

# 24
b = B("Everybody else wasn't.", "golf_green")
for n, x, y in (("kit", -1.0, -1.4), ("gus", -5.2, 0.2), ("dot", -9.4, -1.4)):
    b.at(**{n: (x, y, 0)}).do(n, "face", 0, face="happy").do(n, "shock", b.w(2)).do(n, "face", b.w(2), face="shock")
b.shot(0, (-5.2, -0.8, 0, 12.2, 3, 7), 0.46, 0)

# 25
b = B("I covered my ears just in time.", "golf_green", (0, 1))
b.at(chip=(-4, 0.4, 0)).do("chip", "pose", 0.05, pose="hands_on_head", face="pain", keep=True).do("chip", "face", 0.05, face="pain").sfx("ui_pop", 0.2, 0.7).shot(0, "chip", 0.5, 8).shot(b.w(3), "chip", "close", -8)

# 26
b = B("Poof. Poof. Poof.", "golf_green")
for i, (n, x, y) in enumerate((("kit", -1.0, -1.4), ("gus", -5.2, 0.2), ("dot", -9.4, -1.4))):
    poof(b, n, b.w(i, 0.02), x, y, s=1.25).do(n, "face", 0, face="terror").sfx("ui_pop", b.w(i, 0.02), 0.9)
b.shot(0, (-5.2, -0.8, 0, 12.2, 3, 7), 0.46, 0, "ground", kick=b.w(0, 0.02)).shot(b.w(2, -0.04), (-6.6, -0.6, 0, 9, 3, 6.4), 0.5, -8, "ground", kick=b.w(2, 0.02))

# 27
b = nobody(B("Forty ducks.", "golf_green"))
flock(b, [(-11 + 2.9 * i + (1.4 if r % 2 else 0), 2.0 - 3.0 * r, -10 + 7 * ((i * 3 + r) % 4)) for r in range(4) for i in range(5)], 0.8)
b.sign("40 DUCKS", (-5, -4, 9.0), b.w(0), size=0.95).sfx("quack", 0.05, 0.6).sfx("quack", 0.2, 0.7).sfx("quack", 0.36, 0.6).sfx("quack", 0.5, 0.7).shot(0, (-5, -3, 0, 13.4, 8, 9), 0.52, 0, "high")

# 28
b = nobody(B("Even the Triple Bogey.", "golf_green"))
t = b.w(3)
b.bird("tb", "triplebogey:down:nobag", at=[-6, -8.5, 0], scale=1.15, hide=round(t, 3), hover=0.1).bird("td", "duck:triple", at=[-6, -8.5, 0], scale=2.2, show=round(t, 3), scale_keys=[[t, 0.45], [t + 0.12, 1.2], [t + 0.26, 1.0]], hover=0.08)
b.fx("dust", t, -6, -5.5, 2).fx("dust", t + 0.04, -9, -6, 3).fx("sparkle", t, -6, -5, 6).sfx("ui_pop", t, 1.0).shot(0, (-6, -7.6, 0, 12.5, 5, 13.4), 0.62, 0, "ground", kick=t)

# 29
b = nobody(B("Three heads. Three quacks.", "golf_green"))
b.bird("td", "duck:triple", at=[-6, -4, 0], scale=2.0, hover=0.08, pecks=[b.w(2), b.w(3, 0.15)])
for i, x in enumerate((-2.6, -6, -9.4)):
    b.sign("QUACK", (x, -1.4, 9.6 + (0.9 if i == 1 else 0)), b.w(2, 0.02) + 0.13 * i, size=0.6, color="#ffffff").sfx("quack", b.w(2, 0.02) + 0.13 * i, 0.9)
b.shot(0, (-6, -3, 3.6, 8.6, 3, 5.4), 0.52, 8).shot(b.w(2), (-6, -3, 0, 11.4, 4, 11), 0.55, 0, "ground")

# 30
b = B("Then a giant shadow fell on me.", "golf_green")
t = b.w(4)
b.at(chip=(-4, 0.4, 0)).do("chip", "face", 0, face="happy").do("chip", "look", t, turn=0, nod=-26).do("chip", "face", t, face="terror")
b.prop("big_shadow", (-4, -16, 0), name="shadow", scale=1.3, path=[[0, -4, -17, 0, 0.04, 0, 1.0], [b.w(2), -4, -15, 0, 0.04, 0, 1.0], [t, -4, -1.4, 0, 0.04, 0, 1.45], [b.end + 0.1, -4, -1.0, 0, 0.04, 0, 1.5]])
flock(b, [(1.6, -5.0, 20), (-10, -5.4, -20)], 0.8).sfx("rise", b.w(2), 0.9).sfx("thud", t, 0.9).shot(0, (-4, -1, 0, 9.6, 5, 7), 0.55, 0, "high", kick=t).shot(b.w(5), "chip", "close", 8, "high")

# 31
b = B('"I\'m not a worm!" I yelled.', "golf_green")
b.at(chip=(-4, -1.4, 0)).do("chip", "pose", 0.05, pose="both_arms_up", face="scream", keep=True).do("chip", "face", 0.05, face="scream").bird("ck", "chick", at=[-4, -11.5, 0], scale=4.0, hover=0.12)
b.sign("i'm not a worm", (-4, -0.4, 6.8), b.w(1), size=0.42, color="#ffffff").shot(0, (-4, -5, 0, 14, 6, 19), 0.6, 0, "ground")

# 32
b = nobody(B("It didn't hear me.", "golf_green"))
b.bird("ck", "chick", at=[-4, -11.5, 0], scale=4.0, hover=0.12).sign("?", (-4, -5, 21.0), b.w(1), size=1.5, color="#ffffff").sfx("ui_question", b.w(1), 0.8).shot(0, (-4, -8, 9.4, 11, 5, 14.5), 0.6, -8, "ground")

# 33
b = B("Nobody ever does.", "golf_green")
b.at(chip=(-4, 0.4, 0)).do("chip", "face", 0, face="neutral").do("chip", "pose", 0.05, pose="shrug", face="sad", keep=True).shot(0, "chip", "close", 0)

# 34
b = B("It picked me up.", "golf_green")
t = b.w(1)
b.at(chip=(-4, 0.4, 0)).do("chip", "face", 0, face="terror").do("chip", "fly", t, h=9, dur=0.42).do("chip", "pose", t, pose={"arms.raise": [70, 70]}, face="scream", keep=True)
lift(b, -4, 0.2, -1.4, 9.0, t - 0.03, 0.42).bird("ck", "chick", at=[-4, -11.5, 0], scale=4.0, pecks=[max(0.02, t - 0.1)], hover=0.1).sfx("whoosh", t, 1.0).shot(0, (-4, -4, 0, 14, 6, 18), 0.66, 0, "ground", kick=t)

# 35
b = B("Higher than the trees.", "golf_green")
b.d["flying"] = {"chip": 12.0}
b.at(chip=(-4, 0.4, 0)).do("chip", "fly", 0.0, h=19, dur=b.end).do("chip", "pose", 0, pose={"arms.raise": [70, 70]}, face="terror", keep=True).do("chip", "face", 0, face="terror").do("chip", "look", 0.05, turn=0, nod=-20)
lift(b, -4, 0.2, 12.0, 19.0, 0.0, b.end).sfx("rise", 0.05, 0.8).shot(0, (-4, 0, 13.0, 10.5, 4, 12), 0.6, 0, "high")


def clouds(b, spots, dz, s=1.0):
    """Clouds that slide by dz studs during the beat (dz < 0: we are going up)."""
    for i, (x, y, z, q) in enumerate(spots):
        b.prop("cloud", (x, y, z), name="cloud%d" % i, scale=q * s, path=[[0, x, y, 0, z, 0, q * s], [b.end + 0.1, x, y, 0, z + dz, 0, q * s]])
    return b


SKY = [(-9, -10, 9, 1.0), (9, -9, 4, 0.9), (-7, -16, -1, 1.3), (6, -18, 16, 1.2), (0, -14, 23, 1.1), (-8, -9, 26, 0.9), (9, -10, 30, 1.0)]

# 36
b = B("Higher than the clouds.", "golf_sky")
b.at(chip=(0, 0.4, 0)).do("chip", "pose", 0, pose={"arms.raise": [75, 75]}, face="shock", keep=True).do("chip", "face", 0, face="shock").prop("chick_wing", (0, 0.2, 0), name="wing", scale=0.95)
clouds(b, SKY, -20).sfx("whoosh", 0.05, 0.8).shot(0, (0, 0, -1, 11, 4, 10), 0.58, 0)

EAR = [-8.6, -1.4, 0]
EZ, ES = -12.6, 4.4


def by_ear(b, x=2.8, yaw=0, look=""):
    b.at(chip=(x, 0.6, yaw)).prop("chick_wing", (4.4, 0.2, 0), name="wing", scale=0.95)
    return b.bird("ck", "chick:nowing" + look, at=EAR, scale=ES, z_keys=[[0, EZ], [b.end + 0.1, EZ]], hover=0.06)


# 37
b = by_ear(B("Right next to its giant ear.", "golf_sky"), yaw=30)
b.do("chip", "face", 0, face="shock").do("chip", "turn", b.w(1), yaw=40).do("chip", "point", b.w(4), xy=[-1.5, 0.4])
b.shot(0, (-3.4, 0, -4.4, 16, 4, 15), 0.62, 0).shot(b.w(4), (0.6, 0.4, 0, 7.6, 3, 7), 0.55, 0, punch=b.w(5)).sfx("ding", b.w(5), 0.6)

# 38
b = by_ear(B("And that's when I realized.", "golf_sky"))
b.do("chip", "face", 0, face="sus").do("chip", "face", b.w(4), face="grin").do("chip", "hop", b.w(4)).do("chip", "face", b.w(4, 0.04), face="grin").sfx("ding", b.w(4), 0.9).fx("sparkle", b.w(4), 2.8, 1.0, 6.4).shot(0, "chip", "close", 6, punch=b.w(4))

# 39
b = by_ear(B("I don't have to be loud.", "golf_sky"))
b.do("chip", "pose", 0.05, pose={"arms.swing": [128, 128], "arms.twist": [14, 14], "torso.pitch": -8}, face="scream", keep=True).do("chip", "face", 0.05, face="scream").do("chip", "pose", b.w(4), pose="shrug", face="smug", keep=True).sign("LOUD", (2.8, 1.2, 7.4), b.w(5), size=0.8, color="#ef4444").shot(0, "chip", 0.5, -6).sfx("ui_error", b.w(5), 0.5)

# 40
b = by_ear(B("I just have to be close.", "golf_sky"), x=2.8)
b.do("chip", "face", 0, face="smug").do("chip", "walk", b.w(2), to=[1.4, 0.6]).do("chip", "turn", b.w(5), yaw=42).sign("CLOSE", (0.8, 1.2, 7.4), b.w(5), size=0.8, color="#22c55e").sfx("ding", b.w(5), 0.7).shot(0, (0.8, 0.4, 0, 7.8, 3, 8), 0.58, 0)

WHISPER = {"larm.swing": 96, "larm.twist": 24, "torso.roll": 7, "torso.pitch": 6, "head.turn": 14}
# 41
b = by_ear(B("So I leaned in, and I whispered.", "golf_sky"), x=1.4, yaw=42)
b.do("chip", "face", 0, face="smug").do("chip", "pose", b.w(2), pose=WHISPER, face="sus", keep=True).shot(0, (0.4, 0.4, 0, 7, 3, 6.6), 0.55, 0).shot(b.w(4), (-0.2, 0.4, 2.4, 4.6, 3, 3.6), 0.5, 10)

# 42
b = by_ear(B('"Fore."', "golf_sky"), x=1.4, yaw=42)
b.do("chip", "pose", 0, pose=WHISPER, face="talk", keep=True).do("chip", "face", 0, face="talk").sign("fore", (0.2, 1.6, 5.9), 0.03, size=0.28, color="#ffffff").shot(0, (-0.2, 0.4, 2.3, 4.6, 3, 4.0), 0.54, 0)

# 43
b = B("Poof! One tiny duck.", "golf_sky")
t = 0.17
b.at(chip=(3.4, 0.6, 60)).do("chip", "shock", t).do("chip", "face", t, face="shock").prop("chick_wing", (4.4, 0.2, 0), name="wing", scale=0.95, hide=t)
b.bird("ck", "chick", at=EAR, scale=ES, z_keys=[[0, EZ], [b.end, EZ]], hide=t).bird("td", "duck:teal", at=[-1.8, 0.6, -30], scale=0.62, show=t, z_keys=[[t, 3.4], [b.end, 3.0]], scale_keys=[[t, 0.4], [t + 0.12, 1.5], [t + 0.26, 1.0]], hover=0.12)
for (x, z) in ((-6, 0), (-3, 4), (-9, 5), (-5, 8), (-10, -2), (-7, 6), (-4, 2), (-8, 2)):
    b.fx("dust", t, x, 0.5, z).fx("dust", t + 0.05, x + 1, 1.5, z + 1)
b.fx("sparkle", t, -3, 1, 4).fx("confetti", t, -4, 0, 5).sfx("ui_pop", t, 1.0).sfx("quack", b.w(3), 1.0)
b.shot(0, (-3.0, 0, -3, 15, 4, 14), 0.6, 0, kick=t).shot(b.w(1, 0.12), (-1.8, 0.8, 3.0, 2.6, 2, 2.6), 0.5, 8)

# 44
b = B("And one very long way down.", "golf_sky")
t = b.w(3)
b.at(chip=(1.6, 0.6, 0)).do("chip", "face", 0, face="neutral").do("chip", "look", b.w(1), turn=0, nod=22).do("chip", "pose", t, pose="both_arms_up", face="scream", keep=True).do("chip", "face", t, face="scream")
b.bird("td", "duck:teal", at=[-2.4, 0.6, 0], scale=0.7, z_keys=[[0, 3.0], [b.end, 3.4]], hover=0.12)
for i, (x, y, z, q) in enumerate(((-7, -9, 2, 1.0), (7, -9, -5, 0.9), (-6, -12, -16, 1.2), (6, -8, -24, 0.9), (-8, -9, -34, 1.0), (4, -13, -42, 1.2))):
    b.prop("cloud", (x, y, z), name="cloud%d" % i, scale=q, path=[[0, x, y, 0, z, 0, q], [t, x, y, 0, z, 0, q], [b.end + 0.1, x, y, 0, z + 52, 0, q]])
b.sfx("whoosh", t, 1.0).sfx("whoosh", t + 0.3, 1.0).shot(0, (0, 0.6, 0, 7.6, 3, 6.6), 0.55, 0).shot(t, (0, 0.4, -0.6, 9, 3, 9), 0.58, 0, "high", kick=t)

# 45
b = B("Splash!", "golf_tee4")
t = 0.1
P = (-22.0, -5.0)
b.d["flying"] = {"chip": 9.0}
b.at(chip=(*P, 0)).do("chip", "pose", 0, pose="both_arms_up", face="scream", keep=True).do("chip", "face", 0, face="scream").do("chip", "land", 0.0, dur=t)
Q = (P[0], P[1] - 2.6)
b.prop("splash", (*Q, 0.05), name="splash", scale=2.2, path=[[0, *Q, 0, 0.05, 0, 0.05], [t, *Q, 0, 0.05, 0, 0.6], [t + 0.12, *Q, 0, 0.05, 0, 2.5], [b.end + 0.1, *Q, 0, 0.05, 0, 2.0]])
b.bird("td", "duck:teal", at=[P[0], P[1], 0], scale=0.6, z_keys=[[0, 15.5], [t, 5.9], [t + 0.16, 6.4], [t + 0.3, 5.5]]).sfx("ui_drop", t, 1.0).sfx("whoosh", t, 0.9).shot(0, (*P, 0, 9, 4, 8.6), 0.56, 0, kick=t)

# 46
b = B("Penny and my dad climbed out of the nest.", "chip_roof")
b.prop("big_nest", (0, -4.0, 0), scale=1.75, name="nest")
b.at(penny=(-1.7, -4.0, 0), pops=(1.7, -4.0, 0)).do("penny", "face", 0, face="happy").do("pops", "face", 0, face="dizzy").do("penny", "jump", b.w(4), dx=-1.2, dy=4.6, height=2.4).do("pops", "jump", b.w(5, 0.05), dx=1.2, dy=4.6, height=2.4).do("pops", "face", b.w(6), face="happy")
b.sfx("boing", b.w(4), 0.6).sfx("boing", b.w(5), 0.6).shot(0, (0, -3, 0, 9.6, 4, 7), 0.54, 0).shot(b.w(4, -0.05), (0, -1.6, 0, 10.4, 5, 8), 0.54, 6, "ground")

# 47
b = B('"Chip, you did it!" they yelled.', "chip_roof")
b.prop("big_nest", (0, -4.0, 0), scale=1.75, name="nest").at(penny=(-2.6, 0.4, -10), pops=(2.6, 0.4, 10))
for n, t in (("penny", 0.02), ("pops", 0.12)):
    b.do(n, "jump", t + 0.02, height=1.8).do(n, "pose", t, pose="both_arms_up", face="joy", keep=True).do(n, "face", t, face="joy")
b.fx("confetti", 0.1, 0, 0, 7).sfx("ui_confirm", 0.05, 0.8).shot(0, (0, 0.2, 0, 9.4, 3, 8.4), 0.55, 0)

# 48
b = B("So I took forty ducks to hole nineteen.", "golf_19")
b.at(chip=(2.0, 0.6, 90)).do("chip", "walk", 0.0, to=[-4.4, 0.6]).do("chip", "face", 0, face="happy")
flock(b, [(6.0 + 2.7 * i, 0.8 - 2.6 * (i % 2), 90) for i in range(8)], 0.85, walk=(-7.0, 0, 3.6)).sfx("quack", 0.1, 0.6).sfx("quack", 0.4, 0.7).sfx("quack", 0.75, 0.6).prop("windmill_sails", (-9, -10.5, 10.0), name="sails", path=[[0, -9, -10.5, 90, 10, 0], [b.end + 0.1, -9, -10.5, 90, 10, 130]])
b.shot(0, (4.0, 0, 0, 13, 5, 7.4), 0.48, 6).shot(b.w(5), (0.0, -0.4, 0, 14, 5, 8), 0.48, -8, "ground")

# 49
b = B("One hole in one, and everybody turned back.", "golf_19")
t1, t = b.w(3, 0.05), b.w(6)
b.ball(*drop(t1, (-3.2, -6, 6), CUP19)).prop("golf_flag", (*CUP19, 0.03)).sfx("ui_drop", t1 + 0.1, 1.0).fx("confetti", t1 + 0.2, -5.5, 1.5, 1.5)
for i, (n, x, y) in enumerate((("kit", 9.0, -0.6), ("gus", 4.2, 0.4), ("dot", -0.6, -0.6))):
    q = t + 0.12 * i
    b.at(**{n: (x, y, 0)}).bird("d_" + n, "duck:" + CAP[n], at=[x, y, 0], scale=1.15, hover=0.05).do(n, "unturkey", q, id="d_" + n).do(n, "pose", q + 0.05, pose="both_arms_up", face="joy", keep=True)
b.shot(0, (*CUP19, 0, 2.6, 2.6, 1.7), 0.38, 14, "high", punch=t1 + 0.1).shot(b.w(4), (4.2, 0, 0, 13, 3, 7.4), 0.45, 0, kick=t)

# 50
b = B("It only took me 212 tries.", "golf_19")
t = b.w(4)
b.at(chip=(2.0, 0.2, 0)).do("chip", "hold", 0, item="golf_club", arm="down").do("chip", "face", 0, face="pain").do("chip", "face", t, face="dizzy")
b.prop("ball_pile", (-2.6, -0.4, 0), scale=1.15, name="balls").prop("ball_pile", (6.4, -2.0, 0), scale=1.0, name="balls2")
b.sign("TRY 1", (0, 0.4, 8.2), 0.0, b.w(2), 0.75).sign("TRY 97", (0, 0.4, 8.2), b.w(2), t, 0.75).sign("TRY 212", (0, 0.4, 8.2), t, size=0.95, color="#22c55e").sfx("ui_confirm", t, 0.8).shot(0, (0.2, 0, 0, 9.6, 3, 8.8), 0.55, 0, punch=t)

# 51
b = nobody(B("But the chick stayed a duck.", "golf_19"))
b.bird("td", "duck:teal", at=[0, 0.4, 0], scale=1.0, z_keys=[[0, 0], [b.w(5), 0], [b.w(5, 0.12), 0.9], [b.w(5, 0.28), 0]], pecks=[b.w(2)], hover=0.05).sign("QUACK", (0, 0.8, 5.2), b.w(5), size=0.5, color="#ffffff").sfx("quack", b.w(5), 1.0).shot(0, (0, 0.4, 0, 4.8, 3, 5.6), 0.56, 6, "ground")

# 52
b = B("Now it follows me to school.", "school_front", (1, 0))
b.at(chip=(3.4, 0.4, 90)).do("chip", "walk", 0.0, to=[-2.6, 0.4]).do("chip", "face", 0, face="happy")
b.bird("td", "duck:teal", at=[7.0, 0.4, 90], scale=0.8, walk=[[0.0, 1.0, 0.4]], speed=4.0).sfx("quack", b.w(2), 0.7).shot(0, (1.2, 0.4, 0, 12.5, 3, 6.6), 0.52, 0)

# 53
b = B("And when my teacher calls my name, it quacks.", "cafeteria")
b.at(teacher=(3.6, 0.2, -15), chip=(-3.0, 0.2, 10)).do("teacher", "hold", 0, item="scorecard").do("teacher", "face", 0, face="talk").do("teacher", "face", b.w(7), face="shock").do("chip", "face", 0, face="happy").do("chip", "face", b.w(8), face="grin")
b.bird("td", "duck:teal", at=[0.2, 1.8, 0], scale=0.75, hover=0.04, pecks=[b.w(8)]).sign("CHIP?", (3.6, 0.6, 7.2), b.w(4), b.w(8), 0.6, "#ffffff").sign("QUACK!", (0.2, 2.2, 5.0), b.w(8), size=0.62).sfx("quack", b.w(8), 1.0)
b.shot(0, "teacher", 0.5, -8).shot(b.w(6), (0.4, 0.6, 0, 10, 3, 7.2), 0.54, 0, punch=b.w(8))

# 54
b = B("So I'm never absent.", "cafeteria")
b.at(chip=(1.6, 0.2, 0)).do("chip", "pose", 0.05, pose="both_arms_up", face="joy", keep=True).do("chip", "face", 0.05, face="joy").bird("td", "duck:teal", at=[-2.4, 0.6, -10], scale=0.9, hover=0.1)
b.sign("CHIP: HERE!", (-0.2, 0.4, 8.0), 0.03, size=0.66, color="#22c55e").sfx("ding", 0.05, 0.8).shot(0, (-0.2, 0.3, 0, 8.2, 3, 8.4), 0.58, 0)

# 55
b = B('Then I asked Penny, "Where did you get that egg?"', "chip_roof")
b.prop("big_nest", (0, -3.0, 0), name="nest").prop("egg_shell", (0, -3.0, 0.35), scale=1.35, name="shell")
b.at(chip=(3.6, 0.2, -45), penny=(-3.6, 0.2, 45)).do("chip", "face", 0, face="sus").do("chip", "point", b.w(7), xy=[0, -3]).do("penny", "face", 0, face="happy").do("penny", "face", b.w(8), face="worried")
b.shot(0, (0, -0.8, 0, 10.4, 4, 6.6), 0.54, 0).shot(b.w(5), "chip", 0.62, 14)

# 56
b = B('"I found it," she said.', "chip_roof")
b.at(penny=(-1.4, 0.2, 10)).do("penny", "pose", 0.05, pose="shrug", face="happy", keep=True).prop("egg_shell", (2.2, -1.8, 0.0), scale=1.2, name="shell").shot(0, "penny", 0.6, -6)

# 57
b = B('"In a really, really big nest."', "golf_tee")
b.at(penny=(5.2, 1.6, 20)).do("penny", "pose", b.w(2), pose={"arms.raise": [82, 82], "torso.pitch": -6}, face="shock", keep=True).do("penny", "face", 0, face="happy").do("penny", "look", 0.05, turn=20, nod=-14)
b.prop("big_nest", (-2.2, -9.0, 0), scale=4.6, name="nest", path=[[0, -2.2, -9.0, 0, 0, 0, 4.2], [b.w(3), -2.2, -9.0, 0, 0, 0, 4.2], [b.w(3, 0.14), -2.2, -9.0, 0, 0, 0, 4.9], [b.w(3, 0.28), -2.2, -9.0, 0, 0, 0, 4.7]]).prop("big_egg", (-2.2, -9.0, 4.0), scale=1.7, name="egg")
b.shot(0, (0.4, -5, 0, 18, 8, 12), 0.56, 0, kick=b.w(3)).sfx("boing", b.w(3), 0.7)

# 58
b = B("And the sky", "chip_roof")
for n, x, yw in (("chip", 2.8, -5), ("penny", -2.8, 5)):
    b.at(**{n: (x, 0.6, yw)}).do(n, "face", 0, face="worried").do(n, "look", 0.05, turn=0, nod=-24)
b.shot(0, (0, 0.4, 0, 9, 3, 11), 0.62, 0, "ground")

# 59
b = B("went dark.", "chip_roof", look="dusk")
for n, x, yw in (("chip", 3.6, -5), ("penny", -3.6, 5)):
    b.at(**{n: (x, 1.0, yw)}).do(n, "face", 0, face="terror").do(n, "shock", b.w(1))
b.bird("co", "condor", at=[0, -13, 0], scale=2.5, z_keys=[[0, 9], [b.end, -3.5]], flap=2.0).sfx("whoosh", 0.05, 1.0).sfx("thud", b.w(1), 1.0).shot(0, (0, -6, 0, 17, 6, 17), 0.62, 0, "ground", kick=b.w(1))

# 60
b = B("Follow for Episode 5.", "chip_roof", look="dusk")
for n, x, yw in (("chip", 3.6, 25), ("penny", -3.6, -25)):
    b.at(**{n: (x, 1.2, yw)}).do(n, "face", 0, face="terror").do(n, "pose", 0.05, pose="hands_on_head", face="scream", keep=True)
b.bird("co", "condor", at=[0, -12, 0], scale=2.5, z_keys=[[0, -3.5], [b.end, -3.0]], hover=0.3, flap=2.0)
b.sign("FOLLOW!", (0, -1.0, 13.4), 0.0, b.w(2), 1.1).sign("EPISODE 5", (0, -1.0, 13.4), b.w(2), size=1.1).sfx("ui_confirm", b.w(2), 0.7).shot(0, (0, -5, 0, 14, 6, 15.6), 0.62, 0, amount=0.2)

for bt in __import__("plan_writer").beats:                 # a box must fit the tall frame's width too
    fr = {"prop:" + f["name"]: f["size"] for f in bt.get("frames", [])}
    for sh in bt["shots"]:
        if sh["on"] in fr and not isinstance(sh["size"], str):
            w, _d, h = fr[sh["on"]]
            sh["size"] = round(min(sh["size"], 0.56 * h / w), 3)

save(dict(chip="chip", penny="penny", pops="pops", mayor="mulligan", teacher="teacher", earl="earl", dot="dot", gus="gus", kit="kit", max="max", ben="ben", mia="mia", kai="kai", pizza_guy="pizza_guy"), ["buddy", "jo"])
