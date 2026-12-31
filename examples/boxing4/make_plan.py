"""Writes plan.json for Out Cold (boxing), episode 4:  python examples/boxing4/make_plan.py bounce/clips/boxing4"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import box_stage  # noqa: E402
from box_stage import *  # noqa: E402,F401,F403

open_clip(sys.argv[1])


def B(text, set_=RING, look="dusk", **kw):
    return box_stage.B(text, set_, look=look, **kw)


# 0 the hook: the sun drops and the shadow grows as high as the sky
b = B("In this town, the lower the sun, the bigger your shadow.")
t = b.w(8)
big(b, 1.6, -7, 0, "evil", 1.0)
b.do("giant", "grow", 0.02, to=2.4, dur=0.7).do("giant", "grow", t - 0.1, to=3.6, dur=0.4).do("giant", "face", t, face="grin")
b.prop("sun_big", (-7.0, -26, 27), name="sun_big", scale=1.5, path=[[0, -8.0, -26, 0, 27, 0, 1.5], [0.8, -8.0, -26, 60, 13, 0, 1.5], [round(b.w(6) + 0.3, 3), -8.0, -26, 90, 8.0, 0, 1.5]])
put(b, "boxer", -1.6, 2.6, 0, "scream")
pose(b, "boxer", 0, "hands_on_head", "scream")
b.sfx("whoosh", 0, 1.0).sfx("thud", 0.6, 1.0).sfx("roar", t, 1.0).sfx("rise", 0.0, 0.8).shot(0, (0, -3, 0, 13.0, 6, 14.6), 0.56, 0, "ground", kick=0.65).shot(t - 0.12, (0, -4, 0, 14.0, 6, 21.5), 0.62, 0, "ground", kick=t + 0.2)
b = B("And Jax's shadow just got bigger than the school.", LOT)
t = b.w(5)
b.prop("school_mini", (0, -1.0, 0), name="school_mini", scale=1.0)
big(b, 0, -9, 0, "evil", 1.4)
b.do("giant", "grow", b.w(3), to=3.6, dur=0.6).do("giant", "face", b.w(8), face="grin")
b.sfx("rise", 0.0, 0.9).sfx("thud", b.w(3) + 0.5, 1.0).sfx("metal_heavy", b.w(3) + 0.5, 0.7).shot(0, (0, -4, 0, 14.0, 6, 21.5), 0.62, 0, "ground", kick=b.w(3) + 0.5)
b = B("That's not Jax.")
big(b, 0, -6, 0, "evil")
b.do("giant", "look", 0.1, turn=0, nod=12)
b.sfx("ui_error", b.w(1), 0.8).shot(0, (0, -4, 11.0, 9.0, 6, 9.6), 0.6, 0, "chest", punch=b.w(1))
b = B("The real Jax is flat, under its feet.")
big(b, 0, -5.2, 0, "evil")
waves(b, 0, 5.0, 1.15)
b.sign("HELP!", (0, 1.4, 8.6), b.w(4), size=0.9, color=RED).sfx("ui_drop", b.w(4), 0.8).sfx("wood_knock", b.w(7), 0.6).shot(0, (0, 1, 0, 9.4, 8, 7.4), 0.62, 0, "high", punch=b.w(4))

# 4 the clock
b = B("At four o'clock, it was as big as a house.", LOT, look="day")
t = b.w(8)
b.prop("house_mini", (4.3, -4, 0), name="house_mini", scale=0.72)
big(b, -4.6, -4.0, 0, "smug", 1.1)
b.do("giant", "grow", t - 0.5, to=2.05, dur=0.45).do("giant", "face", t, face="evil")
b.prop("clock_4", (0, -3, 17.2), name="clock_4", scale=1.0).sfx("ding", b.w(1), 0.9).sfx("rise", t - 0.5, 0.8).sfx("thud", t, 0.9)
b.shot(0, (-0.2, -3, 0, 19.0, 6, 21.6), 0.56, 0, "ground")
b = B("At five o'clock, it ate the bell. Gulp.", not_shown={"ate": "the bell flies into the giant's open mouth"})
e, g = b.w(4), b.w(7)
big(b, 0, -9, 0, "evil")
b.do("giant", "face", e - 0.25, face="scream").do("giant", "face", e + 0.42, face="blank").do("giant", "face", g + 0.2, face="grin")
b.prop("clock_5", (3.9, -4, 4.4), name="clock_5", scale=0.9, hide=round(e + 0.1, 3))
b.prop("bell_loose", (-3.0, -3.0, 6), name="big_bell", scale=1.4, hide=round(e + 0.42, 3),
       path=[[0, -3.2, -3, 0, 7.0, 0, 1.5], [round(e - 0.3, 3), -3.2, -3, 0, 8.0, 0, 1.5], [round(e, 3), -2.0, -3, 20, 17.5, 0, 1.4], [round(e + 0.2, 3), -0.4, -3.6, 40, 18.0, 0, 0.8], [round(e + 0.42, 3), 0, -5.6, 60, 15.6, 0, 0.15]])
b.sfx("ding", b.w(1), 0.8).sfx("bell_ring", e - 0.3, 0.5).sfx("whoosh", e, 0.9).sfx("gulp", g, 1.0).shot(0, (0, -5, 0, 14.6, 6, 22.0), 0.64, 0, "ground", punch=e).shot(g - 0.1, (0, -5, 11.0, 9.0, 6, 9.6), 0.6, 0, "chest", punch=g)
b = B("So now nobody can be saved.")
b.prop("bell_frame", (0, -4.4, 0), name="bell_frame", scale=1.1)
put(b, "mom", 2.6, 0, 10, "worried"); put(b, "boxer", -2.4, 0.3, -10, "terror")
b.do("mom", "face", b.w(2), face="terror")
pose(b, "boxer", b.w(2), "hands_on_head", "terror")
b.sfx("ui_error", b.w(5), 0.8).shot(0, (0, -1, 0, 9.0, 4, 9.0), 0.6, 0, "ground", punch=b.w(5))
b = B("And at sunset, the whole town turns into shadows. Forever.", not_shown={"shadows": "black shadows stand up behind the people"})
s, f = b.w(6), b.w(9)
b.prop("sun_big", (0, -26, 13), name="sun_big", scale=2.0, path=[[0, 0, -26, 0, 20, 0, 2.0], [round(b.end, 3), 0, -26, 70, 12.5, 0, 2.0]])
for i, (n, x, lib) in enumerate((("mia", 4.0, "shade_mom"), ("mayor", 0.0, "shade_mayor"), ("kai", -4.0, "shade_milo"))):
    q = s + 0.12 * i
    put(b, n, x, 0.4, 0, "worried").do(n, "face", q + 0.2, face="terror")
    pose(b, n, q + 0.25, {"arms.swing": [40, 40], "arms.raise": [30, 30], "torso.pitch": -8}, "terror")
    b.prop(lib, (x, -1.8, 0.1), name="shade%d" % i, scale=1.45, show=round(q, 3), path=[[round(q, 3), x, -1.8, 0, 0.1, -4, 1.45], [round(q + 0.3, 3), x, -1.8, 0, 0.1, -96, 1.45], [round(q + 0.4, 3), x, -1.8, 0, 0.1, -90, 1.45]]).sfx("whoosh", q, 0.7)
touch(b, ("mayor", "mia"), ("kai", "mayor"))
b.sfx("rise", 0.2, 0.8).sfx("metal_heavy", f, 0.9).shot(0, (0, -1, 0, 12.4, 5, 12.4), 0.62, 0, "ground", punch=s + 0.3)

# 8 the fight
b = B('"Who wants to fight me?" it roared.')
r = b.w(6)
big(b, 0, -9, 0, "evil")
pose(b, "giant", 0.05, {"arms.swing": [30, 30], "arms.raise": [70, 70], "torso.pitch": 10}, "evil")
pose(b, "giant", b.w(3), UP, "scream")
for n, x in (("mayor", 3.6), ("mia", 0.6), ("boxer", -2.6)):
    put(b, n, x, 3.6, 0, "terror")
b.sfx("roar", 0.0, 1.0).sfx("roar", r, 0.8).sfx("thud", 0.1, 0.8).shot(0, (0, -3, 0, 14.6, 8, 24.0), 0.66, 0, "ground", kick=b.w(3))
b = B("Nobody moved. I didn't move, either.")
t = b.w(4)
for n, x in (("mayor", 3.7), ("boxer", 0.0), ("mom", -3.7)):
    put(b, n, x, 0 if n != "boxer" else 0.8, 0, "blank").do(n, "look", 0.35, turn=20 if x >= 0 else -20, nod=0).do(n, "look", 0.8, turn=0, nod=0)
b.do("boxer", "face", t, face="worried")
b.sfx("ui_toggle", 0.35, 0.6).shot(0, (0, 0, 0, 11.0, 4, 8.8), 0.62, 0, "ground").shot(b.w(2, -0.03), (0, 0.8, 1.2, 4.8, 3, 5.4), 0.58, 0, "chest", punch=t)
b = B("But my shoelace did.")
t = b.w(2)
put(b, "boxer", -1.6, 0.4, 0, "worried").do("boxer", "look", t, turn=0, nod=24).do("boxer", "face", t, face="shock")
P = []
for i in range(int((b.end + 0.3) / 0.1)):
    q = 0.1 * i
    k = max(0.0, q - t)
    P.append([round(q, 3), round(-1.0 + min(1.6, 2.2 * k), 3), 1.4, 7 if i % 2 else -7, 0.0, 0, 0.62])
b.prop("long_lace", (-1.0, 1.4, 0), name="shoelace", scale=0.62, path=P)
for i in range(4):
    b.sfx("ui_toggle", t + 0.14 * i, 0.6)
b.shot(0, (0.4, 0.8, 0, 6.4, 3, 5.4), 0.58, 0, "ground", punch=t)
b = B("I fell forward. Into the ring.")
t = b.w(1)
big(b, 1.6, -8.4, 0, "evil")
put(b, "boxer", 3.8, 1.8, 62, "scream")
stride(b, "boxer", (1.6, 1.8), 0.0, max(0.1, t - 0.02), 0.12)
b.do("boxer", "fall", t, face="scream").do("giant", "look", b.w(5), turn=0, nod=20).do("giant", "face", b.w(5), face="grin")
b.sfx("boing", t, 0.6).sfx("bodyfall", t + 0.2, 1.0).fx("dust", t + 0.2, -1.2, 0.4, 0.2, 0.5).sfx("bell_ring", b.w(5), 0.6).shot(0, (-0.8, 0, 0, 10.0, 5, 8.0), 0.6, 0, "ground", kick=t + 0.2).shot(b.w(3, -0.03), (0.6, -3, 0, 14.0, 8, 21.0), 0.64, 0, "ground", punch=b.w(5))
b = B("Everybody gasped.")
t = b.w(1)
for n, x, y in (("mom", 3.7, 0), ("teacher", 0, 0.6), ("mia", -3.7, 0)):
    put(b, n, x, y, 0, "shock")
    pose(b, n, max(0.02, t - 0.1), "hands_on_head" if n == "mom" else {"arms.swing": [40, 40], "arms.raise": [40, 40], "torso.pitch": -10}, "scream" if n == "mom" else "shock")
    b.do(n, "hop", max(0.02, t - 0.1), face="scream" if n == "mom" else "shock")
touch(b, ("mia", "teacher"), ("mom", "teacher"))
b.sfx("crowd_gasp", 0.05, 1.0).shot(0, (0, 0, 0, 11.0, 4, 8.8), 0.62, 0, "ground", punch=t)

# 13 flicked
b = B("It flicked me with one finger. I got up.")
flick(b, b.w(1) + 0.05, up=b.w(8) - 0.35)
b.sfx("ui_confirm", b.w(8), 0.6).shot(0, (0.2, 0, 0, 11.4, 5, 7.0), 0.66, 0, "chest", kick=b.w(1) + 0.05)
b = B("It flicked me again. I got up. And again.")
flick(b, b.w(1) + 0.05, up=b.w(6) - 0.35)
q = b.w(8)
b.do("boxer", "face", q, face="scream").do("boxer", "fall_back", q)
b.fx("impact", q, -2.2, 1.6, 3.6).sfx("punch", q, 1.0).sfx("bodyfall", q + 0.25, 1.0).shot(0, (-0.2, 0, 0, 11.4, 5, 7.0), 0.66, 0, "chest", kick=b.w(1) + 0.05)
b = B("And this time, I couldn't get up.")
t = b.w(5)
big(b, 1.0, -8.6, 0, "evil").do("giant", "look", 0, turn=0, nod=22).do("giant", "face", t, face="grin")
down(b, "boxer", 0, 1.6, 0, "dizzy")
for i in range(3):
    pose(b, "boxer", b.w(3) + 0.3 * i, ({"arms.swing": [60, 60], "head.nod": -10}, {"arms.swing": [16, 16], "head.nod": 14})[i % 2], "dizzy")
b.sfx("cloth", b.w(3), 0.8).sfx("bodyfall", t + 0.1, 0.7).shot(0, (0, 0, 0, 8.6, 5, 7.6), 0.58, 0, "ground", punch=t)
b = B("Five. Six. Seven.")
big(b, 0, -8.6, 0, "grin").do("giant", "look", 0, turn=0, nod=22)
down(b, "boxer", 0, 1.8, 0, "worried").do("boxer", "face", b.w(2), face="terror")
count(b, [("5", b.w(0)), ("6", b.w(1)), ("7", b.w(2))], x=2.7, z=6.9, y=1.6, size=1.25)
b.shot(0, (0, 0, 0, 8.2, 5, 9.6), 0.6, 0, "ground", punch=b.w(2))

# 17 the towel
b = B("But in boxing, somebody who loves you can throw in the towel.")
t = b.w(11)
put(b, "mom", 0, 0, 0, "sad").do("mom", "face", b.w(5), face="love").do("mom", "face", t, face="furious")
pose(b, "mom", 0.1, {"arms.swing": [84, 84], "arms.raise": [-8, -8]}, "sad")
b.prop("towel", (0, 2.6, 3.3), name="towel", scale=0.72, path=[[0, 0, 2.55, 0, 3.0, 0, 0.72], [round(t - 0.1, 3), 0, 2.55, 0, 3.0, 0, 0.72], [round(t + 0.1, 3), 0, 2.6, 0, 3.4, 0, 0.8], [round(b.end + 0.2, 3), 0, 2.6, 0, 3.3, 0, 0.78]])
b.fx("sparkle", t, 1.2, 2.8, 4.4).sfx("ding", t, 0.8).sfx("cloth", 0.15, 0.7).shot(0, (0, 0, 0, 6.8, 3, 7.6), 0.6, 0, "ground").shot(b.w(5, -0.03), (0, 0.6, 1.2, 5.2, 3, 5.4), 0.58, 0, "chest", punch=t)
b = B("Then the fight is over, and they pay for it.")
t = b.w(7)
put(b, "mom", 0, 0.8, 0, "worried").do("mom", "look", 0.2, turn=0, nod=16).do("mom", "look", t, turn=26, nod=0).do("mom", "face", t, face="terror")
b.prop("shade_mom", (0, -1.8, 0.1), name="shadow", scale=1.7, show=round(t - 0.2, 3), path=[[round(t - 0.2, 3), 0, -1.8, 0, 0.1, -4, 1.7], [round(t + 0.15, 3), 0, -1.8, 0, 0.1, -98, 1.7], [round(t + 0.25, 3), 0, -1.8, 0, 0.1, -90, 1.7]])
b.sfx("ui_confirm", b.w(4), 0.6).sfx("rise", b.w(5), 0.9).sfx("metal_heavy", t, 0.8).shot(0, (0, -0.5, 0, 8.4, 4, 10.4), 0.6, 0, "ground", punch=t + 0.1)
b = B('"Mom, don\'t!"', not_shown={"mom": "Milo calls to her; she is in the picture before and after"})
down(b, "boxer", 0, 0, 0, "scream")
pose(b, "boxer", 0.05, {"rarm.swing": 104, "larm.swing": 50}, "scream")
b.sfx("ui_error", b.w(1), 0.7).shot(0, (0, 0.4, 0, 5.8, 3, 5.4), 0.58, 0, "chest", punch=b.w(1))
b = B("Mom threw the towel.")
t = b.w(1)
put(b, "mom", 2.0, -0.6, 10, "furious")
pose(b, "mom", 0, {"rarm.swing": 170, "larm.swing": 30, "torso.pitch": -12}, "furious")
pose(b, "mom", t, {"rarm.swing": 60, "larm.swing": 20, "torso.pitch": 20}, "scream")
b.prop("towel", (1.0, 0.6, 7.2), name="towel", scale=0.7, path=[[0, 0.8, 0.4, 0, 7.0, 0, 0.7], [round(t, 3), 0.6, 0.8, 0, 7.3, 0, 0.75], [round(t + 0.3, 3), -1.0, 2.0, 60, 9.0, 40, 0.9], [round(t + 0.65, 3), -2.8, 3.0, 160, 7.6, 160, 1.0], [round(t + 1.1, 3), -4.6, 4.0, 300, 3.0, 300, 1.0]])
b.sfx("whoosh", t, 1.0).sfx("cloth", t + 0.1, 0.8).shot(0, (-0.6, 0, 0, 9.4, 5, 10.0), 0.6, 0, "ground", kick=t)
b = B("The counting stopped. I was safe.")
t = b.w(2)
down(b, "boxer", 0, 0.6, 0, "terror").do("boxer", "face", b.w(5), face="happy")
b.sign("8", (0, -0.6, 8.2), 0.0, t, 1.7, GOLD)
b.prop("towel", (0, 2.6, 6), name="towel", scale=0.7, path=[[0, 0.6, 2.4, 0, 9.4, 0, 0.8], [round(t, 3), 0.2, 2.6, 0, 4.6, 0, 0.8], [round(t + 0.25, 3), 0.1, 3.4, 0, 0.5, -80, 0.8], [round(b.end + 0.2, 3), 0.1, 3.4, 0, 0.4, -88, 0.8]])
b.sfx("ui_glitch", t, 0.9).sfx("cloth", t + 0.2, 0.9).sfx("ui_confirm", b.w(5), 0.8).shot(0, (0, 0.4, 0, 7.4, 4, 8.4), 0.6, 0, "ground", punch=b.w(5))
b = B("And Mom turned into a shadow.", not_shown={"shadow": "Mom changes into the living shadow s_mom"})
t = b.w(2) + 0.12
put(b, "mom", 0, 0, 0, "happy").do("mom", "face", 0.15, face="teary").do("mom", "hide", t)
b.d["place"]["s_mom"] = [0, 0, 0]
b.do("s_mom", "face", 0, face="blank").do("s_mom", "show", t).do("s_mom", "hop", t + 0.05, face="blank").do("s_mom", "face", b.w(5), face="evil")
b.fx("sparkle", t, 0, 1.6, 4.0).fx("dust", t, 0, -1.8, 0.3, 0.6).sfx("ui_glitch", t, 1.0).sfx("metal_heavy", t, 0.8).sfx("rise", 0.0, 0.8).shot(0, (0, 0, 0, 6.8, 3, 8.0), 0.6, 0, "ground", punch=t)

# 25 the dark
b = B("Then the sun went down.")
b.prop("sun_big", (0, -28, 9), name="sun_big", scale=2.2, path=[[0, 0, -28, 0, 17, 0, 2.2], [round(b.w(3), 3), 0, -28, 40, 13.5, 0, 2.2], [round(b.end + 0.1, 3), 0, -28, 80, -4.0, 0, 2.2]])
put(b, "boxer", 0, 0, 0, "terror").do("boxer", "look", 0.1, turn=20, nod=-8)
b.sfx("ui_drop", b.w(3), 1.0).sfx("rise", 0, 0.6).shot(0, (0, -1, 0, 9.6, 4, 12.4), 0.62, 0, "ground", punch=b.w(4))
b = B("Everything went black.", look=BLACKOUT)
put(b, "boxer", 0, 1.6, 0, "terror").do("boxer", "look", 0.2, turn=24, nod=0).do("boxer", "look", 0.6, turn=-24, nod=0)
for n, x, y in (("s_mom", 4.4, -2.4), ("s_mayor", 2.2, -4.4), ("s_kai", -4.4, -2.4), ("s_teacher", -2.2, -4.4)):
    put(b, n, x, y, 0, "evil")
b.sfx("ui_error", b.w(2), 0.7).sfx("metal", 0.1, 0.8).shot(0, (0, -0.5, 0, 11.4, 5, 8.6), 0.62, 0, "ground", punch=b.w(2))


def on_hand(b, z0, z1, t, face="scream"):
    big(b, 0, -13, 0, "evil").do("giant", "look", 0, turn=0, nod=18)
    pose(b, "giant", 0, {"arms.swing": [-24, -24]}, "evil")
    b.prop("shadow_hand", (0, 0, z0), name="hand", scale=1.0, path=[[0, 0, 0, 0, z0, 0, 1.0], [round(max(0.02, t - 0.3), 3), 0, 0, 0, z0, 0, 1.0], [round(t + 0.6, 3), 0, 0, 0, z1, 0, 1.0], [round(b.end + 0.7, 3), 0, 0, 0, z1 + 0.2, 0, 1.0]])
    b.d["place"]["boxer"] = [0, 0, 0, -z0]
    b.d["do"].append(dict(who="boxer", do="sit", at=-0.9, on="floor", face=face))
    if z1 != z0:
        b.do("boxer", "sink", max(0.02, t - 0.3), to=-z1, dur=round(0.9 if t > 0.32 else t + 0.6, 3))
    return b


b = B("And in the dark, a giant hand picked me up.", look=DARK)
t = b.w(7)
on_hand(b, 0.2, 8.6, t, "terror")
b.do("boxer", "face", t, face="scream").do("giant", "face", t + 0.2, face="grin")
b.sfx("rise", 0.2, 1.0).sfx("metal_heavy", t, 0.8).sfx("whoosh", t, 0.9).shot(0, (0, 0, 0, 9.6, 6, 7.4), 0.6, 0, "ground").shot(t - 0.3, (0, -4, 1.0, 14.0, 8, 21.0), 0.64, 0, "ground", kick=t + 0.5)
b = B("Follow for the finale.", look=DARK)
u = b.w(3)
on_hand(b, 8.6, 8.6, 0, "terror")
b.do("boxer", "look", 0.1, turn=24, nod=-10).do("boxer", "face", u, face="scream").do("giant", "face", u, face="grin")
b.sign("FOLLOW!", (0, -5.0, 24.5), 0.0, u, 1.7).sign("THE FINALE", (0, -5.0, 24.5), u, size=1.7).sfx("ui_confirm", u, 0.9).sfx("roar", u, 0.7).shot(0, (0, -4, 3.0, 14.6, 8, 24.0), 0.66, 0, "ground", punch=u)

finish(extras=("ben", "buddy"))
