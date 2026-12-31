"""Writes plan.json for Travelling, episode 5, the finale (Buzzer Beater):  python examples/travel5/make_plan.py bounce/clips/travel5"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from hoops_stage2 import *  # noqa: E402,F401,F403
from hoops_stage2 import B as B_  # noqa: E402

open_clip(sys.argv[1])
SIZE["stretch"] = 2.5                                      # he got smaller at the end of episode 4: 13 high
CUP = (0, -15.1, 10.0)                                     # the middle of the rim (radius 1.25)
R_ = 0.75


def B(text, set_=TOWN, look="dusk", **kw):
    return B_(text, set_, look=look, **kw) if look else B_(text, set_, **kw)


def clock(b, lib, **kw):
    return b.prop(lib, (0, -30, 0), name=kw.pop("name", "shot_clock"), **kw)


def tick(b, lib, n=2):
    clock(b, lib)
    for i in range(n):
        b.sfx("wood_knock", 0.05 + 0.45 * i, 1.0)
    return b.shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=0.05)


def still(b, *who, face="shock"):
    """(name, x, y, height): floating in one place, bobbing a little."""
    return floaters(b, *who, dz=0.5, face=face)


# 0 the hook: the whole town lifts off
b = B("In this town, if the ball is in the air when the buzzer goes, it still counts.")
moon_up(b)
f, z = b.w(5), b.w(11)
clock(b, "clock_0001", hide=round(z, 3)); clock(b, "shot_clock_zero", name="clock zero", show=round(z, 3))
for i, (n, x, y, h) in enumerate((("mayor", 6.0, -2.6, 9.0), ("grandma", 1.8, 0.8, 6.0), ("jax", -2.4, -2.2, 9.4), ("mia", -6.0, 0.4, 7.0))):
    put(b, n, x, y, 0, "scream").do(n, "pose", 0, pose=FLOAT, face="scream", keep=True).do(n, "sink", 0, to=-h, dur=1.5)
    b.do(n, "hide", f - 0.04)
    for j in range(5):
        b.do(n, "pose", 0.35 * j + 0.05 * i, pose={"legs.swing": [22, -22] if (i + j) % 2 else [-22, 22], "torso.roll": 12 if (i + j) % 2 else -12}, keep=True)
P = [(f, 10.0, -13.0, 4.0)] + [(f + (b.end - f) * u, 10.0 - 7.2 * u, -14 - 1.0 * u, 4.0 + 15.5 * u - 7.5 * u * u) for u in (0.2, 0.4, 0.6, 0.8, 1.0)]
fly(b, "basketball", P, "ball", 2.2, 200, show=round(f - 0.05, 3))
b.sfx("rise", 0.0, 1.0).sfx("whoosh", 0.05, 1.0).sfx("whoosh", f, 0.8).sfx("fire_alarm", z, 0.6).sfx("ui_confirm", b.w(15), 0.8).shot(0, (0, -1.4, 0, 14.4, 5, 14.5), 0.64, 0, "ground").shot(f - 0.04, (3.6, -14, 5.0, 14, 5, 16.0), 0.62, 0, "ground", punch=z)
b = B("Twenty-four seconds.")
tick(b, "clock_0024", 3)
b = B("Then the moon takes the whole town. Forever.")
f = b.w(7)
moon_up(b, -4, -100, 40)
floaters(b, ("mia", 5.4, -3.0, 0.4), ("ben", 1.8, -2.0, 1.4), ("jax", -2.0, -3.0, 0.2), ("kai", -5.6, -2.2, 1.2), dz=4.0)
b.sign("FOREVER", (0, -3.0, 14.4), f, size=1.2, color=RED).sfx("rise", 0.1, 0.9).sfx("thud", f, 1.0).shot(0, (0, -2.4, 0, 14.4, 5, 17.0), 0.64, 0, "ground", punch=b.w(3)).shot(f - 0.04, (0, -2.4, 1, 13.4, 5, 16.6), 0.66, 0, "ground", punch=f)

# 3 everybody floats
b = B("The Mayor was floating.")
moon_up(b); still(b, ("mayor", 0, 0, 2.4), face="terror"); b.sfx("rise", 0.05, 0.6).shot(0, (0, 0, 1.6, 6.6, 3, 8.4), 0.6, 0, "ground", punch=b.w(3))
b = B("Grandma was floating.")
moon_up(b); still(b, ("grandma", 0, 0, 2.4), face="joy"); b.do("grandma", "pose", 0.06, pose=UP, face="joy", keep=True).sfx("rise", 0.05, 0.6).sfx("ui_confirm", b.w(2), 0.5).shot(0, (0, 0, 1.6, 6.4, 3, 8.2), 0.6, 0, "ground", punch=b.w(2))
b = B("Even Gary's sock was floating.")
t = b.w(4)
moon_up(b)
P = [[round(0.12 * i, 3), 1.6, -4.0, 20 + 40 * 0.12 * i, round(5.0 + 1.2 * 0.12 * i, 3), 0, 2.4] for i in range(int(b.end / 0.12) + 2)]
b.prop("old_sock", (1.6, -4.0, 5.0), name="sock", scale=2.4, path=P)
still(b, ("gary", -3.4, -1.0, 1.4), face="love"); b.do("gary", "point", 0.1, xy=[2, -3], face="love").sfx("ui_drop", t, 0.8).shot(0, (-0.4, -2.4, 0.6, 11.0, 5, 15.4), 0.62, 0, "ground", punch=b.w(2))

# 6 one basket
b = B("We needed one basket. Just one.")
t = b.w(3)
b.fx("sparkle", t, 0, -13, 11).sfx("ding", t, 0.9)
u = b.w(4)
put(b, "zeke", 0, 0.8, 0, "terror").do("zeke", "pose", u, pose=dict(FINGER), face="terror", keep=True)
b.sfx("ui_error", b.w(5), 0.6).shot(0, (CUP[0], CUP[1], 8.4, 7.4, 3, 7.0), 0.56, 0, "ground", punch=t).shot(u - 0.04, (0, 0.8, 0, 5.4, 2, 6.6), 0.58, 0, punch=b.w(5))
b = B("Dad jumped for the ball.", not_shown={"jumped": "he leaps up at the ball"})
moon_up(b)
t = b.w(1)
put(b, "dad", 1.0, 0, 0, "furious").do("dad", "pose", t, pose=UP, face="scream", keep=True).do("dad", "sink", t, to=-4.4, dur=0.5)
b.prop("dad_ball", (-1.2, 0.6, 12.4), name="dad_ball", path=[[0, -1.2, 0.6, 0, 11.4, 0, 1], [round(b.end + 0.1, 3), -1.6, 0.6, 0, 13.6, 40, 1]])
b.fx("dust", t, 1.0, 0.6, 0.2, 0.9).sfx("whoosh", t, 1.0).shot(0, (0, 0, 0, 9.0, 3, 14.6), 0.64, 0, "ground", punch=t)
b = B("He missed.")
moon_up(b)
t = b.w(1)
floaters(b, ("dad", 0.6, 0, 5.4), dz=2.2, face="scream")
b.prop("dad_ball", (-2.4, 0.6, 10), name="dad_ball", path=[[0, -2.0, 0.6, 0, 11.6, 0, 1], [round(b.end + 0.1, 3), -3.2, 0.6, 0, 9.4, 40, 1]])
b.sfx("ui_error", t, 0.9).shot(0, (-0.6, 0, 4.6, 7.8, 3, 9.0), 0.6, 0, "ground", punch=t)
b = B("Stretch jumped for the ball.", not_shown={"jumped": "he leaps up at the ball"})
moon_up(b)
t = b.w(1)
put(b, "stretch", 0, -5, 0, "furious").do("stretch", "pose", t, pose=UP, face="scream", keep=True).do("stretch", "sink", t, to=-4.4, dur=0.5)
b.prop("dad_ball", (4.6, -4, 18), name="dad_ball", scale=1.3, path=[[0, 4.6, -4, 0, 17.4, 0, 1.3], [round(b.end + 0.1, 3), 5.4, -4, 0, 18.6, 40, 1.3]])
b.fx("dust", t, 0, -3, 0.3, 1.6).sfx("thud", t, 0.9).sfx("whoosh", t, 1.0).shot(0, (0.6, -4.6, 0, 15.0, 5, 21.0), 0.66, 0, "ground", punch=t)
b = B("He hit his head.")
t = b.w(1)
put(b, "stretch", 0, -14.2, 0, "furious").do("stretch", "pose", 0, pose=UP, face="furious", keep=True)
b.d["place"]["stretch"] = [0, -12.6, 0, 2.6]
b.do("stretch", "sink", 0, to=-0.6, dur=max(0.12, t)).do("stretch", "face", t, face="dizzy").do("stretch", "pose", t + 0.06, pose="hands_on_head", face="dizzy", keep=True).do("stretch", "sink", t + 0.05, to=1.6, dur=0.4)
b.fx("impact", t, 0, -10, 13.4).fx("sparkle", t + 0.1, 2.4, -10, 14).fx("sparkle", t + 0.2, -2.4, -10, 14).sfx("metal_heavy", t, 1.0).sfx("boing", t, 0.9).shot(0, (0, -12, 4.0, 11, 4, 12.0), 0.6, 0, "ground", kick=t)

# 11 the ball comes to me
b = B("And the ball rolled to me.")
t = b.w(5)
put(b, "zeke", 0, 0, 0, "shock").do("zeke", "look", 0.05, turn=24, nod=14).do("zeke", "look", t, turn=0, nod=26).do("zeke", "face", t, face="terror")
b.prop("dad_ball", (5, 1.8, 0.75), name="dad_ball", path=[[0, 5.6, 2.0, 0, 0.75, 0, 1], [round(t, 3), 0.2, 1.7, 0, 0.75, -420, 1], [round(b.end + 0.1, 3), 0.0, 1.7, 0, 0.75, -440, 1]])
b.sfx("step_concrete", 0.2, 0.6).sfx("hit_soft", t, 0.8).shot(0, (1.4, 0.6, 0, 8.4, 3, 6.0), 0.56, 0, "ground", punch=t)
b = B("The kid who can't bounce.")
put(b, "zeke", 0, 0.4, 0, "terror").do("zeke", "look", 0.1, turn=0, nod=0); held(b, "zeke", dz=-0.7)
b.do("zeke", "face", b.w(3), face="worried").sfx("ui_error", b.w(3), 0.6).shot(0, "zeke", "close", -6, punch=b.w(4))
b = B("Ten seconds.")
tick(b, "clock_0010", 2)
b = B('"I can\'t," I said.')
put(b, "zeke", 0, 0.6, 0, "cry").do("zeke", "look", 0.05, turn=-20, nod=8).do("zeke", "look", b.w(2), turn=20, nod=8); held(b, "zeke")
moon_up(b); b.shot(0, (0, 0.6, 0, 5.4, 2, 6.0), 0.58, 0, punch=b.w(1))
b = B("Dad smiled.")
moon_up(b); still(b, ("dad", -2.0, 0, 2.6), face="happy"); b.do("dad", "look", 0.05, turn=-20, nod=14).do("dad", "face", b.w(1), face="joy")
put(b, "zeke", 2.6, 1.0, -10, "sad").do("zeke", "look", 0.05, turn=20, nod=-20); held(b, "zeke")
b.sfx("sparkle", b.w(1), 0.6).shot(0, (0, 0.2, -1, 9.0, 3, 10.8), 0.6, 0, "ground", punch=b.w(1))
b = B('"You don\'t have to bounce it. Just let it go."', not_shown={"bounce": "he does not have to"})
t, u = b.w(6), b.w(9)
moon_up(b); still(b, ("dad", 0, 0, 2.6), face="happy"); b.do("dad", "pose", t, pose={"arms.swing": [130, 130], "arms.raise": [10, 10]}, face="joy", keep=True)
b.sfx("ding", u, 0.8).shot(0, (0, 0, 3.6, 5.8, 3, 6.4), 0.56, 0, punch=b.w(4)).shot(t - 0.04, (0, 0, 2.0, 7.4, 3, 9.0), 0.6, 0, "ground", punch=u)

# 17 up
b = B("Five.")
tick(b, "clock_0005", 1)


def lifted(b, x, y, z, dz, kid="terror", ball=True, face="furious", yaw=0, t0=0.0, dur=None):
    """Stretch holds me over his head: his feet at z, rising by dz."""
    top = 5.35 * 2.5 + 0.55
    dur = round(b.end, 2) if dur is None else dur
    b.d["place"]["stretch"] = [x, y, yaw, -z]
    b.do("stretch", "face", 0, face=face).do("stretch", "pose", 0, pose={"arms.swing": [176, 176], "arms.raise": [-20, -20]}, face=face, keep=True).do("stretch", "sink", t0, to=-(z + dz), dur=dur)
    b.d["place"]["zeke"] = [x, y + 0.2, yaw, -(z + top)]
    b.do("zeke", "face", 0, face=kid).do("zeke", "sink", t0, to=-(z + top + dz), dur=dur)
    b.d.setdefault("contacts", []).append(["zeke", "stretch", -1, "end"])
    if ball:
        h = 2.3 + z + top
        b.do("zeke", "pose", 0, pose=HUG_BALL, face=kid, keep=True)
        b.prop("dad_ball", (x, y + 1.35, h), name="dad_ball", path=[[0, x, y + 1.35, 0, h, 0, 1]] + [[round(t0 + dur * i / 8, 3), x, y + 1.35, 0, round(h + dz * _ease(i / 8), 3), 0, 1] for i in range(1, 9)] + [[round(t0 + dur + 0.2, 3), x, y + 1.35, 0, round(h + dz, 3), 0, 1]])
    return b


def _ease(u):
    return u * u * (3 - 2 * u)


b = B("So Stretch picked me up.")
t = b.w(2)
moon_up(b)
lifted(b, 0, -5, 0, 0.0, kid="shock"); b.do("stretch", "face", t, face="happy").sfx("whoosh", t, 0.9).sfx("rise", t, 0.8).shot(0, (0, -4.6, -1, 11.0, 5, 22.0), 0.66, 0, "ground", punch=t)
b = B("Four. Higher than the houses.")
t = b.w(1)
moon_up(b)
lifted(b, 0, -9, 1.0, 5.0, t0=t, dur=round(b.end - t, 2)); b.sign("4", (5.6, -8, 19.0), 0.0, size=1.4, color=RED).sfx("wood_knock", 0.03, 1.0).sfx("rise", t, 1.0).shot(0, (0, -8, 0, 15.0, 5, 26.0), 0.68, 0, "ground", punch=t)
b = B("Three. Higher than the trees.")
t = b.w(1)
moon_up(b)
lifted(b, 0, -9, 7.0, 6.0, t0=t, dur=round(b.end - t, 2)); b.sign("3", (5.6, -8, 26.0), 0.0, size=1.4, color=RED).sfx("wood_knock", 0.03, 1.0).sfx("rise", t, 1.0).shot(0, (0, -8, 8, 15.0, 5, 26.0), 0.68, 0, "ground", punch=t)
b = B("Two. I closed my eyes.")
t = b.w(2)
moon_up(b)
lifted(b, 0, -9, 13.0, 0.4); b.do("zeke", "face", t, face="sleep").sign("2", (2.3, -9, 32.2), 0.0, size=0.7, color=RED).sfx("wood_knock", 0.03, 1.0).shot(0, (0, -8.6, 26.2, 7.0, 3, 6.2), 0.56, 0, punch=t)
b = B("One. I threw it.")
t = b.w(2)
moon_up(b)
lifted(b, 0, -9, 13.0, 0.0, ball=False, kid="furious")
b.do("zeke", "pose", 0, pose={"arms.swing": [150, 150], "arms.raise": [-14, -14], "torso.pitch": -8}, face="furious", keep=True).do("zeke", "pose", t, pose={"arms.swing": [100, 100], "arms.raise": [-10, -10], "torso.pitch": 14}, face="scream", keep=True)
fly(b, "dad_ball", [(0, 0, -8.4, 32.4), (t - 0.04, 0, -8.4, 32.4), (t + 0.12, 0, -5.6, 34.4), (t + 0.26, 0.4, -2.6, 35.0), (t + 0.45, 1.0, 2.0, 33.4)], "dad_ball")
b.sign("1", (2.8, -9, 33.0), 0.0, size=0.9, color=RED).sfx("wood_knock", 0.03, 1.0).sfx("whoosh", t, 1.0).shot(0, (0, -8, 25.0, 8.4, 3, 9.6), 0.6, 0, punch=t)
b = B("Buzz!")
clock(b, "shot_clock_zero"); b.sfx("fire_alarm", 0.0, 1.0).sfx("ui_error", 0.02, 1.0).fx("impact", 0.03, 0, -28, 22).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", kick=0.03)

# 24 the shot
b = B("But the ball was still in the air.")
t = b.w(4)
moon_up(b)
P = [(b.end * u, 8.0 - 14.0 * u, -4, 9.0 + 13 * u - 12 * u * u) for u in (0, 0.15, 0.3, 0.45, 0.6, 0.75, 0.9, 1.0)]
fly(b, "dad_ball", P, "dad_ball", 1.7, 260)
for i, (n, x, z) in enumerate((("mayor", 4.6, 1.4), ("grandma", 0, 0.8), ("dad", -4.6, 1.8))):
    b.d["place"][n] = [x, 0, 0, -z]
    b.do(n, "pose", 0, pose=FLOAT, face="shock", keep=True).do(n, "look", 0.05, turn=30, nod=-22).do(n, "look", b.end * 0.5, turn=0, nod=-26).do(n, "look", b.end * 0.8, turn=-30, nod=-22)
b.sfx("whoosh", 0.1, 0.9).sfx("rise", 0.3, 0.6).shot(0, (0, -1, 0, 13.4, 5, 15.0), 0.64, 0, "ground", punch=t)
b = B("It hit the rim.")
t = b.w(3)
x0, y0, z0 = CUP
fly(b, "dad_ball", [(0, 5.0, y0 + 5, z0 + 7), (t * 0.5, 3.0, y0 + 2.6, z0 + 5.0), (t, 1.2, y0 + 0.3, z0 + 0.86), (t + 0.14, 0.6, y0 + 0.4, z0 + 2.3), (t + 0.3, 0.1, y0 + 0.9, z0 + 1.6), (t + 0.42, -0.1, y0 + 1.2, z0 + 0.86)], "dad_ball")
b.fx("impact", t, 1.2, y0 + 1.4, z0 + 0.6).sfx("metal", t, 1.0).shot(0, (0.4, y0, 7.4, 8.4, 4, 8.4), 0.58, 0, "ground", kick=t)
b = B("It went round. And round. And round.")
n = int((b.end + 0.1) * 24) + 1
P = []
for i in range(n + 1):
    q, a = i / 24, math.pi / 2 + 2 * math.pi * (i / 24) / 0.62
    P.append([round(q, 3), round(x0 + 1.12 * math.cos(a), 3), round(y0 + 1.12 * math.sin(a), 3), 0, round(z0 + 0.84 + 0.05 * math.sin(3 * a), 3), -30 * i, 1.0])
b.prop("dad_ball", P[0][1:3] + [P[0][4]], name="dad_ball", path=P)
for q in (0.05, 0.36, 0.67, 0.98, 1.29, 1.6):
    b.sfx("metal", q, 0.5)
s1, s2 = b.w(3), b.w(5)
moon_up(b)
b.shot(0, (0, y0, 8.2, 6.4, 4, 6.0), 0.58, 0, "ground").shot(s1 - 0.03, (0, y0, 8.6, 5.4, 4, 5.0), 0.58, 16, "chest").shot(s2 - 0.03, (0, y0, 8.8, 4.6, 4, 4.4), 0.58, -8, "ground", punch=s2 + 0.1)
b = B("Plop.")
fly(b, "dad_ball", [(0, 0.3, y0 + 0.3, z0 + 0.8), (0.08, 0, y0, z0 + 0.3), (0.2, 0, y0, z0 - 1.4), (0.34, 0, y0 + 0.2, z0 - 5), (0.5, 0, y0 + 0.4, 0.75)], "dad_ball")
b.fx("confetti", 0.14, 0, y0 + 1, z0 + 1).fx("sparkle", 0.12, 1.2, y0 + 2, z0).sfx("cloth", 0.1, 1.0).sfx("ui_confirm", 0.14, 1.0).shot(0, (0, y0, 6.6, 7.0, 4, 8.0), 0.58, 0, "ground", punch=0.1)
b = B("The clock went dark.", look=None)
t = b.w(3)
clock(b, "shot_clock_zero", hide=round(t, 3)); clock(b, "shot_clock_off", name="clock off", show=round(t, 3)); b.sfx("ui_drop", t, 1.0).sfx("metal_heavy", t, 0.6).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=t)
b = B("And everybody came down.", look=None)
for i, (n, x, y) in enumerate((("mayor", 7.2, -2.4), ("grandma", 2.4, 1.0), ("dad", -2.4, -2.0), ("mia", -7.2, 1.0))):
    q = 0.34 + 0.16 * i
    b.d["place"][n] = [x, y, 0, -(12 + 2 * i)]
    b.do(n, "pose", 0, pose=FALLING, face="scream", keep=True).do(n, "sink", 0, to=0, dur=q).do(n, "pose", q + 0.04, pose=UP, face="joy", keep=True).fx("dust", q, x, y + 0.8, 0.2, 0.9).sfx("thud", q, 0.8)
b.fx("confetti", 0.7, 0, 1, 9).shot(0, (0, 0, 0, 16.6, 4, 11.4), 0.62, 0, "ground", kick=0.34)

# 30 Stretch
b = B("Stretch got smaller. And smaller.", look=None)
t, u = b.w(2), b.w(4)
put(b, "stretch", 0, -3, 0, "shock").do("stretch", "shrink", t, to=1.6, dur=0.26).do("stretch", "shrink", u, to=0.86, dur=0.26).do("stretch", "face", u, face="joy")
put(b, "zeke", 4.0, 1.4, -10, "shock"); put(b, "dad", -4.2, 1.0, 10, "shock")
b.fx("dust", t, 0, -1.4, 1, 1.3).sfx("fall", t, 0.9).sfx("fall", u, 0.9).shot(0, (0, -1.6, -1, 13.4, 6, 16.0), 0.66, 0, "ground", punch=t).shot(u - 0.05, (0, -1.0, 0, 13.0, 6, 9.4), 0.6, 0, "ground", punch=u)
b = B("Now he's just a kid, like me.", look=None)
t = b.w(6)
put(b, "kidstretch", 1.7, 0, -8, "joy"); put(b, "zeke", -1.7, 0.2, 8, "happy").do("zeke", "face", t, face="joy")
b.do("kidstretch", "pose", b.w(4), pose=UP, face="joy", keep=True).do("zeke", "pose", t, pose=UP, face="joy", keep=True).fx("sparkle", t, 0, 1.6, 6.6).sfx("ui_confirm", t, 0.8).shot(0, (0, 0, 0, 7.8, 3, 7.4), 0.58, 0, "ground", punch=t)
b = B("And me? I still can't bounce a ball.", look=None)
h1, h2 = b.w(4), b.w(7, 0.04)
put(b, "zeke", 0, 0, 0, "happy").do("zeke", "pose", 0.03, pose={"rarm.swing": 96}, face="happy", keep=True).do("zeke", "pose", h1 - 0.1, pose={"rarm.swing": 30}, keep=True)
fly(b, "basketball", [(0, 0.62, 1.7, 2.9), (h1 - 0.12, 0.62, 1.7, 2.7), (h1 + 0.04, 0.6, 1.8, 0.75), (h1 + 0.24, 0.3, 1.8, 5.6), (h2, 0.0, 1.55, 3.9), (h2 + 0.2, 0.8, 3.0, 4.4), (h2 + 0.5, 2.2, 4.2, 0.75)], "ball")
b.do("zeke", "look", h1 + 0.05, turn=0, nod=-26).do("zeke", "pose", h2, pose={"arms.swing": [70, 70], "arms.raise": [40, 40], "torso.pitch": -14}, face="scream", keep=True).fx("impact", h2, 0, 1.4, 3.6).sfx("punch", h2, 1.0).sfx("boing", h2, 0.7).shot(0, (0.2, 0.6, 0, 5.8, 3, 6.4), 0.58, 0, "ground", punch=h2)
b = B("So Stretch carries me everywhere.", look=None)
t = b.w(4)
ride(b, (3.0, -4.6), (-0.8, 1.8), 0.0, b.end + 0.1, 30, 0.24, 0.44, dad="kidstretch", face="joy", kid="joy", off=0.85, sink=-2.8)
b.shot(0, (1.2, -1.4, 0, 7.6, 3, 9.0), 0.62, 0, "ground", punch=t)

# 34 the last secret
b = B("But last night, a ball fell from the moon.", look="night", not_shown={"fell": "the ball falls"})
t = b.w(5)
moon_up(b, -14, -110, 40)
put(b, "zeke", 3.0, 0.4, -10, "happy").do("zeke", "look", b.w(3), turn=20, nod=-26).do("zeke", "face", t, face="shock").do("zeke", "hop", t + 0.1, face="shock")
ball_drop(b, -1.6, 0.6, t + 0.06, 0.75, (0.4, 1.6), T=0.5, h0=24, h=2.4, lib="zeke_ball")
b.sfx("whoosh", max(0, t - 0.4), 1.0).sfx("sparkle", t, 0.7).shot(0, (0.6, -1, 0, 9.6, 4, 12.5), 0.62, 0, "ground", kick=t + 0.06)
b = B("And it had my name on it.", look="night")
t = b.w(4)
b.prop("zeke_ball", (0, 2.0, 0.95), name="zeke_ball", scale=1.25)
put(b, "zeke", 0, 0, 0, "shock").do("zeke", "look", 0.05, turn=0, nod=24).do("zeke", "face", t, face="terror").sfx("ding", t, 0.9).sfx("rise", 0.05, 0.7).shot(0, (0, 1.0, 0, 5.6, 3, 5.6), 0.56, 0, "ground", punch=t)
b = B("Follow for what happens next.", look="night")
t = b.w(2)
moon_up(b, -2, -100, 40)
put(b, "zeke", 0, 0.8, 0, "terror").do("zeke", "look", t, turn=0, nod=-20); held(b, "zeke", lib="zeke_ball")
b.sign("FOLLOW!", (0, 0, 7.6), 0.0, t, 0.85).sign("WHO THREW IT?", (0, 0, 7.6), t, size=0.75).sfx("ui_confirm", t, 0.9).shot(0, (0, 0.4, -1, 8.4, 3, 11.4), 0.6, 0, "ground", punch=t)

finish(extras=("buddy", "earl"))
