"""Writes plan.json for Mini Golf Town, episode 1, and for its two test openings:
    python examples/mini1/make_plan.py bounce/clips/mini1        (the story)
    python examples/mini1/make_plan.py bounce/clips/mini1_A      (opening A: danger)
    python examples/mini1/make_plan.py bounce/clips/mini1_B      (opening B: surprise)
Then bounce/tools/join_opening.py puts an opening in front of the story."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import plan_writer  # noqa: E402
from plan_writer import B, open_clip, save  # noqa: E402

open_clip(sys.argv[1])
NAME = os.path.basename(sys.argv[1].rstrip("/"))
NINE, MOUTH, TOWN = "mini_nine", "croc_mouth", "tiny_town"
RED, GREEN, PINK, WHITE, GOLD = "#ef4444", "#22c55e", "#ff9db5", "#ffffff", "#facc15"
FINGER = {"rarm.swing": 168, "rarm.raise": -10, "head.tilt": 8}
OPEN_ARMS = {"arms.swing": [84, 84], "arms.raise": [34, 34]}
SHH = {"rarm.swing": 122, "rarm.raise": -26, "head.nod": 6}
BIG = dict(ollie=1, ruby=1)                               # inside the mouth and in Tiny Town: the world is big, people are 1
KING = 1.4
CAST = {n: n for n in ("ollie", "ruby", "king_putt", "teacher", "max", "kit", "dot", "ben", "mia", "kai")} | dict(baker="lunchlady")


def croc(b, style, id="cr", at=(0, -16, 0), s=1.3, **kw):
    return b.bird(id, "croc:" + style, at=list(at), scale=s, **kw)


def snap(b, first, then, t, face="", **kw):
    """The crocodile changes his mouth at t (first / then = jaw + looks)."""
    croc(b, first, "c1", hide=round(t, 3), **kw)
    return croc(b, then, "c2", show=round(t, 3), **kw).fx("dust", t, 0, -6.4, 0.8) if face != "quiet" else croc(b, then, "c2", show=round(t, 3), **kw)


def shake(t0, t1, a=0.5, step=0.09):
    """z_keys: a big body shaking (laughing)."""
    n = max(2, int((t1 - t0) / step))
    return [[round(t0 + (t1 - t0) * i / n, 3), a if i % 2 else 0.0] for i in range(n + 1)]


def faces(b, **who):
    for n, f in who.items():
        b.do(n, "face", 0, face=f)
    return b


def ping(b, x0, t0, t1, t2, back=(3.6, 1.8), scale=1.6, z=0.05):
    """A putt that rolls to the crocodile's teeth and pings back over our heads."""
    return b.ball((t0, t1, (x0, 0.4, z), (0.4, -6.4, z), 0), (t1, t2, (0.4, -6.4, 1.6), (back[0], back[1], 7.5), 2.0), scale=scale).fx("impact", t1, 0.4, -6.0, 1.6).sfx("metal", t1, 1.0)


# ------------------------------------------------------------------ opening A: danger
if NAME.endswith("_A"):
    b = B("I'm smaller than a golf ball.", MOUTH, sizes=BIG, not_shown={"smaller": "he is already small: the ball towers over him"})
    b.at(ollie=(-2.0, -15, 0)).do("ollie", "run", 0, to=[-1.8, 1]).do("ollie", "face", 0, face="scream")
    b.prop("golf_ball", (2.0, -23, 4.6), name="ball", scale=12.5, path=[[round(b.end * i / 30, 3), 2.0, -22.5 + 15.0 * i / 30, 0, 4.6 + 0.8 * abs(((i / 7.5) % 2) - 1), -200 * i / 30, 12.5] for i in range(31)])
    b.prop("mouth_teeth", (0, -27.5, 11.0), name="teeth").sfx("whoosh", 0.02, 1.0).sfx("thud", 0.3, 0.8).sfx("thud", 0.75, 0.8)
    b.shot(0, "ollie", 0.32, 4, "ground", follow=True)
    b = B("And I'm inside a crocodile.", MOUTH, sizes=BIG)
    t = b.w(2, 0.05)
    b.at(ollie=(0.8, -13, 0)).do("ollie", "face", 0, face="shock").do("ollie", "jump", t, height=1.6, face="scream").do("ollie", "pose", t, pose="both_arms_up", face="scream", keep=True)
    b.prop("mouth_teeth", (0, -27.5, 12.5), name="teeth", path=[[0, 0, -27.5, 0, 12.5], [t - 0.12, 0, -27.5, 0, 11.5], [t + 0.03, 0, -27.5, 0, 5.0], [b.end + 0.1, 0, -27.5, 0, 5.0]])
    b.fx("dust", t + 0.03, -6, -25, 1).fx("dust", t + 0.03, 6, -25, 1).sfx("whoosh", 0.05, 0.8).sfx("thud", t + 0.03, 1.0).sfx("metal_heavy", t + 0.03, 0.9)
    b.shot(0, (0, -20, 0, 17, 8, 14), 0.56, 0, "ground", kick=t + 0.03).shot(b.w(4, -0.03), (0.8, -13, 0, 5, 3, 6.4), 0.62, 8)

# ------------------------------------------------------------------ opening B: surprise
elif NAME.endswith("_B"):
    b = B("My big sister just shrank.", NINE)
    t1, t2 = 0.24, b.w(4)
    croc(b, "half:laugh", z_keys=shake(0.1, b.end, 0.4))
    faces(b, ruby="shock", ollie="shock").at(ruby=(-1.5, 1.2, 0), ollie=(1.9, 1.6, -10)).do("ruby", "shrink", t1, to=0.66).do("ruby", "shrink", t2, to=0.36).do("ruby", "face", t1, face="scream").do("ruby", "pose", t1, pose="both_arms_up", face="scream", keep=True)
    b.do("ollie", "look", t2, turn=20, nod=18).sfx("metal", t1, 1.0).sfx("metal", t2, 1.0).fx("dust", t1, -1.5, 1.0, 0.2, 0.5).fx("dust", t2, -1.5, 1.0, 0.2, 0.35)
    b.shot(0, (0.1, 1.2, 0, 6.8, 3, 7.2), 0.56, 0, kick=t1, punch=t2)
    b = B("Now she's my little sister.", NINE, sizes=dict(ruby=0.36))
    croc(b, "half:laugh", z_keys=shake(0, b.end, 0.4))
    faces(b, ruby="angry", ollie="grin").at(ruby=(-1.2, 1.6, 0), ollie=(1.2, 1.4, 12)).do("ruby", "pose", 0.05, pose="hips", face="angry", keep=True).do("ruby", "hop", b.w(3), face="angry").do("ollie", "look", 0.05, turn=30, nod=22).do("ollie", "pose", b.w(3), pose={"rarm.swing": 60, "torso.pitch": 14}, face="grin", keep=True)
    b.sfx("ui_pop", b.w(3), 0.9).shot(0, (0, 1.4, 0, 4.7, 2, 5.0), 0.56, 0, punch=b.w(3)).shot(b.w(3, -0.02), "ruby", 0.5, 6)

# ------------------------------------------------------------------ the story
else:
    # 0 the rule
    b = B("In this town, every bad putt makes you smaller. Forever.", NINE)
    t = [0.34, b.w(5), b.w(8)]
    croc(b, "shut:mad")
    b.at(max=(2.0, 0.4, 14), kit=(-2.6, -0.6, -8), dot=(5.6, -1.6, 12))
    faces(b, max="shock", kit="shock", dot="shock").do("max", "hold", 0, item="golf_putter", arm="down")
    for i, (n, d) in enumerate((("max", 0), ("kit", 0.1), ("dot", 0.18))):
        b.do(n, "shrink", t[0] + d, to=0.68).do(n, "shrink", t[1] + d, to=0.44).do(n, "shrink", t[2] + d / 2, to=0.26).do(n, "face", t[0] + d, face="scream").do(n, "jump", t[0] + d, height=1.6)
    b.ball((0, t[0], (0.4, -1.5, 0.1), (0.4, -6.4, 1.2), 0.6), (t[0], t[0] + 0.7, (0.4, -6.4, 1.2), (-4, 5, 9), 2), scale=2.0).fx("impact", t[0], 0.4, -6, 1.4).sfx("metal", t[0], 1.0).sfx("metal", t[1], 0.9).sfx("metal", t[2], 0.9)
    b.sign("FOREVER", (0.6, -4.0, 13.2), b.w(9), size=1.1, color=RED).sfx("thud", b.w(9), 1.0)
    b.shot(0, (1.4, -1, 0, 11.5, 5, 9.5), 0.56, 0, "ground", kick=t[0]).shot(t[2] - 0.06, (1.4, 0, 0, 10.4, 3, 5.4), 0.4, 0, punch=b.w(9))

    # 1 the teacher
    b = B("My teacher missed one.", NINE)
    t = b.w(3)
    croc(b, "half:mad")
    faces(b, teacher="shock").at(teacher=(0, 0.6, 0)).do("teacher", "hold", 0, item="golf_putter", arm="down").do("teacher", "pose", t, pose="both_arms_up", face="scream", keep=True).do("teacher", "shrink", t, to=0.42)
    b.ball((0, t, (3.0, 1.8, 0), (-2.8, 2.2, 0), 0), (t, b.end + 0.1, (-2.8, 2.2, 0), (-4.6, 2.4, 0), 0), scale=1.4).fx("dust", t, 0, 0.4, 0.3, 0.5).shot(0, (0, 0.8, 0, 6.6, 3, 6.6), 0.55, 0, kick=t)
    b = B("Now she fits in a lunchbox.", NINE, sizes=dict(teacher=0.36), flying=dict(teacher=0.4))
    t = b.w(2)
    croc(b, "half:mad")
    faces(b, teacher="terror").at(teacher=(0, 0.0, 0)).prop("lunchbox", (0, 0, 0), name="lunchbox").do("teacher", "hop", t, face="terror").do("teacher", "look", 0, turn=0, nod=-24).do("teacher", "face", b.w(5), face="scream").sfx("plate", t, 0.9)
    b.shot(0, (0, 0, 0, 4.7, 2.4, 3.6), 0.5, 0, "high", punch=b.w(5))

    # 2 the baker
    b = B("The baker missed five.", NINE)
    croc(b, "shut")
    faces(b, baker="shock").at(baker=(0, 0.6, 0)).do("baker", "pose", 0.05, pose="hands_on_head", face="scream", keep=True)
    for i, s in enumerate((0.84, 0.7, 0.56, 0.42, 0.3)):
        q = 0.08 + i * 0.17
        b.do("baker", "shrink", q, to=s, dur=0.1).sfx("metal", q, 0.7).sign(str(i + 1), (2.4, 0.6, 3.4), q, q + 0.17 if i < 4 else None, 0.9)
        b.prop("golf_ball", (-3.0 + 1.5 * i, 3.0 - 0.2 * (i % 2), 0.45), name="b%d" % i, scale=1.25, show=round(q, 3))
    b.shot(0, (0, 0.8, 0, 7.4, 3, 6.4), 0.52, 0, punch=b.w(3))
    b = B("He lives in a cupcake.", NINE, sizes=dict(baker=0.24))
    croc(b, "shut")
    faces(b, baker="happy").at(baker=(1.0, 2.2, -8)).prop("cupcake", (0, -0.4, 0), name="cupcake").do("baker", "wave", 0.1).do("baker", "hop", b.w(4), face="happy").fx("sparkle", b.w(4), 0, 1, 4.5).sfx("ding", b.w(4), 0.7)
    b.shot(0, (0.2, 1, 0, 5.6, 4, 6.2), 0.55, 0, amount=0.15)

    # 3 Ollie
    b = B("I'm Ollie, the shortest kid in town, so I never play.", NINE, sizes=dict(ben=1.12, mia=1.08, kai=1.15, dot=1.1))
    croc(b, "half")
    faces(b, ollie="happy", ben="smug", mia="grin", kai="neutral", dot="grin").at(ollie=(0, 2.0, 0), ben=(3.2, 0.2, 6), mia=(-3.2, 0.2, -6), kai=(6.6, -1.4, 8), dot=(-6.6, -1.4, -8))
    b.do("ollie", "wave", 0.05).do("ollie", "jump", b.w(3), height=1.1, face="happy").do("ben", "look", b.w(3), turn=-25, nod=24).do("mia", "look", b.w(3), turn=25, nod=24)
    b.do("ollie", "pose", b.w(9), pose="arms_crossed", face="sad", keep=True).do("ollie", "face", b.w(7), face="sad").do("ollie", "look", b.w(9), turn=-24, nod=4).do("ollie", "look", b.w(10), turn=24, nod=4).prop("golf_putter", (1.7, 3.0, 0.4), name="putter", yaw=0, scale=0.9, show=round(b.w(7), 3))
    b.sfx("ui_pop", 0.03, 0.8).sfx("ui_error", b.w(9), 0.7).shot(0, "ollie", 0.7, 0, punch=0.06).shot(b.w(2), (0, 0.6, 0, 9.6, 3, 7.0), 0.52, 0).shot(b.w(7), "ollie", 0.62, -8)

    # 4, 5, 6 the secret rule
    b = B("But there's one secret rule.", NINE)
    croc(b, "half")
    faces(b, ollie="sus").at(ollie=(0, 1.6, 0)).do("ollie", "pose", b.w(3), pose=FINGER, face="smug", keep=True).sign("SECRET RULE", (0, 1.2, 5.5), b.w(3), size=0.55).fx("sparkle", b.w(3), 0, 2.0, 5.0).sfx("ding", b.w(3), 0.9)
    b.shot(0, "ollie", "close", 10).shot(b.w(3, -0.03), (0, 1.6, 0, 5.6, 2, 6.6), 0.56, -4)
    b = B("Beat hole nine, and everybody grows back.", NINE, sizes=dict(teacher=0.36, baker=0.3, max=0.3))
    t = b.w(5)
    croc(b, "open")
    faces(b, teacher="shock", baker="shock", max="shock").at(teacher=(0, 1.0, 0), baker=(4.0, -2.8, 8), max=(-4.0, -2.8, -8))
    for i, n in enumerate(("teacher", "baker", "max")):
        b.do(n, "grow", t + 0.07 * i, to=1.0).do(n, "face", t + 0.05 * i, face="joy").do(n, "pose", t + 0.05 * i, pose="both_arms_up", face="joy", keep=True)
    b.ball((0, b.w(2, 0.1), (0.2, 3.0, 0), (0.0, -8.0, 0.4), 0), (b.w(2, 0.1), b.w(2, 0.3), (0, -8, 0.4), (0, -13.5, 2.2), 1.2), scale=1.6)
    b.fx("confetti", t, 0, 1, 7).sfx("rise", t - 0.1, 0.9).sfx("ui_confirm", t, 0.9).shot(0, (0, -9, 0, 12.5, 6, 15), 0.62, 0, "ground", punch=b.w(2)).shot(b.w(3, -0.03), (0, -0.6, 0, 12.6, 3, 8.6), 0.55, 0, punch=t)
    b = B("Nobody ever has.", NINE, sizes=dict(teacher=0.36, baker=0.28, max=0.26, kit=0.3))
    croc(b, "half:laugh", z_keys=shake(0, b.end, 0.4))
    faces(b, teacher="sad", baker="sad", max="cry", kit="sad").at(teacher=(0.95, -0.6, 0), baker=(2.9, -0.9, 8), max=(-2.9, -0.9, -8), kit=(-0.95, -0.6, 0))
    for n in ("teacher", "baker", "max", "kit"):
        b.do(n, "look", 0.12, turn=-24, nod=8).do(n, "look", 0.42, turn=24, nod=8)
    b.sfx("ui_error", 0.1, 0.8).shot(0, (0, -0.8, 0, 8.2, 2, 6.2), 0.42, 0, "ground", amount=0.12)

    # 7, 8 the crocodile
    b = B("Because hole nine is the crocodile.", NINE)
    t = b.w(5)
    snap(b, "shut:mad", "open:mad", t, z_keys=[[0, -4.5], [t - 0.1, 0], [b.end, 0]])
    b.prop("golf_ball", (0, 1.5, 0.45), name="ball", scale=1.4).sign("HOLE 9", (0, -4.6, 15.6), b.w(1), t, 1.2).sfx("rise", 0.05, 0.9).sfx("thud", t, 1.0).sfx("metal_heavy", t, 0.8)
    b.at(ollie=(6.5, 1.6, 0)).do("ollie", "hide", 0).shot(0, (0, -8, 0, 13, 6, 16), 0.62, 0, "ground", kick=t).shot(b.w(5, 0.32), (0, -10, 5, 9, 6, 11), 0.6, 26)
    b = B("And the crocodile cheats.", NINE)
    t = b.w(3)
    croc(b, "open", "c1", hide=round(t, 3)).bird("c2", "croc:open:mad", at=[0, -16, 0], scale=1.3, show=round(t, 3), x_keys=[[t, 0], [t + 0.22, -8.5]])
    b.ball((0, t + 0.12, (0, 3.5, 0), (0, -5.0, 0), 0), (t + 0.12, b.end + 0.1, (0, -5.0, 0), (0, -17, 0), 0), scale=1.7).fx("dust", t, -4, -8, 0.5).fx("dust", t + 0.1, -7, -8, 0.5).sfx("whoosh", t, 1.0).sfx("ui_error", t + 0.2, 0.9)
    b.at(ollie=(2.7, 0.2, 10)).do("ollie", "face", 0, face="happy").do("ollie", "hop", t + 0.05, face="shock").shot(0, (-2.2, -5, 0, 17, 8, 16), 0.6, 0, "ground", kick=t)

    # 9 Ruby
    b = B("My big sister Ruby tried it.", NINE)
    croc(b, "half:mad")
    faces(b, ruby="smug", ollie="love").at(ruby=(1.2, 1.0, 0), ollie=(-2.3, 1.6, -18)).do("ruby", "hold", 0, item="golf_putter", arm="down").do("ruby", "pose", 0.05, pose={"larm.swing": 20, "larm.raise": 40, "torso.pitch": -5}, face="smug", keep=True).do("ollie", "look", 0.1, turn=-20, nod=-20).do("ruby", "hop", b.w(4), face="smug").fx("sparkle", b.w(3), 1.8, 1.6, 6.2).sfx("sparkle", b.w(3), 0.8)
    b.shot(0, (-0.4, 1, 0, 6.4, 3, 6.8), 0.56, 0, "ground").shot(b.w(4, -0.02), "ruby", "close", -14)
    b = B("Her putt was perfect.", NINE)
    h = b.w(1, 0.28)
    croc(b, "open")
    faces(b, ruby="happy", ollie="joy").at(ruby=(2.3, 1.0, 90), ollie=(-3.4, 0.8, -14)).do("ruby", "golf_swing", h, putt=True).do("ollie", "pose", b.w(3), pose="both_arms_up", face="joy", keep=True)
    b.ball((0, h, (0, 1.0, 0), (0, 1.0, 0), 0), (h, b.end + 0.1, (0, 1.0, 0), (0, -5.0, 0), 0), scale=1.7).sign("PERFECT", (0, -4, 13.6), b.w(3), size=1.0, color=GREEN).sfx("ding", b.w(3), 0.8).shot(0, (0, -1, 0, 9.0, 4, 8.6), 0.56, 0, "ground", punch=h)

    # 11 clunk
    b = B("The crocodile shut its mouth. Clunk.", NINE)
    t, c = b.w(2), b.w(5)
    snap(b, "open", "shut:mad", t)
    b.ball((0, c, (0, -0.5, 0), (0, -6.4, 0.3), 0), (c, c + 0.5, (0, -6.4, 0.6), (2.5, 4, 6), 2.4), scale=2.0).fx("impact", c, 0, -5.9, 1.6).sfx("thud", t, 1.0).sfx("metal_heavy", c, 1.0).sign("CLUNK", (0, -3.5, 9.4), c, size=1.0, color=RED)
    b.at(ruby=(-7, 3, 0)).do("ruby", "hide", 0).shot(0, (0, -8, 0, 13, 6, 15.6), 0.62, 0, "ground", kick=t).shot(b.w(4, -0.1), (0, -5.5, 0, 10.4, 4, 11.4), 0.6, 0, "ground", kick=c)
    b = B("She got smaller.", NINE)
    t = b.w(2)
    croc(b, "shut:mad")
    faces(b, ruby="shock", ollie="shock").at(ruby=(1.4, 1.2, 0), ollie=(-1.6, 1.6, -8)).do("ruby", "hold", 0, item="golf_putter", arm="down").do("ruby", "shrink", t, to=0.8).do("ruby", "hop", t, face="terror").do("ollie", "look", t, turn=-20, nod=-4).sfx("metal", t, 0.9)
    b.shot(0, (0, 1.4, 0, 6.2, 3, 6.4), 0.56, 0, punch=t)

    # 13 nine putts
    b = B("Nine putts later, my big sister was my little sister.", NINE, sizes=dict(ruby=0.8))
    croc(b, "shut")
    q = [0.06, 0.3, 0.54]
    faces(b, ruby="angry", ollie="shock").at(ruby=(1.3, 1.4, 0), ollie=(-1.5, 1.6, -8)).do("ruby", "hold", 0, item="golf_putter", arm="down", until=round(b.w(3), 3))
    for i, (tt, s, n) in enumerate(zip(q, (0.64, 0.5, 0.36), ("PUTT 3", "PUTT 6", "PUTT 9"))):
        b.do("ruby", "shrink", tt, to=s, dur=0.14).sign(n, (0, 0.6, 6.1), tt, q[i + 1] if i < 2 else b.w(3, 0.1), 0.75).sfx("metal", tt, 0.9)
        for j in range(3):
            b.prop("golf_ball", (-3.6 + 0.95 * (3 * i + j) - (0.1 if j % 2 else 0), 3.6 + 0.35 * ((i + j) % 2), 0.4), name="p%d%d" % (i, j), scale=1.1, show=round(tt, 3))
    b.do("ruby", "face", b.w(3), face="sad").do("ollie", "look", b.w(4), turn=-24, nod=20).do("ruby", "look", b.w(6), turn=24, nod=-20).do("ruby", "pose", b.w(7), pose="arms_crossed", face="angry", keep=True).do("ruby", "hop", b.w(8), face="angry").do("ollie", "face", b.w(7), face="grin")
    b.shot(0, (-0.1, 1.6, 0, 6.8, 3, 6.8), 0.55, 0, kick=q[2]).shot(b.w(4, -0.04), (0, 1.5, 0, 4.8, 2, 4.6), 0.55, 0, punch=b.w(7))

    # 14, 15 the sneeze
    b = B("Then the crocodile sneezed.", NINE, sizes=dict(ruby=0.36))
    t = b.w(3)
    snap(b, "open:sneeze", "half:sneeze", t, z_keys=[[0, 0], [t - 0.05, 1.4], [t + 0.1, 0], [b.end, 0]])
    faces(b, ruby="shock").at(ruby=(2.5, -2.0, 0)).do("ruby", "fly", t + 0.04, h=9, dur=0.45).do("ruby", "face", t, face="scream").do("ruby", "pose", t, pose="both_arms_up", face="scream", keep=True)
    b.sign("ACHOO!", (0, -3.2, 13.2), t, size=1.25, color=GREEN)
    for i in range(4):
        b.fx("dust", t + 0.03 * i, -2.5 + 1.7 * i, -5 + 1.2 * (i % 2), 1.2, 0.8)
    b.sfx("rise", 0.05, 0.9).sfx("whoosh", t, 1.0).sfx("punch", t, 1.0).shot(0, (0, -6, 0, 12.5, 8, 16.5), 0.62, 0, "ground", kick=t)
    b = B("She blew away, right down the hole.", NINE, sizes=dict(ruby=0.36), flying=dict(ruby=6))
    t = b.w(3)
    croc(b, "open")
    faces(b, ruby="scream").at(ruby=(4.6, 3.0, -15.5)).do("ruby", "pose", 0, pose="both_arms_up", face="scream", keep=True).do("ruby", "backwards", 0.02, dist=17.2, dur=round(b.w(6, 0.1), 3)).do("ruby", "fly", 0.02, h=10, dur=0.4).do("ruby", "fly", t, h=2.4, dur=round(b.w(6, 0.05) - t, 3)).do("ruby", "hide", b.w(6, 0.08))
    b.fx("dust", b.w(6, 0.08), 0, -12.8, 3.4).sfx("whoosh", 0.02, 1.0).sfx("whoosh", t, 0.9).sfx("ui_drop", b.w(6), 1.0).shot(0, (1.4, -7, 0, 12.8, 8, 16.5), 0.62, 0, "ground")

    # 16, 17
    b = B("Ruby!", NINE)
    croc(b, "wide")
    faces(b, ollie="scream").at(ollie=(0, 1.8, 0)).do("ollie", "pose", 0, pose="hands_on_head", face="scream", keep=True).do("ollie", "hop", 0.03, face="scream").sfx("ui_error", 0.02, 0.7).shot(0, "ollie", "close", -8, punch=0.04)
    b = B("I grabbed her putter.", NINE)
    t = b.w(1, 0.05)
    croc(b, "half:mad")
    faces(b, ollie="angry").at(ollie=(0, 1.4, 0)).prop("golf_putter", (1.5, 2.2, 0.35), name="putter", yaw=0, scale=0.9, hide=round(t, 3)).do("ollie", "hold", t, item="golf_putter").do("ollie", "hop", t, face="angry").fx("sparkle", t, 1.4, 2.4, 3.0).sfx("whoosh", t, 0.8).sfx("ding", t, 0.7)
    b.shot(0, (0, 1.4, 0, 5.4, 3, 5.6), 0.56, 0, "ground", kick=t)

    # 18 the tooth
    b = B("The crocodile laughed so hard, it dropped a tooth.", NINE)
    t, l = b.w(6), b.w(8, 0.02)
    croc(b, "half:laugh", "c1", hide=round(t, 3), z_keys=shake(0.05, t, 0.7)).bird("c2", "croc:open:notooth", at=[0, -16, 0], scale=1.3, show=round(t, 3))
    b.prop("croc_tooth", (0.8, -5, 6), name="tooth", scale=0.6, show=round(t, 3), path=[[0, 0.8, -6.6, 0, 8.2, 180, 0.42], [t, 0.8, -6.6, 0, 8.2, 180, 0.42], [l, 0.6, -1.6, 0, 0.6, 70, 0.55], [l + 0.12, 0.5, -0.6, 0, 1.8, 20, 0.6], [l + 0.24, 0.4, 0.2, 0, 0.02, 0, 0.6], [b.end + 0.1, 0.4, 0.2, 0, 0.02, 0, 0.6]])
    faces(b, ollie="angry").at(ollie=(-3.3, 0.8, -8)).do("ollie", "hold", 0, item="golf_putter", arm="down").do("ollie", "face", t, face="shock").do("ollie", "hop", l, face="shock")
    b.sign("HA HA HA", (0, -3.4, 13.4), b.w(2), t, 1.0).fx("dust", l, 0.6, -1.4, 0.3, 0.6).sfx("ui_pop", t, 1.0).sfx("metal", l, 1.0).sfx("wood_knock", l + 0.22, 0.7).shot(0, (0, -6, 0, 12.8, 8, 16), 0.62, 0, "ground").shot(b.w(5, 0.02), (-0.8, -2, 0, 9.4, 6, 11.4), 0.6, 0, "ground", kick=l)

    # 19 two clunks
    b = B("I putted. Clunk. Again. Clunk.", NINE)
    c1, a2, c2 = b.w(2), b.w(3), b.w(4)
    croc(b, "shut:mad:notooth")
    faces(b, ollie="angry").at(ollie=(1.7, 1.4, 60)).do("ollie", "golf_swing", 0.12, putt=True, until=round(b.end, 3)).do("ollie", "shrink", c1, to=0.54).do("ollie", "face", c1, face="shock").do("ollie", "face", a2, face="angry").do("ollie", "shrink", c2, to=0.38).do("ollie", "face", c2, face="scream")
    b.ball((0, 0.12, (0, 1.6, 0), (0, 1.6, 0), 0), (0.12, c1, (0, 1.6, 0), (0, -6.2, 0.5), 0), (c1, a2, (0, -6.2, 0.9), (0, 1.8, 0.0), 3.4), (a2, c2, (0, 1.8, 0), (0, -6.2, 0.5), 0), (c2, c2 + 0.4, (0, -6.2, 0.9), (-4, 4, 6), 3), scale=2.0)
    b.sign("CLUNK", (0, -3.5, 9.2), c1, a2, 0.9, RED).sign("CLUNK", (0, -3.5, 9.2), c2, size=1.15, color=RED).fx("impact", c1, 0, -5.8, 1.6).fx("impact", c2, 0, -5.8, 1.6).sfx("metal_heavy", c1, 1.0).sfx("metal_heavy", c2, 1.0)
    b.shot(0, (0.4, -3, 0, 9.8, 6, 10.4), 0.6, 0, "ground", kick=c1).shot(a2 - 0.03, (0.6, 0.6, 0, 5.8, 4, 6.6), 0.54, 0, "ground", kick=c2)

    # 20, 21 smaller than the ball
    b = B("Soon I was smaller than the ball.", NINE, sizes=dict(ollie=0.36))
    t = b.w(3)
    croc(b, "shut:notooth")
    faces(b, ollie="shock").at(ollie=(-1.6, 1.8, -10)).do("ollie", "shrink", t, to=0.24).do("ollie", "face", t, face="terror").do("ollie", "look", b.w(5), turn=30, nod=-14)
    b.prop("golf_ball", (1.0, 1.4, 0.85), name="ball", scale=2.4, path=[[0, 5.0, 1.4, 0, 0.87, 0, 2.4], [b.w(5), 0.7, 1.5, 0, 0.87, 250, 2.4], [b.end + 0.1, 0.5, 1.5, 0, 0.87, 262, 2.4]]).sfx("metal", t, 0.8).sfx("wood_knock", b.w(6), 0.8).shot(0, (-0.3, 1.6, 0, 4.4, 2, 4.0), 0.5, 0).shot(b.w(5, -0.02), (-0.5, 1.6, 0, 4.4, 2, 3.4), 0.46, 0, punch=b.w(6))
    b = B("And that's when I realized.", NINE, sizes=dict(ollie=0.24))
    t = b.w(4)
    croc(b, "shut:notooth")
    faces(b, ollie="sus").at(ollie=(-0.7, 1.8, 0)).prop("golf_ball", (0.7, 1.4, 0.87), name="ball", scale=2.4).do("ollie", "pose", 0.05, pose="think", face="sus", keep=True).do("ollie", "pose", t, pose=FINGER, face="joy", keep=True).do("ollie", "hop", t, face="joy").fx("sparkle", t, -1.5, 1.6, 2.2).sfx("ding", t, 1.0)
    b.shot(0, "ollie", 0.62, 14).shot(t - 0.04, (-0.2, 1.8, 0, 3.0, 2, 3.2), 0.55, 0, "ground", punch=t)

    # 22, 23 only balls
    b = B("The crocodile only looks for balls.", NINE)
    t = b.w(5)
    croc(b, "open:notooth", "c1", hide=round(t, 3)).bird("c2", "croc:shut:mad:notooth", at=[0, -16, 0], scale=1.3, show=round(t, 3))
    b.ball((0, t, (-5.5, 1.6, 0), (0, -5.8, 0), 0), (t, b.end + 0.1, (0, -5.8, 0.6), (4.5, 3, 5), 2.2), scale=2.4).sign("BALL!", (0, -3.6, 9.4), t, size=1.0, color=RED).fx("impact", t, 0, -5.8, 1.6).sfx("ui_question", b.w(3), 0.8).sfx("metal_heavy", t, 1.0).sfx("thud", t, 0.9)
    b.at(ollie=(-9, 3, 0)).do("ollie", "hide", 0).shot(0, (0, -7, 0, 12.6, 6, 15.6), 0.62, 0, "ground", kick=t).shot(b.w(3), (0, -7, 0, 10.6, 4, 12.8), 0.62, 22, kick=t)
    b = B("It never looks for me.", NINE, sizes=dict(ollie=0.26))
    croc(b, "half:notooth")
    faces(b, ollie="grin").at(ollie=(0, -1.0, 0)).do("ollie", "pose", 0.03, pose="both_arms_up", face="grin", keep=True).do("ollie", "hop", 0.1, face="grin").do("ollie", "pose", b.w(3), pose="hips", face="smug", keep=True).sfx("ui_question", 0.05, 0.6).sfx("ding", b.w(4), 0.8)
    b.shot(0, (0, -4, 0, 8.6, 6, 10.6), 0.6, 0, "ground").shot(b.w(3, -0.03), "ollie", 0.5, 12)

    # 24 into the tooth
    b = B("So I climbed inside the tooth, and I walked.", NINE, sizes=dict(ollie=0.26))
    c, w = b.w(5), b.w(7)
    croc(b, "open:notooth")
    faces(b, ollie="smug").at(ollie=(-1.7, 1.4, -60)).do("ollie", "face", 0, face="smug").do("ollie", "jump", b.w(2), dx=1.7, dy=0.0, height=1.5, face="grin").do("ollie", "turn", b.w(4), yaw=20).do("ollie", "walk", w, to=[0.0, 3.4])
    b.prop("croc_tooth", (0, 1.4, 0), name="tooth", scale=1.12, wear="ollie", z=0.85, waddle=True, path=[[0, 0, 0.9, 0, 0.0, 0, 0.29], [b.w(2, -0.1), 0, 0.9, 0, 0.0, 0, 0.29], [b.w(2, 0.12), 0, 0.9, 0, 2.6, -24, 0.29], [c - 0.12, 0, 1.4, 0, 2.6, 0, 0.29], [c, 0, 1.4, 0, 0.24, 0, 0.29]], **{"from": round(c, 3)})
    b.sfx("whoosh", b.w(2), 0.7).sfx("plate", c, 1.0).sfx("step_wood", w, 0.6).sfx("step_wood", w + 0.2, 0.6).shot(0, (-0.3, 1.4, 0, 4.2, 2, 3.8), 0.5, 0, amount=0.12)

    # 25 the tongue
    b = B("Over the giant tongue.", MOUTH, sizes=BIG)
    faces(b, ollie="smug").at(ollie=(0.4, -13, 0)).do("ollie", "walk", 0, to=[0.2, -4], stop=False)
    b.prop("croc_tooth", (0.4, -13, 0), name="tooth", scale=1.12, wear="ollie", z=0.85, waddle=True).prop("mouth_teeth", (0, -27.5, 11.0), name="teeth").sfx("step_carpet", 0.1, 0.8).sfx("step_carpet", 0.35, 0.8).sfx("step_carpet", 0.6, 0.8).sfx("step_carpet", 0.85, 0.8)
    b.shot(0, (0, -12, 0, 15, 14, 14.5), 0.58, 0, "ground").shot(b.w(2, 0.05), (0.3, -8, 0, 8.6, 4, 9.2), 0.56, 10, "ground", amount=0.12)

    # 26 tickling
    b = B('"Who\'s tickling me?" said the crocodile.', NINE)
    t = b.w(1)
    croc(b, "open:notooth", "c1", hide=round(t, 3)).bird("c2", "croc:half:tickle:notooth", at=[0, -16, 0], scale=1.3, show=round(t, 3), z_keys=shake(t, b.end, 0.55))
    b.at(ollie=(-9, 3, 0)).do("ollie", "hide", 0).sign("HEE HEE", (0, -3.4, 13.2), t, b.w(3), size=1.1, color=PINK).sfx("boing", t, 0.8).sfx("boing", b.w(4), 0.7).shot(0, (0, -7, 0, 12.6, 6, 15.6), 0.62, 0, "ground", kick=t).shot(b.w(3), (0, -8, 3, 9.6, 6, 11.4), 0.6, -24)

    # 27, 28 the jump
    b = B("Too late.", MOUTH, sizes=BIG)
    b.at(ollie=(0, 9.6, 0)).do("ollie", "face", 0, face="smug").do("ollie", "pose", 0.02, pose="both_arms_up", face="smug", keep=True).prop("croc_tooth", (0, 9.6, 0.5), name="tooth", scale=1.12, path=[[0, 0, 9.4, 0, 3.0, 0, 1.12], [0.16, 0.8, 8.4, 0, 8.4, -40, 1.12], [0.42, 3.0, 5.0, 0, 10.5, -150, 1.12], [b.end + 0.1, 3.6, 4.0, 0, 9.0, -190, 1.12]]).prop("mouth_teeth", (0, -27.5, 8.0), name="teeth").sfx("whoosh", 0.02, 1.0)
    b.shot(0, (0.4, 9, 0, 7.6, 4, 9.4), 0.56, 0, "ground", kick=0.04)
    b = B("I jumped down the hole.", MOUTH, sizes=BIG)
    t = b.w(1)
    b.at(ollie=(0, 11.6, 0)).do("ollie", "face", 0, face="grin").do("ollie", "jump", t, dx=0, dy=8.4, height=4.6).do("ollie", "face", t + 0.15, face="scream").do("ollie", "hide", b.w(4, 0.06)).prop("mouth_teeth", (0, -27.5, 8.0), name="teeth").fx("sparkle", b.w(4, 0.06), 0, 20, 1.5).sfx("boing", t, 1.0).sfx("ui_drop", b.w(4), 1.0)
    b.shot(0, (0, 16, 0, 9.5, 8, 8), 0.5, 24, "high")

    # 29-31 Tiny Town
    b = B("But the bottom wasn't dark.", TOWN, sizes=BIG)
    t = b.w(4, -0.12)
    b.at(ollie=(0, -2.4, 0)).do("ollie", "face", 0, face="scream").do("ollie", "drop", t, height=26, time=round(t, 3)).fx("dust", t, 0, -2.4, 0.3, 0.7).sfx("whoosh", 0.05, 1.0).shot(0, (0, -2.4, 0, 11, 6, 15), 0.6, 0, "ground", kick=t)
    b = B("It had lights.", TOWN, sizes=BIG)
    faces(b, ollie="shock").at(ollie=(3.4, -3.0, 0)).do("ollie", "look", 0.02, turn=10, nod=-26).fx("sparkle", b.w(2), 5.8, -6.6, 9.4).sfx("sparkle", b.w(2), 0.9).shot(0, (4.6, -5, 0, 7.4, 4, 11.4), 0.6, 0, "ground", amount=0.1)
    b = B("It had streets.", TOWN, sizes=BIG)
    b.at(ollie=(0, 2.4, 0), teacher=(-9, -1.6, -90), baker=(9.5, -2.8, 90), kit=(-3, -3.6, -90), max=(5, 0.4, 90))
    for n, x in (("teacher", 1), ("baker", -1), ("kit", 1), ("max", -1)):
        b.do(n, "walk", 0, to=[b.d["place"][n][0] + 9 * x, b.d["place"][n][1]], stop=False).do(n, "face", 0, face="happy")
    b.do("ollie", "hide", 0).sfx("ui_maximize", 0.03, 0.8).shot(0, (0, -8, 0, 26, 12, 22), 0.6, 0, "high", punch=b.w(2))

    # 32-34 Ruby
    b = B("And there was Ruby, waving.", TOWN, sizes=BIG)
    faces(b, ruby="joy", ollie="joy").at(ruby=(-3.0, -2.4, -6), ollie=(3.2, 0.6, 40)).do("ruby", "wave", 0.05, face="joy").do("ruby", "wave", b.w(3), face="joy").do("ollie", "pose", b.w(4), pose={"rarm.swing": 150, "rarm.raise": 16}, face="joy", keep=True)
    b.fx("sparkle", b.w(3), -3, -1.6, 6).sfx("ui_confirm", b.w(3), 0.9).shot(0, (0, -1, 0, 9.6, 4, 7.6), 0.55, 0).shot(b.w(3, -0.02), "ruby", 0.62, 6, punch=b.w(4))
    b = B('"Don\'t wave back," she whispered.', TOWN, sizes=BIG)
    faces(b, ruby="terror", ollie="happy").at(ruby=(-2.0, 0.4, -14), ollie=(2.2, 0.6, 14)).do("ollie", "wave", 0).do("ruby", "pose", 0.05, pose=SHH, face="terror", keep=True).do("ollie", "pose", b.w(2), pose="rest", face="worried", keep=True).do("ollie", "face", b.w(2), face="worried").do("ruby", "look", b.w(4), turn=40, nod=0)
    b.sfx("ui_error", 0.05, 0.6).shot(0, (0.1, 0.6, 0, 6.6, 3, 6.8), 0.56, 0).shot(b.w(3), "ruby", "close", -8)
    b = B('"He\'ll see you."', TOWN, sizes=BIG)
    faces(b, ruby="scream", ollie="shock").at(ruby=(-1.7, 0.4, -10), ollie=(2.0, 0.6, 10)).do("ruby", "point", 0.02, xy=[-14, 2], face="scream").do("ollie", "look", 0.1, turn=30, nod=0).sfx("thud", 0.1, 0.9).shot(0, (0.1, 0.6, 0, 6.8, 3, 6.6), 0.56, 0, kick=0.1)

    # 35-37 the King
    b = B("Then a giant golden crown came round the corner.", TOWN, sizes=dict(BIG, king_putt=KING))
    t = b.w(5)
    faces(b, king_putt="evil").at(king_putt=(-16.6, -21.0, -90)).do("king_putt", "walk", 0.05, to=[-20.4, -20.4]).do("king_putt", "walk", t, to=[-20.0, -8.0])
    for i in range(6):
        b.sfx("thud", 0.1 + 0.36 * i, 0.5 + 0.08 * i)
    b.fx("sparkle", b.w(4), -20, -17, 12).sfx("sparkle", b.w(4), 0.8).shot(0, (-18.6, -17, 0, 13, 8, 14), 0.6, 0, "ground").shot(b.w(5, -0.02), "king_putt", 0.55, 8, "ground", follow=True)
    b = B('"Welcome to my town," said King Putt.', TOWN, sizes=dict(BIG, king_putt=KING))
    faces(b, king_putt="smug").at(king_putt=(-1.0, -4.6, 0), ollie=(3.7, -2.8, 24), ruby=(-5.7, -2.8, -24)).do("king_putt", "pose", 0.05, pose=OPEN_ARMS, face="smug", keep=True).do("king_putt", "nod", b.w(3))
    faces(b, ollie="terror", ruby="terror").do("ollie", "look", 0.1, turn=30, nod=-18).do("ruby", "look", 0.1, turn=-30, nod=-18).sfx("ui_confirm", 0.05, 0.8).sfx("sparkle", b.w(5), 0.8).shot(0, (-1.0, -3, 0, 14.4, 6, 12.4), 0.6, 0, "ground", punch=b.w(3)).shot(b.w(4), "king_putt", 0.58, -10, "ground")
    b = B('"Nobody leaves."', TOWN, sizes=dict(BIG, king_putt=KING))
    faces(b, king_putt="smug").at(king_putt=(0, -2.0, 0)).do("king_putt", "look", b.w(1), turn=0, nod=10).do("king_putt", "face", b.w(1), face="evil").sfx("thud", b.w(1), 1.0).sfx("metal_heavy", b.w(1), 0.8).shot(0, "king_putt", 0.95, 0, "ground", kick=b.w(1))

    # 38
    b = B("Follow for Episode 2.", TOWN, sizes=dict(BIG, king_putt=KING))
    faces(b, king_putt="evil", ollie="scream", ruby="scream").at(king_putt=(0, -8.0, 0), ollie=(2.4, -4.4, 0), ruby=(-2.4, -4.4, 0)).do("ollie", "run", 0.02, to=[2.2, 3.0]).do("ruby", "run", 0.08, to=[-2.2, 3.0]).do("king_putt", "pose", 0.05, pose="both_arms_up", face="evil", keep=True)
    b.sign("FOLLOW!", (0, -4.0, 12.6), 0.0, b.w(2), 0.95).sign("EPISODE 2", (0, -4.0, 12.6), b.w(2), size=0.95).sfx("whoosh", 0.03, 0.9).sfx("ui_confirm", b.w(2), 0.9).shot(0, (0, -4, 0, 11.4, 6, 15), 0.62, 0, "ground", amount=0.2)

for bt in plan_writer.beats:                              # a box must fit the tall frame's width too
    fr = {"prop:" + f["name"]: f["size"] for f in bt.get("frames", [])}
    for sh in bt["shots"]:
        if sh["on"] in fr and not isinstance(sh["size"], str):
            w, _d, h = fr[sh["on"]]
            sh["size"] = round(min(sh["size"], 0.56 * h / w), 3)

save(CAST, ["buddy", "jo"], sizes=dict(ollie=0.72))
