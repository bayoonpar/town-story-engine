"""Writes plan.json for "albatross" (Golf Town, episode 2): python examples/albatross/make_plan.py bounce/clips/albatross"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from plan_writer import B, open_clip, rise, save  # noqa: E402

open_clip(sys.argv[1])
CUPBOX = (4.0, -1.0, 0.0, 2.6, 2.6, 1.7)
DB = "doublebogey"
TEE = dict(tee=(0, 0.4, 0.03), ball=(0, 0.4, 0.68))


def tee_ball(b, ball=True):
    b.prop("golf_tee_peg", TEE["tee"])
    return b.prop("golf_ball", TEE["ball"], name="ball") if ball else b


def drop(t, start, bounce=(5.4, -0.4, 0.04)):
    """Ball legs that end in the cup at time t."""
    return ((0, max(0.02, t - 0.5), start, start, 0), (max(0.02, t - 0.5), t - 0.1, start, bounce, 1.5),
            (t - 0.1, t + 0.08, bounce, (4, -1, 0.05), 0.4), (t + 0.08, t + 0.24, (4, -1, 0.05), (4, -1, -1.6), 0))


# 0 ------------------------------------------------------------------ hook
b = B("In this town, if you make an eagle, you become one. Forever.", "golf_green")
b.at(earl=(-6, 2.2, 0), dot=(-9.6, -1.4, -20), wren=(-2.4, -1.4, 20), gus=(9.4, -3.2, 0))
b.do("earl", "pose", 0, pose="both_arms_up", face="joy", keep=True).do("earl", "hop", 0).do("earl", "turkey", 0.3, id="e1")
for n in ("dot", "wren"):
    b.do(n, "face", 0, face="joy").do(n, "shock", 0.36)
b.bird("e1", "eagle", scale=1.15, scale_keys=[[0.3, 0.45], [0.6, 1.0]], z_keys=rise(0.75, 9.0, 0.9), hover=0.1)
tb = b.w(7)
b.ball(*drop(tb + 0.05, (9.2, 2, 5)))
b.do("gus", "pose", b.w(8, -0.1), pose="both_arms_up", face="joy", keep=True).do("gus", "turkey", b.w(9), id="e2")
b.bird("e2", "eagle", scale=1.1, scale_keys=[[b.w(9), 0.45], [b.w(9, 0.3), 1.0]], hover=0.12)
b.shot(0, (-6, 0.8, 0.3, 8.4, 5, 7.4), 0.55, 0, "ground", kick=0.3).shot(tb - 0.42, CUPBOX, 0.4, 20, "high", punch=tb + 0.1)
b.shot(b.w(8, -0.08), (9.4, -3.2, 0, 7.4, 4, 5.6), 0.52, 8, "ground").shot(b.w(11), (9.4, -3.0, 2.2, 3, 2, 3), 0.5, -10, "chest")
b.sfx("ui_drop", tb + 0.1).sfx("bird", 0.8, 0.8).sfx("whoosh", b.w(9), 0.8).fx("sparkle", 0.32, -6, 2.4, 3).fx("sparkle", b.w(9), 9.4, -3, 3)

# 1
b = B("I made one on Sunday.", "golf_tee")
b.at(chip=(0, 0, 0)).do("chip", "pose", 0, pose="both_arms_up", face="joy", keep=True).do("chip", "turkey", b.w(2, 0.05), id="c")
b.sign("SUNDAY", (0, -0.6, 8.8), b.w(3), size=0.8).bird("c", "eagle", scale=1.1, scale_keys=[[b.w(2), 0.45], [b.w(3, 0.1), 1.0]], hover=0.15)
b.shot(0, (0, 0, 0, 7.6, 3, 9.0), 0.66, 8, "ground").sfx("whoosh", b.w(2), 0.8).fx("sparkle", b.w(2), 0, 0.4, 3)

# 2
b = B("Now I can't hold a pencil.", "school_hall", (0, 1))
t = b.w(3, 0.1)
b.bird("c", "eagle", at=[1.2, 0, 0], hover=0.06, pecks=[b.w(5, 0.05)])
b.prop("big_pencil", (-2.6, 1.6, 3.4), scale=0.95, path=[[0, -2.6, 1.6, 20, 3.6], [t, -2.6, 1.6, 20, 3.4], [t + 0.3, -2.8, 2.0, 60, 0.02], [t + 0.42, -2.9, 2.1, 80, 0.7],
                                                        [t + 0.56, -3.0, 2.2, 100, 0.02], [b.end, -3.2, 2.4, 130, 0.02]])
b.shot(0, (0.0, 0.6, 0, 8.4, 3, 5.4), 0.55, 6).shot(b.w(4, 0.1), (-1.2, 1.4, 0, 6.6, 3, 4.6), 0.55, -14, "high").sfx("wood_knock", t + 0.3, 0.8)

# 3
b = B("I can't fit on the bus.", "school_front", (0, 1))
b.prop("bus", (2, -8.6, 0), name="bus").sign("NO BIRDS", (0, -4.0, 6.7), 0.0, size=0.62, color="#ef4444")
b.bird("c", "eagle", at=[0, -1.6, 0], scale=1.35, pecks=[b.w(2), b.w(4)], hover=0.35)
b.shot(0, (0, -1, 0, 10.5, 3, 8.2), 0.62, 10).shot(b.w(3, 0.1), (0, -1.6, 1.0, 6.4, 3, 6.0), 0.55, 0, "ground").sfx("thud", b.w(2, 0.15), 0.8).sfx("thud", b.w(4, 0.15), 0.8)

# 4
b = B("And my lunch is a fish.", "cafeteria", (0, 1))
b.at(teacher=(-3.6, -1.2, -20)).do("teacher", "face", 0, face="sus").do("teacher", "shock", b.w(5, 0.1))
b.bird("c", "eagle", at=[1.6, -0.4, 0], hover=0.06)
f = []
for k in range(8):
    f += [[round(0.24 * k, 3), 0.2, 2.8, 12 if k % 2 else -14, 0.05], [round(0.24 * k + 0.12, 3), 0.2, 2.8, 0, 0.75, 14 if k % 2 else -14]]
b.prop("fish", (0.2, 2.8, 0.05), scale=1.0, path=f).shot(0, (-0.6, 0.6, 0, 8.6, 4, 6.4), 0.58, 6).shot(b.w(4, 0.1), (0.4, 1.8, 0, 4.6, 3, 4.8), 0.55, -8, "chest", punch=b.w(5))
b.sfx("boing", b.w(5), 0.6)

# 5
b = B("And remember the Bogeyman? We turned him into sand.", "golf_green")
t1, t2 = b.w(5), b.w(7, 0.15)
b.bird("bm", "bogeyman:up:mad", at=[-7, -13.5, 0], scale=1.35, z_keys=[[t1, 0], [t2, -9.5]], hide=round(t2 + 0.1, 3)).prop("sand_pile", (-7, -13.5, 0), scale=1.7, show=round(t1 + 0.12, 3))
for k, x in enumerate((-9, -5, -7)):
    b.fx("dust", t1 + 0.14 * k, x, -11.5, 0.5 + k)
b.shot(0, (-7, -13.5, 0, 9, 5, 12), 0.62, 8, "ground").shot(b.w(4), (-7, -13.5, 0, 10, 5, 11), 0.6, -10, "chest", kick=t1).shot(t2 + 0.05, (-6.6, -13.5, 0, 11, 5, 4.4), 0.42, 6)
b.sfx("rise", 0, 0.5).sfx("whoosh", t1, 0.8).sfx("thud", t2, 0.8)

# 6
b = B("Well, his big brother found out.", "golf_green")
b.at(kit=(-3.4, -8.6, 30)).do("kit", "face", 0, face="sus").do("kit", "turn", b.w(2), yaw=150).do("kit", "turn", b.w(5), yaw=15).do("kit", "face", b.w(5), face="scream").do("kit", "shock", b.w(5, 0.05))
b.prop("sand_pile", (-7, -13.5, 0), scale=1.4).bird("db", DB + ":down:mad", at=[-6.5, -20.5, 0], scale=1.5, z_keys=[[b.w(1), -14], [b.end - 0.2, 0]])
b.shot(0, (-5.4, -11.5, 0, 8, 6, 6.4), 0.5, 10).shot(b.w(3), (-5.4, -15, 0, 12, 8, 13), 0.62, 6, "ground")
b.sfx("thud", 0.1, 0.8).sfx("thud", b.w(3), 1.0).sfx("rise", b.w(2), 0.8).fx("dust", b.w(3), -10, -17, 0).fx("dust", b.w(4), -3, -17, 0)

# 7
b = B("The Double Bogey. Two heads. Four fists. Zero patience.", "golf_green")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)
S7 = 1.5
b.bird("db", DB + ":up:mad", at=[-6.5, -13.5, 0], scale=S7, z_keys=[[0, 1.6], [0.16, 0]], hide=round(b.w(5), 3))
b.bird("db2", DB + ":reach:mad", at=[-6.5, -13.5, 0], scale=S7, show=round(b.w(5), 3), hide=round(b.w(7), 3), pecks=[b.w(5, 0.2)])
b.bird("db3", DB + ":down:mad:boss", at=[-6.5, -13.5, 0], scale=S7, show=round(b.w(7), 3), pecks=[b.w(7, 0.25)])
b.sign("DOUBLE BOGEY", (-6.5, -12.4, 15.2), b.w(1), b.w(3), 1.05, "#ef4444").fx("dust", 0.16, -9, -11, 0).fx("dust", 0.18, -4, -11, 0).sfx("thud", 0.16, 1.0).sfx("thud", b.w(5, 0.2), 0.8)
b.shot(0, (-6.5, -13.5, 0, 13.5, 5, 16.5), 0.72, 0, "ground", kick=0.16).shot(b.w(3), (-6.5, -13.2, 6.8, 11.0, 4, 6.6), 0.4, 6)
b.shot(b.w(5), (-6.5, -12, 2.4, 9.5, 5, 9.0), 0.6, -16, "ground").shot(b.w(7), (-4.3, -13, 7.9, 5.0, 4, 5.6), 0.48, 6, punch=b.w(8))

# 8
b = B("He stomped onto the golf course and grabbed my dad.", "golf_tee")
tg = b.w(7)
b.at(pops=(-4.2, 0.5, 0)).do("pops", "golf_swing", b.w(3), until=b.w(4), face="smug", **{"from": 0.0}).do("pops", "shock", b.w(5)).do("pops", "face", b.w(5), face="terror")
b.do("pops", "fly", tg, h=4.4, dur=0.35).do("pops", "pose", tg, pose="both_arms_up", face="scream", keep=True).do("pops", "face", tg + 0.05, face="scream")
b.bird("db", DB + ":down:mad", at=[12, -4.6, 90], scale=1.35, walk=[[0.0, -0.5, -4.6]], speed=9.5, hide=round(b.w(6), 3))
b.bird("db2", DB + ":reach:mad", at=[-4.2, -5.6, 0], scale=1.35, show=round(b.w(6), 3), z_keys=[[b.w(6), 1.2], [b.w(6, 0.15), 0]])
for k in range(4):
    b.sfx("thud", 0.15 + 0.33 * k, 0.8)
b.shot(0, (3.5, -4.6, 0, 10, 4, 12.5), 0.62, 25, "ground").shot(b.w(5), (-4.2, -2.6, 0, 9.4, 5, 12), 0.64, 6, "ground", kick=tg).shot(b.w(8), "pops", 0.36, 6, "chest")

# 9
b = B('"You broke my brother," said one head.', "golf_green")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).prop("sand_pile", (-1.6, -8.5, 0), scale=1.0)
b.bird("db", DB + ":down:mad:boss", at=[-6, -13, 0], scale=1.4, pecks=[b.w(0, 0.05), b.w(2)]).shot(0, (-4.0, -12.4, 7.2, 4.8, 4, 5.4), 0.55, 10).sfx("thud", 0.05, 0.5)

# 10
b = B('"So now he rakes forever," said the other.', "golf_green")
b.at(pops=(-4.2, -12.6, 10)).do("pops", "hold", 0, item="golf_rake", arm="down").do("pops", "loop", 0, kind="scrub").do("pops", "face", 0, face="sob")
b.bird("db", DB + ":down:goofy", at=[-12.0, -17, -10], scale=1.2, hover=0.12)
b.shot(0, (-13.7, -16.4, 5.6, 4.6, 4, 5.4), 0.5, -6).shot(b.w(3), (-8.2, -14.5, 0, 17, 5, 11), 0.5, 6)

# 11
b = B("But there's one secret rule.", "golf_club", (1, 1))
b.at(penny=(2.2, 0.6, 38)).do("penny", "pose", 0.1, pose={"rarm.swing": 78, "rarm.twist": 30, "torso.roll": -7}, face="sus", hold=1.6)
b.bird("c", "eagle", at=[-2.6, 0.4, -35], hover=0.06).shot(0, (0.0, 0.5, 0, 9.6, 3, 6.2), 0.52, 0).shot(b.w(3), "penny", "close", 14)

# 12
b = B("A hole in one turns every bird back.", "golf_green", (1, 0))
t1 = b.w(3, 0.05)
b.at(fogg=(-2.8, 1.0, 0), gus=(-8.2, 1.0, 0)).ball(*drop(t1, (12, 3, 6))).fx("confetti", t1 + 0.2, 4, -1, 1.5).sfx("ui_drop", t1 + 0.1).sfx("sparkle", t1 + 0.2, 0.7)
for k, (n, st) in enumerate((("fogg", "bird:#8c94a3:#3b82f6"), ("gus", "bird:#ff5a5a:#1e3a8a"))):
    t = b.w(6) + 0.1 * k
    b.bird(n, st, at=[-2.8 - 5.4 * k, 1.0, 0], hover=0.2, show=round(b.w(4), 3)).do(n, "unturkey", t, id=n).do(n, "pose", t + 0.05, pose="both_arms_up", face="joy", keep=True)
b.shot(0, CUPBOX, 0.36, 25, "high", punch=t1 + 0.1).shot(b.w(4, 0.1), (-5.5, 1.0, 0, 10, 3, 6.6), 0.5, 0)

# 13
b = B("And on a par four, it's called an albatross.", "golf_tee4")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).bird("al", "albatross", at=[-1, 0, 0], scale=1.2, show=round(b.w(5), 3), z_keys=[[b.w(5), 7.5], [b.w(8), 1.0]], hover=0.35)
b.shot(0, (7, -7, 0.6, 7, 1.5, 5.8), "group", 6).shot(b.w(5, 0.05), (-1, 0, 0.8, 10.6, 3, 8.4), 0.62, 0, "ground").sfx("bird", b.w(8), 0.9).fx("confetti", b.w(8), -1, 0, 4).sfx("whoosh", b.w(5), 0.7)

# 14
b = B("The rarest shot in golf. It beats any birdie. Even an eagle.", "golf_green", (0, 1))
b.at(gus=(8.0, -3.6, 0)).do("gus", "golf_swing", b.w(2), face="angry").do("gus", "hide", b.w(5))
b.ball((0, b.w(2), (8.0, -1.2, 0.04), (8.0, -1.2, 0.04), 0), (b.w(2), b.w(2, 0.7), (8.0, -1.2, 0.04), (-12, 4, 14), 3))
b.bird("bi", "bird:#ffd23f:#1f8a4c", at=[-3.4, 1.8, 0], scale=0.8, show=round(b.w(5), 3), z_keys=[[b.w(8, 0.1), 0], [b.w(8, 0.35), 0]], hover=0.05)
b.bird("ea", "eagle", at=[-10.2, 1.4, 0], scale=0.95, show=round(b.w(9), 3), z_keys=[[b.w(9), 3.0], [b.w(9, 0.25), 0]], hover=0.05)
b.bird("al", "albatross", at=[-6.8, -1.6, 0], scale=1.5, show=round(b.w(5), 3), hover=0.2)
b.sign("#1", (-6.8, -1.6, 9.0), b.w(6), size=0.9).shot(0, "gus", 0.44, 16, "ground", kick=b.w(2)).shot(b.w(5), (-6.8, 0, 0, 12, 4, 10.4), 0.54, 0).fx("sparkle", b.w(6), -6.8, 0, 6).sfx("ding", b.w(6), 0.6)

# 15
b = B("Only one problem. I have wings. I can't hold a club.", "golf_tee4")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).bird("c", "eagle", at=[0, 0, 0], scale=1.1, hover=0.12, pecks=[b.w(9)])
t = b.w(8, 0.05)
b.prop("golf_club", (-3.2, 1.6, 3.2), scale=1.15, path=[[0, -2.4, 2.8, 0, 3.6, 0], [t, -2.4, 2.8, 0, 3.4, 20], [t + 0.28, -2.3, 3.0, 40, 0.2, 90], [b.end, -2.3, 3.0, 50, 0.2, 90]], show=round(b.w(6), 3))
b.shot(0, (0, 0.4, 2.0, 3.4, 3, 3.6), 0.5, 8).shot(b.w(3), (0, 0, 0, 9.6, 3, 6.6), 0.58, 0, "ground").shot(b.w(6), (-1.4, 0.8, 0, 7.2, 3, 5.6), 0.56, -12, "chest").sfx("wood_knock", t + 0.28, 0.9)

POND = (-21.5, -4.5)
for who, line, shot_az, face in (("mayor", "So the Mayor tried. Splash.", 16, "smug"), ("teacher", "My teacher tried. Splash.", -14, "worried")):   # 16, 17
    b = B(line, "golf_tee4")
    n = 3 if who == "mayor" else 2
    ts = b.w(n + 1, 0.04)
    hit = max(0.35, ts - 0.42)
    b.at(**{who: (0, -1.9, 0)}).do(who, "golf_swing", hit, face=face)
    b.ball((0, hit, (0, 0.4, 0.34), (0, 0.4, 0.34), 0), (hit, ts, (0, 0.4, 0.34), (POND[0], POND[1], 0.3), 5.0), (ts, ts + 0.1, (POND[0], POND[1], 0.3), (POND[0], POND[1], -2), 0), scale=1.7)
    b.prop("splash", (POND[0], POND[1], 0), show=round(ts, 3), path=[[0, POND[0], POND[1], 0, 0, 0, 0.1], [ts, POND[0], POND[1], 0, 0, 0, 0.15], [ts + 0.16, POND[0], POND[1], 0, 0, 0, 1.45],
                                                                    [ts + 0.34, POND[0], POND[1], 0, -0.4, 0, 1.2], [ts + 0.62, POND[0], POND[1], 0, -2.5, 0, 0.7], [ts + 0.8, POND[0], POND[1], 0, -4, 0, 0.3]])
    b.shot(0, who, 0.45, shot_az, "chest", kick=hit).shot(ts - 0.14, (POND[0], POND[1], 0, 7.5, 5, 8.0), 0.5, shot_az * 0.5, "chest", kick=ts).sfx("splash", ts, 1.0).sfx("whoosh", ts, 0.7)

# 18
b = B("Hole four. Par four. One ball left.", "golf_tee4")
tee_ball(b)
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).bird("c", "eagle", at=[-3.8, -1.4, -30], scale=0.95, hover=0.05)
b.shot(0, (7, -7, 0.6, 7, 1.5, 5.8), "group", -6).shot(b.w(4), (-1.7, -0.2, 0, 7.0, 3, 5.0), 0.52, 8, "chest")

# 19
b = B("And only one person left to hit it. My best friend Penny.", "golf_tee4")
b.at(mayor=(4.4, -0.8, 20), teacher=(-0.2, -1.6, 25), penny=(-10.0, 2.0, 0)).do("mayor", "face", 0, face="sad").do("teacher", "face", 0, face="sad")
for n in ("mayor", "teacher"):
    b.do(n, "point", b.w(3), xy=[-10, 2])
b.do("penny", "face", 0, face="happy").do("penny", "wave", b.w(9)).do("penny", "face", b.w(11, 0.1), face="worried").sign("PENNY", (-10, 1.2, 7.5), b.w(11), size=0.8)
b.shot(0, (2.0, -1.2, 0, 10.0, 3, 6.6), 0.5, 6).shot(b.w(5), "teacher", "close", 18).shot(b.w(8), "penny", 0.42, 6)

# 20
b = B("She had never played golf in her life.", "golf_tee4")
tee_ball(b)
b.at(penny=(0, -1.9, 0)).do("penny", "golf_swing", b.w(4), miss=True, face="grin").do("penny", "fall", b.w(5, 0.25), face="dizzy").shot(0, "penny", 0.42, 22, "chest", kick=b.w(5, 0.25)).shot(b.w(6), (-2.6, -0.8, 0, 8.4, 5, 4), 0.42, -8, "chest")

# 21
b = B('"Which end do I hold?" she said.', "golf_tee4")
b.at(penny=(0, -1.6, 0)).do("penny", "hold", 0, item="golf_club_wrong", arm="down").do("penny", "pose", 0.02, pose={"rarm.swing": 62, "rarm.raise": 22, "head.turn": 14, "head.nod": 6}, face="sus", keep=True)
b.do("penny", "look", b.w(3), turn=-12, nod=4).do("penny", "face", b.w(2), face="worried").do("penny", "face", b.w(5), face="grin")
b.bird("c", "eagle", at=[-5.4, -2.6, -25], scale=0.9, hover=0.05, pecks=[b.w(5)]).shot(0, "penny", "medium", -8).shot(b.w(4, 0.1), (-2.6, -2.0, 0, 9.6, 3, 6.0), 0.5, 4)

# 22
b = B("The Double Bogey came running.", "golf_tee4")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).bird("db", DB + ":up:mad:goofy", at=[4.5, -17, 0], scale=1.45, walk=[[0.0, 1.0, 1.0]], speed=11)
for k in range(5):
    b.sfx("thud", 0.1 + 0.28 * k, 0.9).fx("dust", 0.1 + 0.28 * k, 4.2 - 0.7 * k, -15 + 3.0 * k, 0)
b.shot(0, (2.6, -7, 0, 12, 6, 14), 0.62, 6, "ground")

# 23
b = B("Penny closed her eyes and swung.", "golf_tee4")
b.at(penny=(0, -1.9, 0)).do("penny", "golf_swing", b.w(5, 0.05)).do("penny", "face", 0, face="terror").do("penny", "face", b.w(1), face="pain").prop("golf_tee_peg", TEE["tee"])
b.ball((0, b.w(5, 0.05), (0, 0.4, 0.3), (0, 0.4, 0.3), 0), (b.w(5, 0.05), b.w(5, 0.5), (0, 0.4, 0.3), (-20, 1.5, 11), 1))
b.shot(0, "penny", "close", 6).shot(b.w(4), "penny", 0.44, 22, "ground", kick=b.w(5, 0.05))

# 24
b = B('One head yelled, "Catch it!" The other head yelled, "Duck!"', "golf_tee4")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)
b.bird("db", DB + ":up:mad:boss", at=[-3, -3, 0], scale=1.35, hide=round(b.w(5), 3), hover=0.15).bird("db2", DB + ":down:mad:goofy", at=[-3, -3, 0], scale=1.35, show=round(b.w(5), 3), hover=0.15)
b.ball((0, b.w(5), (6, 6, 13.5), (0.5, 3.0, 13), 0.3), (b.w(5), b.end, (0.5, 3.0, 13), (-4.6, 1.5, 12.6), 0.2), scale=1.9)
b.shot(0, (-1.2, -2.4, 6.4, 6.4, 4, 7.6), 0.55, 6).shot(b.w(5), (-4.6, -2.4, 6.6, 6.0, 4, 7.2), 0.6, -8)

# 25
b = B("Bonk. They knocked each other out.", "golf_tee4")
t = b.w(3)
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).bird("db", DB + ":bonk", at=[-3, -3, 0], scale=1.35, hide=round(t, 3), z_keys=[[0, 0.7], [0.14, 0]], hover=0.12)
b.bird("db2", DB + ":ko", at=[-3, -3, 25], scale=1.35, show=round(t, 3), z_keys=[[t, 2.2], [t + 0.16, 0]])
b.fx("impact", 0.03, -3, -0.8, 11.4).fx("sparkle", b.w(1), -3, -1, 13).sfx("boing", 0.02, 1.0).sfx("punch", 0.03, 1.0).sfx("thud", t + 0.16, 1.0)
for x in (-7, -3, 1):
    b.fx("dust", t + 0.16, x, 0, 0)
b.shot(0, (-3, -2.6, 5.4, 8.6, 4, 7.6), 0.6, 0, kick=0.03).shot(t - 0.05, (-3, -5, 0, 13, 8, 6.5), 0.5, 48, "high", kick=t + 0.16)

# 26
b = B("The ball rolled, and rolled, and stopped.", "golf_green")
RIM = (4.62, -0.45, 0.04)
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)
b.ball((0, b.w(4, -0.03), (-12.2, 3.6, 0.04), (-9.0, 3.4, 0.04), 0), (b.w(4, -0.03), b.w(4), (-9, 3.4, 0.04), (-4.0, 3.0, 0.04), 0), (b.w(4), b.w(5, -0.03), (-4, 3, 0.04), (0.6, 1.6, 0.04), 0),
       (b.w(5, -0.03), b.w(5), (0.6, 1.6, 0.04), (6.8, 1.6, 0.04), 0), (b.w(5), b.w(6, 0.1), (6.8, 1.6, 0.04), RIM, 0), (b.w(6, 0.1), b.end + 0.1, RIM, RIM, 0))
b.shot(0, (-10.5, 3.5, 0, 6, 1.5, 1.2), 0.2, 20).shot(b.w(3, 0.1), (-1.5, 2.0, 0, 7, 3, 1.6), 0.24, 10, "high").shot(b.w(5, 0.02), CUPBOX, 0.4, 10, "high").sfx("tick", b.w(6), 0.8)

# 27
b = B("Right on the edge of the hole.", "golf_green")
b.at(penny=(8.8, -4.0, 15), mayor=(1.6, -4.0, -15)).ball((0, b.end + 0.1, RIM, RIM, 0))
b.do("penny", "pose", b.w(3), pose="hands_on_head", face="terror", keep=True).do("mayor", "pose", b.w(3), pose="hands_on_head", face="terror", keep=True)
b.shot(0, (4.3, -0.8, 0, 1.6, 1.6, 1.4), 0.4, 14, "chest").shot(b.w(3), (5.4, -2.6, 0, 11, 4, 7.6), 0.52, 4)

# 28
b = B("I couldn't touch it. That's cheating.", "golf_green")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).ball((0, b.end + 0.1, RIM, RIM, 0)).bird("c", "eagle", at=[8.0, 0.2, 50], scale=0.9, hover=0.05, pecks=[b.w(1)])
b.sign("NO TOUCHING!", (6.0, 0.2, 6.6), b.w(4), size=0.5, color="#ef4444").shot(0, (6.0, -0.2, 0, 6.6, 3, 5.0), 0.52, 10).shot(b.w(4), (5.8, -0.6, 0, 7.8, 3, 7.6), 0.62, -6)

# 29
b = B("But that's when I realized. Nobody said anything about wind.", "golf_green")
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0).ball((0, b.end + 0.1, RIM, RIM, 0)).bird("c", "eagle", at=[7.8, 1.0, -20], scale=1.0, hover=0.1)
b.sign("WIND?", (7.6, 0.2, 7.4), b.w(9), size=0.7).shot(0, (7.8, 1.2, 1.9, 3.0, 3, 3.0), 0.5, 6, amount=0.4).shot(b.w(5), (6.4, 0.2, 0, 8.0, 3, 7.4), 0.6, -4, "ground").sfx("ding", b.w(3), 0.8).sfx("whoosh", b.w(9), 0.7)

# 30
b = B("So I flapped. And I flapped. And it dropped.", "golf_green")
td = b.w(8, 0.05)
R2 = (4.48, -0.58, 0.04)
b.at(penny=(-1.4, -3.4, -15)).do("penny", "pose", 0, pose="both_arms_up", face="scream", keep=True).do("penny", "hop", b.w(5)).do("penny", "face", b.w(5, 0.03), face="scream")
b.bird("c", "eagle", at=[8.6, 1.6, 65], scale=1.15, hover=0.7)
b.ball((0, b.w(2), RIM, RIM, 0), (b.w(2), b.w(2, 0.12), RIM, R2, 0), (b.w(2, 0.12), b.w(5), R2, (4.6, -0.48, 0.04), 0), (b.w(5), td - 0.12, (4.6, -0.48, 0.04), R2, 0), (td - 0.12, td, R2, (4, -1, 0.04), 0),
       (td, td + 0.18, (4, -1, 0.04), (4, -1, -1.6), 0))
for k, wi in enumerate((1, 2, 4, 5)):
    b.sfx("whoosh", b.w(wi), 0.8)
b.fx("dust", b.w(2), 6.4, -3.4, 0).fx("dust", b.w(5), 6.0, -3.4, 0)
b.shot(0, (6.6, 0.4, 0, 8.6, 4, 7.2), 0.58, -4, "ground").shot(b.w(3), (7.4, 0.8, 0, 7.4, 3, 6.4), 0.6, 26, "ground").shot(b.w(6), CUPBOX, 0.38, 12, "high", punch=td + 0.1).sfx("ui_drop", td + 0.08, 1.0)

# 31
b = B("Albatross!", "golf_green", (0, 0), not_shown={"albatross": "the ALBATROSS! sign; Penny becomes one a few lines later"})
b.at(penny=(-4.8, 1.2, 0), mayor=(-7.6, -2.4, 0)).sign("ALBATROSS!", (-3.0, 0.4, 9.0), 0.04, size=0.85)
for n in ("penny", "mayor"):
    b.do(n, "pose", 0, pose="both_arms_up", face="joy", keep=True).do(n, "jump", 0.1, height=2.0)
b.bird("c", "eagle", at=[-0.6, 1.2, 0], scale=1.0, hover=0.6).fx("confetti", 0.05, -5, 1, 6).fx("confetti", 0.2, -1, 1, 6).sfx("ui_confirm", 0.05, 0.9).shot(0, (-3.2, 0.4, 0, 11, 4, 9.8), 0.56, 0, "ground")

# 32
b = B("The Double Bogey turned to sand.", "golf_green")
t1, t2 = b.w(3), b.w(5, 0.1)
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)
b.bird("bm", DB + ":up", at=[-7, -13.5, 0], scale=1.4, z_keys=[[t1, 0], [t2, -11.5]], hide=round(t2 + 0.1, 3)).prop("sand_pile", (-7, -13.5, 0), scale=2.0, show=round(t1 + 0.12, 3))
for k, x in enumerate((-10, -4, -7, -8)):
    b.fx("dust", t1 + 0.14 * k, x, -11.0, 0.5 + k)
b.sfx("whoosh", t1, 0.8).sfx("thud", t2, 0.8).shot(0, (-7, -13.5, 0, 12, 5, 14), 0.64, 8, "ground").shot(b.w(4, 0.12), (-7, -13.5, 0, 10, 6, 4.6), 0.38, -10)

# 33
b = B("My dad dropped his rake.", "golf_green")
t = b.w(2)
b.at(pops=(-5.2, -11.4, 0)).do("pops", "hold", 0, item="golf_rake", until=t, arm="down").do("pops", "face", 0, face="shock").do("pops", "pose", t + 0.05, pose="both_arms_up", face="joy", keep=True).do("pops", "hop", b.w(4))
b.prop("golf_rake", (-3.4, -10.4, 1.6), show=round(t, 3), path=[[0, -3.6, -9.6, 0, 1.8, 0], [t, -3.6, -9.6, 0, 1.8, 10], [t + 0.24, -4.6, -8.8, 60, 0.25, 90], [b.end, -4.6, -8.8, 66, 0.25, 90]])
b.shot(0, (-4.6, -10.6, 0, 7.6, 4, 6.6), 0.52, -8, "chest").sfx("wood_knock", t + 0.24, 0.9)

# 34
b = B("My feathers fell off, and I hugged him with real arms.", "golf_club", (1, 1), not_shown={"fell": "Chip bursts out of the feathers"})
t = b.w(2)
b.at(chip=(-1.5, 1, -45), pops=(1.5, 1, 45))
b.bird("c", "eagle", at=[-1.5, 1, 0], scale=0.95, hover=0.12).do("chip", "unturkey", t, id="c").do("chip", "face", t, face="joy").do("pops", "face", 0, face="joy").do("chip", "hug", b.w(6), to="pops", until=b.end + 1)
b.fx("dust", t, -1.5, 1.4, 2).fx("sparkle", t, -1.5, 1.4, 3).sfx("whoosh", t, 0.6).shot(0, (0, 1, 0, 8.6, 3, 6.4), 0.56, 0).shot(b.w(5), ["pops", "chip"], "group", 0).shot(b.w(9), ["pops", "chip"], 0.62, 0)

# 35
b = B('"Penny, you did it!" I yelled. But Penny didn\'t answer.', "golf_tee4")
b.at(chip=(3.2, 0.4, 20), penny=(-3.2, 0, 0)).do("chip", "pose", 0, pose="both_arms_up", face="joy", keep=True).do("chip", "hop", b.w(3)).do("chip", "face", b.w(6), face="confused" if False else "sus")
b.do("penny", "face", 0, face="shock").do("penny", "look", b.w(6), turn=20, nod=16).do("penny", "pose", b.w(7), pose={"arms.raise": [78, 78]}, face="terror", keep=True)
b.shot(0, "chip", "medium", 10).shot(b.w(6), "penny", 0.44, 6).shot(b.w(8, 0.05), "chip", "close", 14)

# 36
b = B("Because an albatross is a bird, too.", "golf_tee4")
t = b.w(3)
b.at(penny=(-3.2, 0, 0), chip=(2.6, -2.4, 30)).do("penny", "pose", 0, pose={"arms.raise": [80, 80]}, face="terror", keep=True).do("penny", "turkey", t, id="p").do("chip", "face", 0, face="sus").do("chip", "shock", t + 0.05)
b.bird("p", "albatross", at=[-3.2, 0, 0], scale=1.15, scale_keys=[[t, 0.45], [t + 0.35, 1.0]], hover=0.15).fx("sparkle", t, -3.2, 0.6, 3).fx("confetti", t, -3.2, 0.6, 4).sfx("whoosh", t, 0.9)
b.shot(0, "penny", 0.46, 0, "ground").shot(t - 0.1, (-1.0, -0.6, 0, 14.0, 3, 7.6), 0.5, 0, "ground")

# 37
b = B('She looked at me and said, "Squawk."', "golf_tee4")
b.at(chip=(3.6, 1.2, 45)).do("chip", "face", 0, face="shock").bird("p", "albatross", at=[-2.2, -0.6, -12], scale=1.0, hover=0.2)
b.shot(0, (1.0, 0, 0, 12, 3, 6.8), 0.5, 0).shot(b.w(3), "chip", "close", 24).shot(b.w(5), (-2.2, -0.2, 1.7, 3.6, 3, 3.6), 0.55, 6, punch=b.w(6)).sfx("bird", b.w(6, 0.04), 1.0)

# 38
b = B("Follow for Episode 3.", "golf_green", (0, 1))
b.at(chip=(-3.2, -2.4, 0), pops=(-10.8, -2.4, 0)).do("chip", "face", 0, face="shock").do("pops", "face", 0, face="shock").do("chip", "wave", b.w(1))
b.bird("p", "albatross", at=[-7, 0.6, 0], scale=1.35, z_keys=[[0, 0.3], [b.end, 3.0]], hover=0.3)
b.sign("FOLLOW!", (-7, 0.2, 12.4), 0.0, b.w(2), 1.0).sign("EPISODE 3", (-7, 0.2, 12.4), b.w(2), size=1.0).fx("confetti", b.w(2), -7, 1, 9).sfx("bird", 0.1, 1.0).sfx("ui_confirm", b.w(2), 0.7)
b.shot(0, (-7, -0.4, 0.3, 10.4, 3, 13.6), 0.66, 0, "chest", amount=0.2)

save(dict(chip="chip", penny="penny", pops="pops", mayor="mulligan", fogg="fogg", teacher="teacher", earl="earl", dot="dot", gus="gus", wren="wren", kit="kit"), ["buddy", "jo", "max"])
