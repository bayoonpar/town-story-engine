"""Writes plan.json for Travelling, episode 4 (Rebound):  python examples/travel4/make_plan.py bounce/clips/travel4"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from hoops_stage2 import *  # noqa: E402,F401,F403
from hoops_stage2 import B as B_  # noqa: E402

open_clip(sys.argv[1])
THROW = {"rarm.swing": 170, "rarm.raise": 0, "torso.pitch": -10}
THROWN = {"rarm.swing": 60, "rarm.raise": -10, "torso.pitch": 14}


def B(text, set_=TOWN, **kw):
    return B_(text, set_, **kw)


def clock(b, lib, **kw):
    return b.prop(lib, (0, -30, 0), name=kw.pop("name", "shot_clock"), **kw)


def throw(b, who, x, y, yaw, item, t, scale=1.0, z=4.6, face="happy"):
    """`who` throws the thing over a shoulder, out of the picture (to screen right)."""
    put(b, who, x, y, yaw, face).do(who, "pose", 0, pose=THROW, face=face, keep=True).do(who, "pose", t, pose=THROWN, face="joy", keep=True)
    fly(b, item, [(0, x + 0.7, y + 0.5, z), (t, x + 0.6, y + 0.8, z), (t + 0.2, x - 3, y + 0.4, z + 3.4), (t + 0.45, x - 8, y - 2, z + 5), (t + 0.8, x - 16, y - 6, z + 2)], item, scale)
    return b.sfx("whoosh", t, 1.0)


# 0 the hook
b = B("In this town, whatever you throw away comes back bigger.")
t = 0.44
put(b, "kai", 2.0, -0.6, 0, "shock").do("kai", "pose", 0, pose=THROWN, face="joy", keep=True).do("kai", "face", 0.3, face="scream").do("kai", "run", t - 0.04, to=[2.6, 5.0], stop=False)
fly(b, "basketball", [(0, 1.2, 0.8, 5.4), (0.16, -2, 0, 9.5), (0.3, -4, -3, 14)], "small ball", hide=0.34)
ball_drop(b, -1.4, -7.0, t, 4.6, (0.6, 6.0), T=0.3, h0=22, h=1.6, dust=2.0, name="big ball")
put(b, "mia", -6.0, 0.6, 14, "shock").do("mia", "pose", t, pose="hands_on_head", face="scream", keep=True)
b.sfx("thud", t, 1.0).sfx("punch", t, 0.9).sfx("whoosh", 0, 1.0).shot(0, (-0.8, -2, 0, 13.4, 8, 12.6), 0.62, 0, "ground", kick=t).shot(b.w(6, -0.03), (0.2, -1, -1, 12, 8, 11.0), 0.6, 10, "ground", punch=b.w(8))
b = B("It's called a rebound.")
t = b.w(3)
b.prop("basketball", (-3.0, -6.0, 4.6), name="big ball", scale=6.1)
put(b, "zeke", 2.8, 0.8, -8, "happy").do("zeke", "point", 0.1, xy=[-4, -2], face="happy")
b.sign("REBOUND", (0, -1.0, 11.6), t, size=1.15, color=GOLD).sfx("ding", t, 0.9).shot(0, (0, -2, 0, 12.4, 6, 13.6), 0.62, 0, "ground", punch=t)

# 2 the donut and the sock
b = B("The baker threw away a donut.")
throw(b, "baker", 1.6, 0, 0, "donut", b.w(2), 0.4, 4.4).shot(0, (0.4, 0, 0, 7.8, 3, 8.4), 0.58, 0, "ground", punch=b.w(2))
b = B("It came back as big as a bus.", not_shown={"bus": "how big the donut is"})
t = b.w(1, 0.1)
P = [[round(max(0, t - 0.36 + 0.04 * i), 3), -1.0, -9.0, 0, round(max(0.0, 26 * (1 - (i / 9) ** 1.6)), 3), 0, 2.6] for i in range(10)] + [[round(t + 0.14, 3), -1.0, -9.0, 0, 1.0, 0, 2.6], [round(t + 0.26, 3), -1.0, -9.0, 0, 0, 0, 2.6], [round(b.end + 0.1, 3), -1.0, -9.0, 0, 0, 0, 2.6]]
b.prop("donut", (-1.0, -9.0, 26), name="donut", scale=2.6, path=P)
put(b, "baker", 1.4, 0.8, 0, "joy").do("baker", "face", t, face="shock").do("baker", "hop", t, face="scream").do("baker", "pose", t + 0.3, pose="hands_on_head", face="scream", keep=True)
b.fx("dust", t, -5, -6, 0.3, 1.8).fx("dust", t, 3, -6, 0.3, 1.8).fx("impact", t, -1, -6, 1).sfx("thud", t, 1.0).sfx("metal_heavy", t, 0.5).shot(0, (0.6, -5, 0, 15.5, 9, 15.0), 0.62, 0, "ground", kick=t)
b = B("Gary threw away his sock.")
throw(b, "gary", 1.6, 0, 0, "old_sock", b.w(1), 0.42, 4.0, "smug").shot(0, (0.4, 0, 0, 7.8, 3, 8.2), 0.58, 0, "ground", punch=b.w(1))
b = B("Nobody talks about the sock.")
t = b.w(1)
b.prop("old_sock", (0, -11, 0), name="sock", scale=3.6, yaw=20)
for n, x, y in (("mia", 3.8, 0.4), ("jax", 0, 1.2), ("grandma", -3.8, 0.4)):
    put(b, n, x, y, 0, "blank").do(n, "face", t, face="sus").do(n, "pose", b.w(4, 0.1), pose="hands_on_face", face="dizzy", keep=True)
b.sfx("ui_drop", 0.1, 0.9).sfx("ui_error", b.w(4), 0.7).shot(0, (0, -5, -1, 14.0, 9, 17.0), 0.64, 0, "ground", punch=b.w(4))

# 6 Dad's ball
b = B("And this morning, my dad dropped his ball.")
d = b.w(5)
put(b, "dad", 0.6, 0, 0, "joy").do("dad", "pose", 0, pose=HUG_BALL, face="joy", keep=True).do("dad", "pose", d, pose=CATCH, face="scream", keep=True)
fly(b, "dad_ball", [(0, 0.6, 1.62, 3.08), (d, 0.6, 1.7, 3.08), (d + 0.2, 0.0, 2.4, 0.75), (d + 0.4, -1.0, 3.0, 2.8), (d + 0.6, -2.2, 3.6, 0.75), (d + 1.1, -5.2, 4.0, 0.75)], "dad_ball")
b.sfx("hit_soft", d + 0.2, 1.0).sfx("hit_soft", d + 0.6, 0.7).shot(0, (0, 0.6, 0, 7.2, 3, 8.0), 0.58, 0, "ground", punch=d)
b = B("Now it was coming down Main Street.")
roller(b, (0, -46), (0, -14), 7.0)
for n, x0, x1 in (("mia", 3.0, 7.4), ("jax", -2.6, -7.4), ("ben", 7.8, 12.0)):
    put(b, n, x0, -5.0, 0, "scream").do(n, "run", 0, to=[x1, 4.0], stop=False)
for q in (0.05, 0.5, 0.95, 1.4):
    b.sfx("thud", q, 1.0)
b.shot(0, (0, -14, -3, 16, 20, 21), 0.66, 0, "ground", kick=b.w(3)).shot(b.w(5, -0.03), (0, -10, -2, 14, 14, 17.5), 0.66, 0, "ground", kick=b.w(6))
for what, flat, who, txt, x_ in (("mailbox", "mailbox_flat", "mailman", "It squashed the mailbox.", 0), ("golf_cart", "car_flat", "mayor", "It squashed the Mayor's car.", 0)):
    b = B(txt)
    t = b.w(1, 0.12)
    r = 5.0
    v = 26.0
    roller(b, (v * t + 1.6, -4.5), (-(v * (b.end + 0.1 - t)) + 1.6, -4.5), r, turn=-150)
    k = 1.6 if what == "mailbox" else 1.15
    nm = "mailbox" if what == "mailbox" else "car"
    b.prop(what, (0, -4.5, 0), name=nm, scale=k, hide=round(t, 3)).prop(flat, (0, -4.5, 0), name=nm + " flat", scale=k, show=round(t, 3))
    put(b, who, 3.6, 1.2, -10, "shock").do(who, "look", 0.03, turn=20, nod=0).do(who, "pose", t + 0.1, pose="hands_on_head", face="scream", keep=True)
    b.fx("dust", t, 0, -2.0, 0.4, 1.6).sfx("metal_heavy", t, 1.0).sfx("thud", t, 1.0).sfx("ui_drop", b.w(3), 0.6).shot(0, (0.2, -2.5, -1, 12.0, 6, 11.5), 0.6, 0, "ground", kick=t)

# 10 me
b = B("And I was next.")
roller(b, (0, -30), (0, -11.5), 6.4)
put(b, "zeke", 0, 1.6, 0, "terror").do("zeke", "look", 0.05, turn=30, nod=-10).do("zeke", "look", b.w(3), turn=0, nod=0).do("zeke", "face", b.w(3), face="scream").do("zeke", "pose", b.w(3), pose="hands_on_head", face="scream", keep=True)
b.sfx("rise", 0, 1.0).sfx("thud", 0.1, 1.0).sfx("thud", 0.55, 1.0).shot(0, (0, -4, -1, 11.0, 12, 14.5), 0.64, 0, "ground", kick=b.w(3))
b = B("Then something stopped it.")
t = b.w(2)
roller(b, (0, -14), (0, -7.6), 6.4, 0, t)
put(b, "zeke", 0, 1.8, 0, "scream").do("zeke", "pose", 0, pose=UP, face="scream", keep=True).do("zeke", "face", t + 0.2, face="sus").do("zeke", "pose", t + 0.3, pose={"arms.swing": [40, 40]}, face="shock", keep=True)
b.fx("dust", t, -4, -3, 0.4, 1.9).fx("dust", t, 4, -3, 0.4, 1.9).fx("impact", t, 0, -2, 11).sfx("metal_heavy", t, 1.0).sfx("thud", t, 1.0).shot(0, (0, -3, -1, 11.0, 10, 14.5), 0.64, 0, "ground", kick=t)
b = B("A giant red shoe.")
t = b.w(3)
b.prop("giant_legs", (0, -7.6, 0), name="giant").prop("dad_ball", (-13.5, -11, 6.4), name="dad_ball", scale=8.5)
put(b, "zeke", 3.2, 2.2, 0, "shock").do("zeke", "look", 0.05, turn=20, nod=-16).do("zeke", "face", t, face="terror")
b.sfx("rise", 0.05, 0.8).sfx("thud", t, 0.8).shot(0, (0.4, -2.5, 0, 11.6, 9, 10.4), 0.6, 0, "ground", punch=t)

# 13 Stretch
b = B("It was Stretch.")
t = b.w(2)
giant(b, 0, -9, 0, "worried").do("stretch", "look", 0, turn=0, nod=18).do("stretch", "face", t, face="sad")
b.sfx("ding", t, 0.8).shot(0, (0, -8.4, 9.6, 12, 4, 11.6), 0.62, 0, punch=t)
b = B("He followed us home.")
t = b.w(3)
giant(b, 0, -10, 0, "sad").do("stretch", "look", 0, turn=0, nod=18).do("stretch", "wave", 0.1, side="r", face="worried")
put(b, "dad", -4.0, 1.2, 0, "shock").do("dad", "look", 0.05, turn=-20, nod=-24).do("dad", "face", t, face="terror"); put(b, "zeke", 3.8, 1.6, 0, "shock").do("zeke", "look", 0.05, turn=20, nod=-26)
b.sfx("ui_question", 0.1, 0.7).shot(0, (0, -5, -4, 15, 8, 25.5), 0.68, 0, "ground", punch=t)
b = B("Everybody screamed. Everybody ran.")
t = b.w(2)
for i, (n, x, y, tx) in enumerate((("mayor", 5.4, -1.0, 9.4), ("mia", 2.0, 0.8, 5.0), ("jax", -1.8, 1.4, -4.6), ("grandma", -5.6, -1.0, -10.4))):
    put(b, n, x, y, 0, "scream").do(n, "pose", 0.02, pose="hands_on_head", face="scream", keep=True).do(n, "run", t, to=[tx, 4.0 + i % 2], stop=False)
b.sfx("fire_alarm", 0, 0.35).sfx("whoosh", t, 1.0).shot(0, (0, 0, 0, 14.4, 3, 9.0), 0.6, 0, "ground", kick=0.05)
b = B("But I looked up.")
put(b, "zeke", 0, 0.4, 0, "worried").do("zeke", "look", b.w(2), turn=0, nod=-28).do("zeke", "face", b.w(3), face="shock").sfx("rise", 0.05, 0.7).shot(0, (0, 0.4, 0, 5.2, 2, 6.6), 0.58, 6, punch=b.w(3))
b = B("And he was crying.")
t = b.w(3)
giant(b, 0, -9, 0, "sad").do("stretch", "look", 0, turn=0, nod=14).do("stretch", "face", t, face="cry").sfx("ui_error", t, 0.4).shot(0, (0, -9, 12.4, 8.2, 3, 6.2), 0.58, 0, punch=t)

# 18 fifty years ago
b = B("Fifty years ago, he was just a kid.", look="dusk")
t = b.w(7)
put(b, "kidstretch", 0, 0, 0, "joy"); bounce(b, "kidstretch", per=0.4, loud=0.6)
b.sign("50 YEARS AGO", (0, -1.0, 8.0), 0.0, t - 0.03, 0.85, WHITE).sign("A KID", (0, -1.0, 8.0), t, size=0.9, color=GOLD).sfx("sparkle", 0.05, 0.8).sfx("ding", t, 0.8).shot(0, (0, 0, 0, 7.0, 3, 9.2), 0.6, 0, "ground", punch=t)
b = B("He took ten steps, too.", look="dusk", not_shown=FAKE)
t = b.w(4, 0.16)
put(b, "kidstretch", 3.8, 0, 70, "happy")
stride(b, "kidstretch", (-1.8, 0), 0.0, t, 0.2, 34); b.do("kidstretch", "face", b.w(3), face="shock").do("kidstretch", "hide", t)
b.sign("10", (0, -0.6, 7.4), b.w(2), size=1.2, color=RED).sfx("ui_pop", b.w(2), 0.9)
poof(b, t, -1.8, 0.6, 2.4, 1.3).shot(0, (0.8, 0, 0, 9.4, 3, 8.6), 0.6, 0, "ground", kick=t)
b = B("But nobody came to get him.", MOON)
put(b, "kidstretch", 0, 0, 0, "worried").do("kidstretch", "pose", 0.05, pose=UP, face="scream", keep=True).do("kidstretch", "pose", b.w(3), pose={"arms.swing": [0, 0], "arms.raise": [0, 0]}, face="sad", keep=True).do("kidstretch", "look", b.w(4), turn=30, nod=0)
b.sfx("ui_question", 0.1, 0.5).shot(0, (1.4, -1, 0, 11, 5, 14.0), 0.6, 0, "ground").shot(b.w(3, -0.03), (0, 0, 0, 6.4, 2, 7.4), 0.58, 0, punch=b.w(5))
b = B("They forgot him.", MOON)
put(b, "kidstretch", 0, 0, 0, "sad").do("kidstretch", "sit", 0, on="floor", face="sad").do("kidstretch", "look", 0.05, turn=0, nod=16)
b.sfx("ui_error", b.w(1), 0.5).shot(0, (0.8, -1, -2, 11, 5, 14.0), 0.62, 0, "ground", punch=b.w(1))
b = B("They threw him away.", MOON, not_shown={"threw": "he sits alone on the moon"})
put(b, "kidstretch", 0, 0, 0, "sad").do("kidstretch", "sit", 0, on="floor", face="sad").do("kidstretch", "face", b.w(1), face="cry")
b.sfx("thud", b.w(3), 0.6).shot(0, (0, 0.2, 0, 6.0, 2, 5.0), 0.52, 0, punch=b.w(3))

# 23 what I realized
b = B("That's when I realized.")
t = b.w(3)
put(b, "zeke", 0, 0.4, 0, "sad").do("zeke", "look", 0.03, turn=0, nod=-10).do("zeke", "face", t, face="shock").sfx("rise", 0.02, 0.9).sfx("ding", t, 0.9).fx("sparkle", t, 1.2, 1.4, 5.0).shot(0, "zeke", "close", 6, punch=t)
b = B("Stretch is a rebound, too.")
t = b.w(3)
giant(b, 0, -9, 0, "sad").do("stretch", "look", 0, turn=0, nod=10)
b.sign("REBOUND", (0, -6.4, 21.0), t, size=1.5, color=GOLD).sfx("ding", t, 0.9).shot(0, (0, -6, 0, 15, 7, 23.5), 0.68, 0, "ground", punch=t)
b = B("He didn't want our balls.")
t = b.w(1)
giant(b, -2.6, -10, 0, "sad").do("stretch", "look", t, turn=22, nod=8).do("stretch", "look", t + 0.26, turn=-22, nod=8).do("stretch", "look", t + 0.52, turn=0, nod=8)
b.prop("ball_mountain", (9.0, -7.5, 0), name="mountain of balls", scale=1.0)
b.sfx("ui_error", t, 0.6).shot(0, (2.2, -8, 0, 21, 6, 19.0), 0.66, 0, "ground", punch=b.w(4))
b = B("He wanted somebody to play with.")
t = b.w(4)
giant(b, 0, -9, 0, "sad").do("stretch", "look", 0, turn=0, nod=20).do("stretch", "face", t, face="worried").do("stretch", "pose", 0.1, pose={"arms.swing": [58, 58], "arms.raise": [-14, -14]}, face="sad", keep=True)
b.prop("basketball", (0, -3.6, 9.0), name="ball", scale=1.6).sfx("rise", 0.05, 0.5).shot(0, (0, -8, 6.6, 12, 4, 13.6), 0.62, 0, punch=t)
b = B('So I said, "Wanna play?"')
t = b.w(3)
giant(b, 0, -10.5, 0, "sad").do("stretch", "look", 0, turn=0, nod=20).do("stretch", "face", b.w(4), face="shock")
put(b, "zeke", 0, 1.6, 0, "happy"); held(b, "zeke")
b.do("zeke", "pose", t, pose={"arms.swing": [104, 104], "arms.raise": [-14, -14]}, face="joy", keep=True)
b.sfx("ui_confirm", t, 0.8).fx("sparkle", t, 0, 3.4, 4.0).shot(0, (0, 1.6, 0, 6.0, 3, 6.6), 0.58, 0, "ground", punch=t).shot(b.w(4, -0.02), (0, -5, -3, 15, 8, 24.0), 0.68, 0, "ground")
b = B("He smiled.")
t = b.w(1)
giant(b, 0, -9, 0, "sad").do("stretch", "look", 0, turn=0, nod=8).do("stretch", "face", t, face="joy").fx("sparkle", t, 5, -5, 17).sfx("sparkle", t, 0.9).shot(0, (0, -9, 12.4, 8.2, 3, 6.2), 0.58, 0, punch=t)
b = B("And he got a little bit smaller.")
t = b.w(6)
giant(b, 0, -9, 0, "joy").do("stretch", "shrink", t, to=2.5, dur=0.3).do("stretch", "face", t, face="shock").do("stretch", "look", t + 0.3, turn=0, nod=16)
put(b, "zeke", 4.4, 1.4, 0, "joy").do("zeke", "hop", t + 0.1, face="shock"); put(b, "dad", -4.6, 1.0, 0, "happy").do("dad", "face", t + 0.1, face="shock")
b.fx("dust", t, 0, -5, 1, 1.6).sfx("fall", t, 0.9).shot(0, (0, -5, -4, 15.5, 8, 25.5), 0.68, 0, "ground", punch=t)

# 30 the clock again
b = B("But then the clock turned back on.", look="dusk")
t = b.w(5)
clock(b, "shot_clock_off", name="clock off", hide=round(t, 3)); clock(b, "clock_0024", show=round(t, 3))
put(b, "zeke", 2.4, 0.8, 0, "shock").do("zeke", "look", 0.05, turn=20, nod=-12).do("zeke", "hop", t, face="scream"); put(b, "dad", -2.6, 0.4, 0, "shock").do("dad", "look", 0.05, turn=-20, nod=-10).do("dad", "pose", t, pose="hands_on_head", face="scream", keep=True)
b.sfx("metal_heavy", t, 1.0).sfx("fire_alarm", t, 0.5).shot(0, (0, -12, -4, 19, 24, 32), 0.66, 0, "ground", kick=t)
b = B("Twenty-four seconds.", look="dusk")
clock(b, "clock_0024"); b.sfx("wood_knock", 0.05, 1.0).sfx("wood_knock", 0.5, 1.0).sfx("wood_knock", 0.95, 1.0).shot(0, (0, -30, 15.6, 23, 2, 13), 0.42, 0, "chest", punch=0.05)
b = B("The moon wanted him back.", look="dusk")
t = b.w(4)
moon_up(b, -12, -100, 40); giant(b, 0, -9, 0, "worried")
b.do("stretch", "look", 0.05, turn=24, nod=-10).do("stretch", "pose", t - 0.3, pose=FLOAT, face="scream", keep=True).do("stretch", "sink", t - 0.3, to=-3.0, dur=0.8)
b.sfx("rise", 0.05, 1.0).shot(0, (-1.4, -8, -2, 17, 6, 25.0), 0.68, 0, "ground", punch=t)
b = B("And if it can't have Stretch, it takes the whole town.", look="dusk")
t = b.w(7)
moon_up(b)
floaters(b, ("mayor", 5.6, -3.0, 0.6), ("grandma", 1.8, -1.0, 0.2), ("jax", -2.2, -2.4, 0.8), ("mia", -5.8, -1.4, 0.3), t0=0.0, dz=6.0)
b.sfx("rise", 0.1, 0.9).sfx("whoosh", t, 1.0).sfx("thud", b.w(10), 0.8).shot(0, (0, -2, -1, 14.6, 5, 12.0), 0.62, 0, "ground", punch=b.w(5)).shot(b.w(6, -0.02), (0, -2, 1, 15.0, 5, 15.5), 0.64, 0, "ground", punch=b.w(10))
b = B("Then my feet left the ground.", look="dusk")
t = b.w(3)
moon_up(b)
put(b, "zeke", 0, 0.6, 0, "worried").do("zeke", "look", 0.05, turn=0, nod=24).do("zeke", "sink", t, to=-2.4, dur=round(b.end - t, 2)).do("zeke", "face", t, face="scream").do("zeke", "pose", t, pose=FLOAT, face="scream", keep=True).do("zeke", "look", t + 0.15, turn=0, nod=0)
b.fx("dust", t, 0, 1.0, 0.2, 0.7).sfx("rise", t, 1.0).shot(0, (0, 0.6, 0, 6.6, 3, 7.8), 0.6, 0, "ground", punch=t)
b = B("Follow for the finale.", look="dusk")
moon_up(b, -4, -100, 40)
floaters(b, ("zeke", 0, 0.8, 2.4), ("dad", -4.6, -1.0, 3.6), ("mayor", 5.0, -2.6, 4.6), t0=0.0, dz=2.0)
b.sign("FOLLOW!", (0, -1.0, 11.4), 0.0, b.w(3), 0.95).sign("THE FINALE", (0, -1.0, 11.4), b.w(3), size=0.95).sfx("ui_confirm", b.w(3), 0.9).shot(0, (0, -0.6, 0, 13.0, 4, 14.5), 0.62, 0, "ground", punch=b.w(3))

finish(extras=("buddy", "earl"))
