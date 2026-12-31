"""Writes plan.json for Out Cold (boxing), episode 1:  python examples/boxing1/make_plan.py bounce/clips/boxing1"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from box_stage import *  # noqa: E402,F401,F403
from box_stage import B  # noqa: E402

open_clip(sys.argv[1])

# 0 the hook: a block of ice falls out of the sky on the Mayor
b = B("In this town, stay down for ten seconds, and you freeze forever.")
t, f = b.w(4), b.w(10)
down(b, "mayor", 0, 0, 0, "scream")
pose(b, "mayor", 0, {"arms.swing": [150, 150], "arms.raise": [20, 20]}, "scream")
put(b, "kai", 4.7, -1.6, 0, "scream").do("kai", "run", 0.1, to=[6.6, 2.0], stop=False)
put(b, "mia", -4.6, -1.8, 0, "scream").do("mia", "pose", 0, pose="hands_on_head", face="scream", keep=True).do("mia", "hop", 0.3, face="scream")
freeze(b, 0.3, 0, 0, h=8.0, T=0.42)
b.sfx("whoosh", 0, 1.0).sign("10", (0, -2.4, 8.4), b.w(7), size=1.7, color=RED)
b.shot(0, (0, 0, 0, 10.4, 5, 8.4), 0.56, 0, "ground", kick=0.3).shot(b.w(9, -0.02), (0, 1.5, 0, 6.6, 4, 5.2), 0.56, 0, "ground", punch=f)

# 1 the teacher
b = B("My teacher slipped on a banana.")
t = b.w(2)
put(b, "teacher", 3.6, 0.2, 62, "happy")
stride(b, "teacher", (0.9, 0.2), 0.0, t, 0.17)
b.do("teacher", "fall_back", t, face="scream")
fly(b, "banana", [(0, -0.6, 0.6, 0.05), (t, -0.6, 0.6, 0.05), (t + 0.2, -2.0, 1.0, 4.2), (t + 0.42, -3.4, 1.4, 5.0), (t + 0.8, -4.6, 2.2, 0.1)], "banana", 1.15, 500)
b.sfx("ui_scratch", t, 0.9).sfx("boing", t + 0.05, 0.9).shot(0, (1.6, 0.2, 0, 9.8, 4, 7.4), 0.58, 0, "ground", kick=t + 0.2)
b = B("Eight. Nine. Ten. Frozen.")
f = b.w(3)
down(b, "teacher", 0, 0, 0, "worried").do("teacher", "face", b.w(1), face="terror").do("teacher", "face", b.w(2), face="scream")
count(b, [("8", b.w(0)), ("9", b.w(1)), ("10", b.w(2))])
b.prop("banana", (3.0, 1.6, 0), name="banana")
freeze(b, f, 0, 0)
b.shot(0, (0, 0, 0, 7.4, 3, 9.0), 0.6, 0, "ground", kick=f)

# 3 the mailman
b = B("The mailman took a nap. Frozen.")
f = b.w(5)
b.d["place"]["mailman"] = [0, 0, 90]
b.do("mailman", "sleep", -0.9, x=0, y=0, yaw=90)
b.sign("Z Z Z", (2.4, -0.6, 4.2), 0.1, f - 0.05, 0.8, WHITE)
freeze(b, f, 0, 0, "ice_long", 1.0)
b.sfx("rise", 0.2, 0.5).shot(0, (0, 0, 0, 8.6, 4, 5.4), 0.6, 0, "chest", kick=f)
b = B("So nobody ever lies down.")
t = b.w(3)
for n, x in (("gary", 3.4), ("lunchlady", 0), ("ben", -3.4)):
    put(b, n, x, 0 if x else 0.7, 0, "blank")
cycle(b, "gary", ({"torso.roll": 10, "head.tilt": 12}, {"torso.roll": -6, "head.tilt": -10}), 0.05, None, 0.5, "sleep")
cycle(b, "ben", ({"torso.roll": -10, "head.tilt": -12}, {"torso.roll": 6, "head.tilt": 10}), 0.2, None, 0.5, "blank")
pose(b, "lunchlady", t, "hands_on_head", "terror")
b.sign("NO LYING DOWN", (0, -1.0, 8.4), 0.12, size=0.62, color=RED).shot(0, (0, 0, 0, 10.4, 3, 9.2), 0.6, 0, "ground", punch=t)
b = B("We even sleep standing up.", ROOM)
for n, x, q in (("mom", 1.7, 3), ("milo", -1.8, -3)):
    put(b, n, x, 0, q, "sleep")
    cycle(b, n, ({"torso.roll": 7, "head.nod": 14, "head.tilt": 10}, {"torso.roll": -5, "head.nod": 18, "head.tilt": -8}), 0.0 if x > 0 else 0.25, None, 0.55, "sleep")
b.sign("Z Z Z", (0, 0, 7.2), b.w(2), size=0.8, color=WHITE).sfx("rise", 0.05, 0.4).shot(0, (0, 0, 0, 8.0, 3, 8.2), 0.6, 0, "ground", punch=b.w(3))

# 6 Milo and his shoelace
b = B("And me? I'm Milo.")
t = b.w(3)
put(b, "milo", 0, 0, 0, "happy").do("milo", "wave", 0.05, side="r", face="joy").do("milo", "hop", t, face="joy")
b.sign("MILO", (0, -1, 7.6), t, size=1.3, color=GOLD).sfx("ding", t, 0.8).shot(0, (0, 0, 0, 6.6, 3, 8.6), 0.6, 0, "ground", punch=t)
b = B("I fall over forty times a day.")
t = b.w(1, 0.16)
put(b, "milo", 3.8, 0, 62, "happy")
stride(b, "milo", (1.4, 0), 0.0, t - 0.16, 0.12)
b.do("milo", "fall", t, face="scream")
for i, (n, q) in enumerate((("38", 0.02), ("39", b.w(2)), ("40", b.w(3)))):
    b.sign(n, (0, -1, 7.4), q, (b.w(2, -0.02), b.w(3, -0.02), None)[i], 1.4, (WHITE, WHITE, RED)[i]).sfx("ui_pop", q, 0.8)
b.fx("dust", t, -1.4, -0.8, 0.2, 0.5).sfx("boing", t, 0.6).shot(0, (-0.4, 0, 0, 9.6, 4, 8.2), 0.58, 0, "ground", kick=t)
b = B("It's my shoelace. It never stays tied.")
u = b.w(4)
put(b, "milo", 0, 0, 0, "happy")
b.prop("bow", (0.45, 0.72, 0.62), name="shoelace", scale=0.9, path=[[0, 0.45, 0.72, 0.62, 0, 0, 0.9][:3] + [0, 0.62, 0, 0.9], [u, 0.45, 0.72, 0, 0.62, 0, 0.9], [u + 0.12, 0.45, 1.0, 0, 1.6, 0, 1.4], [u + 0.4, 1.6, 1.6, 0, 3.6, 200, 0.9], [u + 0.7, 3.4, 2.0, 0, 6.0, 400, 0.4]])
b.do("milo", "look", b.w(3), turn=0, nod=22).do("milo", "face", u, face="sus")
b.sfx("ui_pop", u, 1.0).sfx("boing", u, 0.7).fx("sparkle", u, 0.45, 1.2, 1.0).shot(0, (0.35, 0.8, 0, 3.6, 3, 3.2), 0.56, 0, "chest", punch=b.w(2)).shot(b.w(5, -0.02), (0, 0, 0, 5.6, 3, 6.6), 0.6, 0, "ground")
b = B("But I always get back up. Every single time.")
t, e = b.w(4), b.w(6)
down(b, "milo", 0, 0, 0, "dizzy").do("milo", "face", b.w(2), face="happy").do("milo", "stand", t - 0.1, face="joy")
b.do("milo", "hop", e, face="joy").do("milo", "hop", b.w(8), face="joy")
pose(b, "milo", e, UP, "joy")
b.sfx("rise", 0.1, 0.8).sfx("ui_confirm", e, 0.9).fx("confetti", b.w(8), 0, 0.5, 6.5).shot(0, (0, 0, 0, 6.8, 3, 7.4), 0.58, 0, "ground").shot(e - 0.03, (0, 0, 0, 7.6, 3, 9.4), 0.6, 0, "ground", punch=b.w(8))

# 10 Jax
b = B("Jax is the champion.", RING)
t = b.w(3)
bell(b, 6.4, -9)
put(b, "jax", 0, 0, 0, "smug").do("jax", "pose", 0.02, pose="hips", face="smug", keep=True)
pose(b, "jax", t, UP, "evil")
b.fx("confetti", t, 0, -1, 8).sfx("crowd_cheer", 0.02, 0.8).sfx("ding", t, 0.8).sign("CHAMPION", (0, -1, 9.0), t, size=0.95, color=GOLD).shot(0, (0, 0, 0, 7.4, 3, 9.8), 0.6, 0, "ground", punch=t)
b = B("He has never fallen down. Not once.", RING)
k, k2 = b.w(3), b.w(6)
put(b, "jax", 0, 0, 0, "smug").do("jax", "pose", 0, pose="hips", face="smug", keep=True).do("jax", "look", k + 0.05, turn=14, nod=0).do("jax", "face", k2, face="evil")
fly(b, "basketball", [(0, 11, 0.4, 6), (k, 1.75, 0.4, 5.0), (k + 0.2, 4.0, 1.4, 6.6), (k + 0.5, 7.5, 3, 0.8), (k + 0.8, 10, 4, 3)], "ball1", 1.3)
fly(b, "soccer_ball", [(0, -14, 0.4, 6), (k2 - 0.5, -11, 0.4, 5.6), (k2, -1.75, 0.4, 4.6), (k2 + 0.2, -4.0, 1.4, 6.6), (k2 + 0.45, -7.5, 3, 0.8)], "ball2", 1.3)
for q, x in ((k, 1.6), (k2, -1.6)):
    b.fx("impact", q, x, 0.8, 4.8).sfx("hit_soft", q, 1.0).sfx("punch", q, 0.6)
b.shot(0, (0, 0, 0, 8.6, 3, 8.4), 0.58, 0, "ground", punch=k)
b = B("And he thinks I'm hilarious.", RING)
put(b, "jax", 2.0, -0.6, 14, "joy")
cycle(b, "jax", LAUGH, 0.0, None, 0.2, "joy")
down(b, "milo", -2.2, 0.8, -10, "sad").do("milo", "look", b.w(3), turn=-20, nod=-10)
b.sign("HA HA", (0.6, -1.4, 8.4), b.w(4), size=0.95, color=RED).sfx("crowd_cheer", 0.05, 0.4).shot(0, (0, 0, 0, 8.8, 3, 8.8), 0.6, 0, "ground", punch=b.w(4))

# 13 the stairs
b = B("Then on Saturday, I tripped again.")
t = b.w(4)
b.prop("stairs", (0, 1.6, 0), name="stairs", scale=1.5)
b.d["place"]["milo"] = [0, -2.4, 0, -4.5]
stride(b, "milo", (0, -1.9), 0.0, t - 0.05, 0.22)
b.do("milo", "face", 0, face="happy")
cycle(b, "milo", FLAIL, t, None, 0.13, "scream")
b.sign("SATURDAY", (0, -3, 12.0), b.w(2), t - 0.03, 0.8, GOLD).sfx("ui_scratch", t, 1.0).sfx("boing", t, 0.6).shot(0, (0, -2, 4.0, 6.6, 3, 7.4), 0.6, 0, "chest", kick=t)
b = B("Right at the top of the stairs.")
b.prop("stairs", (0, 1.6, 0), name="stairs", scale=1.5)
b.d["place"]["milo"] = [0, -1.9, 0, -4.5]
cycle(b, "milo", FLAIL, 0, None, 0.14, "scream")
put(b, "mom", 5.6, 3.6, 40, "scream").do("mom", "pose", 0.3, pose="hands_on_head", face="scream", keep=True)
b.sfx("rise", 0.0, 1.0).shot(0, (1.2, 0, 0, 11.0, 6, 12.0), 0.62, 0, "ground", punch=b.w(3))
b = B("Mom ran. She caught me!", not_shown={"ran": "she runs in from the side (glide with running legs)"})
c = b.w(4)
b.prop("stairs", (0, -4.0, 0), name="stairs", scale=1.5)
put(b, "mom", 6.4, 1.2, 60, "scream")
stride(b, "mom", (1.3, 1.2), 0.0, c - 0.15, 0.14, 40, arms=True)
b.do("mom", "turn", c - 0.12, yaw=0)
pose(b, "mom", c - 0.1, {"arms.swing": [92, 92], "arms.raise": [10, 10]}, "scream")
b.d["place"]["milo"] = [-1.6, -5.6, 0, -6.5]
pose(b, "milo", 0, {"arms.swing": [165, 165], "arms.raise": [20, 20], "legs.raise": [18, 18], "torso.pitch": 20}, "scream")
b.do("milo", "glide", 0.0, to=[-0.9, 1.6], dur=c).do("milo", "sink", 0.05, to=0, dur=round(c - 0.05, 3))
b.do("milo", "hug", c + 0.05, to="mom", until=round(b.end + 0.3, 2))
touch(b, ("milo", "mom"))
b.fx("dust", c, 0, 0, 0.2, 0.6).fx("sparkle", c + 0.1, 0.2, 2, 5.5).sfx("whoosh", 0.0, 1.0).sfx("hit_soft", c, 1.0).sfx("ui_confirm", c + 0.05, 0.8).shot(0, (0.6, 0.6, 0, 10.4, 5, 9.6), 0.6, 0, "ground", kick=c)

# 16 Mom is down
b = B("But then Mom slipped.")
t = b.w(3)
put(b, "mom", 1.0, 0, 0, "happy")
b.d["do"].append(dict(who="mom", do="sit", at=round(t - 0.1, 3), on="floor", face="scream"))
b.d["place"]["milo"] = [-3.0, 0.6, -14]
b.do("milo", "face", 0, face="happy").do("milo", "face", t, face="shock")
pose(b, "milo", t + 0.08, "hands_on_head", "scream")
touch(b, ("milo", "mom"))
b.fx("dust", t + 0.1, 4.0, -0.8, 0.2, 0.5).sfx("ui_scratch", t - 0.1, 1.0).sfx("bodyfall", t + 0.1, 1.0).shot(0, (-0.8, 0, 0, 8.6, 3, 8.2), 0.6, 0, "ground", kick=t + 0.1)


def pull(b, t0=0.0, face="scream"):
    down(b, "mom", 1.2, 0, 0, "worried")
    put(b, "milo", -2.7, 0.8, -60, face)
    cycle(b, "milo", ({"arms.swing": [88, 88], "arms.raise": [-10, -10], "torso.pitch": -24}, {"arms.swing": [84, 84], "arms.raise": [-10, -10], "torso.pitch": -8}), t0, None, 0.24, face)
    b.prop("tangle", (1.2, 2.3, 0), name="shoelace", scale=1.0)
    touch(b, ("milo", "mom"))


b = B("One. Two. I pulled her arm.")
pull(b, b.w(2))
count(b, [("1", b.w(0)), ("2", b.w(1))], x=-0.6)
b.sfx("cloth", b.w(3), 0.9).sfx("cloth", b.w(5), 0.8).shot(0, (-0.6, 0, 0, 8.4, 3, 9.0), 0.6, 0, "ground", punch=b.w(3))
b = B("Three. Four. She was stuck. On my shoelace.")
pull(b, 0)
count(b, [("3", b.w(0)), ("4", b.w(1))], x=-0.6, end=b.w(4, -0.05))
b.do("mom", "face", b.w(4), face="shock").sfx("ui_error", b.w(4), 0.8).sfx("ding", b.w(7), 0.7).shot(0, (-0.6, 0, 0, 8.4, 3, 9.0), 0.6, 0, "ground").shot(b.w(4, -0.03), (1.3, 2.0, 0, 4.4, 3, 3.6), 0.56, 0, "chest", punch=b.w(7))
b = B('Five. Six. "Get up, Mom!"')
g = b.w(2)
pull(b, 0, "scream")
count(b, [("5", b.w(0)), ("6", b.w(1))], x=-0.6)
b.do("mom", "face", b.w(1), face="terror").sfx("cloth", g, 1.0).shot(0, (-0.9, 0, 0, 7.8, 3, 8.8), 0.6, 0, "ground", punch=g)
b = B("Seven. Eight. She looked at me, and she smiled.")
s_ = b.w(8)
touch(b, ("milo", "mom"))
down(b, "mom", 0.9, 0, 0, "terror").do("mom", "look", b.w(3), turn=-16, nod=-4).do("mom", "face", b.w(3), face="teary").do("mom", "face", s_, face="happy")
put(b, "milo", -2.6, 0.6, -30, "cry")
count(b, [("7", b.w(0)), ("8", b.w(1))], x=-0.6, end=b.w(2, -0.05))
b.sfx("sparkle", s_, 0.6).shot(0, (-0.6, 0, 0, 8.4, 3, 9.0), 0.6, 0, "ground").shot(b.w(2, -0.03), (0.9, 0, 1.0, 3.8, 3, 3.8), 0.56, 0, "chest", punch=s_)
b = B('"You always get back up," she said.')
down(b, "mom", 1.2, 0, 0, "happy")
touch(b, ("milo", "mom"))
pose(b, "mom", b.w(1), {"rarm.swing": 40, "larm.swing": 96, "larm.raise": 24}, "happy")
down(b, "milo", -1.9, 0.5, -20, "cry").do("milo", "look", 0.1, turn=-14, nod=-8)
b.fx("sparkle", b.w(3), -0.4, 1.0, 4.4).shot(0, (-0.3, 0, 0, 7.0, 3, 6.0), 0.58, 0, "ground", punch=b.w(4))
b = B("Nine. Ten. Mom froze.")
f = b.w(3)
down(b, "mom", 1.0, 0, 0, "happy")
put(b, "milo", -4.0, 0.8, -26, "scream")
pose(b, "milo", b.w(1), "hands_on_head", "scream")
count(b, [("9", b.w(0)), ("10", b.w(1))], x=-0.8, z=8.6)
freeze(b, f, 1.0, 0, s=1.05)
b.shot(0, (-0.8, 0, 0, 10.2, 4, 9.6), 0.6, 0, "ground", kick=f)

# 23 night
b = B("And it was all my fault.")
down(b, "mom", 1.6, -1.6, 0, "happy")
frozen(b, 1.6, -1.6, s=1.05)
put(b, "milo", -1.8, 1.8, -4, "sad").do("milo", "look", b.w(3), turn=0, nod=20).do("milo", "face", b.w(5), face="cry")
b.sfx("ui_error", b.w(5), 0.6).shot(0, (-0.2, 0.4, 0, 8.6, 4, 7.6), 0.6, 0, "ground", punch=b.w(5))
b = B("That night, I went back to the ice.", look="night")
down(b, "mom", 1.4, -2.0, 0, "happy")
frozen(b, 1.4, -2.0, s=1.05)
put(b, "milo", -7.6, 1.0, -70, "sad")
stride(b, "milo", (-2.8, 1.0), 0.0, b.w(6), 0.3, 22)
b.shot(0, (-0.8, -0.5, 0, 10.2, 5, 9.4), 0.62, 0, "ground", punch=b.w(7))
b = B("I said sorry.", look="night")
down(b, "mom", 0.9, -2.4, 0, "happy")
frozen(b, 0.9, -2.4, s=1.05)
put(b, "milo", -1.8, 1.0, -6, "teary").do("milo", "look", b.w(1), turn=0, nod=18).do("milo", "face", b.w(2), face="cry")
b.shot(0, (-1.0, 0.8, 1.2, 5.0, 3, 4.6), 0.56, 0, "chest", punch=b.w(2))


def at_ice(b, face="sad"):
    down(b, "mom", 1.2, -0.6, 0, "happy")
    put(b, "milo", -2.75, 1.4, -62, face)
    touch(b, ("milo", "mom"))


b = B("And I knocked on it. Twice.", look="night")
k1, k2 = b.w(2), b.w(5)
at_ice(b)
frozen(b, 1.2, -0.6)
for q in (k1, k2, k2 + 0.24):
    pose(b, "milo", max(0, q - 0.1), {"larm.swing": 74, "larm.raise": -6}).do("milo", "pose", q, pose={"larm.swing": 98}, keep=True).do("milo", "pose", q + 0.1, pose={"larm.swing": 76}, keep=True)
    b.sfx("ice_knock", q, 1.0).fx("sparkle", q, -1.6, 1.6, 3.4)
b.shot(0, (-0.6, 0.6, 0, 7.6, 3, 7.0), 0.58, 0, "ground", punch=k2)
b = B("Then something knocked back.", look="night")
k = b.w(2)
at_ice(b, "sad")
P = [[0, 1.2, -0.6, 0, 0, 0, 1.0]]
for q in (k, k + 0.26, k + 0.52):
    P += [[round(q, 3), 1.2, -0.6, 0, 0, 0, 1.0], [round(q + 0.05, 3), 1.32, -0.6, 2, 0.1, 0, 1.06], [round(q + 0.12, 3), 1.1, -0.6, -2, 0, 0, 0.98], [round(q + 0.2, 3), 1.2, -0.6, 0, 0, 0, 1.0]]
    b.sfx("ice_knock", q, 1.0).sfx("thud", q, 0.7)
b.prop("ice_block", (1.2, -0.6, 0), name="ice", path=P)
b.do("mom", "face", k, face="shock").do("milo", "face", k, face="shock").do("milo", "face", k + 0.3, face="terror")
pose(b, "milo", k + 0.05, {"arms.swing": [60, 60], "arms.raise": [40, 40], "torso.pitch": -12}, "terror")
b.fx("impact", k, 1.0, 2.0, 3.0).shot(0, (-0.6, 0.6, 0, 7.6, 3, 7.0), 0.58, 0, "ground", kick=k)
b = B("Follow for Episode 2.", look="night")
down(b, "mom", 1.6, -2.2, 0, "shock")
P = [[round(0.1 * i, 3), 1.6 + (0.07 if i % 2 else -0.07), -2.2, 0, 0, 0, 1.05] for i in range(int(b.end * 10) + 3)]
b.prop("ice_block", (1.6, -2.2, 0), name="ice", scale=1.05, path=P)
put(b, "milo", -1.5, 1.4, 0, "terror")
pose(b, "milo", 0, "hands_on_head", "terror")
b.do("milo", "look", 0.2, turn=-24, nod=0).do("milo", "look", b.w(2), turn=0, nod=0)
for q in (0.1, 0.36, b.w(2) + 0.2):
    b.sfx("ice_knock", q, 0.8)
b.sign("FOLLOW!", (0, -3.0, 9.8), 0.0, b.w(2), 0.95).sign("EPISODE 2", (0, -3.0, 9.8), b.w(2), size=0.95).sfx("ui_confirm", b.w(2), 0.9).shot(0, (0, 0, -1.4, 9.4, 3, 14.0), 0.6, 0, "ground", punch=b.w(2))

finish(extras=("ben", "buddy"))
