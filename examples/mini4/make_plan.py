"""Writes plan.json for Mini Golf Town, episode 4 (The Gimme):  python examples/mini4/make_plan.py bounce/clips/mini4"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from mini_stage import *  # noqa: E402,F401,F403
from mini_stage import B as B_, open_clip  # noqa: E402

open_clip(sys.argv[1])
BOW = {"arms.swing": [60, 60], "arms.raise": [30, 30]}
HANDS = {"arms.swing": [92, 92], "arms.raise": [-6, -6]}
DISPLAY = {"arms.swing": [150, 150], "arms.raise": [18, 18]}


def B(text, set_=GREEN_, **kw):
    return B_(text, set_, no_pit=True, **kw)


def poof(b, t, x, y, z=2.5, big=0.9):
    return b.fx("dust", t, x, y, z, big).fx("dust", t, x, y + 0.8, z + 1.2, 0.6 * big).fx("sparkle", t, x, y + 1, z + 3).sfx("ui_pop", t, 1.0)


# 0 the hook: a golden dad crashes down
b = B("In this town, one word turned my dad into gold.")
b.d["place"]["dad_gold"] = [0, -1.6, 0, -16]
b.do("dad_gold", "face", 0, face="shock").do("dad_gold", "pose", 0, pose=OPEN_ARMS, face="shock", keep=True).do("dad_gold", "sink", 0.0, to=0.0, dur=0.24)
put(b, "ollie", 3.6, 0.8, -18, "shock").do("ollie", "hop", 0.24, face="scream").do("ollie", "pose", 0.4, pose="hands_on_head", face="scream", keep=True); put(b, "ruby", -3.6, 0.8, 18, "shock").do("ruby", "hop", 0.26, face="cry").do("ruby", "pose", 0.42, pose="hands_on_face", face="cry", keep=True)
b.fx("dust", 0.22, 0, 0, 0.3, 1.5).fx("impact", 0.22, 0, 0, 0.4).fx("sparkle", 0.3, 0.8, 0, 5.8).sfx("metal_heavy", 0.2, 1.0).sfx("thud", 0.2, 1.0).sfx("ding", b.w(1), 0.7).shot(0, (0, -0.8, 0, 10.4, 4, 9.4), 0.58, 0, "ground", kick=0.22).shot(b.w(5, -0.03), (0, -1, 0.6, 7.0, 3, 6.6), 0.56, 0, punch=b.w(9))
b = B("And he just blinked.")
t = b.w(3)
put(b, "dad_gold", 0, 0, 0, "shock").do("dad_gold", "pose", 0, pose=OPEN_ARMS, face="shock", keep=True).do("dad_gold", "face", t, face="sleep").do("dad_gold", "face", t + 0.17, face="shock").do("dad_gold", "face", t + 0.36, face="sleep").do("dad_gold", "face", t + 0.5, face="worried")
b.sfx("ui_pop", t, 0.8).sfx("ui_pop", t + 0.36, 0.8).sfx("rise", 0, 0.7).shot(0, (0, 0.4, 3.5, 3.2, 1, 3.0), 0.5, 0, punch=t)

# 2 the rule
b = B("That word is gimme. Say it, and you get anything you want.", TOWN)
g, a = b.w(3), b.w(9)
put(b, "kit", -2.8, 0.8, 14, "happy").do("kit", "pose", g, pose=HANDS, face="joy", keep=True).do("kit", "hop", a, face="joy").do("kit", "pose", b.w(11), pose="both_arms_up", face="joy", keep=True)
b.sign("GIMME!", (-2.8, 0.6, 7.2), g, a, 0.85, GOLD).prop("golf_cart", (2.8, -1.8, 0), name="golf cart", yaw=30, scale=1.15, show=round(a, 3))
poof(b, a, 2.8, 0.4, 2.4, 1.3).sfx("ui_confirm", a, 0.9).shot(0, "kit", 0.6, 0, punch=g).shot(b.w(7, -0.03), (0.2, -0.4, 0, 11.4, 5, 8.6), 0.58, 0, "ground", punch=a)
b = B("But King Putt takes something of yours. Forever.", TOWN)
t, g = b.w(3), b.w(7)
put(b, "king_putt", 3.0, -0.6, -20, "evil").do("king_putt", "pose", t, pose=HANDS, face="evil", keep=True).do("king_putt", "pose", g, pose="both_arms_up", face="joy", keep=True)
put(b, "kit", -3.0, 0.6, 14, "worried").do("kit", "pose", t, pose=HANDS, face="scream", keep=True).do("kit", "pose", g, pose="hands_on_head", face="cry", keep=True)
b.prop("frog", (-3, 2.6, 3), name="something", scale=1.3, path=[[0, -3.0, 2.6, 0, 2.6, 0, 1.3], [t, -3.0, 2.6, 0, 2.6, 0, 1.3], [t + 0.18, 0, 2.6, 0, 5.0, 60, 1.3], [t + 0.36, 3.0, 2.4, 0, 3.9, 0, 1.3], [b.end + 0.1, 3.0, 2.4, 0, 3.9, 0, 1.3]])
b.sign("FOREVER", (0, -2, 13.4), g, size=1.0, color=RED).sfx("whoosh", t, 1.0).sfx("ui_error", t + 0.36, 0.8).sfx("thud", g, 1.0).shot(0, (0, 0, 0, 11.4, 4, 11.2), 0.6, 0, "ground", punch=t).shot(b.w(5, 0.08), (1.6, 0, 0, 10.6, 3, 12.6), 0.6, 0, "ground", punch=g)

# 4 the baker: a cookie for his hair
b = B("The baker said, gimme a cookie.", TOWN, not_shown={"cookie": "he asks; the cookie appears on the next line"})
g = b.w(3)
put(b, "baker", 0, 0.4, 0, "happy").do("baker", "pose", g, pose=HANDS, face="joy", keep=True).prop("wig", (0, 0.4, 4.45), name="hair", scale=1.0).sign("GIMME!", (0, 0.0, 8.0), g, size=0.85, color=GOLD).sfx("ding", g, 0.7).shot(0, (0, 0.4, 1.4, 5.4, 2, 7.8), 0.58, 0, punch=g)
b = B("He got a cookie.", TOWN)
t = b.w(1)
put(b, "baker", -2.8, 0.4, 10, "shock").prop("wig", (-2.8, 0.4, 4.45), name="hair", yaw=10).prop("big_cookie", (1.8, -0.6, 0), name="cookie", scale=1.25, show=round(t, 3)).do("baker", "pose", b.w(3), pose="both_arms_up", face="joy", keep=True)
poof(b, t, 1.8, 0.8, 2.6, 1.3).shot(0, (-0.4, 0, 0, 9.0, 3, 7.4), 0.58, 0, punch=t)
b = B("The King got his hair.", TOWN)
t = b.w(2)
put(b, "baker", -3.3, 0.8, 14, "joy").do("baker", "hide", t); put(b, "baker_bald", -3.3, 0.8, 14, "shock").do("baker_bald", "show", t).do("baker_bald", "pose", t + 0.12, pose="hands_on_head", face="scream", keep=True)
put(b, "king_putt", 2.3, -0.8, -10, "evil").do("king_putt", "face", t + 0.3, face="joy").do("king_putt", "pose", t + 0.3, pose="hips", face="smug", keep=True)
b.prop("wig", (-3.3, 0.8, 4.45), name="hair", path=[[0, -3.3, 0.8, 14, 4.45, 0, 1.0], [t, -3.3, 0.8, 14, 4.45, 0, 1.0], [t + 0.16, -0.4, 0.4, 0, 11.4, 160, 1.4], [t + 0.32, 2.3, -0.8, 0, 9.6, 360, 2.0], [b.end + 0.1, 2.3, -0.8, 0, 9.6, 360, 2.0]])
b.fx("dust", t, -3.3, 1.2, 5.2, 0.6).sfx("whoosh", t, 1.0).sfx("boing", t + 0.32, 0.9).shot(0, (-0.2, 0, 0, 10.6, 3, 13), 0.62, 0, punch=t + 0.3)

# 7 the teacher: a nap for her name
b = B("My teacher said, gimme a nap.", TOWN)
g = b.w(3)
put(b, "teacher", 0, 0.4, 0, "smug").do("teacher", "pose", 0.05, pose={"larm.swing": 150, "larm.raise": 20, "rarm.swing": 120, "rarm.twist": 40}, face="sleep", keep=True).do("teacher", "pose", g, pose=HANDS, face="happy", keep=True).sign("MISS BELL", (0, 0, 6.6), 0.0, g, 0.75, WHITE).sign("GIMME!", (0, 0, 6.9), g, size=0.85, color=GOLD).sfx("ding", g, 0.7).shot(0, (0, 0.4, 1.2, 5.6, 2, 7.0), 0.58, 0, punch=g)
b = B("She got a nap.", TOWN)
t = b.w(1)
put(b, "teacher", 0, 0.6, 0, "shock").do("teacher", "lie", t, x=0, y=-0.4, z=1.45, yaw=-90, face="sleep").do("teacher", "face", t + 0.1, face="sleep")
b.prop("matchbox_bed", (0, -0.4, 0), name="nap", show=round(t, 3)).sign("Z Z Z", (-2.0, 0, 5.4), b.w(3), size=0.8, color=WHITE)
poof(b, t, 0, 1.0, 1.6, 1.3).shot(0, (0, 0, 0, 8.6, 4, 6.4), 0.56, 0, "high", punch=t)
b = B("The King got her name.", TOWN)
t = b.w(2)
put(b, "teacher", -3.8, 0.8, 14, "worried").do("teacher", "face", t, face="shock").do("teacher", "pose", t + 0.1, pose="shrug", face="shock", keep=True)
put(b, "king_putt", 2.3, -0.8, -10, "evil").do("king_putt", "pose", t, pose="both_arms_up", face="joy", keep=True)
b.sign("MISS BELL", (-3.3, 0.6, 6.4), 0.0, t, 0.7, WHITE).sign("MISS BELL", (1.9, 0.0, 12.6), t + 0.12, size=0.75, color=GOLD).sfx("whoosh", t, 1.0).sfx("ui_confirm", t + 0.12, 0.8).shot(0, (-0.3, 0, 0, 10.6, 3, 13.6), 0.62, 0, punch=t + 0.12)
b = B("Now she's called Kevin.", TOWN)
t = b.w(3)
put(b, "teacher", 0, 0.5, 0, "blank").do("teacher", "face", t, face="blank").do("teacher", "look", t + 0.2, turn=-22, nod=6).sign("KEVIN", (0, 0.2, 6.7), t, size=0.95, color=GOLD).sfx("ui_error", t, 0.8).shot(0, (0, 0.5, 1.0, 5.4, 2, 7.0), 0.58, 0, punch=t)

# 11 Dad
b = B("And Dad?", TOWN)
put(b, "ruby", -1.9, 0.5, 14, "worried").do("ruby", "look", 0.05, turn=24, nod=0); put(b, "ollie", 1.9, 0.5, -14, "sad").do("ollie", "look", 0.05, turn=-24, nod=4).do("ollie", "face", b.w(1), face="teary")
b.prop("dad_watch", (0, 1.8, 1.6), name="watch", scale=0.9)
b.sfx("ui_question", 0.1, 0.8).shot(0, (0, 0.5, 0, 7.0, 2, 6.4), 0.56, 0)
b = B("Dad said, gimme my kids.", TOWN)
g = b.w(2)
put(b, "dad", 0, -0.4, 0, "worried").do("dad", "pose", g, pose=OPEN_ARMS, face="love", keep=True)
b.sign("GIMME!", (0, -0.6, 7.6), g, size=0.85, color=GOLD).sfx("ding", g, 0.8)
for n, x in (("ollie", 4.4), ("ruby", -4.4)):
    put(b, n, x, 0.6, -10 if x > 0 else 10, "joy").do(n, "hide", 0).do(n, "show", b.w(4)).do(n, "pose", b.w(4), pose="both_arms_up", face="joy", keep=True)
    poof(b, b.w(4), x, 1.2, 2.2, 0.8)
b.shot(0, (0, 0, 0, 11.6, 3, 8.8), 0.58, 0, punch=g)
b = B("So the King took Dad.", TOWN)
t = b.w(4)
put(b, "dad", -2.8, 0.4, 10, "scream").do("dad", "pose", 0.02, pose=OPEN_ARMS, face="scream", keep=True).do("dad", "hide", t); put(b, "dad_gold", -2.8, 0.4, 10, "scream").do("dad_gold", "pose", 0, pose=OPEN_ARMS, face="scream", keep=True).do("dad_gold", "show", t)
put(b, "king_putt", 2.6, -0.8, -20, "evil").do("king_putt", "point", b.w(2), xy=[-2.8, 0.4], face="evil").do("king_putt", "face", t, face="joy")
b.fx("sparkle", t, -2.8, 1.4, 5.8).fx("sparkle", t, -4.0, 1.4, 3).fx("sparkle", t + 0.08, -1.6, 1.4, 2.4).fx("dust", t, -2.8, 1.2, 2.4, 1.0).sfx("ding", t, 1.0).sfx("metal_heavy", t, 1.0).shot(0, (-0.1, 0, 0, 10.8, 3, 12), 0.6, 0, "ground", punch=t)

# 14 to the castle
b = B("The ant carried us to the castle.")
v = 6.0
x0, y0 = 11.5, -6.5
ant(b, "happy", at=(x0, y0, 62), walk=[[0, x0 - 20, y0 + 8.4]], speed=v)
import math  # noqa: E402
L = math.hypot(20, 8.4)
dx, dy = -20 / L, 8.4 / L
yw = math.degrees(math.atan2(-dx, dy))
for n, back, z in (("ollie", 0.2, 2.9), ("ruby", 3.7, 3.8)):
    sx, sy = x0 - dx * back, y0 - dy * back
    b.d["place"][n] = [sx, sy, yw, -z]
    b.do(n, "pose", 0, pose=RIDE, face="joy", keep=True).do(n, "look", 0.03, turn=-44, nod=0).do(n, "glide", 0, to=[sx + dx * L, sy + dy * L], dur=round(L / v, 3))
for i in range(4):
    b.sfx("wood_knock", 0.1 + 0.3 * i, 0.4)
b.shot(0, (4.6, -4, 0, 15, 8, 12), 0.6, 0, "ground").shot(b.w(4, -0.03), (4.4, -8, 0, 20, 14, 23), 0.62, 0, "ground")

# 15 the challenge
b = B('"Give him back!" yelled Ruby.', not_shown={"give": "she asks; nothing is handed over"})
put(b, "ruby", 0, 0.6, 0, "furious").do("ruby", "pose", 0.02, pose=YELL, face="scream", keep=True).do("ruby", "hop", b.w(2), face="scream").do("ruby", "point", b.w(3), xy=[1.5, 6], face="furious").sfx("ui_error", b.w(2), 0.5).shot(0, "ruby", 0.58, 0, punch=b.w(2))
b = B('"Beat me at golf," said the King.')
g = b.w(3)
put(b, "king_putt", 0, -1.4, 0, "evil").do("king_putt", "hold", 0, item="golf_putter", arm="down").do("king_putt", "pose", g, pose={"larm.swing": 150, "larm.raise": 20}, face="evil", keep=True)
b.d["place"]["dad_gold"] = [6.6, -6.0, -10]
b.do("dad_gold", "pose", 0, pose=OPEN_ARMS, face="scream", keep=True).sfx("metal", g, 0.8).shot(0, "king_putt", 0.62, -8, "ground", punch=g)
b = B("Easy.")
put(b, "ruby", 0, 0.6, 0, "smug").do("ruby", "pose", 0.02, pose="arms_crossed", face="smug", keep=True).sfx("ui_confirm", 0.02, 0.8).shot(0, "ruby", "close", 8)
b = B("Nobody putts like Ruby.")
h = b.w(1)
put(b, "ruby", 2.4, -3.0, 90, "smug").do("ruby", "golf_swing", h, putt=True, face="smug").do("ruby", "face", b.w(3), face="joy")
b.ball((0, h, (0, -3.0, 0), (0, -3.0, 0), 0), (h, h + 0.4, (0, -3.0, 0), (0, -8.8, 0), 0), (h + 0.4, b.end + 0.1, (0, -8.8, 0), (0, -9.0, -2), 0), scale=1.2)
b.sfx("wood_knock", h, 1.0).sfx("ui_pop", h + 0.42, 1.0).sfx("ding", h + 0.46, 0.8).fx("confetti", h + 0.44, 0, -8, 4).shot(0, (0.8, -4.6, 0, 9.4, 8, 8.6), 0.58, 0, punch=h)

# 19 he cheats
b = B("But the King cheats too.")
t = b.w(3)
put(b, "king_putt", 0, 0, 0, "smug").do("king_putt", "look", 0.05, turn=30, nod=0).do("king_putt", "look", b.w(2), turn=-30, nod=0).do("king_putt", "pose", t, pose={"rarm.swing": 122, "rarm.raise": -26, "head.nod": 6}, face="evil", keep=True).sfx("ui_question", t, 0.7).shot(0, "king_putt", "close", 0, punch=t)
b = B("He pushed a giant golf ball, right at me.")
t = b.w(6)
r = 3.6
b.prop("golf_ball", (3.0, -9, r), name="ball", scale=round(r / 0.36, 2), path=[[0, 3.6, -7.6, 0, r, 0, r / 0.36], [b.w(1), 3.6, -7.2, 0, r, -10, r / 0.36], [t, 1.0, -4.4, 0, r, -70, r / 0.36], [b.end + 0.1, -1.4, -2.8, 0, r, -150, r / 0.36]])
put(b, "king_putt", 8.6, -9.6, -60, "furious").do("king_putt", "pose", 0.02, pose=PUSH, face="furious", keep=True).do("king_putt", "glide", b.w(1), to=[6.6, -7.6], dur=1.0)
put(b, "ollie", -4.0, 2.6, 30, "worried").do("ollie", "face", b.w(4), face="terror").do("ollie", "look", b.w(4), turn=20, nod=-16).do("ollie", "pose", t, pose="cover", face="scream", keep=True)
for i in range(4):
    b.sfx("thud", b.w(1) + 0.32 * i, 0.7)
b.fx("dust", b.w(1), 3, -5, 0.3, 1.0).shot(0, (4.6, -7, 0, 14, 8, 12.4), 0.6, 0, "ground").shot(t - 0.05, (-1.0, 0, 0, 10.8, 6, 9.0), 0.58, 0, "ground", kick=t)
b = B('"Gimme Ollie!" screamed Ruby.')
put(b, "ruby", 0, 0.6, 0, "scream").do("ruby", "pose", 0.02, pose=HANDS, face="scream", keep=True).do("ruby", "hop", b.w(1), face="scream").sign("GIMME!", (0, 0.2, 7.2), 0.02, size=0.95, color=GOLD).sfx("ding", 0.02, 1.0).shot(0, (0, 0.6, 1.0, 5.6, 2, 7.4), 0.58, 0, punch=b.w(1))
b = B("Poof. I was safe.")
put(b, "ruby", -2.4, 0.6, 14, "shock").do("ruby", "face", b.w(1), face="joy").do("ruby", "pose", b.w(3), pose="hips", face="happy", keep=True)
put(b, "ollie", 2.4, 0.6, -14, "shock").do("ollie", "hide", 0).do("ollie", "show", 0.1).do("ollie", "look", b.w(1), turn=0, nod=26).do("ollie", "pose", b.w(3), pose="both_arms_up", face="joy", keep=True).do("ollie", "look", b.w(3), turn=0, nod=0)
poof(b, 0.08, 2.4, 1.4, 2.0, 1.4).sfx("ui_confirm", b.w(3), 0.8).shot(0, (0, 0.6, 0, 7.4, 2, 7.0), 0.56, 0, "ground", kick=0.1)
b = B("But the King was smiling.")
put(b, "king_putt", 0, 0, 0, "smug").do("king_putt", "face", b.w(4), face="evil").do("king_putt", "nod", b.w(4)).do("king_putt", "look", 0.05, turn=0, nod=8).sfx("rise", 0.05, 0.9).sfx("ui_error", b.w(4), 0.7).shot(0, "king_putt", "close", 10, punch=b.w(4))

# 25 the price: her golf
b = B("Ruby picked up her putter.")
t = b.w(2)
put(b, "ruby", 0, 0.6, 0, "happy").do("ruby", "pose", 0.02, pose={"torso.pitch": 12, "arms.swing": [40, 40]}, face="happy", keep=True).do("ruby", "hold", t, item="golf_putter").do("ruby", "pose", t, pose={"rarm.swing": 110}, face="smug", keep=True).sfx("metal", t, 0.8).shot(0, (0, 0.6, 0, 5.4, 2, 6.6), 0.58, 0)
b = B("She held it upside down.")
put(b, "ruby", 0, 0.6, 0, "smug").do("ruby", "hold", 0, item="golf_club_wrong").do("ruby", "look", b.w(3), turn=-14, nod=10).do("ruby", "face", b.w(4), face="sus").sfx("ui_question", b.w(3), 0.9).shot(0, (0, 0.6, 0, 5.4, 2, 7.6), 0.6, 10, punch=b.w(3))
b = B('"What is this?" she asked.')
put(b, "ruby", -2.0, 0.6, 10, "worried").do("ruby", "hold", 0, item="golf_club_wrong").do("ruby", "look", 0.05, turn=-10, nod=8).do("ruby", "look", b.w(3), turn=24, nod=0)
put(b, "ollie", 2.2, 0.6, -20, "shock").do("ollie", "pose", b.w(2), pose="hands_on_head", face="scream", keep=True).sfx("ui_question", 0.05, 0.8).shot(0, (0, 0.6, 0, 7.8, 2, 7.0), 0.56, 0, punch=b.w(2))
b = B("The King had stolen her golf.")
t = b.w(3)
put(b, "king_putt", 0, -0.6, 0, "evil").do("king_putt", "pose", t, pose="both_arms_up", face="joy", keep=True)
b.sign("RUBY'S GOLF", (0, 0.6, 12.4), t, size=0.95, color=GOLD).fx("sparkle", t, -1.6, 1, 11).fx("sparkle", t + 0.1, 1.8, 1, 12.6).sfx("ding", t, 1.0).sfx("ui_error", b.w(5), 0.8).shot(0, (0, 0, 0, 8.6, 3, 14), 0.62, 0, "ground", punch=t)

# 29 the one who never plays
b = B("That's when I realized.")
t = b.w(3)
put(b, "ollie", 0, 0.6, 0, "worried").do("ollie", "look", 0.05, turn=26, nod=0).do("ollie", "look", b.w(2), turn=0, nod=0).do("ollie", "face", t, face="shock").sfx("rise", 0.02, 0.9).shot(0, "ollie", "close", 8, punch=t)
b = B("There was only one player left.")
t = b.w(4)
put(b, "baker_bald", 5.4, -1.0, 0, "cry").do("baker_bald", "hide", b.w(1)); put(b, "teacher", 2.7, -1.6, 0, "blank").do("teacher", "hide", b.w(2)); put(b, "ruby", -2.7, -1.6, 0, "cry").do("ruby", "hide", b.w(3)); put(b, "kit", -5.4, -1.0, 0, "cry").do("kit", "hide", b.w(1, 0.08))
put(b, "ollie", 0, 0.6, 0, "worried").do("ollie", "look", b.w(1), turn=26, nod=0).do("ollie", "look", b.w(3), turn=-26, nod=0).do("ollie", "look", t, turn=0, nod=0).do("ollie", "face", t, face="terror")
for (x, q) in ((5.4, b.w(1)), (-5.4, b.w(1, 0.08)), (2.7, b.w(2)), (-2.7, b.w(3))):
    b.fx("dust", q, x, 0, 2.2, 0.8).sfx("ui_pop", q, 0.8)
b.sign("1 PLAYER", (0, 0, 7.6), t, size=0.95, color=RED).sfx("thud", t, 0.9).shot(0, (0, 0, 0, 14.4, 4, 9), 0.58, 0).shot(b.w(3, 0.12), (0, 0.6, 0, 7.4, 2, 8.8), 0.58, 0, "ground", punch=t)
b = B("The one who never plays.")
put(b, "ollie", 0, 0.6, 0, "terror").do("ollie", "look", 0.05, turn=0, nod=12).do("ollie", "pose", b.w(3), pose={"rarm.swing": 100, "rarm.twist": 60, "head.nod": 6}, face="worried", keep=True).sfx("ui_question", b.w(3), 0.7).shot(0, "ollie", "close", 0, punch=b.w(3))
b = B('"One hole," said the King.')
put(b, "king_putt", 0, 0, 0, "evil").do("king_putt", "pose", 0.02, pose=FINGER, face="evil", keep=True).sign("1", (-2.9, 0.4, 7.6), 0.03, size=1.2, color=GOLD).sfx("ding", 0.03, 0.8).shot(0, (-0.6, 0, 2.2, 9.0, 2, 9.8), 0.58, 0, "ground", punch=b.w(1))
b = B('"If you lose, everybody turns to gold."')
t = b.w(4)
for i, (n, gname, x) in enumerate((("mom", "mom_gold", 4.4), ("ruby", "ruby_gold", 0.0), ("dad", "dad_gold", -4.4))):
    q = t + 0.16 * i
    if n == "dad":
        put(b, gname, x, 0, 8, "scream").do(gname, "pose", 0, pose=OPEN_ARMS, face="scream", keep=True)
        continue
    put(b, n, x, 0, -8 if i == 0 else 0, "terror").do(n, "pose", 0.04, pose="both_arms_up" if i else "cover", face="scream", keep=True).do(n, "hide", q)
    put(b, gname, x, 0, -8 if i == 0 else 0, "scream").do(gname, "pose", 0, pose="both_arms_up" if i else "cover", face="scream", keep=True).do(gname, "show", q)
    b.fx("sparkle", q, x, 1.2, 5.6).fx("sparkle", q + 0.05, x + 1, 1.2, 3).fx("dust", q, x, 1.0, 2.4, 1.0).sfx("metal_heavy", q, 0.9).sfx("ding", q, 0.8)
b.shot(0, (0, 0, 0, 13, 3, 8.8), 0.58, 0, "ground").shot(b.w(4, -0.05), (1.6, 0, 0, 9.6, 3, 7.4), 0.56, 0, punch=t + 0.16)

# 35 the cliffhanger
b = B("I'm Ollie.")
put(b, "ollie", 0, 0.6, 0, "worried").do("ollie", "hold", 0, item="golf_putter", arm="down").do("ollie", "wave", 0.05, side="l", face="worried").sfx("ui_pop", 0.05, 0.6).shot(0, "ollie", 0.6, -8)
b = B("And I've never made a putt in my life.")
h = b.w(5)
put(b, "ollie", 2.4, -1.0, 90, "worried").do("ollie", "golf_swing", h, putt=True, face="worried").do("ollie", "face", h + 0.3, face="terror").do("ollie", "turn", h + 0.35, yaw=20)
b.ball((0, h, (0, -1.0, 0), (0, -1.0, 0), 0), (h, h + 0.4, (0, -1.0, 0), (-3.8, -4.6, 0), 0), (h + 0.4, b.end + 0.1, (-3.8, -4.6, 0), (-7.6, -2.0, 0), 0), scale=1.4)
b.sfx("wood_knock", h, 1.0).sfx("ui_error", h + 0.35, 0.9).shot(0, (0.6, -1.0, 0, 7.6, 4, 7.2), 0.56, 0, "ground").shot(b.w(4, -0.03), (-0.6, -3.0, 0, 11.4, 8, 10.4), 0.58, 0, kick=h)
b = B("Follow for the finale.")
put(b, "king_putt", 0, -4.6, 0, "evil").do("king_putt", "pose", 0.05, pose="both_arms_up", face="joy", keep=True)
put(b, "ollie", 2.7, 1.4, 8, "terror").do("ollie", "hold", 0, item="golf_putter", arm="down").do("ollie", "hop", b.w(3), face="scream")
b.d["place"]["dad_gold"] = [5.0, -3.0, -8]
b.do("dad_gold", "pose", 0, pose=OPEN_ARMS, face="scream", keep=True)
b.d["place"]["mom_gold"] = [-5.0, -3.0, 8]
b.do("mom_gold", "pose", 0, pose="cover", face="scream", keep=True)
b.sign("FOLLOW!", (0, -4.4, 14.6), 0.0, b.w(2), 0.95).sign("THE FINALE", (0, -4.4, 14.6), b.w(2), size=0.95).sfx("ui_confirm", b.w(2), 0.9).sfx("thud", b.w(3), 1.0).shot(0, (0, -2, 0, 11.6, 6, 17), 0.62, 0, "ground", punch=b.w(3))

finish(extras=("buddy", "jo"))
