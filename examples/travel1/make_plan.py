"""Writes plan.json for Travelling, episode 1:  python examples/travel1/make_plan.py bounce/clips/travel1"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from hoops_stage import *  # noqa: E402,F401,F403
from hoops_stage import B as B_  # noqa: E402

open_clip(sys.argv[1])
FAKE = {"steps": "counted by the numbers on screen"}


def B(text, set_=TOWN, **kw):
    return B_(text, set_, no_pit=True, **kw)


def legs(b, t=None, y=-8.5, x=0.0):
    """The giant's shoes: landing at t, or already there."""
    P = [[0, x, y, 0, 46 if t else 0, 0, 1.0]]
    if t:
        P += [[max(0.02, t - 0.2), x, y, 0, 46, 0, 1.0], [t, x, y, 0, 0, 0, 1.0]]
        b.fx("dust", t, x - 4, y + 5, 0.3, 1.8).fx("dust", t, x + 4, y + 5, 0.3, 1.8).fx("impact", t, x, y + 5, 0.4).sfx("thud", t, 1.0).sfx("metal_heavy", t, 0.6)
    return b.prop("giant_legs", (x, y, 46 if t else 0), name="giant", path=P + [[b.end + 0.1, x, y, 0, 0, 0, 1.0]])


# 0 the hook: Dad falls onto the moon
b = B("In this town, taking ten steps sends you to the moon.", MOON, not_shown=FAKE)
b.d["place"]["dad"] = [0, 0, 0, -13]
b.do("dad", "pose", 0, pose=FALLING, face="scream", keep=True).do("dad", "sink", 0.0, to=0.0, dur=0.26).do("dad", "pose", 0.3, pose={"legs.swing": [0, 0], "legs.raise": [10, 10], "arms.swing": [84, 84], "arms.raise": [36, 36]}, face="scream", keep=True)
b.fx("dust", 0.25, 0, 0.6, 0.3, 1.7).fx("impact", 0.25, 0, 0.6, 0.4).sfx("thud", 0.24, 1.0).sfx("punch", 0.24, 0.9).sfx("whoosh", 0.0, 0.9)
b.sign("10 STEPS", (0, 0.4, 8.0), b.w(4), size=0.95).sfx("ui_pop", b.w(4), 0.8).shot(0, (0.4, 0, 0, 9.0, 3, 10.4), 0.6, 0, "ground", kick=0.24).shot(b.w(4, -0.03), (0, 0, 1.6, 6.2, 2, 8.2), 0.6, 0, punch=b.w(4)).shot(b.w(8, -0.03), (1.6, -1, 0, 13, 5, 17.5), 0.62, 0, "ground", punch=b.w(10))
b = B("My dad just took ten.", MOON)
t = b.w(4)
put(b, "dad", -1.0, 0, 0, "shock").do("dad", "look", 0.03, turn=30, nod=-12).do("dad", "pose", t, pose="hands_on_head", face="terror", keep=True).do("dad", "hop", b.w(1), face="shock")
b.sfx("rise", 0, 0.9).sfx("ding", t, 0.8).shot(0, "dad", 0.58, 8, punch=t)

# 2 the town and its rule
b = B("Here, you bounce a ball everywhere you go.")
for n, x, y, yaw, per, ph in (("grandma", 5.6, 0.8, 10, 0.46, 0), ("mia", 2.0, -2.4, 0, 0.42, 0.4), ("mailman", -2.2, 0.2, -8, 0.5, 0.2)):
    put(b, n, x, y, yaw, "happy")
    bounce(b, n, per=per, phase=ph, loud=0.5 if n == "grandma" else 0.25)
put(b, "mayor", -13, -5.4, 90, "smug")
bounce(b, "mayor", per=0.48, track=stride(b, "mayor", (13, -5.4), 0.0, 6.0, 0.26), yaw=90, side=-1, loud=0.2)
b.d["place"]["mayor"][2] = -90
put(b, "jax", -6.2, 1.4, -14, "joy")
bounce(b, "jax", per=0.4, phase=0.6, loud=0.3)
b.shot(0, (0, -1.4, 0, 15.5, 6, 12), 0.6, 0).shot(b.w(2, -0.03), (4.0, 0.4, 0, 8.4, 4, 8.4), 0.58, 14, "ground", punch=b.w(4)).shot(b.w(5, -0.03), (-3.6, 0.4, 0, 9.6, 4, 9.0), 0.58, -14)
b = B("Because if you walk without bouncing, you travel.", not_shown={"walk": "he walks (stride), carrying his ball"})
t = b.w(7)
put(b, "kai", 5.4, 0, 90, "smug")
tr = stride(b, "kai", (-0.2, 0), b.w(1), t, 0.24)
held(b, "kai", 0, t, tr, "basketball", hide=round(t, 3))
b.do("kai", "face", b.w(4), face="joy").do("kai", "face", b.w(6), face="shock").do("kai", "hide", t)
put(b, "zoe", -4.6, -1.0, -20, "worried").do("zoe", "face", t, face="shock").do("zoe", "pose", t + 0.05, pose="hands_on_head", face="scream", keep=True)
poof(b, t, -0.2, 0.6, 2.0, 1.5).sfx("ui_question", b.w(4), 0.6).shot(0, (3.4, 0, 0, 8.4, 3, 7.0), 0.58, 0, "ground").shot(b.w(4, -0.03), (-1.6, 0, 0, 10.4, 3, 8.4), 0.58, 0, kick=t)
b = B("For real.")
put(b, "zoe", 0, 0.4, 0, "shock").do("zoe", "look", 0.02, turn=30, nod=0).do("zoe", "look", b.w(1), turn=0, nod=0).do("zoe", "face", b.w(1), face="scream").do("zoe", "pose", b.w(1), pose="hands_on_head", face="scream", keep=True)
b.sfx("ui_error", b.w(1), 0.8).shot(0, "zoe", 0.58, 6, punch=b.w(1))

# 5 the mailman, the teacher
b = B("The mailman took three steps. Poof.", not_shown=FAKE)
t = b.w(5)
put(b, "mailman", 4.0, 0, 90, "happy").do("mailman", "hold", 0, item="mailbag", arm="down")
stride(b, "mailman", (-1.4, 0), b.w(1), t, 0.27)
b.do("mailman", "face", b.w(4), face="shock").do("mailman", "hide", t).prop("basketball", (5.6, -1.4, 0.75), name="ball left behind")
for i, q in enumerate((b.w(2), b.w(3), b.w(4))):
    b.sign(str(i + 1), (2.4 - 1.9 * i, 0.2, 7.6), q, size=1.0, color=(GOLD, GOLD, RED)[i]).sfx("ui_pop", q, 0.8)
poof(b, t, -1.4, 0.6, 2.4, 1.5).shot(0, (1.0, 0, 0, 10.4, 3, 9.4), 0.6, 0, "ground", kick=t)
b = B("North Pole.", "north_pole")
b.d["place"]["mailman"] = [-1.6, 1.0, 8, -7]
b.do("mailman", "pose", 0, pose=FALLING, face="scream", keep=True).do("mailman", "sink", 0, to=0.0, dur=0.2).do("mailman", "pose", 0.26, pose={"arms.swing": [70, 70], "arms.raise": [-20, -20], "arms.twist": [40, 40], "legs.swing": [0, 0], "legs.raise": [0, 0]}, face="shock", keep=True)
put(b, "santa", 3.4, -1.2, -16, "joy").do("santa", "wave", 0.1, side="r", face="joy")
b.fx("dust", 0.2, -1.6, 1.4, 0.3, 1.4).sfx("thud", 0.2, 1.0).sfx("ding", b.w(1), 0.8).shot(0, (0.5, 0, 0, 9.4, 3, 8.2), 0.58, 0, "ground", kick=0.2)
b = B("My teacher took five. Poof.", not_shown=FAKE)
t = b.w(4)
put(b, "teacher", 4.8, 0, 90, "smug").do("teacher", "hold", 0, item="scorecard")
stride(b, "teacher", (-2.6, 0), 0.0, t, 0.225)
b.do("teacher", "face", b.w(3), face="shock").do("teacher", "hide", t)
for i in range(5):
    q = 0.12 + (b.w(3, 0.1) - 0.12) * i / 4
    b.sign(str(i + 1), (3.6 - 1.75 * i, 0.2, 7.4), q, size=0.85, color=RED if i == 4 else GOLD).sfx("ui_pop", q, 0.7)
poof(b, t, -2.6, 0.6, 2.4, 1.5).shot(0, (0.4, 0, 0, 11.6, 3, 9.2), 0.6, 0, kick=t)
b = B("Lost in a maze.", "maze_hall", look="dusk")
put(b, "teacher", 1.3, 0.6, 0, "terror").do("teacher", "look", 0.03, turn=-30, nod=0).do("teacher", "look", b.w(2), turn=30, nod=0).do("teacher", "pose", b.w(3), pose="hands_on_head", face="scream", keep=True)
put(b, "gary", -2.4, -2.0, 12, "happy").do("gary", "wave", b.w(1), side="l", face="happy")
b.sfx("ui_question", 0.05, 0.9).sfx("ui_error", b.w(3), 0.6).shot(0, (-0.4, 0, 0, 7.8, 3, 7.4), 0.58, 0, punch=b.w(3))

# 9 so everybody bounces
b = B("So everybody bounces.")
for i, (n, x, y) in enumerate((("mayor", 7.6, -2.2), ("mia", 4.0, 0.6), ("jax", 0.2, -1.6), ("zoe", -3.6, 0.8), ("mailman", -7.4, -2.0))):
    put(b, n, x, y, 0, "worried")
    bounce(b, n, per=0.4, loud=0.55 if i < 2 else 0.2)
    b.do(n, "face", b.w(2), face="joy" if i % 2 else "smug")
b.shot(0, (0, -0.6, 0, 18.5, 4, 10.4), 0.6, 0, "ground", punch=b.w(2))
b = B("Even Grandma.")
put(b, "grandma", 0, 0.4, 0, "smug")
bounce(b, "grandma", per=0.36, loud=0.6)
bounce(b, "grandma", per=0.36, side=-1, phase=0.5, loud=0.4)
b.sfx("ui_confirm", b.w(1), 0.7).shot(0, (0, 0.8, 0, 5.8, 3, 6.4), 0.58, 0, "ground", punch=b.w(1))
b = B("Even in her sleep.", "bedroom")
put(b, "grandma", -8.6, -3.6, 0, "sleep").do("grandma", "sleep", 0, on="bed")
P = [[round(i / 24, 3), -4.4, -1.2, 0, round(0.75 + 2.5 * abs(math.cos(math.pi * (i / 24) / 0.42)), 3), -12 * i, 1.0] for i in range(int(b.end * 24) + 4)]
b.prop("basketball", P[0][1:3] + [P[0][4]], name="ball", path=P)
b.sign("Z Z Z", (-7.4, -4.0, 7.2), 0.1, size=0.7, color=WHITE)
for q in (0.21, 0.63):
    b.sfx("hit_soft", q, 0.7)
b.shot(0, (-6.8, -2.6, 0.4, 8.6, 4, 7.6), 0.58, 0, "high")

# 12 me
b = B("And me? I can't bounce a ball.")
h1, h2 = b.w(4), b.w(6, 0.06)
put(b, "zeke", 0, 0, 0, "worried").do("zeke", "pose", 0.03, pose={"rarm.swing": 96}, face="happy", keep=True).do("zeke", "pose", h1 - 0.16, pose={"rarm.swing": 30}, face="worried", keep=True)
b.prop("basketball", (0.6, 1.5, 2.6), name="ball", path=[[0, 0.62, 1.7, 0, 2.9, 0, 1], [h1 - 0.16, 0.62, 1.7, 0, 2.7, 0, 1], [h1, 0.6, 1.8, 0, 0.75, 60, 1], [h1 + 0.2, 0.4, 1.9, 0, 5.2, 200, 1],
                                                         [h1 + 0.34, 0.2, 1.8, 0, 5.8, 280, 1], [h2, 0.0, 1.55, 0, 3.9, 380, 1], [h2 + 0.2, 0.8, 3.0, 0, 4.4, 500, 1], [h2 + 0.5, 2.2, 4.2, 0, 0.75, 700, 1], [b.end + 0.1, 2.6, 4.6, 0, 1.6, 800, 1]])
b.do("zeke", "look", h1 + 0.05, turn=0, nod=-26).do("zeke", "face", h1 + 0.05, face="shock").do("zeke", "look", h2, turn=0, nod=-30).do("zeke", "pose", h2, pose={"arms.swing": [70, 70], "arms.raise": [40, 40], "torso.pitch": -14}, face="scream", keep=True)
b.fx("impact", h2, 0, 1.4, 3.6).sfx("hit_soft", h1, 0.9).sfx("punch", h2, 1.0).sfx("boing", h2, 0.7).shot(0, (0.2, 0.6, 0, 5.8, 3, 6.4), 0.58, 0, "ground", punch=h2)
b = B("At all.")
put(b, "zeke", 0, 0, 0, "blank").do("zeke", "face", b.w(1), face="sus")
b.prop("basketball", (0, 0, 5.2), name="ball", path=[[0, 0, 0.1, 0, 8, 0, 1], [0.12, 0, 0.1, 0, 4.95, 40, 1], [0.24, 0.3, 0.4, 0, 6.0, 90, 1], [0.42, 1.4, 1.2, 0, 3.0, 200, 1], [b.end + 0.1, 2.0, 1.6, 0, 0.75, 300, 1]])
b.fx("impact", 0.12, 0, 0.8, 4.6).sfx("wood_knock", 0.12, 1.0).shot(0, "zeke", 0.6, 0, punch=0.12)
b = B("So my dad carries me everywhere.")
A, C_ = (3.4, -5.2), (-1.0, 2.4)
put(b, "dad", *A, 30, "joy")
tr = stride(b, "dad", C_, 0.0, b.end + 0.1, 0.26)
bounce(b, "dad", per=0.5, track=tr, loud=0.6, lib="dad_ball", side=-1)
dx, dy = math.sin(math.radians(30)) * 1.05, -math.cos(math.radians(30)) * 1.05
b.d["place"]["zeke"] = [A[0] + dx, A[1] + dy, 30, -3.6]
b.do("zeke", "pose", 0, pose={"legs.swing": [52, 52], "legs.raise": [40, 40], "arms.swing": [168, 168], "arms.raise": [-45, -45]}, face="joy", keep=True).do("zeke", "glide", 0, to=[C_[0] + dx, C_[1] + dy], dur=round(b.end + 0.1, 3))
b.d.setdefault("contacts", []).append(["zeke", "dad", -1, "end"])
b.shot(0, (2.4, -3.4, 0, 7.6, 3, 10.6), 0.62, 0, "ground").shot(b.w(3, -0.03), (0.2, 0.6, 1.6, 6.8, 3, 9.6), 0.62, 0, punch=b.w(5))

# 15 this morning
RIM = (0, -13.4)
b = B("But this morning, I fell.")
t = b.w(4)
b.d["place"]["zeke"] = [0, RIM[1], 0, -5.6]
b.do("zeke", "pose", 0, pose={"arms.swing": [176, 176], "arms.raise": [-6, -6], "legs.swing": [14, -14]}, face="joy", keep=True).do("zeke", "pose", 0.35, pose={"legs.swing": [-14, 14]}, keep=True).do("zeke", "face", b.w(3), face="worried").do("zeke", "pose", b.w(3), pose={"larm.swing": 100, "legs.swing": [20, -20]}, face="shock", keep=True)
b.do("zeke", "pose", t, pose=FALLING, face="scream", keep=True).do("zeke", "sink", t, to=-2.6, dur=0.62).sfx("metal", b.w(3), 0.9).sfx("whoosh", t, 0.9).shot(0, (0, -14, 3.4, 9.2, 4, 11.2), 0.62, 0, "ground").shot(b.w(3, -0.03), (0, RIM[1], 5.0, 5.6, 3, 7.0), 0.58, 0, punch=t)
b = B("Dad dropped his ball, and ran to catch me.")
d, r = b.w(1), b.w(5)
put(b, "dad", 11.0, -2.0, 40, "shock").do("dad", "face", d, face="scream").do("dad", "pose", 0.03, pose="hands_on_head", face="shock", keep=True)
b.prop("dad_ball", (11.4, 0.6, 3), name="dad_ball", path=[[0, 10.8, 0, 0, 3.2, 0, 1], [d, 10.8, 0, 0, 3.1, 0, 1], [d + 0.2, 10.8, 0.6, 0, 0.75, 100, 1], [d + 0.4, 10.8, 1.4, 0, 1.9, 200, 1], [d + 0.6, 10.8, 2.2, 0, 0.75, 300, 1], [b.end + 0.1, 10.8, 3.6, 0, 0.75, 500, 1]])
b.do("dad", "run", r - 0.05, to=[0.6, -11.6]).sfx("hit_soft", d + 0.2, 1.0).sfx("hit_soft", d + 0.6, 0.6)
b.d["place"]["zeke"] = [0, RIM[1] + 0.6, 0, -4.4]
b.do("zeke", "pose", 0, pose=FALLING, face="scream", keep=True).do("zeke", "sink", 0, to=-3.6, dur=round(b.end, 2))
for i in range(5):
    q = r + (b.end - r - 0.1) * i / 4
    b.d["contacts"] = [["zeke", "dad", -1, "end"]]
    b.sign(str(2 * i + 1), (9.0 - 1.9 * i, -5.5 - 1.5 * i, 8.4), q, q + 0.24, 1.0, GOLD).sfx("ui_pop", q, 0.6)
b.shot(0, (11, -1.0, 0, 7.0, 3, 7.6), 0.58, 0, punch=d).shot(r - 0.04, (5.0, -8, 0, 14, 8, 13.2), 0.62, 10, "ground")
b = B("Ten steps.", not_shown=FAKE)
put(b, "dad", -1.7, -1.0, 0, "scream").do("dad", "turn", 0, yaw=0).do("dad", "pose", 0, pose={"arms.swing": [92, 92], "arms.raise": [8, 8], "larm.twist": 30, "rarm.twist": -40}, face="joy", keep=True)
b.d["place"]["zeke"] = [1.5, 0.5, 0, -8.4]
b.do("zeke", "pose", 0, pose={"legs.swing": [70, 70], "arms.swing": [130, 130], "arms.raise": [-30, -30]}, face="scream", keep=True).do("zeke", "sink", 0, to=-2.7, dur=0.16).do("zeke", "face", 0.2, face="joy")
b.d.setdefault("contacts", []).append(["zeke", "dad", -1, "end"])
b.sign("10", (0, -2.0, 9.6), 0.02, size=1.5, color=RED).sfx("hit_soft", 0.16, 0.9).sfx("ding", 0.04, 0.9).shot(0, (0, -1.4, 0, 8.4, 3, 11.0), 0.62, 0, "ground", punch=0.16)
b = B("Poof. Gone.")
g = b.w(1)
put(b, "dad", -1.7, -1.0, 0, "shock").do("dad", "pose", 0, pose={"arms.swing": [92, 92], "arms.raise": [8, 8], "larm.twist": 30, "rarm.twist": -40}, face="shock", keep=True).do("dad", "hide", 0.1)
b.d["place"]["zeke"] = [1.5, 0.5, 0, -2.7]
b.do("zeke", "pose", 0, pose={"legs.swing": [70, 70], "arms.swing": [110, 110], "arms.raise": [-30, -30]}, face="shock", keep=True).do("zeke", "sink", 0.14, to=0, dur=0.2).do("zeke", "sit", 0.36, on="floor", face="shock").do("zeke", "look", g, turn=30, nod=0).do("zeke", "face", g, face="cry").do("zeke", "look", g + 0.22, turn=-20, nod=0)
b.d.setdefault("contacts", []).append(["zeke", "dad", -1, 0.2])
poof(b, 0.1, -1.7, -0.6, 3.0, 1.8).fx("dust", 0.34, 1.5, 0.5, 0.2, 0.8).sfx("thud", 0.34, 0.8).sfx("ui_error", g, 0.7).shot(0, (0, -1.4, 0, 8.4, 3, 9.4), 0.6, 0, "ground").shot(g - 0.04, (1.5, 0.5, 0, 5.4, 2, 5.4), 0.58, 0, punch=g)

# 20 the clock
b = B("Then a giant clock lit up over the town.")
t = b.w(4)
b.prop("shot_clock_off", (0, -30, 0), name="clock off", hide=round(t, 3)).prop("shot_clock", (0, -30, 0), name="shot_clock", show=round(t, 3))
put(b, "zeke", 0.6, 0.6, 0, "worried").do("zeke", "look", 0.05, turn=26, nod=-10).do("zeke", "face", t, face="shock").do("zeke", "hop", t, face="shock")
for n, x, y, q in (("mia", 5.0, -1.4, -14), ("mayor", -4.6, -1.6, 14)):
    put(b, n, x, y, q, "worried").do(n, "face", t, face="shock").do(n, "pose", t + 0.05, pose="hands_on_head", face="scream", keep=True)
b.fx("sparkle", t, -6, -24, 25).fx("sparkle", t, 6, -24, 27).sfx("metal_heavy", t, 1.0).sfx("ding", t, 1.0).sfx("rise", 0.05, 0.8).shot(0, (0, -12, -4, 19, 24, 32), 0.66, 0, "ground", punch=t)
b = B("Twenty-four hours.")
b.prop("shot_clock", (0, -30, 0), name="shot_clock")
b.sfx("wood_knock", 0.05, 1.0).sfx("wood_knock", 0.5, 1.0).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=b.w(0, 0.05))
b = B("When it hits zero,")
z = b.w(3)
b.prop("shot_clock", (0, -30, 0), name="shot_clock", hide=round(z, 3)).prop("shot_clock_zero", (0, -30, 0), name="clock zero", show=round(z, 3))
b.sfx("fire_alarm", z, 0.6).sfx("ui_error", z, 0.9).fx("impact", z, 0, -28, 22).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", kick=z)
b = B("Dad stays up there. Forever.", MOON)
f = b.w(4)
put(b, "dad", 0, 0, 0, "sad").do("dad", "sit", 0, on="floor", face="sad").do("dad", "face", f, face="cry").do("dad", "look", 0.3, turn=0, nod=14)
b.sign("FOREVER", (0, -0.4, 6.4), f, size=0.9, color=RED).sfx("thud", f, 0.9).shot(0, (1.4, -1, 0, 14, 5, 17.0), 0.62, 0, "ground").shot(f - 0.04, (0, 0, 0, 6.6, 2, 8.0), 0.58, 0, punch=f)

# 25 nobody else can do it
b = B("Everybody tried to save him.")
for i, (n, x, y) in enumerate((("mayor", 5.8, -1.6), ("mia", 2.2, 0.8), ("jax", -1.6, -1.0), ("grandma", -5.4, 0.6))):
    put(b, n, x, y, 0, "furious")
    bounce(b, n, per=0.38, phase=0.15 * i, loud=0.35)
    b.do(n, "face", b.w(3), face="worried")
b.shot(0, (0.2, -0.4, 0, 15, 4, 10), 0.6, 0, "ground", punch=b.w(3))
b = B("But they couldn't stop bouncing.")
put(b, "mayor", 2.2, 0, 0, "shock")
bounce(b, "mayor", per=0.3, loud=0.6)
bounce(b, "mayor", per=0.3, side=-1, phase=0.5, loud=0.3)
b.do("mayor", "look", 0.05, turn=0, nod=18).do("mayor", "face", b.w(3), face="scream").do("mayor", "look", b.w(3), turn=0, nod=0)
put(b, "mia", -2.8, 0.2, 0, "worried")
bounce(b, "mia", per=0.3, phase=0.3, loud=0.3)
bounce(b, "mia", per=0.3, side=-1, phase=0.8, loud=0.2)
b.do("mia", "face", b.w(2), face="cry").sfx("ui_error", b.w(3), 0.7).shot(0, (0, 0.4, 0, 9.6, 3, 8.4), 0.6, 0, punch=b.w(3))

# 27 the way to use it
b = B("That's when I realized.")
t = b.w(3)
put(b, "zeke", 0, 0.4, 0, "sad").do("zeke", "look", 0.05, turn=0, nod=14).do("zeke", "look", b.w(2), turn=0, nod=-6).do("zeke", "face", t, face="shock").sfx("rise", 0.02, 0.9).sfx("ding", t, 0.9).fx("sparkle", t, 1.2, 1.4, 5.2).shot(0, "zeke", "close", 6, punch=t)
b = B("The more steps you take, the further you go.", not_shown=FAKE)
put(b, "zeke", 0, 0.8, 0, "happy").do("zeke", "point", b.w(6), xy=[-3, 5], face="joy")
for i, (txt, q) in enumerate((("3 = NORTH POLE", b.w(1)), ("5 = MAZE", b.w(3)), ("10 = MOON", b.w(6)))):
    b.sign(txt, (0, -1.0, 7.4 + 2.3 * i), q, size=(0.62, 0.78, 1.0)[i], color=(WHITE, GOLD, RED)[i]).sfx("ui_pop", q, 0.9)
b.sfx("ding", b.w(6), 0.9).shot(0, (0, 0, 0.2, 9.4, 3, 13.4), 0.66, 0, "ground", punch=b.w(6))
b = B("And only one kid in town never bounces. Me.")
m = b.w(8)
for i, (n, x, y) in enumerate((("mayor", 6.4, -4.4), ("mia", 3.4, -3.4), ("grandma", -3.4, -3.4), ("jax", -6.4, -4.4))):
    put(b, n, x, y, 0, "worried")
    bounce(b, n, per=0.42, phase=0.2 * i, loud=0.25)
put(b, "zeke", 0, 1.4, 0, "blank").do("zeke", "look", b.w(2), turn=30, nod=0).do("zeke", "look", b.w(5), turn=-30, nod=0).do("zeke", "look", m, turn=0, nod=0).do("zeke", "face", m, face="shock").do("zeke", "pose", m, pose={"rarm.swing": 70, "rarm.twist": 60}, face="shock", keep=True)
b.sfx("ding", m, 0.9).shot(0, (0, -2, 0, 16.4, 5, 10.4), 0.6, 0, "ground").shot(m - 0.04, "zeke", "close", 0, punch=m)

# 30 ten steps
b = B("So I picked up Dad's ball, and I held on tight.")
t, k_ = b.w(3), b.w(8)
put(b, "zeke", 0, 0, 0, "worried").do("zeke", "pose", b.w(1), pose={"torso.pitch": 34, "arms.swing": [70, 70]}, face="worried", keep=True).do("zeke", "pose", t, pose={"torso.pitch": 0}, face="happy", keep=True)
b.prop("dad_ball", (0, 1.7, 0.75), name="dad_ball", hide=round(t, 3))
held(b, "zeke", t, dz=-0.45, show=round(t, 3)).do("zeke", "pose", k_, pose={"arms.swing": [72, 72], "arms.twist": [36, 36], "torso.pitch": 6}, face="furious", keep=True).do("zeke", "nod", k_ + 0.25)
b.sfx("cloth", t, 0.9).sfx("hit_soft", k_, 0.7).shot(0, (0, 0.6, 0, 5.2, 3, 5.8), 0.58, 0, "ground").shot(b.w(6, -0.03), "zeke", 0.62, -22, punch=k_)
b = B("One. Two. Three.")
put(b, "zeke", 3.0, 0, 70, "furious")
tr = stride(b, "zeke", (-1.6, 0), 0.0, b.end + 0.1, 0.24, 34)
held(b, "zeke", 0, track=tr)
for i in range(3):
    b.sign(str(i + 1), (2.6 - 2.0 * i, 0, 6.0), b.w(i), size=0.95).sfx("ui_pop", b.w(i), 0.9)
b.shot(0, (0.7, 0, 0, 8.4, 3, 7.6), 0.6, 0, "ground")
b = B("Eight. Nine. Ten. Poof.")
t = b.w(3)
for n, x in (("mayor", 6.4), ("mia", 3.0), ("grandma", -5.6)):
    put(b, n, x, -4.4, 0, "shock")
    bounce(b, n, per=0.36, phase=0.1 * x % 1, loud=0.15)
put(b, "zeke", 3.4, 0.4, 70, "furious")
tr = stride(b, "zeke", (-1.6, 0.4), 0.0, t, 0.15, 40)
held(b, "zeke", 0, t, tr, hide=round(t, 3))
b.do("zeke", "face", b.w(2), face="scream").do("zeke", "hide", t)
for i in range(3):
    b.sign(str(i + 8), (2.8 - 2.2 * i, 0.4, 6.4), b.w(i), size=(0.9, 0.9, 1.3)[i], color=RED if i == 2 else GOLD).sfx("ui_pop", b.w(i), 0.9)
poof(b, t, -1.6, 1.0, 2.0, 1.7).shot(0, (0.4, -0.8, 0, 11.4, 4, 9.0), 0.6, 0, "ground", kick=t)

# 33 the moon
b = B("I was on the moon.", MOON)
b.d["place"]["zeke"] = [0.4, 0.4, 0, -8]
b.do("zeke", "sink", 0, to=0.0, dur=0.24).do("zeke", "face", 0, face="scream").do("zeke", "pose", 0, pose=HUG_BALL, keep=True).do("zeke", "face", 0.3, face="shock")
b.prop("dad_ball", (0.4, 1.5, 8), name="dad_ball", path=[[0, 0.4, 1.55, 0, 10.1, 0, 1], [0.24, 0.4, 1.55, 0, 2.15, 0, 1], [b.end + 0.1, 0.4, 1.55, 0, 2.15, 0, 1]])
b.fx("dust", 0.24, 0.4, 0.8, 0.3, 1.5).sfx("thud", 0.24, 1.0).sfx("ding", b.w(4), 0.7).shot(0, (1.6, -1, 0, 9.6, 5, 13.0), 0.6, 0, "ground", kick=0.24)
b = B("And there was Dad!", MOON)
put(b, "zeke", 2.8, 0.8, -16, "joy").do("zeke", "hop", b.w(1), face="love")
held(b, "zeke")
put(b, "dad", -2.8, -0.4, 14, "shock").do("dad", "pose", 0.03, pose={"arms.swing": [30, 30], "arms.raise": [20, 20]}, face="terror", keep=True)
b.fx("sparkle", b.w(3), -2.8, 1.0, 7.4).sfx("ui_confirm", b.w(3), 0.9).shot(0, (0, 0, 0, 10.4, 3, 9.8), 0.6, 0, punch=b.w(3))
b = B("But he wasn't smiling.", MOON)
put(b, "dad", 0, 0, 0, "terror").do("dad", "look", b.w(2), turn=0, nod=12).do("dad", "face", b.w(3), face="worried").sfx("ui_error", b.w(3), 0.6).sfx("rise", 0.05, 0.6).shot(0, "dad", "close", 6, punch=b.w(3))
b = B("He was pointing at a footprint.", MOON)
f = b.w(5)
put(b, "dad", -4.6, -2.0, 24, "terror").do("dad", "point", b.w(2), xy=[1.0, 2.0], face="terror")
b.prop("moon_footprint", (1.8, 2.0, 0), name="footprint", yaw=14)
b.sfx("ding", f, 0.8).sfx("thud", f, 0.8).shot(0, (-4.0, -1.6, 0, 6.6, 3, 8.0), 0.58, 10).shot(b.w(3, -0.03), (-0.6, 0.8, 0, 12, 11, 4.5), 0.66, 14, "high", punch=f)
b = B("It was bigger than a car.", MOON)
c = b.w(5)
b.prop("moon_footprint", (0, 0, 0), name="footprint", yaw=0, scale=1.25).prop("golf_cart", (0, 0.4, 0.1), name="car", yaw=0, scale=0.95, show=round(c, 3))
put(b, "zeke", 6.6, 2.4, -34, "shock").do("zeke", "look", 0.05, turn=-20, nod=16).do("zeke", "pose", c, pose="hands_on_head", face="scream", keep=True)
b.sign("CAR", (0, 0, 6.0), c, size=0.8).fx("dust", c, 0, 2, 0.4, 1.0).sfx("ui_pop", c, 1.0).shot(0, (1.2, 0.4, 0, 12, 12, 4.5), 0.66, 12, "high", punch=c)

# 38 the cliffhanger
b = B('"Zeke," he whispered.', MOON)
put(b, "dad", -2.3, -0.2, 16, "terror").do("dad", "pose", 0.03, pose={"larm.swing": 120, "larm.twist": 40, "torso.pitch": 8}, face="terror", keep=True).do("dad", "look", b.w(2), turn=20, nod=-16)
put(b, "zeke", 2.4, 0.6, -20, "shock").do("zeke", "look", 0.05, turn=-24, nod=-8).do("zeke", "face", b.w(1), face="worried")
held(b, "zeke")
b.sfx("rise", 0.1, 0.9).shot(0, (0, 0, 0, 8.8, 3, 8.6), 0.6, 0, punch=b.w(2))
b = B('"Don\'t turn around."', MOON)
t = b.w(1)
put(b, "dad", -3.9, 0.8, 14, "terror").do("dad", "pose", t, pose="hands_on_head", face="scream", keep=True)
put(b, "zeke", 3.6, 1.6, -8, "worried").do("zeke", "hop", t, face="terror").do("zeke", "look", b.w(2), turn=0, nod=0)
held(b, "zeke")
legs(b, t, -6.6).shot(0, (0, -3, -1, 12.6, 10, 16.0), 0.64, 0, "ground", kick=t)
b = B("Follow for Episode 2.", MOON)
put(b, "dad", -3.9, 1.0, 12, "terror").do("dad", "pose", 0.02, pose="hands_on_head", face="terror", keep=True)
put(b, "zeke", 3.6, 1.6, -8, "terror").do("zeke", "face", b.w(2), face="scream")
held(b, "zeke")
legs(b, None, -6.6)
r = 4.4
P = []
for i in range(int(b.end * 24) + 4):
    u = (i / 24 / 0.9 + 0.5) % 1.0
    P.append([round(i / 24, 3), 9.4, -9, 0, round(r + 9 * abs(math.cos(math.pi * u)), 3), -8 * i, round(r / 0.75, 2)])
b.prop("basketball", (9.4, -9, r), name="giant ball", scale=round(r / 0.75, 2), path=P).sfx("thud", 0.02, 1.0).sfx("thud", 0.9, 1.0)
b.sign("FOLLOW!", (0, -4.0, 11.2), 0.0, b.w(2), 0.95).sign("EPISODE 2", (0, -4.0, 11.2), b.w(2), size=0.95).sfx("ui_confirm", b.w(2), 0.9).shot(0, (0, -2, -2, 12.6, 8, 19.6), 0.66, 0, "ground", punch=b.w(2))

finish(extras=("ben", "buddy"))
