"""Writes plan.json for Travelling, episode 3 (Double Dribble):  python examples/travel3/make_plan.py bounce/clips/travel3"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from hoops_stage2 import *  # noqa: E402,F401,F403
from hoops_stage2 import B as B_  # noqa: E402

open_clip(sys.argv[1])
RIM = (0, -13.4)
HANG = {"arms.swing": [176, 176], "arms.raise": [-6, -6], "legs.swing": [14, -14]}


def B(text, set_=TOWN, **kw):
    return B_(text, set_, **kw)


def clock(b, lib="shot_clock", **kw):
    return b.prop(lib, (0, -30, 0), name=kw.pop("name", "shot_clock"), **kw)


def dads(b, x=2.6, y=0, f="happy", yaw=8):
    put(b, "dad", -x, y, yaw, f)
    return put(b, "dad2", x, y, -yaw, f)


# 0 the hook: one Dad turns into two
b = B("In this town, if you bounce with two hands, there are two of you.", not_shown={"hands": "he slaps the ball with both hands"})
t, h, q = 0.42, b.w(6), b.w(9)
put(b, "dad", 0, 0.4, 0, "joy").do("dad", "face", 0.24, face="shock").do("dad", "glide", t, to=[-3.0, 0.2], dur=0.1).do("dad", "pose", t + 0.02, pose=UP, face="scream", keep=True).do("dad", "hop", t + 0.02, face="scream")
bounce(b, "dad", per=0.3, lib="dad_ball", loud=0.8, side=1, t1=t); bounce(b, "dad", per=0.3, loud=0.4, side=-1, phase=0.5, t1=t)
put(b, "dad2", 3.0, 0.2, 0, "scream").do("dad2", "show", t + 0.06).do("dad2", "pose", t + 0.02, pose=UP, face="scream", keep=True).do("dad2", "hop", t + 0.02, face="scream")
put(b, "zeke", 0, 3.0, 0, "shock").do("zeke", "hide", 0).do("zeke", "show", h - 0.05).do("zeke", "look", h, turn=30, nod=-10).do("zeke", "look", q, turn=-30, nod=-10).do("zeke", "face", q, face="scream").do("zeke", "pose", q, pose="hands_on_head", face="scream", keep=True)
for n in ("dad", "dad2"):
    b.do(n, "look", h, turn=30 if n == "dad" else -30, nod=0).do(n, "pose", q, pose="hands_on_head", face="terror", keep=True)
b.sign("2 HANDS", (0, -0.8, 9.0), h, q - 0.02, 0.95, RED).sign("2 DADS", (0, -0.8, 9.0), q, size=1.0, color=GOLD).sfx("ui_pop", h, 0.8).sfx("metal_heavy", q, 0.8).sfx("whoosh", 0, 0.9)
poof(b, t, 0, 1.2, 3, 1.4).shot(0, (0, 0.4, 0, 10.0, 3, 9.0), 0.6, 0, "ground", kick=t).shot(h - 0.05, (0, 0.4, 0, 10.4, 3, 10.4), 0.6, 0, "ground", punch=q)
b = B("So now I have two dads.")
t = b.w(4)
dads(b, 3.6); b.do("dad", "wave", 0.1, side="l", face="happy").do("dad2", "wave", 0.1, side="r", face="happy")
put(b, "zeke", 0, 1.4, 0, "blank").do("zeke", "look", 0.1, turn=30, nod=-10).do("zeke", "look", b.w(3), turn=-30, nod=-10).do("zeke", "look", b.w(5), turn=0, nod=0).do("zeke", "face", b.w(5), face="shock")
b.sfx("ui_question", t, 0.8).shot(0, (0, 0, 0, 11.4, 3, 8.6), 0.6, 0, "ground", punch=b.w(5))
b = B("Same shirt. Same face.")
t = b.w(2)
dads(b, 2.75, 0, "smug", 0); b.do("dad", "pose", 0, pose="hips", face="smug", keep=True).do("dad2", "pose", 0, pose="hips", face="smug", keep=True).do("dad", "face", t, face="shock").do("dad2", "face", t, face="shock")
b.sfx("ui_pop", 0.05, 0.9).sfx("ui_pop", t, 0.9).shot(0, (0, 0.3, 2.0, 8.4, 2, 3.4), 0.46, 0, punch=0.08).shot(t - 0.03, (0, 0.3, 4.4, 8.0, 2, 2.6), 0.44, 0, punch=t)
b = B("Same terrible dancing.")
dads(b, 2.5, 0, "joy", 0)
dance(b, "dad", 0, b.end, step=0.27); dance(b, "dad2", 0, b.end, step=0.27)
put(b, "zeke", 0, 2.0, 0, "blank").do("zeke", "pose", b.w(1), pose="hands_on_face", face="cry", keep=True)
b.sfx("boing", 0.1, 0.6).sfx("boing", 0.64, 0.6).fx("confetti", 0.1, 0, -1, 8).shot(0, (0, 0.2, 0, 9.4, 3, 8.0), 0.58, 0, "ground", punch=b.w(2))
b = B("But one of them is fake.")
t = b.w(5)
dads(b, 2.7, 0, "neutral", 14); b.do("dad", "look", 0.1, turn=-30, nod=0).do("dad2", "look", 0.1, turn=30, nod=0).do("dad", "face", t, face="sus").do("dad2", "face", t, face="sus")
b.sign("FAKE?", (2.7, 0, 8.4), t, size=0.8, color=RED).sign("FAKE?", (-2.7, 0, 8.4), t + 0.12, size=0.8, color=RED).sfx("ui_error", t, 0.9).shot(0, (0, 0, 0, 10.2, 3, 9.6), 0.6, 0, punch=t)

# 5 the clock
b = B("And the giant clock was still ticking.")
clock(b, "clock_0200")
put(b, "zeke", 0, 0.8, 0, "worried").do("zeke", "look", 0.1, turn=24, nod=-10); dads(b, 4.0, -1.0, "worried")
for q in (0.1, 0.55, 1.0, 1.45):
    b.sfx("wood_knock", q, 0.9)
b.shot(0, (0, -12, -4, 19, 24, 32), 0.66, 0, "ground", punch=b.w(6))
b = B("Two hours.")
clock(b, "clock_0200"); b.sfx("wood_knock", 0.05, 1.0).sfx("wood_knock", 0.5, 1.0).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=0.05)
b = B("When it hits zero, the fake one stays.")
z = b.w(3)
clock(b, "shot_clock_zero")
put(b, "dad2", 0, 0, 0, "smug").do("dad2", "face", b.w(4), face="evil").do("dad2", "pose", b.w(7), pose="hips", face="evil", keep=True)
put(b, "zeke", 4.3, 0.8, -14, "shock").do("zeke", "pose", b.w(5), pose="hands_on_head", face="scream", keep=True)
b.sfx("fire_alarm", z, 0.5).sfx("ui_error", b.w(5), 0.8).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=z).shot(b.w(4, -0.04), (1.8, 0, 0, 9.0, 3, 7.4), 0.58, 0, "ground", punch=b.w(5))
b = B("And my real dad goes back to the moon. Forever.", MOON)
f = b.w(9)
b.d["place"]["dad"] = [0, 0, 0, -15]
b.do("dad", "pose", 0, pose=FALLING, face="scream", keep=True).do("dad", "sink", 0, to=0, dur=0.34).do("dad", "pose", 0.4, pose={"arms.swing": [30, 30], "arms.raise": [20, 20]}, face="terror", keep=True).do("dad", "sit", b.w(6), on="floor", face="sad").do("dad", "face", f, face="cry")
b.fx("dust", 0.34, 0, 0.6, 0.3, 1.5).sfx("thud", 0.34, 1.0).sfx("thud", f, 0.9).sign("FOREVER", (0, -0.6, 7.0), f, size=0.95, color=RED).shot(0, (1.2, -1, 0, 11, 5, 14.0), 0.6, 0, "ground", kick=0.34).shot(b.w(6, 0.1), (0, 0, 0, 7.0, 2, 8.6), 0.6, 0, punch=f)
b = B("And I only get one guess.")
t = b.w(4)
put(b, "zeke", 0, 0.6, 0, "worried").do("zeke", "pose", t, pose=dict(FINGER), face="terror", keep=True)
b.sign("1 GUESS", (0, -0.4, 6.4), t, size=0.85, color=GOLD).sfx("ding", t, 0.9).shot(0, (0, 0.6, 0, 5.4, 2, 7.6), 0.6, 0, punch=t)

# 10 the Mayor's help
b = B("The Mayor said he could help.")
t = b.w(5)
put(b, "mayor", 0, 0, 0, "smug").do("mayor", "pose", t, pose=UP, face="joy", keep=True)
bounce(b, "mayor", per=0.36, loud=0.6, t1=t); bounce(b, "mayor", per=0.36, side=-1, phase=0.5, loud=0.3, t1=t)
put(b, "zeke", 3.8, 1.0, -20, "sus")
b.sfx("ui_confirm", t, 0.7).shot(0, (1.0, 0, 0, 8.4, 3, 8.6), 0.58, 0, "ground", punch=t)
b = B("But now there were two Mayors.")
t = b.w(4)
put(b, "mayor", -2.2, 0, 8, "shock").do("mayor", "look", t, turn=-34, nod=0).do("mayor", "pose", t + 0.1, pose="hands_on_head", face="scream", keep=True); put(b, "mayor2", 2.2, 0, -8, "shock").do("mayor2", "show", 0.12).do("mayor2", "look", t, turn=34, nod=0).do("mayor2", "pose", t + 0.1, pose="hands_on_head", face="scream", keep=True)
poof(b, 0.12, 2.2, 1.0, 3, 1.3).shot(0, (0, 0, 0, 9.4, 3, 8.8), 0.58, 0, "ground", punch=t)
b = B("They were fighting over one hat.")
t = b.w(2)
put(b, "mayor", -2.7, 0, 66, "furious").do("mayor", "turn", 0, yaw=-66); put(b, "mayor2", 2.7, 0, 66, "furious")
for i in range(6):
    q = 0.05 + 0.26 * i
    b.do("mayor", "pose", q, pose={"arms.swing": [84, 84], "torso.pitch": -14 if i % 2 else 8}, face="furious", keep=True).do("mayor2", "pose", q, pose={"arms.swing": [84, 84], "torso.pitch": 8 if i % 2 else -14}, face="scream" if i > 2 else "furious", keep=True)
P = [[round(0.13 * i, 3), 0.45 * (1 if (i // 2) % 2 else -1), 0.2, 0, 3.6, 10 * (1 if i % 2 else -1), 1.5] for i in range(int(b.end / 0.13) + 2)]
b.prop("mayor_hat", (0, 0.2, 3.6), name="hat", scale=1.5, path=P)
for q in (0.1, 0.62, 1.14):
    b.sfx("cloth", q, 0.9)
b.sfx("punch_light", t, 0.6).shot(0, (0, 0, 0, 8.8, 3, 7.6), 0.58, 0, "ground", punch=b.w(5))

# 13 the questions
b = B("So I asked my dads a question.")
t = b.w(6)
dads(b, 3.0, -0.6, "neutral"); put(b, "zeke", 0, 1.4, 0, "sus").do("zeke", "pose", b.w(2), pose=dict(FINGER), face="sus", keep=True)
b.sign("?", (0, -0.4, 7.0), t, size=1.3, color=GOLD).sfx("ui_question", t, 0.9).shot(0, (0, 0.2, 0, 10.0, 3, 8.8), 0.6, 0, "ground", punch=t)
b = B('"What\'s my name?" "Zeke," they said.')
t = b.w(3)
put(b, "zeke", 0, 0.6, 0, "sus").do("zeke", "pose", 0, pose=dict(FINGER), face="sus", keep=True).do("zeke", "hide", t - 0.04)
dads(b, 2.3, -3.0, "neutral", 0); b.do("dad", "face", t, face="joy").do("dad2", "face", t, face="joy").do("dad", "pose", t, pose=dict(FINGER), face="joy", keep=True).do("dad2", "pose", t, pose=dict(FINGER), face="joy", keep=True)
b.sign("ZEKE!", (2.3, -3.2, 8.0), t, size=0.58, color=GOLD).sign("ZEKE!", (-2.3, -3.2, 8.0), t, size=0.58, color=GOLD).sfx("ui_confirm", t, 0.8).shot(0, "zeke", "close", 8).shot(t - 0.04, (0, -3, 0, 8.4, 3, 9.0), 0.58, 0, punch=t)
b = B('"What\'s seven times eight?"')
t = b.w(3)
put(b, "zeke", 0, 0.6, 0, "smug").do("zeke", "pose", 0.05, pose="arms_crossed", face="smug", keep=True)
b.sign("7 x 8 = ?", (0, -0.4, 6.6), b.w(1), size=0.95, color=WHITE).sfx("ui_question", t, 0.9).shot(0, (0, 0.6, 0, 5.6, 2, 7.8), 0.6, -6, punch=t)
b = B('"Um," they said.')
dads(b, 2.3, 0, "blank", 0); b.do("dad", "pose", 0.05, pose={"rarm.swing": 150, "rarm.twist": 40, "head.tilt": 10}, face="dizzy", keep=True).do("dad2", "pose", 0.05, pose={"rarm.swing": 150, "rarm.twist": 40, "head.tilt": 10}, face="dizzy", keep=True)
b.sfx("ui_drop", 0.1, 0.9).sfx("ui_error", b.w(2), 0.6).shot(0, (0, 0, 0, 8.4, 3, 7.8), 0.58, 0, punch=0.1)
b = B("Yep. That's my dad. Both of them.")
t, u = b.w(1), b.w(4)
dads(b, 3.0, -0.4, "worried"); b.do("dad", "face", u, face="happy").do("dad2", "face", u, face="happy")
put(b, "zeke", 0, 1.4, 0, "blank").do("zeke", "nod", t).do("zeke", "pose", u, pose="hands_on_face", face="cry", keep=True)
b.sfx("ui_error", u, 0.7).shot(0, "zeke", "close", 0, punch=0.05).shot(u - 0.04, (0, 0.2, 0, 10.0, 3, 8.4), 0.6, 0, "ground", punch=u)

# 19 the way to tell
b = B("Ten minutes left.")
clock(b, "clock_0010m"); b.sfx("fire_alarm", 0.0, 0.4).sfx("wood_knock", 0.05, 1.0).sfx("wood_knock", 0.5, 1.0).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=0.05)
b = B("Then I remembered.")
t = b.w(2)
put(b, "zeke", 0, 0.4, 0, "sad").do("zeke", "look", 0.03, turn=0, nod=16).do("zeke", "look", t, turn=0, nod=-4).do("zeke", "face", t, face="shock").sfx("rise", 0.02, 0.9).sfx("ding", t, 0.9).fx("sparkle", t, 1.2, 1.4, 5.0).shot(0, "zeke", "close", 6, punch=t)
b = B("The real one dropped his ball to catch me.")
d, c = b.w(3), b.w(7)
put(b, "dad", -1.7, -1.0, 0, "shock").do("dad", "pose", d, pose=CATCH, face="joy", keep=True)
b.d["place"]["zeke"] = [1.5, 0.5, 0, -11]
b.do("zeke", "pose", 0, pose={"legs.swing": [70, 70], "arms.swing": [130, 130], "arms.raise": [-30, -30]}, face="scream", keep=True).do("zeke", "sink", c - 0.2, to=-2.7, dur=0.2).do("zeke", "face", c + 0.05, face="joy")
touch(b, ("zeke", "dad"))
fly(b, "dad_ball", [(0, -1.7, 0.7, 3.1), (d, -1.7, 0.8, 3.1), (d + 0.18, -2.4, 1.8, 0.75), (d + 0.36, -3.4, 2.4, 2.4), (d + 0.54, -4.4, 3.0, 0.75), (d + 1.2, -6.2, 3.6, 0.75)], "dad_ball")
b.sfx("hit_soft", d + 0.18, 1.0).sfx("hit_soft", c, 0.9).sfx("sparkle", c, 0.8).fx("sparkle", c, 0, 1.6, 6.8).shot(0, (-1.2, 0, 0, 7.0, 3, 7.8), 0.58, 0, "ground", punch=d).shot(b.w(5, -0.02), (0, -0.6, 0, 8.4, 3, 9.6), 0.6, 0, "ground", punch=c)

# 22 up the hoop
b = B("So I climbed all the way up.")
t = b.w(6)
b.d["place"]["zeke"] = [0, RIM[1] + 0.7, 0, -0.2]
b.do("zeke", "face", 0, face="furious").do("zeke", "sink", 0, to=-6.2, dur=round(t + 0.1, 2))
for i in range(int((t + 0.1) / 0.2) + 1):
    b.do("zeke", "pose", 0.2 * i, pose={"larm.swing": 176 if i % 2 else 120, "rarm.swing": 120 if i % 2 else 176, "legs.swing": [40, 4] if i % 2 else [4, 40]}, keep=True).sfx("metal", 0.2 * i + 0.1, 0.5)
b.do("zeke", "pose", t + 0.12, pose=HANG, face="worried", keep=True)
put(b, "dad", -6.6, -8.5, 0, "shock"); put(b, "dad2", 6.6, -8.5, 0, "shock")
b.shot(0, (0, -12, 0, 9.0, 4, 9.4), 0.6, 0, "ground").shot(b.w(4, -0.03), (0, -12, 0, 16.4, 5, 15.0), 0.62, 0, "ground", punch=t)
b = B("I closed my eyes.")
b.d["place"]["zeke"] = [0, RIM[1], 0, -5.6]
b.do("zeke", "pose", 0, pose=HANG, face="terror", keep=True).do("zeke", "face", b.w(1), face="sleep").sfx("rise", 0.02, 0.8).shot(0, (0, RIM[1], 5.4, 5.0, 3, 6.2), 0.56, 0, punch=b.w(3))
b = B("And I let go.")
t = b.w(3)
b.d["place"]["zeke"] = [0, RIM[1], 0, -5.6]
b.do("zeke", "pose", 0, pose=HANG, face="sleep", keep=True).do("zeke", "pose", t, pose=FALLING, face="scream", keep=True).do("zeke", "sink", t, to=-1.6, dur=0.5)
put(b, "dad", -5.4, -8.0, 0, "shock"); put(b, "dad2", 5.4, -8.0, 0, "shock")
for n in ("dad", "dad2"):
    held(b, n)
    b.do(n, "look", 0.05, turn=30 if n == "dad" else -30, nod=-14).do(n, "face", t, face="scream")
b.sfx("whoosh", t, 1.0).shot(0, (0, -11, 0, 14.6, 5, 14.0), 0.62, 0, "ground", punch=t)
b = B("One dad held on tight to his ball.")
t = b.w(4)
put(b, "dad2", 0, 0, 0, "shock"); held(b, "dad2")
b.do("dad2", "pose", t, pose={"arms.swing": [72, 72], "arms.twist": [36, 36], "torso.pitch": 8}, face="evil", keep=True).do("dad2", "look", 0.1, turn=0, nod=-18).do("dad2", "look", t, turn=0, nod=6).sfx("cloth", t, 0.9).sfx("ui_error", b.w(7), 0.7).shot(0, (0, 0, 0, 6.4, 3, 7.6), 0.58, 6, punch=t)
b = B("The other one dropped it.")
t = b.w(3)
put(b, "dad", 0, 0, 0, "shock").do("dad", "look", 0.05, turn=0, nod=-18).do("dad", "pose", 0, pose=HUG_BALL, face="shock", keep=True).do("dad", "pose", t, pose=UP, face="scream", keep=True).do("dad", "hop", t + 0.05, face="scream")
fly(b, "dad_ball", [(0, 0, 1.62, 3.08), (t, 0, 1.7, 3.08), (t + 0.2, 0.3, 2.4, 0.75), (t + 0.4, 1.0, 3.0, 2.6), (t + 0.6, 1.8, 3.6, 0.75), (t + 0.9, 2.8, 4.0, 1.4)], "dad_ball")
b.sfx("hit_soft", t + 0.2, 1.0).sfx("hit_soft", t + 0.6, 0.7).shot(0, (0, 0.6, 0, 6.4, 3, 7.6), 0.58, -6, "ground", punch=t)
b = B("He caught me.")
t = b.w(1)
put(b, "dad", -1.7, -1.0, 0, "scream").do("dad", "pose", 0, pose=CATCH, face="scream", keep=True).do("dad", "face", t + 0.1, face="love")
b.d["place"]["zeke"] = [1.5, 0.5, 0, -8.4]
b.do("zeke", "pose", 0, pose={"legs.swing": [70, 70], "arms.swing": [130, 130], "arms.raise": [-30, -30]}, face="scream", keep=True).do("zeke", "sink", max(0, t - 0.16), to=-2.7, dur=0.16).do("zeke", "face", t + 0.08, face="joy")
touch(b, ("zeke", "dad"))
b.fx("sparkle", t, 0, 1.4, 7.4).fx("confetti", t, 0, -1, 9).sfx("hit_soft", t, 1.0).sfx("sparkle", t, 0.9).shot(0, (0, -0.8, 0, 8.4, 3, 9.0), 0.6, 0, "ground", punch=t)
b = B('"Hi, Dad."')
put(b, "dad", -1.7, -1.0, 0, "love").do("dad", "pose", 0, pose=CATCH, face="love", keep=True).do("dad", "look", 0.05, turn=-26, nod=0)
b.d["place"]["zeke"] = [1.5, 0.5, 0, -2.7]
b.do("zeke", "pose", 0, pose={"legs.swing": [70, 70], "arms.swing": [60, 60]}, face="love", keep=True).do("zeke", "look", 0.05, turn=24, nod=-6)
touch(b, ("zeke", "dad"))
b.fx("sparkle", 0.1, 0, 1.6, 7).shot(0, (0, -0.4, 2.6, 6.4, 2, 4.8), 0.5, 0, punch=b.w(1))

# 29 the fake one
b = B("And the fake one? Poof.")
t = b.w(4)
put(b, "dad2", 0, 0, 0, "evil").do("dad2", "face", b.w(3), face="shock").do("dad2", "pose", b.w(3), pose="hands_on_head", face="scream", keep=True).do("dad2", "hide", t)
poof(b, t, 0, 0.8, 3, 1.4).shot(0, (0, 0, 0, 6.6, 3, 8.0), 0.58, 0, "ground", punch=b.w(3))
b = B("The clock stopped. We won!")
t = b.w(3)
b.prop("shot_clock_off", (0, -30, 0), name="clock off", show=round(b.w(2), 3)); clock(b, "clock_0010m", hide=round(b.w(2), 3))
put(b, "zeke", 2.0, 0.6, -6, "joy").do("zeke", "pose", t, pose=UP, face="joy", keep=True).do("zeke", "hop", t, face="joy"); put(b, "dad", -2.0, 0, 6, "joy").do("dad", "pose", t, pose=UP, face="joy", keep=True).do("dad", "hop", t + 0.1, face="joy")
b.sfx("ui_drop", b.w(2), 0.9).sfx("ui_confirm", t, 0.9).fx("confetti", t, 0, 1, 9).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=b.w(2)).shot(t - 0.05, (0, 0, 0, 9.4, 3, 9.0), 0.6, 0, "ground", punch=t)

# 31 the ball
b = B("But nobody was watching Dad's ball.")
t = b.w(5)
put(b, "zeke", 3.4, -6, 0, "joy").do("zeke", "pose", 0, pose=UP, face="joy", keep=True); put(b, "dad", -3.4, -6, 0, "joy").do("dad", "pose", 0, pose=UP, face="joy", keep=True)
b.prop("dad_ball", (1.0, 2.6, 0.75), name="dad_ball", path=[[0, 2.0, 2.4, 0, 0.75, 0, 1], [round(b.end + 0.1, 3), -1.4, 3.2, 0, 0.75, -260, 1]])
b.sfx("ui_question", t, 0.8).sfx("step_concrete", 0.3, 0.6).shot(0, (0, 0, 0, 10.4, 6, 7.2), 0.58, 0, "ground", punch=t)
b = B("It rolled down the street.")
b.prop("dad_ball", (4.4, 0, 0.75), name="dad_ball", path=[[0, 5.0, 1.0, 0, 0.75, 0, 1], [round(b.end + 0.1, 3), -5.4, -6.0, 0, 0.75, -900, 1]])
put(b, "gary", -6.2, -9.0, 20, "sus")
b.sfx("step_concrete", 0.2, 0.6).sfx("step_concrete", 0.6, 0.5).sfx("rise", 0.1, 0.5).shot(0, (0, -1, 0, 11.6, 6, 7.4), 0.56, 0, "ground", punch=b.w(4))
b = B("And then it came back.")
t = b.w(4)
put(b, "dad", -2.2, 1.0, 0, "joy").do("dad", "look", b.w(3), turn=-20, nod=-10).do("dad", "face", t, face="terror"); put(b, "zeke", 2.2, 1.4, 0, "joy").do("zeke", "look", b.w(3), turn=20, nod=-10).do("zeke", "face", t, face="terror")
b.prop("big_shadow", (0, 1.0, 0.08), name="shadow", scale=1.0, show=round(b.w(2), 3))
for q in (0.1, 0.5, 0.9):
    b.sfx("thud", q, 1.0)
b.shot(0, (0, 1.0, 0, 8.4, 3, 7.0), 0.56, 0, "ground", kick=t)


def roller(b, y0, y1, r=9.0, x=0.0):
    n = int((b.end + 0.1) * 12) + 1
    P = [[round(i / 12, 3), x, round(y0 + (y1 - y0) * i / n, 3), 0, round(r + 0.5 * abs(math.sin(3.6 * i / 12)), 3), 0, round(r / 0.75, 3)] for i in range(n + 1)]
    return b.prop("dad_ball", (x, y0, r), name="dad_ball", scale=round(r / 0.75, 3), path=P)


b = B("And it was bigger than a house.")
t = b.w(6)
roller(b, -34, -19, 9.5)
put(b, "dad", -3.4, 1.0, 0, "scream").do("dad", "run", 0, to=[-3.0, 5.0], stop=False); put(b, "zeke", 3.2, 0.6, 0, "scream").do("zeke", "run", 0, to=[3.0, 4.6], stop=False)
for q in (0.1, 0.55, 1.0, 1.45):
    b.sfx("thud", q, 1.0)
b.shot(0, (0, -12, -3, 19, 20, 26), 0.68, 0, "ground", kick=t)
b = B("Follow for Episode 4.")
roller(b, -21, -17, 9.5)
put(b, "dad", -3.4, 1.0, 0, "terror").do("dad", "pose", 0, pose="hands_on_head", face="scream", keep=True); put(b, "zeke", 3.2, 1.4, 0, "terror").do("zeke", "pose", 0, pose="hands_on_head", face="scream", keep=True)
b.sign("FOLLOW!", (0, -2.0, 9.6), 0.0, b.w(2), 1.0).sign("EPISODE 4", (0, -2.0, 9.6), b.w(2), size=1.0).sfx("ui_confirm", b.w(2), 0.9).sfx("thud", 0.1, 1.0).sfx("thud", 0.7, 1.0).shot(0, (0, -4, -2, 13.4, 10, 19.5), 0.66, 0, "ground", punch=b.w(2))

finish(extras=("ben", "buddy"))
