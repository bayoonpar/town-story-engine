"""Writes plan.json for Mini Golf Town, episode 2 (Lost Ball):  python examples/mini2/make_plan.py bounce/clips/mini2"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from mini_stage import *  # noqa: E402,F401,F403
from mini_stage import B, open_clip  # noqa: E402

open_clip(sys.argv[1])

# 0 the hook: a giant ball smashes down right behind a tiny kid
b = B("In this town, it rains golf balls.", TOWN)
put(b, "ollie", 0.3, -4.6, 0, "scream").do("ollie", "run", 0, to=[0.0, 5.0], stop=False)
rain(b, -0.6, -6.6, 0.16, 2.9, (-6, 4), h=5).fx("dust", 0.18, 1.5, -5.5, 0.3, 1.0)
rain(b, 4.0, -4.0, 0.62, 2.4, (4, 3)); rain(b, -4.6, -2.6, 0.98, 2.4, (-4, 3))
b.sfx("whoosh", 0.0, 1.0).shot(0, (0, -3.6, 0, 9.5, 6, 10.5), 0.62, 0, "ground", kick=0.16).shot(b.w(5, -0.03), "ollie", 0.42, -10, "ground", follow=True, kick=0.98)
b = B("And they're bigger than me.", TOWN)
put(b, "ollie", 2.7, 0.4, -20, "terror").do("ollie", "look", 0.05, turn=20, nod=-24).do("ollie", "hop", 0.12, face="terror")
rain(b, -2.0, -0.8, 0.1, 3.4, None, T=0.2).shot(0, (0.2, 0, 0, 9.4, 4, 8.2), 0.56, 0, "ground", kick=0.1)

# 2 the rule
b = B("Every golf ball you lose falls on us.", TOWN)
t = b.w(5)
put(b, "kit", 3.0, -1.5, 40, "scream").do("kit", "run", 0, to=[-9, 0.6], stop=False)
put(b, "dot", -4.4, -6.0, -60, "scream").do("dot", "run", 0.05, to=[10, -5.4], stop=False)
put(b, "max", 0.4, 1.6, 0, "shock").do("max", "look", 0.1, turn=0, nod=-28).do("max", "pose", t, pose="hands_on_head", face="scream", keep=True)
rain(b, 5.4, -6.4, 0.3, 2.6, (6, 2)); rain(b, -5.6, -6.6, 0.95, 2.6, (-6, 2)); rain(b, 3.4, -0.4, t, 2.6, (5, 1)); rain(b, -3.4, -0.8, t + 0.28, 2.6, (-5, 1))
b.shot(0, (0, -4, 0, 17, 8, 15), 0.6, 0, "ground", kick=0.3).shot(b.w(2, -0.02), (0, -3, 0, 13, 8, 12.5), 0.6, 14, kick=0.95).shot(t - 0.16, (0, 0.6, 0, 8.4, 3, 8.0), 0.56, 0, "ground", kick=t)

# 3 the King's part of it
b = B("And if one hits your house, you work for King Putt. Forever.", TOWN)
t, k = b.w(3), b.w(6, -0.04)
put(b, "earl", -9.0, -5.8, 0, "scream").do("earl", "pose", t, pose="hands_on_head", face="scream", keep=True).do("earl", "hide", k)
rain(b, -13, -13.5, t, 3.0, (9, 5), base=10.4, h=3, end=k)
put(b, "king_putt", 1.7, -1.0, 0, "evil").do("king_putt", "point", k + 0.1, xy=[-5, 6], face="evil").do("king_putt", "pose", b.w(11), pose="hips", face="smug", keep=True)
put(b, "kit", -3.4, 0.9, 12, "cry").do("kit", "hold", k, item="golf_rake").do("kit", "face", k, face="cry")
b.sign("FOREVER", (0, -2.0, 13.6), b.w(11), size=1.0, color=RED).sfx("thud", b.w(11), 1.0)
b.shot(0, (-12, -10, 0, 13.5, 8, 15.5), 0.62, 4, "ground", kick=t).shot(k, (0, 0, 0, 9.6, 3, 11.5), 0.6, 0, "ground", punch=b.w(11))

# 4 the baker
b = B("The baker got hit.", TOWN)
t = b.w(3, -0.05)
put(b, "baker", -3.4, 1.0, 14, "happy").do("baker", "face", t - 0.18, face="shock").do("baker", "pose", t, pose="hands_on_head", face="scream", keep=True)
swap(b, "cupcake", "cupcake_flat", t, (1.6, -2.4, 0), 1.5, 1.5); rain(b, 1.6, -2.4, t, 2.6, (4, 2), base=2.2, h=3)
b.shot(0, (0, -1, 0, 9.6, 5, 9.6), 0.58, 0, "ground", kick=t)
b = B("Now he combs the King's beard.", TOWN)
put(b, "king_putt", 1.2, -0.6, 4, "smug").do("king_putt", "look", 0.1, turn=0, nod=-6)
put(b, "baker", -2.9, 1.5, 40, "sad").do("baker", "hold", 0, item="golf_rake").do("baker", "pose", 0.04, pose={"rarm.swing": 118, "rarm.raise": 8}, face="sad", keep=True)
for i in range(4):
    b.do("baker", "pose", b.w(2, -0.05 + 0.24 * i), pose={"rarm.swing": 96 if i % 2 else 124, "rarm.raise": 8}, face="worried", keep=True)
b.sfx("cloth", b.w(2), 0.8).sfx("cloth", b.w(4), 0.8).fx("sparkle", b.w(5), 1.0, 0.6, 7).shot(0, (-0.5, 0, 0, 8.6, 3, 11), 0.62, 0).shot(b.w(4, -0.03), (0.2, 0.5, 3.4, 5.6, 3, 7.0), 0.6, -10)

# 6 the teacher
b = B("My teacher got hit.", TOWN)
t = b.w(3, -0.05)
put(b, "teacher", 3.6, 1.0, -14, "happy").do("teacher", "face", t - 0.18, face="shock").do("teacher", "pose", t, pose="both_arms_up", face="scream", keep=True)
swap(b, "lunchbox", "lunchbox_flat", t, (-1.6, -1.8, 0), 1.6, 1.6); rain(b, -1.6, -1.8, t, 2.6, (-4, 2), base=1.2, h=3)
b.shot(0, (0.4, -0.8, 0, 10, 5, 8.6), 0.56, 0, "ground", kick=t)
b = B("Now she counts the King's score.", TOWN)
h = b.w(2)
put(b, "king_putt", 1.4, -1.4, 40, "smug").do("king_putt", "golf_swing", h, putt=True, face="smug")
put(b, "teacher", -2.9, 1.4, 12, "worried").do("teacher", "hold", 0, item="scorecard").do("teacher", "look", 0.1, turn=0, nod=18).do("teacher", "nod", b.w(5))
b.prop("golf_ball", (0.0, 1.2, 0.6), name="little ball", scale=1.6, path=[[0, 0, 1.2, 0, 0.6, 0, 1.6], [h, 0, 1.2, 0, 0.6, 0, 1.6], [b.end + 0.1, 3.4, 5.5, 0, 0.6, -700, 1.6]])
b.sfx("wood_knock", h, 0.8).shot(0, (-0.5, 0, 0, 8.8, 3, 11), 0.62, 0).shot(b.w(4, -0.03), "teacher", 0.6, 8)

# 8 the smallest number wins
b = B("One. Always one. Because in golf, the smallest number wins.", TOWN)
c, w = b.w(3, -0.03), b.w(9)
put(b, "king_putt", 0, -1.0, 0, "smug").do("king_putt", "pose", 0.03, pose=FINGER, face="smug", keep=True).do("king_putt", "pose", w, pose="both_arms_up", face="joy", keep=True)
put(b, "kit", 4.2, 0.4, -8, "neutral").do("kit", "face", w, face="cry"); put(b, "dot", -4.2, 0.4, 8, "neutral").do("dot", "face", w, face="cry")
b.sign("1", (0, 0.4, 11.6), 0.0, b.w(1), 1.5, GOLD).sign("1", (0, 0.4, 11.6), b.w(2), size=1.5, color=GOLD).sign("7", (4.2, 0.6, 6.4), c + 0.1, size=1.0, color=WHITE).sign("9", (-4.2, 0.6, 6.4), c + 0.25, size=1.0, color=WHITE)
b.fx("confetti", w, 0, 1, 9).sfx("ui_confirm", w, 0.9).sfx("ui_error", w + 0.15, 0.5).shot(0, (0, 0, 3.4, 5.6, 2, 10), 0.6, 0, punch=b.w(2)).shot(c, (0, 0, 0, 11.4, 3, 13.4), 0.6, 0, "ground", punch=w)

# 9 the question
b = B('"So who\'s the smallest?" I asked.', TOWN)
put(b, "king_putt", 1.8, -1.6, -8, "smug").do("king_putt", "look", 0.3, turn=14, nod=16).do("king_putt", "face", b.w(3), face="shock")
put(b, "ollie", -2.1, 0.8, 26, "sus").do("ollie", "look", 0.02, turn=14, nod=-20).do("ollie", "pose", 0.08, pose=FINGER, face="sus", keep=True)
b.sfx("ui_question", 0.05, 0.8).shot(0, (0, 0, 0, 8.6, 3, 11.4), 0.6, 0, "ground").shot(b.w(3, 0.05), "king_putt", 0.62, -8, "ground", punch=b.w(3, 0.25)).shot(b.w(4, -0.04), "ollie", "close", 10)
b = B("The King went very red.", TOWN)
t = b.w(3)
put(b, "king_putt", 0, 0, 0, "shock").do("king_putt", "hide", t); put(b, "king_red", 0, 0, 0, "furious").do("king_red", "show", t).do("king_red", "hop", t + 0.05, face="furious").do("king_red", "pose", t + 0.02, pose={"arms.swing": [30, 30], "arms.raise": [36, 36], "torso.pitch": 8}, face="furious", keep=True)
for i in range(3):
    b.fx("dust", t + 0.1 * i, (-1.8, 1.8, 0)[i], 0, 9.2, 0.45)
b.sfx("rise", 0.05, 0.9).sfx("whoosh", t, 1.0).sfx("ui_error", t, 0.8).shot(0, (0, 0, 3.6, 5.6, 2, 7.6), 0.6, 0, punch=t)

# 11 run and hide
b = B("So Ruby and I ran.", TOWN)
put(b, "ollie", 2.2, -5.0, 0, "scream").do("ollie", "run", 0, to=[2.2, 6.0], stop=False); put(b, "ruby", -2.2, -5.0, 0, "terror").do("ruby", "run", 0.03, to=[-2.2, 6.2], stop=False)
rain(b, 4.6, -5.0, 0.18, 2.6, (3, 4)); rain(b, -4.4, -4.0, 0.5, 2.6, (-3, 4)); rain(b, 0.0, -6.6, 0.78, 2.8, (0, 3))
b.shot(0, ["ollie", "ruby"], 0.42, 0, "ground", follow=True, kick=0.18)
b = B("We hid in a cupcake. Splat.", TOWN)
i_, t = b.w(4, 0.12), b.w(5)
for n, x in (("ollie", 5.0), ("ruby", -5.0)):
    sx = 1 if x > 0 else -1
    put(b, n, x, 0.6, sx * 60, "terror").do(n, "run", 0, to=[sx * 1.2, -0.8]).do(n, "hide", i_)
swap(b, "cupcake", "cupcake_flat", t, (0, -3.6, 0), 1.6, 1.6); rain(b, 0, -3.6, t, 2.8, (1.5, -1.0), base=2.0, h=1.5)
b.fx("dust", i_, 0, -0.6, 0.6, 0.7).fx("dust", t, 0, -1, 1.5, 1.4).sfx("ui_pop", i_, 0.9).sfx("hit_soft", t, 1.0).shot(0, (0, -2, 0, 10.6, 5, 11), 0.6, 0, "ground", kick=t)
b = B("We hid in a lunchbox. Crunch.", TOWN)
i_, t = b.w(4, 0.1), b.w(5)
for n, x in (("ollie", 2.5), ("ruby", -2.5)):
    sx = 1 if x > 0 else -1
    put(b, n, x, -1.9, 0, "worried").do(n, "look", 0.1, turn=-sx * 20, nod=0).do(n, "look", i_, turn=0, nod=-22).do(n, "face", i_, face="scream").do(n, "jump", t - 0.1, dx=sx * 2.6, dy=3.4, height=2.6, face="scream")
swap(b, "lunchbox", "lunchbox_flat", t, (0, -2.0, 0), 2.3, 2.3); rain(b, 0, -2.0, t, 2.8, (0, -2.0), base=1.4, h=2)
b.sfx("plate", 0.05, 0.8).sfx("metal_heavy", t, 1.0).shot(0, (0, -1.0, 0, 11.6, 5, 9.6), 0.56, 0, "ground", kick=t)

# 16 the name on the ball
b = B("Then I saw it.", TOWN)
put(b, "ollie", 0, 0.6, 0, "terror").do("ollie", "look", b.w(2), turn=-14, nod=-14).do("ollie", "face", b.w(2), face="shock").sfx("sparkle", b.w(2), 0.8).shot(0, "ollie", "close", -8, punch=b.w(2))
b = B("One ball had a name on it. Mom.", TOWN)
t = b.w(7)
n = 16
P = []
for i in range(n + 1):
    u = i / n
    e = 1 - (1 - u) ** 2
    P.append([round((t - 0.12) * u, 3), -0.8, round(-17 + 15.4 * e, 3), 0, 2.5, round(540 * (1 - e) + 0, 2), 1.0])
b.prop("ball_mom", (-0.8, -17, 2.5), name="ball", path=P + [[round(b.end + 0.1, 3), -0.8, -1.6, 0, 2.5, 0, 1.0]])
put(b, "ollie", 3.7, 0.4, -26, "sus").do("ollie", "face", t, face="shock").do("ollie", "hop", t, face="shock")
b.fx("sparkle", t, -0.8, 1.6, 5.4).sfx("wood_knock", t - 0.1, 0.8).sfx("ding", t, 1.0).shot(0, (0.6, -4, 0, 10.4, 8, 9.6), 0.56, 0, "ground").shot(t - 0.05, (-0.4, 0, 0, 7.0, 3, 6.6), 0.56, 0, punch=t)

# 18 Mom
b = B("She was up there, on hole nine, looking for us.", NINE, sizes=dict(mom=1.1))
croc(b, "half")
put(b, "mom", 2.4, 0.6, 20, "worried").do("mom", "hold", 0, item="golf_putter", arm="down").do("mom", "pose", b.w(4), pose={"larm.swing": 146, "larm.twist": 34}, face="worried", keep=True).do("mom", "look", 0.1, turn=30, nod=6).do("mom", "look", b.w(5), turn=-30, nod=6).do("mom", "walk", b.w(7, -0.1), to=[1.6, 3.4]).do("mom", "look", b.w(8), turn=24, nod=14)
b.sfx("ui_question", b.w(7), 0.7).shot(0, (1.2, -7, 0, 14, 8, 15.4), 0.62, 0, "ground").shot(b.w(7, -0.06), "mom", 0.62, 6)
b = B("One bad putt, and she'd be tiny too.", TOWN, not_shown={"putt": "said by tiny Ollie: Mom's putt comes at the end"})
t = b.w(6)
put(b, "ollie", 2.0, 0.4, -14, "worried").do("ollie", "look", 0.05, turn=10, nod=-24).do("ollie", "pose", t, pose="hands_on_head", face="terror", keep=True)
put(b, "ruby", -2.0, 0.4, 14, "worried").do("ruby", "look", 0.05, turn=-10, nod=-24).do("ruby", "pose", b.w(3), pose={"rarm.swing": 40, "rarm.raise": 22, "torso.pitch": 12}, face="terror", keep=True).do("ruby", "hop", t, face="scream")
b.sfx("ui_error", t, 0.8).shot(0, (0, 0.4, 0, 7.4, 2, 6.8), 0.56, 0, "high").shot(b.w(4, -0.02), (0, 0.4, 0, 6.6, 2, 6.0), 0.56, 0, "ground", punch=t)

# 20 the message
b = B("So Ruby wrote on the ball. Don't putt.", TOWN)
t = b.w(6, -0.06)
b.prop("ball_mom", (0.9, -1.4, 2.5), name="ball", yaw=70, hide=t).prop("ball_note", (0.9, -1.4, 2.5), name="ball note", show=t)
put(b, "ruby", -3.3, 0.9, 52, "angry").do("ruby", "hold", 0, item="marker").do("ruby", "draw", 0.12, until=round(t, 3)).do("ruby", "pose", t, pose="hips", face="smug", keep=True).do("ruby", "glide", t - 0.02, to=[-4.0, 0.3], dur=0.2).do("ruby", "turn", t - 0.05, yaw=8)
b.sfx("ui_scratch", 0.3, 0.9).sfx("ui_scratch", 0.7, 0.9).sfx("ding", t, 0.8).fx("sparkle", t, 0.9, 1.6, 5.4).shot(0, (-0.9, 0, 0, 8.6, 4, 6.8), 0.56, 0).shot(t, (-0.6, 0, 0, 8.6, 3, 6.4), 0.58, 0, punch=b.w(7))
b = B("But how do you throw a ball that's bigger than you?", TOWN)
t = b.w(8)
Q = [[0, 0.8, -1.0, 0, 2.5, 0, 1.0], [0.35, 1.3, -1.0, 0, 2.5, 0, 1.0], [0.6, 0.7, -1.0, 0, 2.5, 0, 1.0], [0.95, 1.5, -1.0, 0, 2.5, 0, 1.0], [t, 0.9, -1.0, 0, 2.5, 0, 1.0], [t + 0.25, -0.7, -0.9, 0, 2.5, 0, 1.0], [b.end + 0.1, -0.9, -0.9, 0, 2.5, 0, 1.0]]
b.prop("ball_note", (0.8, -1.0, 2.5), name="ball", path=Q)
put(b, "ollie", -3.0, 0.5, 64, "angry").do("ollie", "pose", 0.02, pose=PUSH, face="pain", keep=True).do("ollie", "face", t, face="scream").do("ollie", "glide", t, to=[-5.0, 1.3], dur=0.3).do("ollie", "turn", t, yaw=20).do("ollie", "pose", t, pose="both_arms_up", face="scream", keep=True)
b.sfx("cloth", 0.2, 0.8).sfx("cloth", 0.8, 0.8).sfx("hit_soft", t + 0.1, 0.9).shot(0, (-0.8, -0.4, 0, 8.6, 4, 6.6), 0.56, 0).shot(b.w(5, -0.02), (-1.6, -0.4, 0, 9.6, 4, 7.4), 0.56, 0, "ground", kick=t)

# 22 the idea
b = B("That's when I realized.", TOWN)
t = b.w(3)
put(b, "ollie", 0, 0.6, 0, "sus").do("ollie", "pose", 0.03, pose="think", face="sus", keep=True).do("ollie", "pose", t, pose=FINGER, face="joy", keep=True).do("ollie", "hop", t, face="joy").fx("sparkle", t, -1.2, 1.2, 6.2).sfx("ding", t, 1.0).shot(0, "ollie", "close", 10).shot(t - 0.03, "ollie", 0.62, -6, punch=t)
b = B("You don't. You make a King do it.", TOWN)
k = b.w(2, -0.02)
put(b, "ollie", 0, 9.0, 0, "smug").do("ollie", "look", 0.05, turn=-20, nod=0).do("ollie", "look", b.w(1), turn=20, nod=0).do("ollie", "hide", k)
put(b, "king_putt", 0, -7.0, 0, "angry").do("king_putt", "walk", 0, to=[0, 0.5], stop=False)
for i in range(4):
    b.sfx("thud", k + 0.05 + 0.27 * i, 0.8)
b.fx("sparkle", b.w(5), 0, 0, 11).shot(0, "ollie", 0.62, 0).shot(k, "king_putt", 0.62, 0, "ground", follow=True)

# 24 the ruler
TILT = 13.0


def seesaw(b, path=None):
    b.prop("big_pencil", (0, -0.9, 0), name="pencil", scale=2.6, yaw=90)
    return b.prop("ruler", (0, 0, 1.75), name="ruler", yaw=90, path=path or [[0, 0, 0, 90, 1.75, TILT, 1.0], [b.end + 0.1, 0, 0, 90, 1.75, TILT, 1.0]])


b = B("I put the ball on a ruler.", TOWN)
t = b.w(6)
seesaw(b).prop("ball_note", (9.5, 0, 2.0), name="ball", scale=0.72, path=[[0, 9.4, 0, 0, 1.8, 0, 0.72], [b.w(2), 7.4, 0, 0, 1.8, 0, 0.72], [t - 0.1, 5.2, 0, 0, 2.6, 0, 0.72], [t, 4.9, 0, 0, 2.5, 0, 0.72], [b.end + 0.1, 4.9, 0, 0, 2.5, 0, 0.72]])
put(b, "ollie", 8.4, 0.9, -14, "happy").do("ollie", "pose", 0.02, pose="both_arms_up", face="happy", keep=True).do("ollie", "hop", t, face="grin").do("ollie", "pose", t, pose="hips", face="smug", keep=True)
b.sfx("wood_knock", t - 0.02, 1.0).fx("dust", t, 5, 0, 0.4, 0.5).shot(0, (4.6, 0.4, 0, 10.4, 5, 7.0), 0.56, 0, punch=t)
b = B('"Hey, Shorty!" I yelled.', TOWN)
k = b.w(2, -0.12)
put(b, "ollie", -5.2, 0.9, 8, "grin").do("ollie", "pose", 0.02, pose=YELL, face="talk", keep=True).do("ollie", "hop", b.w(1), face="talk").do("ollie", "hide", k)
put(b, "king_putt", 5, -1.0, -10, "smug").do("king_putt", "look", k + 0.05, turn=-10, nod=8).do("king_putt", "hide", k + 0.3); put(b, "king_red", 5, -1.0, -10, "furious").do("king_red", "show", k + 0.3).do("king_red", "face", k + 0.3, face="furious").do("king_red", "hop", k + 0.32, face="furious")
b.sfx("ui_error", k + 0.3, 0.9).sfx("whoosh", k + 0.3, 0.8).shot(0, "ollie", 0.6, 6, punch=b.w(1)).shot(k, (5, -0.8, 3.2, 5.6, 2, 8.2), 0.6, 0, punch=k + 0.3)
b = B("The King stomped at me. He missed. Boing.", TOWN)
s1, m, z = b.w(2), b.w(5), b.w(7)
seesaw(b, [[0, 0, 0, 90, 1.75, TILT, 1.0], [z, 0, 0, 90, 1.75, TILT, 1.0], [z + 0.06, 0, 0, 90, 1.75, -TILT, 1.0], [b.end + 0.1, 0, 0, 90, 1.75, -TILT, 1.0]])
b.prop("ball_note", (4.9, 0, 2.5), name="ball", scale=0.72, path=[[0, 4.9, 0, 0, 2.5, 0, 0.72], [z, 4.9, 0, 0, 2.5, 0, 0.72], [z + 0.08, 4.9, 0, 0, 5.0, 0, 0.72], [b.end + 0.1, 4.6, 0, 0, 34, -200, 0.72]])
put(b, "king_red", -10.6, -2.6, -20, "furious").do("king_red", "hop", s1 - 0.1, face="furious").do("king_red", "jump", m - 0.2, dx=4.6, dy=2.6, height=3.0, face="furious").do("king_red", "face", z, face="shock")
put(b, "ollie", -6.0, 1.6, -6, "grin").do("ollie", "face", s1, face="scream").do("ollie", "jump", m - 0.12, dx=5.0, dy=3.0, height=1.8, face="grin")
b.fx("dust", s1 + 0.15, -10, -2, 0.3, 1.0).fx("dust", z, -6, 0, 0.5, 1.2).fx("impact", z, -6, 0.4, 1.0).sfx("thud", s1 + 0.1, 1.0).sfx("whoosh", m, 0.9).sfx("boing", z, 1.0).sfx("punch", z, 1.0)
b.shot(0, (-7.6, -0.6, 0, 9.4, 5, 11.4), 0.6, 0, "ground", kick=s1 + 0.1).shot(m - 0.04, (-1.0, 0, 0, 14.6, 5, 13), 0.6, 0, "ground", kick=z)

# 27 the flight
b = B("The ball flew up,", TOWN)
b.prop("ball_note", (0, -3, 4), name="ball", scale=0.72, path=[[0, 0.4, -3, 0, 3.0, 0, 0.72], [b.end + 0.1, 0, -4, 0, 40, -540, 0.72]])
put(b, "ollie", 2.4, 0.4, -10, "joy").do("ollie", "look", 0.02, turn=0, nod=-30).do("ollie", "pose", 0.02, pose="both_arms_up", face="joy", keep=True); put(b, "ruby", -2.4, 0.4, 10, "joy").do("ruby", "look", 0.02, turn=0, nod=-30).do("ruby", "hop", 0.1, face="joy")
b.sfx("rise", 0.0, 1.0).sfx("whoosh", 0.05, 0.9).shot(0, (0, -2, 0, 12, 6, 17), 0.62, 0, "ground")
b = B("out of the crocodile,", NINE)
t = 0.22
snap(b, "shut:mad", "wide:sneeze", t, z_keys=[[0, 0], [t - 0.04, -0.5], [t + 0.08, 0.7], [t + 0.3, 0]])
b.prop("ball_note", (0, -12, 3.6), name="ball", scale=0.34, show=round(t, 3), path=[[t, 0, -12, 0, 3.6, 0, 0.34], [t + 0.3, 0.6, -5, 0, 12.5, -300, 0.34], [b.end + 0.1, 1.4, 4, 0, 13.5, -900, 0.34]])
b.sfx("ui_pop", t, 1.0).sfx("whoosh", t, 1.0).fx("dust", t, 1, -6, 3, 1.0).shot(0, (0, -7, 0, 12.6, 6, 16.4), 0.62, 0, "ground", kick=t)
b = B("and landed at Mom's feet.", NINE, sizes=dict(mom=1.1))
t = b.w(2)
croc(b, "half")
put(b, "mom", 1.7, 0.6, -12, "worried").do("mom", "hold", 0, item="golf_putter", arm="down").do("mom", "hop", t, face="shock").do("mom", "look", t + 0.1, turn=-24, nod=24)
b.prop("ball_note", (-0.9, 2.0, 10), name="ball", scale=0.34, path=[[0, -0.6, -2, 0, 13, 700, 0.34], [t, -0.9, 2.0, 0, 0.86, 360, 0.34], [t + 0.18, -0.9, 2.3, 0, 2.2, 180, 0.34], [t + 0.36, -0.9, 2.6, 0, 0.86, 0, 0.34], [b.end + 0.1, -0.9, 2.6, 0, 0.86, 0, 0.34]])
b.fx("dust", t, -0.9, 2, 0.2, 0.5).sfx("wood_knock", t, 1.0).sfx("wood_knock", t + 0.36, 0.6).shot(0, (0.4, 1.4, 0, 7.6, 3, 8.4), 0.58, 0, "ground", kick=t)
b = B("She read it. Don't putt.", NINE, sizes=dict(mom=1.1))
k = b.w(3, -0.04)
croc(b, "half")
put(b, "mom", 0.9, 0.0, -8, "sus").do("mom", "hold", 0, item="golf_putter", arm="down").do("mom", "pose", 0.02, pose={"torso.pitch": 12, "head.nod": 6}, face="sus", keep=True)
b.prop("ball_note", (-0.7, 2.6, 0.86), name="ball", scale=0.34).sfx("ui_question", 0.05, 0.7).sfx("ding", k, 0.7).shot(0, (0.3, 1.2, 0, 5.8, 3, 6.4), 0.56, 0, "ground").shot(k, (-0.7, 2.6, 0, 2.7, 2, 2.4), 0.5, 0, punch=b.w(4))
b = B('She laughed. "Nice try, crocodile."', NINE, sizes=dict(mom=1.1))
n, c = b.w(2), b.w(4, -0.04)
croc(b, "half", "c1", hide=round(c, 3)); croc(b, "shut", "c2", show=round(c, 3), z_keys=[[c, 0], [c + 0.2, 0.7], [c + 0.4, 0]])
put(b, "mom", 0.8, 1.0, 0, "joy").do("mom", "hold", 0, item="golf_putter", arm="down").do("mom", "pose", 0.02, pose={"torso.pitch": -10, "head.nod": -14, "larm.swing": 60, "larm.twist": 40}, face="joy", keep=True).do("mom", "hop", b.w(1), face="joy").do("mom", "pose", n, pose={"larm.swing": 160, "larm.raise": -8, "head.tilt": -8}, face="smug", keep=True)
b.prop("ball_note", (-1.6, 2.4, 0.86), name="ball", scale=0.34).sfx("ui_confirm", n, 0.6).sfx("ui_question", c + 0.1, 0.9).shot(0, "mom", 0.6, 6, punch=n).shot(c, (0, -8, 0, 12.4, 6, 13.6), 0.6, 0, "ground")

# 32 she putts anyway
b = B("And then she putted.", NINE, sizes=dict(mom=1.1))
h = b.w(3, 0.06)
croc(b, "open:mad")
put(b, "mom", 2.4, 1.0, 90, "happy").do("mom", "golf_swing", h, putt=True, face="happy")
b.ball((0, h, (0, 1.0, 0), (0, 1.0, 0), 0), (h, b.end + 0.1, (0, 1.0, 0), (0, -5.5, 0), 0), scale=1.7).sfx("wood_knock", h, 1.0).sfx("rise", 0.02, 0.9).shot(0, (0.4, -2, 0, 9.6, 5, 11.0), 0.6, 0, "ground", punch=h)
b = B("Follow for Episode 3.", TOWN)
put(b, "ollie", 1.9, -3.0, -6, "scream").do("ollie", "run", 0.02, to=[2.0, 2.6]).do("ollie", "face", 0.05, face="scream"); put(b, "ruby", -1.9, -3.0, 6, "scream").do("ruby", "run", 0.06, to=[-2.0, 2.6]).do("ruby", "face", 0.05, face="scream")
b.sign("FOLLOW!", (0, -4.0, 11.4), 0.0, b.w(2), 0.95).sign("EPISODE 3", (0, -4.0, 11.4), b.w(2), size=0.95).sfx("metal_heavy", 0.02, 1.0).sfx("ui_confirm", b.w(2), 0.9)
rain(b, 0, -7.4, 0.42, 2.8, (5, 2)).shot(0, (0, -2, 0, 9.4, 6, 14), 0.62, 0, "ground", kick=0.42)

finish()
