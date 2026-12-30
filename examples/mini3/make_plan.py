"""Writes plan.json for Mini Golf Town, episode 3 (Don't Touch the Sand):  python examples/mini3/make_plan.py bounce/clips/mini3"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from mini_stage import *  # noqa: E402,F401,F403
from mini_stage import B as B_, open_clip  # noqa: E402

open_clip(sys.argv[1])


def B(text, set_=SAND, **kw):
    return B_(text, set_, no_pit=True, **kw)


def puffs(b, pts, z=0.3, size=0.7):
    for (t, x, y) in pts:
        b.fx("dust", t, x, y, z, size)
    return b


# 0 the hook: the sand swallows Ruby
b = B("In this town, the sand eats people.")
stuck(b, "ruby", -1.7, 0, 6, -4.5, "scream").do("ruby", "pose", 0.02, pose="both_arms_up", face="scream", keep=True).do("ruby", "sink", 0.02, to=2.4, dur=0.34).do("ruby", "sink", b.w(5), to=3.5, dur=0.8)
put(b, "ollie", 3.0, 0.8, -40, "scream").do("ollie", "pose", 0.02, pose=PULL, face="scream", keep=True).do("ollie", "hop", b.w(5), face="terror")
puffs(b, [(0.2, -1.7, 1.2), (0.24, -3.2, 0.4), (0.24, -0.2, 0.8), (0.9, -1.5, 1.4)], size=1.2).sfx("whoosh", 0.0, 1.0).sfx("rise", 0.05, 0.9).sfx("hit_soft", 0.3, 0.9)
b.shot(0, (0.3, 0.4, 0, 8.0, 3, 6.6), 0.56, 0, "ground", kick=0.22).shot(b.w(5, -0.02), (-1.5, 0.4, 0, 5.4, 2, 4.4), 0.5, 0)
b = B("First my sister. And I'm next.")
stuck(b, "ruby", -2.6, -0.6, 10, 2.9, "scream").do("ruby", "pose", 0.02, pose="both_arms_up", face="scream", keep=True).do("ruby", "sink", b.w(2), to=3.7, dur=0.5)
stuck(b, "ollie", 1.8, 0, 0, 0.6, "terror").do("ollie", "look", 0.02, turn=-20, nod=16).do("ollie", "sink", b.w(4), to=1.7, dur=0.4).do("ollie", "pose", b.w(5), pose="hands_on_head", face="scream", keep=True).do("ollie", "look", b.w(5), turn=0, nod=0)
puffs(b, [(b.w(2), -2.6, 1.0), (b.w(4), 3.0, 1.2), (b.w(5), 0.6, 1.2)]).sfx("hit_soft", b.w(2), 0.9).sfx("hit_soft", b.w(4), 1.0)
b.shot(0, (-0.4, 0.2, 0, 8.6, 2, 6.0), 0.56, 0, "ground", punch=b.w(2)).shot(b.w(3, -0.03), (1.8, 0.4, 0, 5.8, 2, 5.4), 0.54, -8, punch=b.w(5))

# 2 the rule
b = B("The bunker here is a desert.")
put(b, "ollie", 7, -7, -60, "worried").do("ollie", "run", 0, to=[-7, -5.0], stop=False); put(b, "ruby", 11, -8, -60, "worried").do("ruby", "run", 0, to=[-4, -7.6], stop=False)
b.sfx("whoosh", 0.05, 0.6).shot(0, (4, -8, 0, 20, 10, 20), 0.62, 0).shot(b.w(2, -0.03), (4, -12, 0, 30, 14, 30), 0.62, -14, "high")
b = B("And if you stand still, it swallows you. Forever.")
s1, s2, g = b.w(3), b.w(6), b.w(8)
put(b, "kit", 0, 0, 0, "neutral").prop("sand_swirl", (0, 0, 0), name="swirl", show=round(s1, 3))
b.do("kit", "look", b.w(4), turn=0, nod=28).do("kit", "face", b.w(4), face="shock").do("kit", "sink", b.w(4), to=1.4, dur=0.3).do("kit", "pose", b.w(5), pose="both_arms_up", face="scream", keep=True).do("kit", "sink", s2, to=3.7, dur=0.45).do("kit", "sink", g, to=7.6, dur=0.35)
puffs(b, [(b.w(4), 1.4, 1), (s2, 0, 1.4), (s2 + 0.15, -1.6, 1), (g, 0, 1)]).sfx("hit_soft", b.w(4), 0.8).sfx("whoosh", s2, 0.9).sfx("thud", g, 1.0).sign("FOREVER", (0, -1.0, 6.6), g, size=0.95, color=RED)
b.shot(0, (0, 0, 0, 7.4, 3, 6.8), 0.58, 0).shot(s2 - 0.05, (0, 0, 0, 8.4, 3, 8.8), 0.56, 0, "ground", punch=g)

# 4 the golfer and the mailman
b = B("A golfer stopped to find his ball. Gone.")
g = b.w(7)
b.prop("golf_ball", (2.8, -2.0, 1.6), name="his ball", scale=5.6).prop("sand_swirl", (-1.4, 0.4, 0), name="swirl", show=round(b.w(3), 3))
put(b, "max", -7.0, 1.6, 70, "neutral").do("max", "hold", 0, item="golf_putter", arm="down").do("max", "walk", 0, to=[-1.4, 0.4]).do("max", "pose", b.w(3, 0.15), pose=SEARCH, face="sus", keep=True).do("max", "turn", b.w(3, 0.15), yaw=16).do("max", "sink", b.w(5), to=1.5, dur=0.4).do("max", "face", b.w(6), face="shock").do("max", "sink", g - 0.06, to=8, dur=0.22)
puffs(b, [(b.w(5), -1.4, 1.6), (g, -1.4, 1.2), (g + 0.08, -0.4, 1.4)]).sfx("hit_soft", b.w(5), 0.8).sfx("ui_pop", g, 1.0).sfx("thud", g, 0.8).shot(0, (0, -0.6, 0, 10.2, 5, 7.4), 0.56, 0).shot(b.w(5, -0.02), (0, -0.6, 0, 9.0, 4, 6.2), 0.56, 0, "ground", punch=g)
b = B("The mailman stopped to wave. Gone.")
g = b.w(5)
b.prop("sand_swirl", (0, 0.4, 0), name="swirl", show=round(b.w(2), 3))
put(b, "mailman", 4.6, 0.4, -80, "happy").do("mailman", "walk", 0, to=[0, 0.4]).do("mailman", "turn", b.w(2), yaw=0).do("mailman", "wave", b.w(2, 0.1), face="joy").do("mailman", "sink", b.w(4), to=2.0, dur=0.35).do("mailman", "sink", g - 0.06, to=8, dur=0.22)
puffs(b, [(b.w(4), 0, 1.6), (g, 0, 1.4), (g + 0.08, 1.2, 1.2)]).sfx("hit_soft", b.w(4), 0.8).sfx("ui_pop", g, 1.0).sfx("thud", g, 0.8).shot(0, (0.4, 0, 0, 7.6, 3, 6.8), 0.58, 0).shot(b.w(4, -0.02), (0, 0, 0, 6.6, 3, 6.0), 0.56, 0, "ground", punch=g)

# 6 Mom
b = B("And Mom?")
put(b, "ollie", 1.7, 0.5, -10, "worried").do("ollie", "look", 0.05, turn=-24, nod=0).do("ollie", "face", b.w(1), face="shock"); put(b, "ruby", -1.9, 0.5, 10, "worried").do("ruby", "look", 0.05, turn=24, nod=0).do("ruby", "face", b.w(1), face="shock")
b.prop("ball_mom", (0, -4.0, 2.5), name="ball").sfx("ui_question", 0.1, 0.9).shot(0, (0, 0.5, 0, 7.6, 2, 6.6), 0.56, 0, punch=b.w(1))
b = B("Mom missed her putt.", NINE, sizes=dict(mom=1.1))
h = b.w(1)
croc(b, "open:mad")
put(b, "mom", 2.4, 1.0, 90, "happy").do("mom", "golf_swing", h, putt=True, face="happy").do("mom", "face", b.w(2), face="shock").do("mom", "turn", b.w(2), yaw=30)
b.ball((0, h, (0, 1.0, 0), (0, 1.0, 0), 0), (h, h + 0.7, (0, 1.0, 0), (-4.6, -3.6, 0), 0), (h + 0.7, b.end + 0.1, (-4.6, -3.6, 0), (-5.2, 0.5, 0), 0), scale=1.7)
b.sfx("wood_knock", h, 1.0).sfx("ui_error", b.w(3), 0.9).shot(0, (-0.4, -1.5, 0, 10.6, 5, 10.6), 0.6, 0, "ground", punch=b.w(3))
b = B("Now she was tiny, right in the middle of the sand.")
t = b.w(5)
put(b, "mom", 0, -1.0, 0, "scream").do("mom", "drop", t, height=26).do("mom", "face", t + 0.3, face="dizzy").do("mom", "get_up", t + 0.55)
b.sfx("cartoon_fall", 0.05, 0.8).sfx("thud", t, 1.0).shot(0, (0, -3, 0, 16, 8, 17), 0.62, 0, "ground").shot(t - 0.1, (0, -0.6, 0, 9, 4, 7.6), 0.56, 0, kick=t)
b = B("So she danced. She had been dancing for three hours.")
c = b.w(3, -0.04)
put(b, "mom", 0, 0, 0, "worried")
dance(b, "mom", 0.05, b.end, "worried", 0.26).do("mom", "face", b.w(2), face="joy").do("mom", "face", c, face="pain").do("mom", "face", b.w(9), face="dizzy")
b.sign("3 HOURS", (0, -1.0, 8.0), b.w(8), size=0.9, color=WHITE).sfx("ding", b.w(8), 0.8)
for i in range(6):
    b.fx("dust", 0.15 + 0.4 * i, (-1.2, 1.2)[i % 2], 1.0, 0.2, 0.4)
b.shot(0, (0, 0, 0, 6.8, 3, 7.0), 0.58, 0).shot(c, (0, 0, 2.2, 5.0, 2, 4.6), 0.5, 12).shot(b.w(7, -0.03), (0, 0, 0, 7.6, 3, 10.4), 0.6, 0, "ground", punch=b.w(9))
b = B('"Keep moving!" I yelled.')
put(b, "ollie", 0, 0.6, 0, "talk").do("ollie", "pose", 0.02, pose=YELL, face="talk", keep=True)
for t in (0.05, b.w(1), b.w(3)):
    b.do("ollie", "hop", t, face="talk")
b.shot(0, "ollie", 0.56, -8, punch=b.w(1))
b = B("Ruby and I ran to save her.")
put(b, "ollie", 2.9, -7, 0, "angry").do("ollie", "run", 0, to=[2.9, 5], stop=False); put(b, "ruby", -2.6, -6.4, 0, "angry").do("ruby", "run", 0, to=[-2.6, 6], stop=False)
puffs(b, [(0.25 * i, (2.3, -2.3)[i % 2], -7 + 2.2 * i) for i in range(5)], size=0.5).sfx("whoosh", 0.05, 0.8).shot(0, ["ollie", "ruby"], 0.42, 0, "ground", follow=True)

# 14 the ant
b = B("Then the sand shook.")
t = b.w(3)
put(b, "ollie", 2.7, 0.6, -10, "sus").do("ollie", "look", b.w(1), turn=-20, nod=20); put(b, "ruby", -2.7, 0.6, 10, "sus").do("ruby", "look", b.w(1), turn=20, nod=20)
for i in range(5):
    for n in ("ollie", "ruby"):
        b.do(n, "pose", t + 0.09 * i, pose={"torso.roll": 7 if i % 2 else -7, "arms.raise": [40, 40]}, face="terror", keep=True)
puffs(b, [(t + 0.08 * i, -5 + 2.4 * i, -3.0 + (i % 2)) for i in range(5)], size=1.0).sfx("thud", t, 1.0).sfx("thud", t + 0.22, 1.0).sfx("rise", 0.1, 0.8).shot(0, (0, 0, 0, 9.6, 3, 7.4), 0.56, 0, "ground", kick=t)
b = B("Something was chasing us.")
put(b, "ollie", 2.5, -9, 0, "terror").do("ollie", "run", 0, to=[2.5, 1], stop=False); put(b, "ruby", -2.5, -9, 0, "terror").do("ruby", "run", 0, to=[-2.5, 1.4], stop=False)
ant(b, "", at=(0, -25, 0), walk=[[0, 0, -3]], speed=9.0, z_keys=[[0, -5.6], [b.end, -4.6]], legs_on=True)
puffs(b, [(0.12 * i, 0, -20 + 1.05 * i) for i in range(12)], size=1.1).sfx("whoosh", 0.1, 0.8).shot(0, (0, -5, 0, 11, 8, 11), 0.6, 0, "ground")
b = B("An ant.")
ant(b, "open:mad", at=(0, -6, 0), z_keys=[[0, -7], [0.2, 1.6], [0.36, 0]])
puffs(b, [(0.03, 0, -3), (0.1, 2.5, -4), (0.14, -2.5, -4)], size=1.4).sfx("cannon_boom", 0.05, 1.0).shot(0, (0, -4, 0, 9.4, 8, 9.6), 0.6, 0, "ground", kick=0.12)
b = B("As big as a horse.")
t = b.w(4)
ant(b, "mad", at=(-2.2, -5.0, -24))
put(b, "ollie", 3.6, 0.0, -30, "shock").do("ollie", "look", 0.04, turn=-30, nod=-18).do("ollie", "pose", t, pose="hands_on_head", face="scream", keep=True)
b.sfx("thud", t, 0.9).shot(0, (0, -3, 0, 13, 8, 8.6), 0.56, 0, punch=t)
b = B("We ran faster.")
put(b, "ollie", 2.3, -6, 0, "scream").do("ollie", "run", 0, to=[2.3, 7], stop=False); put(b, "ruby", -2.3, -6, 0, "scream").do("ruby", "run", 0, to=[-2.3, 7.4], stop=False)
puffs(b, [(0.2 * i, (2.3, -2.3)[i % 2], -6 + 2.4 * i) for i in range(5)], size=0.5).sfx("whoosh", 0.03, 1.0).shot(0, ["ollie", "ruby"], 0.42, 0, "ground", follow=True)
b = B("The ant ran faster.")
ant(b, "open:mad", at=(0.6, -20, 0), walk=[[0, 0, 0]], speed=15.0, leg_rate=5)
put(b, "ollie", 3.8, 1.0, 0, "scream").do("ollie", "run", 0.0, to=[3.6, 11], stop=False); put(b, "ruby", -3.8, 1.0, 0, "scream").do("ruby", "run", 0.0, to=[-3.6, 11], stop=False)
puffs(b, [(0.12 * i, (2, -2)[i % 2], -16 + 1.8 * i) for i in range(8)], size=0.9).sfx("whoosh", 0.03, 1.0).shot(0, (0, -4, 0, 10.6, 8, 9.6), 0.6, 0, "ground")

# 20 surfing: along the diagonal, towards the camera and to the right
D = (-math.sin(math.radians(50)), math.cos(math.radians(50)))


def surf(b, riders, start, dist, t0=0.0, t1=None, z=1.15):
    t1 = b.end if t1 is None else t1
    e = (start[0] + D[0] * dist, start[1] + D[1] * dist)
    keys = [[0, start[0], start[1], 50, 0.0, 0, 1.0]] + ([[t0, start[0], start[1], 50, 0.0, 0, 1.0]] if t0 > 0 else [])
    n = 8
    for i in range(1, n + 1):
        u = i / n
        keys.append([round(t0 + (t1 + 0.1 - t0) * u, 3), start[0] + D[0] * dist * u, start[1] + D[1] * dist * u, 50 + (5 if i % 2 else -5), 0.12 * (i % 2), 0, 1.0])
        b.fx("dust", t0 + (t1 - t0) * (u - 0.06), start[0] + D[0] * (dist * u - 5), start[1] + D[1] * (dist * u - 5), 0.3, 0.8)
    b.prop("tee_board", (start[0], start[1], 0), name="golf tee", path=keys)
    for (n_, off, face) in riders:
        b.d["place"][n_] = [start[0] + D[0] * off, start[1] + D[1] * off, 50, -z]
        b.do(n_, "face", 0, face=face).do(n_, "pose", 0.02, pose=SURF, face=face, keep=True).do(n_, "look", 0.03, turn=-34, nod=0)
        b.do(n_, "glide", t0, to=[e[0] + D[0] * off, e[1] + D[1] * off], dur=round(t1 - t0 + 0.1, 3))
    return b


b = B("So we jumped on a golf tee, and we surfed.", contacts=[["ollie", "ruby", 0, 9]])
j, c = b.w(2), b.w(7, -0.04)
s0 = (4.6, -5.2)
surf(b, [("ollie", 2.3, "grin"), ("ruby", -2.4, "joy")], s0, 11, t0=c)
ant(b, "open:mad", at=(17, -19, 50), walk=[[c, 9, -12]], speed=8.0, leg_rate=5)
for n in ("ollie", "ruby"):
    x, y = b.d["place"][n][:2]
    b.d["place"][n] = [x + 3.4, y + 1.6, 50, 0.0]
    b.do(n, "glide", j, to=[x, y], dur=0.3).do(n, "sink", j, to=-3.4, dur=0.16).do(n, "sink", j + 0.18, to=-1.15, dur=0.16)
b.fx("dust", j + 0.36, s0[0], s0[1] + 1.5, 0.3, 1.0).sfx("whoosh", j, 0.8).sfx("wood_knock", j + 0.34, 0.9).sfx("rise", c, 0.9).sfx("whoosh", c, 1.0)
b.shot(0, (5.0, -4.6, 0, 11.6, 6, 9.4), 0.58, 0, "ground", kick=j + 0.34).shot(c, (0.6, -2.6, 0, 12.4, 6, 10), 0.58, 0, "ground")
b = B("We grabbed Mom.", contacts=[["mom", "ollie", "w0-0.3", 9], ["mom", "ruby", "w0-0.3", 9]])
t = b.w(1)
surf(b, [("ollie", 2.7, "joy"), ("ruby", -2.7, "joy")], (6.4, -5.4), 9)
u = (t + 0.05) / (b.end + 0.1)
mx, my = 6.4 + D[0] * 9 * u, -5.4 + D[1] * 9 * u
b.d["place"]["mom"] = [mx, my, 20, 0.0]
b.do("mom", "pose", 0.02, pose="both_arms_up", face="joy", keep=True).do("mom", "sink", t - 0.06, to=-2.4, dur=0.12).do("mom", "sink", t + 0.1, to=-1.15, dur=0.14).do("mom", "glide", t + 0.05, to=[6.4 + D[0] * 9, -5.4 + D[1] * 9], dur=round(b.end + 0.1 - t - 0.05, 3))
b.sfx("ding", t, 1.0).sfx("whoosh", 0.03, 0.8).fx("sparkle", t, mx, my + 1, 6).shot(0, (2.4, -2.6, 0, 12.6, 6, 9), 0.56, 0, "ground", punch=t)
b = B("We were nearly out.")
put(b, "mom", 0, -3.4, 0, "joy").do("mom", "run", 0, to=[0, 5], stop=False); put(b, "ollie", 3.8, -5.0, 0, "joy").do("ollie", "run", 0, to=[3.8, 4], stop=False); put(b, "ruby", -3.8, -5.6, 0, "joy").do("ruby", "run", 0, to=[-3.8, 3], stop=False)
b.sign("EXIT", (0, -6.0, 9.4), 0.0, size=0.9, color=GREEN).sfx("ui_confirm", b.w(3), 0.6).shot(0, (0, -2, 0, 11.4, 6, 11.6), 0.6, 0, "ground")

# 23 Ruby gets stuck
b = B("Then Ruby's shoe got stuck.", not_shown={"shoe": "Ruby's own shoe, seen close up in the sand"})
t = b.w(4)
put(b, "ruby", 0, -5.6, 0, "joy").do("ruby", "run", 0, to=[0, 0.4]).do("ruby", "sink", t, to=0.8, dur=0.15).do("ruby", "face", t, face="shock").do("ruby", "look", t + 0.1, turn=0, nod=28)
b.prop("sand_swirl", (0, 0.4, 0), name="swirl", show=round(t, 3)).fx("dust", t, 0, 1.6, 0.3, 0.9).sfx("hit_soft", t, 1.0).shot(0, (0, -0.6, 0, 7.0, 4, 6.8), 0.56, 0, "ground").shot(t - 0.06, (0, 0.6, 0, 4.6, 2, 3.0), 0.44, 10, punch=t)
b = B("One. Two. Three.")
stuck(b, "ruby", 0, 0.4, 0, 0.8, "shock").do("ruby", "pose", 0.02, pose={"arms.raise": [60, 60]}, face="terror", keep=True)
for i in range(3):
    t = b.w(i)
    b.do("ruby", "sink", t, to=1.2 + 0.5 * i, dur=0.1).fx("dust", t, (1.4, -1.4, 0)[i], 1.6, 0.2, 0.6).sfx("wood_knock", t, 1.0)
    b.sign(str(i + 1), (0, -0.6, 7.6), t, b.w(i + 1) if i < 2 else None, 1.5, (WHITE, GOLD, RED)[i])
b.shot(0, (0, 0.2, 0, 6.4, 2, 8.8), 0.52, 0)
b = B("She sank.")
stuck(b, "ruby", -1.4, 0.4, 0, 2.2, "scream").do("ruby", "pose", 0.02, pose="both_arms_up", face="scream", keep=True).do("ruby", "sink", b.w(1, -0.05), to=3.4, dur=0.25)
put(b, "ollie", 5.4, 1.0, -70, "scream").do("ollie", "run", 0, to=[2.5, 0.9])
b.fx("dust", b.w(1), -1.4, 2, 0.3, 1.2).sfx("whoosh", b.w(1), 1.0).shot(0, (0.4, 0.4, 0, 7.8, 3, 6.4), 0.56, 0, "ground", kick=b.w(1))
b = B("I pulled. Nothing.")
stuck(b, "ruby", -1.6, 0.2, 20, 3.4, "cry").do("ruby", "pose", 0.02, pose={"larm.swing": 150, "larm.raise": 40, "rarm.swing": 165}, face="cry", keep=True)
put(b, "ollie", 2.7, 0.8, -62, "pain").do("ollie", "pose", 0.02, pose=PULL, face="pain", keep=True).do("ollie", "pose", b.w(1), pose={"arms.swing": [90, 90], "torso.pitch": -28}, face="pain", keep=True).do("ollie", "face", b.w(2), face="worried")
b.sfx("cloth", b.w(1), 0.9).sfx("ui_error", b.w(2), 0.7).shot(0, (0.4, 0.4, 0, 8.0, 3, 6.4), 0.56, 0, punch=b.w(1))
b = B("I pulled harder. Nothing.")
stuck(b, "ruby", -1.6, 0.2, 20, 3.5, "scream").do("ruby", "pose", 0.02, pose={"larm.swing": 150, "larm.raise": 40, "rarm.swing": 165}, face="scream", keep=True).do("ruby", "sink", b.w(3), to=3.9, dur=0.2)
put(b, "ollie", 2.7, 0.8, -62, "furious")
for i in range(4):
    b.do("ollie", "pose", b.w(1) + 0.16 * i, pose={"arms.swing": [90, 90], "torso.pitch": -34 if i % 2 else -14}, face="scream", keep=True)
b.do("ollie", "face", b.w(3), face="cry").fx("dust", b.w(3), -1.6, 1.6, 0.3, 0.9).sfx("cloth", b.w(1), 1.0).sfx("cloth", b.w(2), 1.0).sfx("ui_error", b.w(3), 0.9).shot(0, (0.6, 0.4, 0, 7.6, 3, 6.2), 0.56, 14, "ground", punch=b.w(2))

# 30 the idea
b = B("That's when I realized.")
t = b.w(3)
put(b, "ollie", 0, 0.6, 0, "cry").do("ollie", "look", 0.05, turn=24, nod=0).do("ollie", "face", t, face="shock").do("ollie", "pose", t, pose=FINGER, face="shock", keep=True).fx("sparkle", t, -1.2, 1.2, 6.2).sfx("ding", t, 1.0).shot(0, "ollie", "close", 10, punch=t)
b = B("The ant never sinks.")
ant(b, "", at=(6.5, -6.0, 55), walk=[[0, -4, 0.4]], speed=5.0)
for i in range(5):
    b.sfx("wood_knock", 0.1 + 0.2 * i, 0.5)
b.shot(0, (1.4, -3, 0, 13.4, 8, 8.4), 0.56, 0, "ground")
b = B("So I did the scariest thing ever.")
put(b, "ollie", 0, 0.5, 0, "terror").do("ollie", "pose", 0.1, pose="hands_on_face", face="terror", keep=True).do("ollie", "pose", b.w(4), pose="rest", face="angry", keep=True).do("ollie", "nod", b.w(5)).sfx("rise", 0.05, 0.9).shot(0, "ollie", 0.6, 8).shot(b.w(4, -0.03), "ollie", "close", -6)
b = B("I stopped running, and I waved.")
s1, w = b.w(1), b.w(5)
put(b, "ollie", 1.6, -6.0, 0, "worried").do("ollie", "run", 0, to=[1.0, 0.4]).do("ollie", "wave", w - 0.1, face="happy").do("ollie", "sink", w, to=0.9, dur=0.4)
b.prop("sand_swirl", (1.0, 0.4, 0), name="swirl", show=round(w - 0.2, 3)).sfx("hit_soft", w, 0.8).shot(0, (0.8, -1.4, 0, 8, 5, 7.6), 0.56, 0, "ground").shot(b.w(3, -0.02), (1.0, 0.4, 0, 6.4, 3, 6.6), 0.56, 0, punch=w)
b = B("The ant ran right at me.")
stuck(b, "ollie", 2.8, 1.4, 0, 0.9, "terror").do("ollie", "look", 0.05, turn=30, nod=-4).do("ollie", "pose", b.w(3), pose="cover", face="terror", keep=True)
ant(b, "open:mad", at=(-2.0, -26, 0), walk=[[0, -1.6, -4.4]], speed=round(21.6 / max(0.6, b.end - 0.05), 2), leg_rate=5)
puffs(b, [(0.14 * i, (0, -4)[i % 2], -22 + 2.0 * i) for i in range(8)], size=0.9).sfx("rise", 0.03, 1.0).sfx("whoosh", b.w(3), 1.0).shot(0, (0, -3, 0, 11, 8, 9.8), 0.6, 0, "ground")
b = B("It opened its mouth.")
t = b.w(1)
ant_snap(b, "mad", "open:mad", t, at=(0, -4.5, 0), z_keys=[[0, 0], [t, 0.5], [t + 0.25, 0]])
b.sfx("ui_pop", t, 1.0).shot(0, (0, -1, 1.6, 5.6, 3, 6.4), 0.54, 0, punch=t).shot(b.w(3, -0.02), (0, 0, 2.4, 3.6, 2, 3.4), 0.5, 0)
b = B("And it pulled Ruby out.")
t = b.w(2)
ant(b, "open", at=(0, -9.6, 0), s=1.6, z_keys=[[0, -1.2], [t, -1.2], [t + 0.25, 0.9], [t + 0.6, 0]])
stuck(b, "ruby", 0, -0.2, 0, 3.4, "scream").do("ruby", "pose", 0.02, pose="both_arms_up", face="scream", keep=True).do("ruby", "sink", t, to=-2.0, dur=0.25).do("ruby", "face", t + 0.2, face="shock").do("ruby", "sink", b.w(4), to=-1.0, dur=0.25)
b.fx("dust", t, 0, 1.0, 0.3, 1.4).fx("dust", t + 0.08, 1.6, 0.8, 0.3, 1.0).sfx("ui_pop", t + 0.05, 1.0).sfx("whoosh", t, 0.9).shot(0, (0, -2, 0, 10.4, 6, 11.6), 0.6, 0, "ground", kick=t + 0.05)

# 38 it was helping
b = B("It was never hunting us.")
ant(b, "", at=(0, -6.6, 0))
put(b, "ollie", 3.7, 0.6, -14, "shock").do("ollie", "look", b.w(1), turn=-34, nod=-14).do("ollie", "face", b.w(3), face="happy"); put(b, "ruby", -3.7, 0.6, 14, "shock").do("ruby", "look", b.w(1), turn=34, nod=-14).do("ruby", "face", b.w(3), face="happy")
b.sfx("ui_question", b.w(1), 0.6).shot(0, (0, -2, 0, 11.6, 6, 9.4), 0.58, 0, "ground")
b = B("It was helping.")
t = b.w(2)
ant(b, "happy", at=(0, -6.6, 0), z_keys=[[0, 0], [t, 0.6], [t + 0.25, 0]])
for i, n in enumerate(("max", "mailman")):
    x = (4.2, -4.2)[i]
    b.d["place"][n] = [x, 0.2, 0, 7.5]
    b.prop("sand_swirl", (x, 0.2, 0), name="swirl%d" % i)
    b.do(n, "face", 0, face="joy").do(n, "pop", t - 0.2 + 0.12 * i).do(n, "pose", t + 0.1 + 0.12 * i, pose="both_arms_up", face="joy", keep=True).sfx("ui_pop", t - 0.1 + 0.12 * i, 1.0)
b.sfx("ui_confirm", t, 0.9).fx("sparkle", t, 0, 0, 7.6).shot(0, (0, -2, 0, 12.4, 6, 9.6), 0.58, 0, "ground", punch=t)
b = B("Then it held out its leg.")
t = b.w(2)
ant_snap(b, "happy", "happy:watch:leg", t, at=(0.8, -5.4, 0))
b.sfx("cloth", t, 0.9).sfx("sparkle", t + 0.05, 0.8).shot(0, (0, -2, 0, 9.0, 6, 8.6), 0.58, 0, punch=t)
b = B("And on its leg was a watch.")
t = b.w(6)
ant(b, "happy:watch:leg", at=(2.4, -4.0, 0))
b.fx("sparkle", t, 0.2, 0.6, 5.6).sfx("ding", t, 1.0).shot(0, (0.6, -1, 2.0, 6.4, 3, 5.0), 0.5, 0).shot(b.w(4, -0.02), (-0.35, -0.4, 3.3, 2.9, 2, 2.6), 0.5, 0, punch=t)
b = B("My dad's watch.")
ant(b, "happy:watch:leg", at=(0.6, -6.6, 0))
put(b, "ollie", 3.6, 0.8, -10, "shock").do("ollie", "face", b.w(1), face="teary").do("ollie", "hop", b.w(1), face="shock"); put(b, "ruby", -3.8, 0.8, 10, "shock").do("ruby", "pose", b.w(2), pose="hands_on_head", face="shock", keep=True)
b.sfx("thud", b.w(1), 0.9).sfx("rise", 0.02, 0.8).shot(0, (0, -1.4, 0, 11.2, 5, 9.2), 0.58, 0, "ground", punch=b.w(1))
b = B("Follow for Episode 4.")
ant(b, "happy:watch:leg", at=(0, -7.4, 0), z_keys=[[0, 0], [0.25, 0.7], [0.5, 0], [b.w(2), 0], [b.w(2) + 0.25, 0.7], [b.w(2) + 0.5, 0]])
put(b, "ollie", 3.7, -0.2, -10, "grin").do("ollie", "wave", 0.1, face="grin"); put(b, "ruby", -3.7, -0.2, 10, "joy").do("ruby", "hop", b.w(2), face="joy")
b.sign("FOLLOW!", (0, -4.0, 11.6), 0.0, b.w(2), 0.95).sign("EPISODE 4", (0, -4.0, 11.6), b.w(2), size=0.95).sfx("ui_confirm", b.w(2), 0.9).shot(0, (0, -2, 0, 10.8, 6, 14.2), 0.62, 0, "ground", punch=b.w(2))

finish(extras=("buddy", "jo"))
