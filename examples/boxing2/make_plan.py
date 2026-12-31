"""Writes plan.json for Out Cold (boxing), episode 2:  python examples/boxing2/make_plan.py bounce/clips/boxing2"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import box_stage  # noqa: E402
from box_stage import *  # noqa: E402,F401,F403

open_clip(sys.argv[1])


def B(text, set_=RING, **kw):
    return box_stage.B(text, set_, **kw)


def rings(b, t, x, y, z, n=3, step=0.12, big=7.0):
    for i in range(n):
        q = t + step * i
        b.prop("shout_ring", (x, y, z), name="ring%d_%d" % (i, int(t * 100)), show=round(q, 3), hide=round(q + 0.45, 3),
               path=[[round(q, 3), x, y, 0, z, 0, 0.6], [round(q + 0.45, 3), x, y, 0, z, 0, big]])
    return b


def wake(b, who, t, x, y, s=1.0, yaw=0, name="ice", kind="ice_block"):
    down(b, who, x, y, yaw, "blank")
    crack(b, t, x, y, s, name=name, kind=kind)
    b.do(who, "get_up", t + 0.02).do(who, "face", t + 0.03, face="joy")
    return pose(b, who, t + 0.3, UP, "joy")


# 0 the hook: the bell rings and the ice explodes
b = B("In this town, when the bell rings, everybody who's frozen wakes up.")
t = b.w(6)
bell(b, 0, -6.5, 0, (0.0, b.w(4), b.w(5)), 1.0)
rings(b, 0.0, 0, -5.5, 4.8)
wake(b, "mayor", 0.3, 0, 0.6)
b.do("mayor", "jump", 0.75, height=3.2, face="joy")
wake(b, "mia", t, 4.6, -0.8, 0.85, name="ice2"); wake(b, "gary", t + 0.45, -4.8, -0.8, 0.95, name="ice3")
b.fx("confetti", b.w(9), 0, 0, 8).sfx("crowd_cheer", b.w(9), 0.7)
b.shot(0, (0, 0, 0, 9.0, 5, 8.8), 0.56, 0, "ground", kick=0.3).shot(b.w(5, 0.1), (0, 0, 0, 13.4, 5, 9.2), 0.6, 0, "ground", punch=t + 0.45)
b = B("But only the champion can ring it. That's Jax.")
u = b.w(7)
bell(b, 2.0, -2.6, -6)
put(b, "jax", -2.4, 0, -6, "smug").do("jax", "pose", 0.05, pose="hips", face="smug", keep=True).do("jax", "face", u, face="evil")
b.sign("ONLY JAX", (0, -3.4, 9.8), b.w(3), u - 0.05, 0.8, RED).sign("JAX", (-2.4, -1.4, 7.8), u, size=1.2, color=GOLD)
b.sfx("ding", u, 0.8).shot(0, (0, -1, 0, 9.4, 4, 10.4), 0.62, 0, "ground").shot(u - 0.03, (-2.4, 0, 1.2, 5.4, 3, 7.0), 0.58, 0, "ground", punch=u + 0.15)
b = B("And Jax never rings it.")
t = b.w(2)
bell(b, 1.9, -1.8, -6)
b.prop("cobweb", (0.0, -1.0, 4.4), name="cobweb", scale=1.1)
put(b, "jax", -2.4, 0.2, 10, "smug").do("jax", "look", t, turn=22, nod=0).do("jax", "look", t + 0.25, turn=-22, nod=0).do("jax", "look", t + 0.5, turn=22, nod=0).do("jax", "look", t + 0.75, turn=0, nod=0)
b.sfx("ui_error", t, 0.8).shot(0, (-0.2, 0, 0, 8.4, 3, 8.6), 0.6, 0, "ground", punch=t)
b = B('"If nobody gets up," he said, "nobody can beat me."')
u = b.w(6)
for n, x, k in (("mom", 4.0, "ice"), ("teacher", -4.0, "ice2")):
    down(b, n, x, -3.0, 0, "worried")
    frozen(b, x, -3.0, s=0.95, name=k)
put(b, "jax", 0, 1.0, 0, "smug")
pose(b, "jax", 0.05, {"arms.swing": [40, 40], "arms.raise": [60, 60]}, "smug")
pose(b, "jax", u + 0.1, UP, "evil")
b.sfx("metal", 0.1, 0.5).shot(0, (0, -1, 0, 12.4, 5, 8.0), 0.6, 0, "ground", punch=b.w(2)).shot(u - 0.03, (0, 1, 1.0, 6.4, 3, 7.4), 0.58, 0, "ground", punch=b.w(9))

# 4 into the ring
b = B("So I walked into his ring.", not_shown={"walked": "he walks into the ring (glide with walking legs)"})
put(b, "boxer", 0, -5.0, 0, "furious")
stride(b, "boxer", (0, 0.4), 0.0, b.end + 0.1, 0.24, 26)
pose(b, "boxer", 0.02, GUARD, "furious")
b.sfx("rise", 0.0, 0.8).sfx("ui_confirm", b.w(5), 0.5).shot(0, (0, -1.6, 0, 6.8, 5, 7.6), 0.62, 0, "ground", punch=b.w(5))
b = B("Well, I fell into his ring.")
t = b.w(2, 0.12)
put(b, "boxer", 3.6, 0, 62, "furious")
stride(b, "boxer", (1.4, 0), 0.0, t - 0.16, 0.13)
b.do("boxer", "fall", t, face="scream").sfx("boing", t, 0.7).sfx("ui_scratch", t - 0.16, 0.8).fx("dust", t, -1.4, -0.8, 0.2, 0.5).shot(0, (-0.2, 0, 0, 9.4, 4, 7.4), 0.58, 0, "ground", kick=t)
b = B("Everybody laughed.")
for n, x, q in (("mia", 3.6, 0.0), ("mayor", 0.2, 0.08), ("kai", -3.4, 0.16)):
    put(b, n, x, 0 if n != "mayor" else -0.6, 0, "joy")
    cycle(b, n, LAUGH, q, None, 0.2, "joy")
b.sign("HA HA HA", (0, -1.4, 9.0), b.w(1), size=0.95, color=RED).sfx("crowd_cheer", 0.0, 0.6).shot(0, (0, 0, 0, 10.2, 3, 9.2), 0.6, 0, "ground", punch=b.w(1))
b = B("Jax didn't even hit me. He just blew.", not_shown={"hit": "he does not hit: he only blows"})
t = b.w(7)
put(b, "jax", 2.5, 0, 48, "smug").do("jax", "pose", 0.02, pose="hips", face="smug", keep=True)
pose(b, "jax", t - 0.22, {"torso.pitch": -12, "arms.swing": [-20, -20]}, "blank")
pose(b, "jax", t, {"torso.pitch": 20, "arms.swing": [-30, -30]}, "shock")
put(b, "boxer", -2.5, 0.2, -46, "worried")
pose(b, "boxer", 0.05, GUARD, "worried")
pose(b, "boxer", t + 0.14, {"torso.pitch": -22, "arms.swing": [150, 150], "arms.raise": [10, 10]}, "scream")
for i, z in enumerate((4.6, 4.1, 5.0)):
    q = t + 0.06 * i
    b.prop("cloud", (1.6, 0.8, z), name="breath%d" % i, scale=0.1, show=round(q, 3), path=[[round(q, 3), 1.6, 0.9, 0, z, 0, 0.05], [round(q + 0.3, 3), -1.6 - 0.5 * i, 1.0, 0, z, 0, 0.17], [round(q + 0.6, 3), -5.4, 1.0, 0, z + 0.4, 0, 0.22]])
b.sfx("whoosh", t, 1.0).shot(0, (0, 0, 0, 8.8, 3, 7.4), 0.58, 0, "ground", punch=t)
b = B("I fell over. One. Two. I got up.")
knock(b, b.w(1), up=b.w(5) - 0.1)
count(b, [("1", b.w(3)), ("2", b.w(4))], x=0.2, end=b.w(6))
b.sfx("ui_confirm", b.w(6), 0.7).shot(0, (-0.6, 0, 0, 10.4, 4, 9.0), 0.6, 0, "ground", kick=b.w(1) + 0.2)
b = B("He poked me. I fell over. I got up.")
p, t = b.w(1), b.w(4)
knock(b, t - 0.16, up=b.w(7) - 0.1, jx=2.2)
touch(b, ("boxer", "jax"))
pose(b, "jax", p, {"larm.swing": 60}).do("jax", "pose", p + 0.12, pose={"larm.swing": 100, "torso.pitch": 14}, keep=True).do("jax", "pose", p + 0.4, pose={"larm.swing": 20, "torso.pitch": 0}, keep=True)
b.fx("impact", p + 0.14, -0.4, 1.0, 3.6).sfx("ui_pop", p + 0.12, 1.0).shot(0, (-0.8, 0, 0, 9.8, 4, 8.0), 0.58, 0, "ground", kick=t)
b = B("He tickled me. I fell over. I got up.")
p, t = b.w(1), b.w(4)
knock(b, t - 0.06, up=b.w(7) - 0.1, x=-1.4, jx=2.0, jface="joy")
for i in range(5):
    pose(b, "jax", 0.04 + 0.13 * i, {"larm.swing": 92 if i % 2 else 74, "rarm.swing": 74 if i % 2 else 92, "torso.pitch": 14}, "joy")
b.do("boxer", "face", 0.05, face="joy")
touch(b, ("boxer", "jax"))
b.sfx("ui_toggle", p, 0.8).sfx("ui_toggle", p + 0.2, 0.8).shot(0, (-0.6, 0, 0, 9.4, 4, 8.0), 0.58, 0, "ground", kick=t)
b = B("Ten times. Twenty times. Thirty-nine times.")
a, c, d = 0.1, b.w(2), b.w(4)
put(b, "boxer", 0.6, 0.4, 54, "dizzy")
for i, (q, txt) in enumerate(((a, "10"), (c, "20"), (d, "39"))):
    b.do("boxer", "fall_back" if i % 2 == 0 else "fall", q + 0.1).do("boxer", "get_up", q + 0.52).do("boxer", "face", q + 0.7, face="happy")
    b.sign(txt, (0.6, -2.0, 8.2), q, (c - 0.02, d - 0.02, None)[i], 1.5, (WHITE, GOLD, RED)[i]).sfx("bodyfall", q + 0.28, 1.0).sfx("boing", q + 0.55, 0.6)
b.shot(0, (2.0, 0, 0, 10.6, 5, 8.8), 0.6, 0, "ground", kick=a + 0.25).shot(c - 0.04, (-0.6, 0, 0, 10.8, 5, 8.8), 0.6, 14, "ground", kick=c + 0.25).shot(d - 0.04, (2.0, 0, 0, 10.2, 5, 8.8), 0.6, -14, "ground", kick=d + 0.25)

# 12 Jax gets tired
b = B('"Why won\'t you stay down?" shouted Jax.')
put(b, "jax", 1.9, 0.4, 14, "furious")
cycle(b, "jax", (YELL, {"arms.swing": [10, 10], "arms.raise": [84, 84], "torso.pitch": -6, "head.nod": -14}), 0.05, None, 0.34, "scream")
put(b, "boxer", -2.4, 0, -12, "happy")
pose(b, "boxer", 0, GUARD, "happy")
b.sfx("ui_error", 0.1, 0.6).shot(0, (-0.1, 0, 0, 8.8, 3, 8.4), 0.6, 0, "ground", punch=b.w(4))
b = B('"Practice," I said.')
put(b, "boxer", 0, 0, 0, "smug")
pose(b, "boxer", 0.05, {"arms.swing": [30, 30], "arms.raise": [40, 40]}, "smug")
b.do("boxer", "face", b.w(1), face="grin").fx("sparkle", b.w(1), 0.6, 1.2, 4.9).sfx("ding", b.w(1), 0.8).shot(0, (0, 0, 1.8, 4.6, 3, 4.2), 0.58, 0, "chest", punch=b.w(1))
b = B("And now Jax was tired. He was puffing.")
t = b.w(4)
put(b, "jax", 0, 0, 0, "worried")
cycle(b, "jax", TIRED, 0.0, None, 0.26, "dizzy")
for i in range(3):
    q = b.w(7) - 0.2 + 0.26 * i
    b.prop("cloud", (0, 1.4, 4.4), name="puff%d" % i, scale=0.08, show=round(q, 3), path=[[round(q, 3), 0.4, 1.6, 0, 4.2, 0, 0.05], [round(q + 0.5, 3), 1.8 + 0.3 * i, 1.8, 0, 5.8, 0, 0.13]])
b.sfx("cloth", 0.3, 0.7).sfx("cloth", 0.85, 0.7).sfx("whoosh", b.w(7), 0.5).shot(0, (0, 0, 0, 7.0, 3, 7.4), 0.58, 0, "ground", punch=b.w(7))
b = B("He was wobbling. He grabbed the rope.")
t = b.w(4)
put(b, "jax", 0.8, -12.3, 0, "dizzy")
cycle(b, "jax", ({"torso.roll": 14, "arms.swing": [30, 60]}, {"torso.roll": -14, "arms.swing": [60, 30]}), 0.0, t - 0.1, 0.24, "dizzy")
pose(b, "jax", t, {"arms.raise": [76, 76], "arms.swing": [0, 0], "torso.pitch": -8, "torso.roll": 6, "head.nod": 12}, "dizzy")
b.sfx("cloth", t, 1.0).sfx("boing", t + 0.05, 0.6).shot(0, (0.6, -12.3, 0, 8.2, 3, 7.6), 0.58, 0, "ground", punch=t)
b = B("So I ran right past him.", not_shown={"ran": "he runs across the ring (glide with running legs)"})
put(b, "jax", -0.6, -3.4, 10, "dizzy").do("jax", "look", 0.45, turn=34, nod=0).do("jax", "face", 0.45, face="shock")
put(b, "boxer", -7.0, 0.8, -72, "furious")
stride(b, "boxer", (5.4, 0.8), 0.0, b.end + 0.1, 0.13, 42, arms=True)
b.sfx("whoosh", 0.35, 1.0).shot(0, (-0.4, -0.5, 0, 9.4, 5, 7.6), 0.58, 0, "ground", punch=b.w(4))
b = B("And I hit that bell as hard as I could.")
h = b.end - 0.06
bell(b, 2.6, 0, 20)
put(b, "boxer", -5.6, 0.6, -70, "scream")
stride(b, "boxer", (-1.6, 0.6), 0.0, 0.7, 0.14, 40)
pose(b, "boxer", 0.72, {"rarm.swing": -60, "larm.swing": 60, "torso.pitch": -18, "torso.twist": -16}, "furious")
for i in range(5):
    pose(b, "boxer", 0.9 + 0.14 * i, {"rarm.swing": -70 - 14 * (i % 2)})
b.do("boxer", "glide", h - 0.2, to=[-0.7, 0.6], dur=0.18)
pose(b, "boxer", h - 0.12, {"rarm.swing": 104, "larm.swing": 20, "torso.pitch": 22, "torso.twist": 14}, "scream")
b.fx("sparkle", 1.0, -2.6, 0.8, 3.4).sfx("rise", 0.6, 1.0).sfx("whoosh", h - 0.15, 1.0).shot(0, (-0.4, 0, 0, 10.4, 4, 9.2), 0.62, 0, "ground", punch=0.9)

# 18 Bong
b = B("Bong! The ice cracked.")
t = b.w(3) - 0.02
bell(b, 1.8, -3.2, 0, (0.0,), 1.1)
rings(b, 0.0, 1.8, -2.0, 4.8, 4, 0.1, 9.0)
b.d["place"]["mom"] = [0, 40, 0]
b.d["place"].pop("mom")
down(b, "mom", -2.0, 1.2, 0, "blank").do("mom", "face", t, face="shock")
crack(b, t + 0.1, -2.0, 1.2, 0.95, shake=t)
b.sfx("thud", 0.0, 1.0).shot(0, (0, -1, 0, 10.6, 5, 9.4), 0.62, 0, "ground", kick=0.02)
b = B("My teacher woke up. The mailman woke up.")
a, c = b.w(2), b.w(6)
wake(b, "teacher", a, 2.7, 0, name="ice"); wake(b, "mailman", c, -2.9, 0, name="ice2")
b.shot(0, (0.3, 0, 0, 11.4, 5, 8.4), 0.6, 0, "ground", punch=a).shot(c - 0.25, (-2.6, 0, 0, 7.4, 4, 8.4), 0.6, 0, "ground", punch=c)
b = B("And Mom! She hugged me so hard.")
put(b, "mom", 1.2, 0, 0, "love"); put(b, "boxer", -1.4, 0.2, 0, "joy").do("boxer", "hug", b.w(3) - 0.15, to="mom", until=round(b.end + 0.2, 2))
touch(b, ("boxer", "mom"))
b.fx("sparkle", b.w(3), 0, 1.4, 6.4).fx("confetti", 0.1, 0, 0, 8).sfx("sparkle", b.w(3), 0.8).sfx("crowd_cheer", 0.1, 0.6).shot(0, (0, 0, 0, 7.4, 3, 8.0), 0.6, 0, "ground", punch=b.w(3))

# 21 everything wakes up
b = B("But that bell wakes up everything that's lying down. Everything.")
bell(b, 6.2, -9, -10, (0.0, 0.7))
t, u = b.w(5), b.w(9)
for i, (lib, x, y, z, s, q) in enumerate((("old_sock", 2.2, 1.0, 0, 0.85, t), ("banana", 0.0, 1.8, 0, 1.1, t + 0.35), ("flat_ball", -2.7, 1.2, 0, 1.1, t + 0.7))):
    lie_, r = (-88 if lib == "old_sock" else 0), 1.5 if lib == "old_sock" else 0
    P = [[0, x, y + r, 20 * i - 20, 0.6 if lib == "old_sock" else 0, lie_, s], [round(q, 3), x, y + r, 20 * i - 20, 0.6 if lib == "old_sock" else 0, lie_, s]]
    for j in range(1, 12):
        P.append([round(q + 0.1 * j, 3), x, y, 20 * i - 20 + (14 if j % 2 else -14), round(1.7 * abs(math.sin(j * 1.05)), 3), 0, s])
    b.prop(lib, (x, y, 0), name=lib, scale=s, path=P)
    b.sfx("boing", q, 0.7).sfx("ui_pop", q + 0.4, 0.5)
put(b, "boxer", 0, -3.6, 0, "happy").do("boxer", "face", t, face="shock").do("boxer", "look", t, turn=20, nod=14).do("boxer", "look", t + 0.5, turn=-20, nod=14).do("boxer", "face", u, face="worried")
b.sfx("rise", u, 0.9).shot(0, (0, -1, 0, 10.4, 5, 7.6), 0.6, 0, "ground", punch=t).shot(u - 0.03, (0, -3.6, 1.6, 4.4, 3, 4.4), 0.58, 0, "chest", punch=u + 0.1)
b = B("I looked at the ground.")
t = b.w(1)
put(b, "boxer", 0, -2.0, 0, "worried").do("boxer", "look", t - 0.05, turn=0, nod=26)
b.prop("shade_milo", (0, -1.7, 0), name="shadow", yaw=180, scale=0.95, hide=round(b.w(4), 3)).prop("shade_milo_eyes", (0, -1.7, 0), name="shadow eyes", yaw=180, scale=0.95, show=round(b.w(4), 3))
b.sfx("ui_question", b.w(4), 0.9).shot(0, (0, 0.6, 0, 6.6, 8, 4.4), 0.62, 0, "high", punch=b.w(4))
b = B("And my shadow stood up.")
put(b, "boxer", 2.3, -0.4, 12, "shock").do("boxer", "face", b.w(3), face="terror")
pose(b, "boxer", b.w(3) + 0.1, "hands_on_head", "terror")
rise_shadow(b, b.w(3) - 0.25, -2.0, 0.8)
b.shot(0, (0.1, 0, 0, 9.0, 4, 8.2), 0.6, 0, "ground", kick=b.w(3) + 0.2)
b = B("Follow for Episode 3.")
u = b.w(2)
put(b, "boxer", 2.3, -0.2, 8, "terror")
pose(b, "boxer", 0, "hands_on_head", "terror")
put(b, "s_milo", -2.2, 0.4, -8, "evil").do("s_milo", "look", 0.15, turn=-24, nod=0).do("s_milo", "look", u, turn=0, nod=0).do("s_milo", "face", u, face="grin")
pose(b, "s_milo", u, GUARD, "grin")
b.sign("FOLLOW!", (0, -3.0, 9.8), 0.0, u, 0.95).sign("EPISODE 3", (0, -3.0, 9.8), u, size=0.95).sfx("ui_confirm", u, 0.9).shot(0, (0, 0, -1.4, 9.4, 3, 14.0), 0.6, 0, "ground", punch=u)

finish(extras=("ben", "buddy"))
