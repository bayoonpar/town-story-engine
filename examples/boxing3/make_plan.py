"""Writes plan.json for Out Cold (boxing), episode 3:  python examples/boxing3/make_plan.py bounce/clips/boxing3"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import box_stage  # noqa: E402
from box_stage import *  # noqa: E402,F401,F403

open_clip(sys.argv[1])


def B(text, set_=RING, **kw):
    return box_stage.B(text, set_, **kw)


def lay(b, lib, x, y, s=0.95, yaw=0, name=None, **kw):
    """Somebody flat on the ground, the middle of the body at (x, y)."""
    a = math.radians(yaw)
    return b.prop(lib, (x - 2.6 * s * math.sin(a), y + 2.6 * s * math.cos(a), 0), name=name or lib, scale=s, yaw=yaw, **kw)


def lunge(b, who, t, right=True, face="evil"):
    """A straight punch that lands at t."""
    p, q = (dict(JAB), "rarm") if right else (dict(JAB_L), "larm")
    pose(b, who, max(0, t - 0.2), {q + ".swing": -30, "torso.pitch": -8, "torso.twist": -14 if right else 14}, face)
    return pose(b, who, max(0.02, t - 0.05), p, face)


def fall_flat(b, who, lib, t, x, y, s=0.95):
    """A living shadow falls over and is an ordinary flat shadow again."""
    b.do(who, "face", t, face="shock").do(who, "fall_back", t).do(who, "hide", t + 0.2)
    return lay(b, lib, x, y - 1.4, s, show=round(t + 0.2, 3)).fx("dust", t + 0.2, x, y - 2.0, 0.2, 0.5).sfx("ui_drop", t + 0.2, 0.8)


# 0 the hook: a boy is punched flat by his own shadow
b = B("In this town, if your shadow knocks you down, it takes your place.", not_shown={"shadow": "the boy's own living shadow, s_kai"})
d, u = b.w(8), b.w(10)
put(b, "s_kai", 2.2, 0.4, 40, "evil")
lunge(b, "s_kai", 0.2, False)
b.do("s_kai", "glide", 0.0, to=[1.2, 0.5], dur=0.18)
put(b, "kai", -0.9, 0.4, -40, "scream")
pose(b, "kai", 0.0, {"arms.swing": [150, 150], "arms.raise": [30, 30], "torso.pitch": -24, "legs.swing": [40, 10]}, "scream")
b.do("kai", "glide", 0.2, to=[-4.4, -0.8], dur=0.7).do("kai", "sink", 0.2, to=-1.9, dur=0.3).do("kai", "sink", 0.55, to=0.0, dur=0.35).do("kai", "hide", d)
b.prop("flat_kai", (-3.0, 2.2, 0), name="flat_kai", show=round(d, 3), path=[[round(d, 3), -3.0, 1.0, 0, 0.2, -88, 0.95], [round(d + 0.16, 3), -3.0, 2.2, 0, 0.05, 0, 0.95], [round(b.end + 0.2, 3), -3.0, 2.2, 0, 0, 0, 0.95]])
pose(b, "s_kai", u, "hips", "grin")
b.do("s_kai", "glide", u - 0.3, to=[0.6, 0.2], dur=0.3).do("s_kai", "turn", u - 0.1, yaw=0)
put(b, "mia", -5.4, -4.4, 0, "scream")
touch(b, ("kai", "s_kai"), ("kai", "mia"))
b.fx("impact", 0.2, -0.6, 1.2, 3.8).sfx("whoosh", 0, 1.0).sfx("punch", 0.2, 1.0).sfx("thud", 0.2, 0.9).sfx("ui_drop", d + 0.14, 1.0).sfx("metal_heavy", u, 0.6)
b.shot(0, (-0.8, 0, 0, 9.8, 4, 8.8), 0.56, 0, "ground", kick=0.2).shot(d - 0.06, (-0.8, 0.6, 0, 8.8, 6, 6.0), 0.62, 0, "high", punch=u)
b = B("It's called shadow boxing.")
t = b.w(3)
put(b, "boxer", 2.3, 0, 26, "furious"); put(b, "s_milo", -2.3, 0, -26, "evil")
for n in ("boxer", "s_milo"):
    cycle(b, n, (GUARD, dict(GUARD, **{"torso.pitch": 12, "torso.roll": 5})), 0.0, None, 0.24)
b.sign("SHADOW BOXING", (0, -2.0, 8.6), b.w(2), size=0.72, color=RED).sfx("bell_ring", b.w(2), 0.8).shot(0, (0, 0, 0, 9.2, 3, 9.2), 0.6, 0, "ground", punch=t)

# 2 the Mayor and Grandma
b = B("The Mayor lost. Now he's flat.")
t, u = b.w(2), b.w(3)
put(b, "s_mayor", 2.3, 0, 40, "evil")
lunge(b, "s_mayor", t, False)
put(b, "mayor", -1.4, 0.2, -30, "worried")
touch(b, ("mayor", "s_mayor"))
pose(b, "mayor", 0, GUARD, "worried")
flatten(b, "mayor", "flat_mayor", t + 0.04, -2.0, 0.2, 1.0)
b.fx("impact", t, -0.2, 1.0, 4.4).sfx("whoosh", t - 0.15, 0.9).shot(0, (0, 0, 0, 9.2, 4, 8.6), 0.6, 0, "ground", kick=t).shot(u - 0.03, (-2.0, 0.2, 0, 7.2, 6, 3.6), 0.6, 0, "high", punch=b.w(5))
b = B("And his shadow wears the hat.", not_shown={"hat": "the Mayor's shadow wears his top hat"})
t = b.w(5)
lay(b, "flat_mayor", 3.0, 1.2, 0.95)
put(b, "s_mayor", -1.4, 0, 0, "grin")
dance(b, "s_mayor", 0.0, b.end, "grin", 0.24)
b.fx("sparkle", t, -1.4, 1.0, 7.4).sfx("ding", t, 0.8).sfx("ui_confirm", 0.1, 0.5).shot(0, (0.2, 0, 0, 9.0, 4, 8.4), 0.6, 0, "ground", punch=t)
b = B("Grandma won. Nobody messes with Grandma.")
t, u = b.w(1), b.w(2)
put(b, "grandma", 2.2, 0, 40, "furious")
lunge(b, "grandma", t, False, "furious")
put(b, "s_grandma", -1.4, 0.2, -36, "evil")
b.do("s_grandma", "face", t, face="scream").do("s_grandma", "sink", t, to=-24, dur=0.5).do("s_grandma", "glide", t, to=[-7.0, -8.0], dur=0.5)
pose(b, "s_grandma", t, {"arms.swing": [160, 160], "legs.swing": [40, -30], "torso.pitch": -30}, "scream")
b.do("s_grandma", "hide", t + 0.55)
b.do("grandma", "turn", u - 0.1, yaw=0)
pose(b, "grandma", u + 0.05, "hips", "smug")
b.fx("impact", t, -0.2, 1.0, 4.4).fx("sparkle", t + 0.5, -4.6, -8, 15).sfx("punch", t, 1.0).sfx("whoosh", t + 0.05, 1.0).sfx("crowd_cheer", u, 0.8).fx("confetti", b.w(5), 2, 0, 8).shot(0, (0.2, 0, 0, 9.4, 4, 9.0), 0.6, 0, "ground", kick=t).shot(u - 0.03, (2.2, 0, 0.6, 5.4, 3, 6.6), 0.58, 0, "ground", punch=b.w(5))

# 5 Milo's turn
b = B("Then it was my turn.")
put(b, "boxer", 1.5, 0.6, 0, "worried").do("boxer", "face", b.w(4), face="terror").do("boxer", "look", b.w(4), turn=-26, nod=0)
pose(b, "boxer", 0.05, GUARD, "worried")
put(b, "s_milo", -2.2, -2.6, 0, "evil")
b.do("s_milo", "hop", 0.1, face="evil")
b.sfx("gulp", b.w(4), 0.9).sfx("rise", 0, 0.6).shot(0, (-0.2, 0, 0, 8.0, 5, 8.2), 0.6, 0, "ground", punch=b.w(4))


def pair(b, x=2.25, yaw=30, face="furious", sface="evil"):
    put(b, "boxer", x, 0, yaw, face)
    return put(b, "s_milo", -x, 0, -yaw, sface)


b = B("I punched. It punched.")
p, q = b.w(1), b.w(3)
pair(b)
lunge(b, "boxer", p + 0.05, False, "furious"); lunge(b, "s_milo", q + 0.05, True, "evil")
pose(b, "boxer", q - 0.05, GUARD); pose(b, "s_milo", 0, GUARD)
b.fx("impact", p + 0.05, 0.3, 1.0, 3.8).fx("impact", q + 0.05, -0.3, 1.0, 3.8).sfx("punch", p + 0.05, 1.0).sfx("punch", q + 0.05, 1.0).shot(0, (0, 0, 0, 9.0, 3, 8.0), 0.6, 0, "ground", kick=p + 0.05)
b = B("I ducked. It ducked.")
p, q = b.w(1), b.w(3)
pair(b, 2.25, 12)
for n, t in (("boxer", p), ("s_milo", q)):
    pose(b, n, 0, GUARD)
    pose(b, n, t, {"torso.pitch": 46, "head.nod": -40, "legs.raise": [16, 16], "arms.swing": [110, 110], "arms.raise": [-16, -16]})
    b.do(n, "sink", t, to=0.35, dur=0.12).sfx("whoosh", t, 0.7)
b.shot(0, (0, 0, 0, 9.0, 3, 8.0), 0.6, 0, "ground", punch=q)
b = B("I danced. It danced. Better than me.")
p, q, u = b.w(1), b.w(3), b.w(4)
pair(b, 2.25, 4, "joy", "grin")
dance(b, "boxer", 0.0, q - 0.05, "joy", 0.26); dance(b, "s_milo", q - 0.1, b.end, "grin", 0.17)
b.do("boxer", "face", q, face="sus")
for i in range(3):
    b.fx("sparkle", u - 0.2 + 0.3 * i, -2.2 + (1.2 if i % 2 else -1.0), 0.8, 5.5)
b.sfx("ui_confirm", p, 0.5).sfx("ui_confirm", q, 0.7).sfx("crowd_cheer", u, 0.5).shot(0, (0, 0, 0, 9.4, 3, 8.4), 0.6, 0, "ground", punch=q).shot(u - 0.03, (-2.2, 0, 0, 6.6, 3, 8.0), 0.6, 0, "ground", punch=u + 0.2)
b = B("How do you beat somebody who does everything you do?")
think = {"rarm.swing": 140, "rarm.raise": -34, "rarm.twist": 30, "larm.swing": 40, "head.tilt": 12, "head.nod": 6}
put(b, "boxer", 1.9, 0.6, 6, "worried"); put(b, "s_milo", -2.2, 0, -6, "smug")
pose(b, "boxer", b.w(3), think, "sus"); pose(b, "s_milo", b.w(3) + 0.18, think, "smug")
pose(b, "boxer", b.w(7), "hands_on_head", "worried"); pose(b, "s_milo", b.w(7) + 0.18, "hands_on_head", "grin")
b.sign("?", (0, -1.4, 9.0), b.w(3), size=1.6, color=GOLD).sfx("ui_question", b.w(3), 0.9).shot(0, (0, 0, 0, 9.0, 3, 9.4), 0.6, 0, "ground", punch=b.w(7))

# 10 the town is flat
b = B("By lunchtime, half the town was flat.")
t = b.w(2)
for lib, x, y in (("flat_fogg", 3.4, 2.4), ("flat_kai", -3.4, 2.4), ("flat_baker", 0, -1.4), ("flat_mayor", 6.6, -2.0), ("flat_teacher", -6.6, -2.0)):
    lay(b, lib, x, y, 0.95)
for n, x in (("s_mailman", 5.2), ("s_kai", -5.2), ("s_baker", 0.0)):
    put(b, n, x, -7.0, 0, "grin").do(n, "pose", 0, pose="hips", face="grin", keep=True)
b.sfx("ui_error", b.w(6), 0.9).sfx("rise", 0.0, 0.5).shot(0, (0, -1.0, 0, 10.0, 8, 4.4), 0.72, 0, "high", punch=b.w(6))
b = B("Even my teacher. Even Mom.")
t, u = b.w(2), b.w(4)
put(b, "teacher", 2.6, 0, 10, "scream"); put(b, "mom", -2.6, 0, -10, "scream")
pose(b, "mom", 0, "hands_on_head", "scream")
flatten(b, "teacher", "flat_teacher", t, 2.6, 0, 0.95); flatten(b, "mom", "flat_mom", u, -2.6, 0, 0.95)
b.sfx("ui_error", u, 0.8).shot(0, (0, 0.6, 0, 10.4, 6, 6.4), 0.64, 0, "high", kick=t).shot(u - 0.18, (-2.6, 0.6, 0, 7.2, 6, 5.4), 0.6, 0, "high", kick=u + 0.14)
b = B("And I was next.")
put(b, "boxer", 0, 1.0, 0, "worried").do("boxer", "look", 0.1, turn=24, nod=0).do("boxer", "look", 0.45, turn=-24, nod=0).do("boxer", "face", b.w(3), face="terror")
for n, x, y, q in (("s_mom", 4.0, -1.6, 24), ("s_teacher", -4.0, -1.6, -24), ("s_milo", 0.0, -4.2, 0)):
    put(b, n, x, y, q, "evil").do(n, "glide", 0.0, to=[x * 0.82, y + 0.5], dur=round(b.end, 2))
    pose(b, n, 0.0, {"arms.swing": [96, 96], "arms.raise": [10, 10], "torso.pitch": 8}, "evil")
touch(b, ("boxer", "s_mom"), ("boxer", "s_teacher"), ("boxer", "s_milo"))
b.sfx("roar", 0.05, 0.6).shot(0, (0, 0, 0, 10.6, 5, 8.6), 0.6, 0, "ground", punch=b.w(3))

# 13 the shoelace
b = B("I stepped back. Right onto my shoelace.")
t, u = b.w(2), b.w(6)
put(b, "boxer", 0.6, 1.6, 0, "terror")
stride(b, "boxer", (0.6, 0.2), 0.1, b.w(3), 0.3, 24)
pose(b, "boxer", u, {"larm.swing": 150, "rarm.swing": 70, "arms.raise": [30, 30], "torso.pitch": -14}, "scream")
b.fx("sparkle", u, 0.9, 1.6, 0.6).sfx("ui_scratch", u, 1.0).sfx("boing", u + 0.1, 0.6).shot(0, (0.6, 0.6, 0, 6.8, 4, 7.4), 0.6, 0, "ground").shot(b.w(3, -0.02), (0.8, 1.2, 0, 3.6, 3, 2.6), 0.52, 0, "chest", punch=u)
b = B("I fell over. And my shadow fell over, too.")
p, q = b.w(1), b.w(6)
put(b, "boxer", 1.6, 1.0, -52, "scream"); put(b, "s_milo", -1.6, 1.0, 52, "evil")
b.do("boxer", "fall_back", p).do("s_milo", "face", p + 0.2, face="shock").do("s_milo", "fall_back", q).do("s_milo", "face", q + 0.24, face="dizzy")
b.sfx("bodyfall", p + 0.2, 1.0).sfx("bodyfall", q + 0.2, 1.0).fx("dust", p + 0.2, 3.4, -0.8, 0.2, 0.5).fx("dust", q + 0.2, -3.4, -0.8, 0.2, 0.5).shot(0, (0, 0.2, 0, 11.6, 5, 7.6), 0.6, 0, "chest", kick=p + 0.2).shot(b.w(3, -0.02), (-1.8, 0.2, 0, 8.6, 5, 7.0), 0.6, 0, "chest", kick=q + 0.2)
b = B("That's when I realized.")
t = b.w(3)
down(b, "boxer", 1.8, 0.4, 0, "worried").do("boxer", "face", t, face="joy")
down(b, "s_milo", -2.4, -0.4, 0, "shock").do("s_milo", "look", 0, turn=0, nod=-14)
touch(b, ("boxer", "s_milo"))
b.sign("!", (1.8, -1.4, 7.4), t, size=1.6, color=GOLD).fx("sparkle", t, 1.8, 0.8, 5.6).sfx("ding", t, 1.0).shot(0, (0, 0, 0, 9.4, 3, 7.4), 0.6, 0, "ground", punch=t)
b = B("It has to do everything I do.")
t = b.w(4)
pair(b, 2.2, 6, "smug", "worried")
hi = {"rarm.swing": 170, "larm.swing": 20, "torso.roll": 6}
lo = {"rarm.swing": 20, "larm.swing": 170, "torso.roll": -6}
for i in range(4):
    pose(b, "boxer", 0.1 + 0.34 * i, hi if i % 2 else lo, "joy"); pose(b, "s_milo", 0.2 + 0.34 * i, lo if i % 2 else hi, "worried")
    b.sfx("ui_toggle", 0.1 + 0.34 * i, 0.7)
b.shot(0, (0, 0, 0, 9.0, 3, 8.6), 0.6, 0, "ground", punch=t)
b = B("And what do I do better than anybody? I fall down.")
u, t = b.w(8), b.w(9)
put(b, "boxer", 0.6, 0.6, 0, "smug").do("boxer", "face", b.w(5), face="grin").do("boxer", "look", 0.2, turn=0, nod=8)
b.do("boxer", "turn", u - 0.1, yaw=50).do("boxer", "fall", t + 0.12, face="joy")
b.sfx("ui_question", b.w(7), 0.6).sfx("bodyfall", t + 0.12, 1.0).fx("dust", t + 0.12, -1.6, 1.0, 0.2, 0.5).shot(0, (0.6, 0.6, 1.2, 5.0, 3, 5.4), 0.58, 0, "chest", punch=b.w(5)).shot(u - 0.04, (-0.6, 1.0, 0, 9.0, 4, 7.4), 0.58, 0, "ground", kick=t + 0.12)

# 18 everybody
b = B('So I shouted, "Everybody! Fall down!"', not_shown={"fall": "they fall in the next beat"})
t, u = b.w(3), b.w(4)
put(b, "boxer", 0, 0.6, 0, "scream")
pose(b, "boxer", 0.1, {"torso.pitch": -10, "arms.swing": [30, 30]}, "joy")
pose(b, "boxer", t, YELL, "scream"); pose(b, "boxer", u, {"arms.swing": [60, 60], "arms.raise": [30, 30], "torso.pitch": 16, "head.nod": -10}, "scream")
for q0 in (t, u):
    for i in range(3):
        q = q0 + 0.12 * i
        b.prop("shout_ring", (0, 1.6, 4.2), name="ring%d_%d" % (i, int(q0 * 100)), show=round(q, 3), hide=round(q + 0.45, 3), path=[[round(q, 3), 0, 1.7, 0, 4.2, 0, 0.5], [round(q + 0.45, 3), 0, 2.4, 0, 4.2, 0, 4.6]])
b.sfx("whoosh", t, 0.7).sfx("ui_maximize", t, 0.8).sfx("ui_maximize", u, 0.8).shot(0, (0, 0.6, 0.6, 6.4, 3, 6.8), 0.58, 0, "ground", punch=t)
b = B("And the whole town fell down.")
t = b.w(4)
for i, (n, x, y) in enumerate((("grandma", 4.4, 0), ("gary", 1.5, 0.6), ("mia", -1.5, 0.6), ("ben", -4.4, 0))):
    put(b, n, x, y, 0, "shock")
    pose(b, n, 0.1, UP, "shock")
    b.do(n, "fall_back", t + 0.06 * i).do(n, "face", t + 0.3 + 0.06 * i, face="joy").sfx("bodyfall", t + 0.2 + 0.06 * i, 0.9)
touch(b, ("grandma", "gary"), ("gary", "mia"), ("mia", "ben"))
b.fx("dust", t + 0.3, 0, -5.0, 0.2, 0.7).sfx("thud", t + 0.3, 1.0).shot(0, (0, 0, 0, 13.0, 6, 8.0), 0.62, 0, "ground", kick=t + 0.2).shot(t + 0.3, (0, -1.4, 0, 11.6, 6, 3.4), 0.72, 0, "high")
b = B("And every single shadow went flat.")
t = b.w(5)
for i, (n, lib, x, y) in enumerate((("s_mom", "shade_mom", 4.0, 0), ("s_milo", "shade_milo", 0.0, 0.8), ("s_mayor", "shade_mayor", -4.0, 0))):
    put(b, n, x, y, 0, "scream")
    pose(b, n, 0, "hands_on_head", "scream")
    fall_flat(b, n, lib, t - 0.2 + 0.12 * i, x, y)
b.sfx("ui_confirm", t + 0.4, 0.8).shot(0, (0, -0.4, 0, 12.2, 6, 8.0), 0.62, 0, "ground").shot(t + 0.02, (0, -1.6, 0, 11.6, 7, 3.6), 0.74, 0, "high", kick=t + 0.2)
b = B('Eight. Nine. "Now get up!"')
t = b.w(4)
for i, (n, x) in enumerate((("grandma", 3.6), ("boxer", 0.0), ("mia", -3.6))):
    down(b, n, x, 0.6 if not x else -0.6, 0, "worried" if x else "scream").do(n, "get_up", t - 0.1 + 0.05 * i).do(n, "face", t + 0.1, face="joy")
    pose(b, n, t + 0.24, UP, "joy")
count(b, [("8", b.w(0)), ("9", b.w(1))], end=b.w(2, -0.04))
touch(b, ("boxer", "grandma"), ("boxer", "mia"))
b.sfx("boing", t, 0.7).sfx("ui_confirm", t + 0.2, 0.9).shot(0, (0, 0, 0, 11.4, 4, 9.2), 0.62, 0, "ground", punch=t + 0.15)
b = B("We did it! Mom was back.")
t = b.w(3)
put(b, "boxer", -1.8, 0.2, 0, "joy")
pose(b, "boxer", 0.05, UP, "joy")
b.prop("flat_mom", (1.5, 2.0, 0), name="flat_mom", scale=0.95, hide=round(t + 0.24, 3), path=[[0, 1.5, 2.0, 0, 0, 0, 0.95], [round(t - 0.05, 3), 1.5, 2.0, 0, 0, 0, 0.95], [round(t + 0.24, 3), 1.5, 0.4, 0, 0.1, -88, 0.95]])
b.d["place"]["mom"] = [1.5, 0.2, 0]
b.do("mom", "face", 0, face="joy").do("mom", "show", t + 0.24)
touch(b, ("boxer", "mom"))
b.fx("sparkle", t + 0.24, 1.5, 1.0, 4).fx("confetti", 0.1, 0, 0, 8).sfx("crowd_cheer", 0.05, 0.8).sfx("ui_pop", t + 0.24, 1.0).shot(0, (0, 0, 0, 8.4, 3, 8.4), 0.6, 0, "ground", punch=t + 0.24)
b = B("Everybody was back.")
for n, x, y in (("mayor", 3.8, -0.4), ("teacher", 0, 0.6), ("kai", -3.8, -0.4)):
    put(b, n, x, y, 0, "joy")
    pose(b, n, 0.05, UP, "joy")
touch(b, ("mayor", "teacher"), ("teacher", "kai"))
b.fx("confetti", 0.2, 0, 0, 8).sfx("crowd_cheer", 0.0, 0.7).shot(0, (0, 0, 0, 11.4, 4, 9.6), 0.62, 0, "ground", punch=b.w(2))

# 24 Jax
b = B("But one shadow didn't fall.", not_shown={"fall": "it does not fall"})
put(b, "s_jax", 0, -5.4, 0, "blank").do("s_jax", "face", b.w(4), face="evil")
for lib, x, y in (("shade_mom", 3.4, 0.6), ("shade_milo", -3.4, 0.6)):
    lay(b, lib, x, y, 0.95)
b.sfx("rise", 0.0, 1.0).shot(0, (0, -3.0, 0, 9.6, 7, 6.0), 0.66, 0, "high", punch=b.w(4))
b = B("Because Jax never falls.", not_shown={"falls": "he never falls: he stands still"})
put(b, "s_jax", 0, 0, 0, "evil").do("s_jax", "pose", 0.05, pose="hips", face="evil", keep=True)
b.sfx("metal_heavy", b.w(2), 0.7).shot(0, (0, 0, 0, 7.0, 3, 7.6), 0.6, 0, "ground", punch=b.w(2))
b = B("He just stood there, smiling.")
put(b, "s_jax", 0, 0, 0, "evil").do("s_jax", "face", b.w(4) - 0.1, face="grin").do("s_jax", "look", 0.1, turn=0, nod=6)
b.sfx("rise", 0.1, 0.8).sfx("ding", b.w(4), 0.7).fx("sparkle", b.w(4), 0.4, 1.0, 4.6).shot(0, (0, 0, 2.4, 3.6, 3, 3.6), 0.56, 0, "chest", punch=b.w(4))
b = B("Then I looked at the ground.")
put(b, "boxer", 0, 0, 0, "worried").do("boxer", "look", b.w(2) - 0.05, turn=0, nod=26).do("boxer", "face", b.w(5), face="shock")
b.sfx("ui_question", b.w(5), 0.8).shot(0, (0, 0, 1.4, 5.0, 3, 5.0), 0.58, 0, "chest", punch=b.w(5))
b = B("And the real Jax was waving for help.")
t = b.w(3)
put(b, "s_jax", 2.7, -2.4, 0, "evil").do("s_jax", "pose", 0, pose="hips", face="evil", keep=True)
waves(b, -1.2, 3.4, 1.15, t0=0.0)
b.sign("HELP!", (-1.2, -2.8, 7.4), b.w(7), size=1.0, color=RED).sfx("ui_error", t, 0.8).sfx("wood_knock", b.w(5), 0.7).sfx("wood_knock", b.w(5) + 0.26, 0.7).shot(0, (0.2, 0, 0, 9.0, 8, 6.4), 0.62, 0, "high", punch=t)
b = B("Follow for Episode 4.")
u = b.w(2)
put(b, "s_jax", 2.4, -1.0, 6, "evil").do("s_jax", "look", u, turn=0, nod=10).do("s_jax", "face", u, face="grin")
pose(b, "s_jax", 0, "hips", "evil")
put(b, "boxer", -2.4, 0.0, -6, "terror")
pose(b, "boxer", 0, "hands_on_head", "terror")
waves(b, 0.0, 3.0, 0.85)
b.sign("FOLLOW!", (0, -3.0, 9.8), 0.0, u, 0.95).sign("EPISODE 4", (0, -3.0, 9.8), u, size=0.95).sfx("ui_confirm", u, 0.9).shot(0, (0, 0, -1.4, 9.4, 3, 14.0), 0.6, 0, "ground", punch=u)

finish(extras=("ben", "buddy"))
