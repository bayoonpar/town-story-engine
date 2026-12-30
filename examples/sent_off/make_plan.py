"""Writes plan.json for "Sent Off", episode 1 of the football series:
    python examples/sent_off/make_plan.py bounce/clips/sent_off
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import plan_writer  # noqa: E402
from plan_writer import B, open_clip, save  # noqa: E402

open_clip(sys.argv[1])
PITCH, EMPTY, GARDEN, LOST, WHITE = "foot_pitch", "foot_empty", "foot_garden", "foot_lost", "foot_white"
RED, GOLD = "#ff1f2e", "#facc15"
CAST = dict(benny="benny", bennys="benny_scarf", nan="nan", nanref="nan_ref", ref="referee", refbare="referee_bare", pe="pe_teacher", postman="fogg",
            old="old_player", danny="danny", tansy="tansy", sid="sid", gwen="gwen", helper1="helper1", helper2="helper2", mia="mia", lily="lily", kai="kai", milo="milo")
CARD_UP = {"rarm.swing": 166, "rarm.raise": -4, "head.nod": -4}
POCKET = {"rarm.swing": 78, "rarm.twist": 62, "head.nod": 8}
OPEN_ARMS = {"arms.swing": [84, 84], "arms.raise": [34, 34]}
FINGER = {"rarm.swing": 168, "rarm.raise": 6, "head.tilt": 8, "larm.swing": 0, "larm.twist": 0, "larm.raise": 6}
TO_MOUTH = {"rarm.swing": 88, "rarm.twist": 36, "rarm.raise": -6, "head.nod": 2}
HOLD_SCARF = {"rarm.swing": 74, "rarm.twist": 58, "head.tilt": 9, "head.nod": 6}
SWAY = ({"arms.swing": [160, 160], "arms.raise": [-52, 12], "torso.roll": 9}, {"arms.swing": [160, 160], "arms.raise": [12, -52], "torso.roll": -9})


def faces(b, **who):
    for n, f in who.items():
        b.do(n, "face", 0, face=f)
    return b


def card(b, who, t, face=None, item="red_card", loud=0.55, until=None):
    """who whips a card out of the pocket and holds it up."""
    kw = {} if until is None else {"until": round(until, 3)}
    b.do(who, "hold", t, item=item, arm="down", **kw).do(who, "pose", max(0, t - 0.04), pose=CARD_UP, keep=True, **({"face": face} if face else {}))
    b.sfx("whoosh", max(0, t - 0.05), 0.6)
    return b.sfx("ref_whistle", t, loud) if loud else b


def gone(b, who, t, x, y, s=1.0, z=0.0):
    """who (or a creature id: hide it yourself) vanishes in a red puff."""
    if who:
        b.do(who, "hide", t)
    b.prop("red_puff", (x, y, z), name="puff", show=round(t, 3), hide=round(t + 0.62, 3),
           path=[[round(t + a, 3), x, y, 0, z + h, 0, k * s] for a, h, k in ((0, 0, 0.45), (0.08, 0, 1.08), (0.2, 0.1, 1.0), (0.42, 0.7, 0.85), (0.62, 1.6, 0.12))])
    return b.fx("sparkle", t, x, y + 1.5, z + 3 * s).sfx("punch_light", t, 0.8).sfx("ui_pop", t + 0.02, 0.9)


def fball(b, *legs, show=0.0, hide=None, scale=1.0, spin=700):
    """The football: legs (t0, t1, (x, y, z), (x, y, z), arc height); z = height of its underside."""
    path = []
    for (a, e, p, q, h) in legs:
        n = max(2, int((e - a) * 24))
        for i in range(n + 1):
            u = i / n
            t = a + (e - a) * u
            if path and t <= path[-1][0]:
                continue
            path.append([round(t, 3)] + [round(p[k] + (q[k] - p[k]) * u, 3) for k in (0, 1)] + [0, round(p[2] + (q[2] - p[2]) * u + 4 * h * u * (1 - u) + 0.72 * scale, 3),
                         round(-spin * t % 360, 1) if p != q else 20.0])
    kw = {} if hide is None else {"hide": round(hide, 3)}
    return b.prop("football", legs[0][2], name="ball", path=path, show=round(show, 3), scale=scale, **kw)


def fans(b, x, y, lib="fans", phase=0.0, yaw=0):
    """A block of fans jumping in time."""
    n = int(b.end / 0.22) + 2
    return b.prop(lib, (x, y, 0), name="fans", path=[[round(i * 0.22, 3), x, y, yaw, 0.75 if (i + phase) % 2 else 0.0] for i in range(n)])


def sway(b, who, t0=0.0, step=0.42, face="joy"):
    t, i = t0, 0
    while t < b.end - 0.15:
        b.do(who, "pose", t, pose=SWAY[i % 2], face=face, keep=True)
        t, i = t + step, i + 1
    return b


# ------------------------------------------------------------------ the opening
b = B("I just got a red card. On purpose.", PITCH)
faces(b, bennys="shock", ref="happy").at(bennys=(-1.4, 0.8, 0), ref=(2.9, -0.9, 0)).do("bennys", "hop", 0.2, face="grin").do("bennys", "pose", 0.24, pose="both_arms_up", face="grin", keep=True)
card(b, "ref", 0.03, loud=0.5)
b.prop("giant_red_card", (0.2, -3.6, 0), name="card", path=[[0, 1.6, -3.6, 24, 7.5, 30], [0.2, 0.2, -3.6, 0, 0, 0], [0.27, 0.2, -3.6, 0, 0.7, -5], [0.36, 0.2, -3.6, 0, 0, 0], [b.end + 0.1, 0.2, -3.6, 0, 0, 0]])
b.fx("dust", 0.2, 0.4, -4.5, 0.3).sfx("whoosh", 0.0, 1.0).sfx("thud", 0.2, 1.0).sfx("metal_heavy", 0.2, 0.8)
b.do("bennys", "pose", b.w(6, -0.02), pose="arms_crossed", face="grin", keep=True).fx("sparkle", b.w(7), 0.0, 1.8, 4.6).sfx("ding", b.w(7), 0.8)
b.shot(0, (0.5, -1, 0, 8.8, 3, 9.0), 0.62, 0, "ground", kick=0.2, amount=0.08).shot(b.w(6, -0.04), "bennys", 0.78, -8, punch=b.w(7))

# ------------------------------------------------------------------ the rule
b = B("In this town, if you get a red card, you vanish. Forever.", PITCH)
t, c = b.w(10), b.w(7)
faces(b, ref="happy", sid="angry", danny="neutral").at(ref=(2.3, -0.4, 0), sid=(-2.0, 0.2, -16), danny=(-5.6, -7.0, -20), gwen=(5.4, -8.0, 20))
b.do("sid", "pose", 0.05, pose=OPEN_ARMS, face="angry", keep=True).do("ref", "pose", b.w(3), pose=POCKET, face="happy", keep=True).do("sid", "face", c, face="shock").do("sid", "pose", c + 0.06, pose="hands_on_head", face="terror", keep=True)
card(b, "ref", c, "happy")
gone(b, "sid", t, -2.0, 0.2).do("danny", "shock", t + 0.05).do("gwen", "shock", t + 0.08)
fball(b, (0, b.end + 0.1, (-0.3, 1.5, 0), (-0.3, 1.5, 0), 0)).sign("FOREVER", (0.0, -2.5, 8.0), b.w(11), size=0.8, color=RED).sfx("thud", b.w(11), 1.0)
b.shot(0, (0.1, 0, 0, 7.8, 3, 7.2), 0.56, 0).shot(c - 0.08, (0.1, 0, 0, 7.6, 3, 7.6), 0.6, 0, "ground", kick=t)

b = B("My PE teacher argued with the referee. Gone.", PITCH)
t = b.w(7)
faces(b, pe="furious", ref="happy").at(pe=(2.0, 0.4, 34), ref=(-2.1, -0.1, -24)).do("pe", "pose", 0.02, pose=OPEN_ARMS, face="furious", keep=True).do("pe", "hop", 0.35, face="furious").do("pe", "point", b.w(3), xy=[-2, 3], face="furious").do("pe", "hop", b.w(4), face="furious")
b.do("ref", "pose", b.w(4), pose=POCKET, face="happy", keep=True).do("pe", "face", b.w(6), face="shock")
card(b, "ref", b.w(6), "happy")
gone(b, "pe", t, 2.0, 0.4)
b.sign("OFFSIDE?!", (1.4, -1.6, 7.0), 0.1, b.w(5), 0.55, "#ff7a1a").shot(0, (0, 0, 0, 7.6, 3, 7.0), 0.56, -6).shot(b.w(5), (0, 0, 0, 7.0, 3, 6.8), 0.6, 8, "ground", kick=t)

b = B("The postman dived in his own garden. Gone.", GARDEN)
d, t = b.w(2, 0.14), b.w(7)
faces(b, postman="pain", ref="happy").at(postman=(8.6, -2.6, 70), ref=(6.4, -9.3, 0)).do("postman", "run", 0, to=[6.2, -2.0]).do("postman", "fall", d, face="pain")
b.do("ref", "show", b.w(4)).do("ref", "hop", b.w(4, 0.02), face="happy")
card(b, "ref", b.w(6), "happy")
gone(b, "postman", t, 3.4, -1.4, 0.95).fx("dust", d, 3.6, -1.5, 0.2).sfx("boing", b.w(4), 0.7)
fball(b, (0, b.end + 0.1, (0.2, -1.0, 0), (0.2, -1.0, 0), 0))
b.shot(0, (5.0, -2.5, 0, 9.0, 4, 7.6), 0.56, 0, "ground", kick=d).shot(b.w(4, -0.04), (5.0, -4.5, 0, 8.2, 5, 8.2), 0.6, 0, kick=t)

b = B("Even the cat got one.", PITCH)
t = b.w(4)
faces(b, ref="happy").at(ref=(1.9, 0.2, 0)).do("ref", "look", 0, turn=24, nod=14).do("ref", "pose", 0.02, pose={"torso.pitch": 20, "rarm.swing": 78, "rarm.twist": 62, "head.nod": 14}, face="happy", keep=True)
b.bird("cat", "cat:mad", at=[-1.7, 1.4, -14], scale=0.95, hide=round(t, 3))
b.do("ref", "hold", b.w(2), item="red_card", arm="down").do("ref", "pose", b.w(2, -0.04), pose=dict(CARD_UP, **{"torso.pitch": 16, "head.nod": 16}), face="happy", keep=True).sfx("ref_whistle", b.w(2), 0.5)
gone(b, None, t, -1.7, 1.2, 0.7)
b.shot(0, (0.2, 0.6, 0, 7.0, 3, 6.8), 0.56, 0, kick=t)

# ------------------------------------------------------------------ Benny
b = B("I'm Benny, the substitute.", PITCH)
faces(b, benny="happy").at(benny=(18, -21.0, 0), old=(22.6, -21.8, 14)).do("benny", "wave", 0.02, face="joy").do("old", "face", 0, face="sleep").do("benny", "hop", b.w(3), face="grin")
b.sfx("ui_pop", 0.03, 0.8).shot(0, "benny", 0.72, 0, punch=0.08).shot(b.w(2), (18, -22, 0, 9.4, 3, 8.4), 0.54, 0)
b = B("Three years on the bench, and I've never touched the ball.", PITCH)
n = b.w(7)
faces(b, benny="sad", kai="sleep").at(benny=(18, -21.9, 0), kai=(22.4, -21.9, 0)).do("benny", "sit", 0.0, on="bench2", face="sad").prop("cobweb", (18.9, -23.1, 3.6), name="web")
b.sign("3 YEARS", (18, -22.0, 9.6), b.w(0), b.w(5), 0.8, GOLD).do("benny", "face", n, face="love").do("benny", "look", n, turn=-34, nod=10).do("benny", "look", b.w(9), turn=34, nod=10).do("benny", "face", b.w(10, 0.05), face="sad")
k = b.w(10)
fball(b, (n - 0.1, b.end + 0.1, (21.6, -19.4, 0), (15.0, -19.4, 0), 0), show=n - 0.1, spin=420).sfx("whoosh", n, 0.4).sfx("ui_error", k + 0.05, 0.6)
b.shot(0, (18, -22.5, 0, 8.6, 3, 8.8), 0.58, 0, amount=0.15).shot(b.w(5), (18, -21.5, 0, 7.6, 4, 6.6), 0.54, 0, "ground", punch=n)

b = B("And the match has never finished.", PITCH)
faces(b, old="dizzy", gwen="sleep", danny="dizzy", tansy="pain").at(old=(0.2, 0.6, 0), gwen=(-3.6, -2.0, 0), danny=(3.6, -1.6, 10), tansy=(6.8, -7, 10))
b.do("old", "pose", 0.02, pose={"torso.pitch": 30, "arms.swing": [30, 30], "head.nod": -14}, face="dizzy", keep=True).do("gwen", "sit", 0, on="floor", face="sleep").do("danny", "pose", 0.05, pose={"torso.pitch": 24, "arms.swing": [38, 38], "head.nod": 14}, face="dizzy", keep=True)
b.do("tansy", "walk", 0, to=[3, -6.5]).do("old", "face", b.w(4), face="pain").do("danny", "face", b.w(4), face="cry")
fball(b, (0, b.end + 0.1, (1.9, 2.0, 0), (1.9, 2.0, 0), 0)).shot(0, (0, -0.6, 0, 9.4, 4, 7.4), 0.5, 0).sfx("ui_error", b.w(5), 0.5)
b = B("Look at the clock.", PITCH)
b.at(benny=(12, -10, 0)).do("benny", "hide", 0).shot(0, (0, -29, 14.6, 21, 2, 10.4), 0.3, 0, punch=b.w(3), amount=0.4).fx("sparkle", b.w(3), 8.0, -27.4, 22.5).sfx("ui_glitch", b.w(3), 0.8).sfx("wood_knock", 0.08, 0.7)

# ------------------------------------------------------------------ Nan
NX, NY = -17.0, -19.0
b = B("Then on Saturday, my nan came to watch.", PITCH)
c = b.w(5)
faces(b, nan="happy", mia="happy", kai="grin").at(nan=(NX - 3.4, NY - 4.6, -36), mia=(NX + 8.4, NY - 0.8, 10), kai=(NX + 4.4, NY - 0.8, 6)).do("nan", "walk", 0, to=[NX, NY]).do("nan", "turn", c + 0.1, yaw=0).do("nan", "pose", b.w(7), pose="both_arms_up", face="joy", keep=True).do("mia", "wave", c).do("nan", "hop", b.w(7), face="joy")
b.sign("SATURDAY", (NX, NY - 2.6, 8.6), b.w(2), c, 0.7, "#38bdf8").fx("sparkle", b.w(7), NX, NY + 1, 6).sfx("ui_confirm", b.w(4), 0.7).shot(0, (NX - 0.4, NY - 1.5, 0, 8.0, 3, 7.4), 0.56, 0).shot(c, (NX, NY, 0, 6.4, 3, 6.6), 0.6, 8, "ground", punch=b.w(7))
b = B("My nan is the loudest nan in town.", PITCH)
s = b.w(4)
faces(b, nan="happy", mia="happy", kai="happy").at(nan=(NX, NY, 0), mia=(NX - 3.0, NY - 0.9, 0), kai=(NX + 3.0, NY - 0.9, 0)).do("nan", "pose", s - 0.05, pose={"arms.swing": [150, 150], "arms.raise": [-24, -24], "torso.pitch": 10, "head.nod": -8}, face="scream", keep=True)
for q, x in (("mia", -1), ("kai", 1)):
    b.do(q, "pose", s + 0.04, pose="hands_on_head", face="scream", keep=True).do(q, "backwards", s + 0.05, dist=3.0, dur=0.6)
for i in range(4):
    a = s + 0.2 * i
    b.prop("shout_ring", (NX, NY + 1.0, 4.3), name="ring", show=round(a, 3), hide=round(min(b.end, a + 0.45), 3), path=[[round(a, 3), NX, NY + 1.0, 0, 4.3, 0, 0.5], [round(a + 0.45, 3), NX, NY + 1.6, 0, 4.5, 0, 4.4]])
b.sign("GO BENNYYY!", (NX, NY - 2.2, 9.0), s, size=0.72, color=GOLD).sfx("punch", s, 0.9).sfx("whoosh", s, 1.0).sfx("rise", s - 0.2, 0.5).shot(0, "nan", 0.72, 10).shot(s - 0.06, (NX, NY - 0.5, 0, 8.4, 3, 8.4), 0.58, 0, "ground", kick=s)
b = B('"Are you blind, ref?" she shouted.', PITCH)
r = b.w(3)
faces(b, nan="furious", ref="happy").at(nan=(NX, NY, -8), ref=(-2.0, -11.0, 0)).do("nan", "point", 0.03, xy=[NX + 5, NY + 9], face="furious").do("nan", "hop", b.w(2), face="scream").do("ref", "face", r, face="sus").do("ref", "look", r + 0.12, turn=34, nod=0)
b.sfx("whoosh", 0.02, 0.8).sfx("ui_question", r, 0.7).shot(0, "nan", 0.86, 6, punch=b.w(2)).shot(r - 0.03, "ref", 0.72, 0, "ground")
b = B("The whole stadium went quiet.", PITCH)
q = b.w(3)
faces(b, nan="angry", mia="shock", kai="shock", ref="blank").at(nan=(NX, NY, 0), mia=(NX - 3.2, NY - 1.0, 0), kai=(NX + 3.2, NY - 1.0, 0), ref=(-2.0, -11.0, 0)).do("mia", "look", 0.08, turn=-42, nod=0).do("kai", "look", 0.12, turn=42, nod=0).do("nan", "pose", 0.05, pose="hips", face="angry", keep=True)
b.do("ref", "look", 0, turn=0, nod=14).do("ref", "look", q + 0.15, turn=0, nod=-2).do("ref", "face", q + 0.3, face="happy").sfx("ui_scratch", 0.03, 0.7).shot(0, (NX, NY - 0.6, 0, 8.6, 3, 7.4), 0.54, 0, amount=0.12).shot(q - 0.03, "ref", 0.95, 0, amount=0.35)
b = B("The referee walked over.", PITCH)
faces(b, ref="happy").at(ref=(-5.0, -17.0, 0)).do("ref", "walk", 0, to=[-5.6, -8.0], stop=False)
for i in range(4):
    b.sfx("thud", 0.06 + 0.27 * i, 0.7)
b.shot(0, "ref", 0.6, 6, "ground", follow=True)
b = B("He reached into his pocket.", PITCH, not_shown={"pocket": "his hand goes into his chest pocket, close up"})
faces(b, ref="happy", nan="angry").at(ref=(NX + 3.6, NY + 1.0, 16), nan=(NX - 1.4, NY, -22)).do("nan", "pose", 0, pose="hips", face="angry", keep=True).do("ref", "pose", b.w(1), pose=POCKET, face="happy", keep=True).do("ref", "face", b.w(4), face="evil").do("nan", "face", b.w(4), face="worried").sfx("cloth", b.w(1, 0.1), 1.0).sfx("rise", b.w(1), 0.7)
b.shot(0, (NX + 1.1, NY, 0, 8.0, 3, 7.0), 0.56, 0).shot(b.w(3), "ref", 1.0, -6, amount=0.4)
b = B("I ran. Too late. Red.", PITCH)
z, c = b.w(2), b.w(4)
faces(b, benny="scream", ref="evil", nan="shock").at(benny=(9.0, -19.0, 36), ref=(NX + 3.6, NY + 1.0, 16), nan=(NX - 1.4, NY, -22)).do("benny", "run", 0, to=[-1.5, -4.0], stop=False).do("benny", "face", 0, face="scream")
card(b, "ref", c - 0.05, "evil", loud=0.8)
b.do("nan", "pose", c, pose="hands_on_face", face="terror", keep=True).shot(0, "benny", 0.6, 20, "ground", follow=True).shot(z + 0.12, (NX + 1.1, NY, 0, 8.0, 3, 8.4), 0.6, 0, "ground", kick=c)
b = B("All that was left was her scarf.", PITCH)
g, SX = 0.05, NX - 1.4
faces(b, ref="evil", nan="terror", benny="shock").at(ref=(NX + 3.6, NY + 1.0, 16), nan=(SX, NY, -22), benny=(SX + 0.2, NY - 2.8, 0)).do("nan", "pose", 0, pose="hands_on_face", face="terror", keep=True).do("ref", "hold", 0, item="red_card", arm="down").do("ref", "pose", 0, pose=CARD_UP, face="evil", keep=True)
gone(b, "nan", g, SX, NY)
l = b.w(4)
b.do("benny", "show", b.w(3, 0.02)).do("benny", "face", b.w(3, 0.03), face="teary").do("benny", "look", l, turn=0, nod=22).do("ref", "hide", b.w(3, 0.02))
b.prop("nan_scarf", (SX, NY + 0.8, 0), name="scarf", show=round(g + 0.06, 3), scale=0.8, path=[[g + 0.06, SX, NY + 0.8, 30, 4.6, 40], [0.3, SX + 0.7, NY + 0.8, 10, 3.2, -25], [0.5, SX - 0.5, NY + 0.8, -10, 1.8, 20], [l + 0.1, SX, NY + 0.8, 0, 0.0, 0], [b.end + 0.1, SX, NY + 0.8, 0, 0.0, 0]])
b.sfx("cloth", l + 0.1, 1.0).sfx("ui_drop", l + 0.08, 0.6).shot(0, (NX + 1.1, NY, 0, 8.0, 3, 7.4), 0.58, 0, kick=g).shot(b.w(3, 0.02), (SX, NY, 0, 6.6, 3, 5.6), 0.5, 0, "ground", punch=b.w(6))

# ------------------------------------------------------------------ thinking
b = B("Everybody went home. But I kept thinking.", EMPTY, not_shown={"home": "they leave the stadium; the seats are empty"})
k = b.w(3)
faces(b, bennys="sad").at(bennys=(0, 0.6, 0), danny=(3.2, -7, -80), tansy=(-3.6, -8.5, 80), gwen=(6.2, -9.5, -80), milo=(-6.4, -6.4, 80))
for n_, x in (("danny", 1), ("gwen", 1), ("tansy", -1), ("milo", -1)):
    b.do(n_, "walk", 0, to=[b.d["place"][n_][0] + 12 * x, b.d["place"][n_][1] + 2.5], stop=False).do(n_, "face", 0, face="sad")
b.do("bennys", "look", 0.05, turn=0, nod=14).do("bennys", "pose", k + 0.1, pose=HOLD_SCARF, face="sus", keep=True).shot(0, (0, -2, 0, 11.5, 4, 8.8), 0.52, 0, amount=0.12).shot(k, "bennys", 0.74, -10).sfx("ui_question", b.w(6), 0.6)
b = B("Sent off. Sent off to where?", EMPTY)
q = b.w(5)
faces(b, bennys="sus").at(bennys=(0, 0.6, 0)).do("bennys", "pose", 0, pose=HOLD_SCARF, face="sus", keep=True).do("bennys", "pose", q, pose=OPEN_ARMS, face="shock", keep=True).do("bennys", "hop", q, face="shock")
b.sign("WHERE?", (0, -1.2, 7.7), q, size=0.75, color=GOLD).sfx("ding", q, 0.9).sfx("rise", b.w(3), 0.6).shot(0, "bennys", 1.0, 8).shot(b.w(3, -0.10), (0, 0.6, 0, 6.4, 2, 9.0), 0.66, 0, "ground", punch=q)

# ------------------------------------------------------------------ the plan
b = B("So I put the ball on the grass.", PITCH)
p, l = b.w(2), b.w(4, 0.12)
faces(b, bennys="smug", ref="neutral").at(bennys=(-0.6, 0.0, 0), ref=(3.6, -8.6, -30)).do("bennys", "pose", 0, pose="hold_forward", face="smug", keep=True).do("bennys", "pose", p, pose={"torso.pitch": 44, "arms.swing": [66, 66], "head.nod": -16}, face="smug", keep=True).do("bennys", "pose", l + 0.12, pose="hips", face="grin", keep=True)
fball(b, (0, p, (-0.6, 1.9, 2.6), (-0.6, 1.9, 2.6), 0), (p, l, (-0.6, 1.9, 2.6), (-0.6, 2.4, 0), 0), (l, b.end + 0.1, (-0.6, 2.4, 0), (-0.6, 2.4, 0), 0), spin=0).sfx("hit_soft", l, 0.8)
b.shot(0, (0.4, 0.2, 0, 7.4, 3, 6.6), 0.55, 0).shot(b.w(5), (-0.6, 1.6, -0.6, 5.6, 3, 6.4), 0.6, 0, amount=0.12)
b = B("And I kicked it, right at the referee's hat.", PITCH)
k, s2, s3, h = b.w(2, 0.05), b.w(4, -0.04), b.w(6, 0.12), b.w(8, 0.05)
RX, RY = -13.0, -6.0
faces(b, bennys="furious", ref="neutral", refbare="shock").at(bennys=(1.4, -0.4, 14), ref=(RX, RY, 0), refbare=(RX, RY, 0)).do("bennys", "pose", 0.0, pose={"rleg.swing": -48, "larm.swing": 50, "rarm.swing": -40, "torso.pitch": 8}, face="furious", keep=True).do("bennys", "pose", k - 0.05, pose={"rleg.swing": 84, "larm.swing": -30, "rarm.swing": 70, "torso.pitch": -14}, face="scream", keep=True)
b.do("ref", "look", s3, turn=0, nod=0).do("ref", "hide", h).do("refbare", "show", h).do("refbare", "face", h, face="shock").do("refbare", "pose", h + 0.02, pose={"torso.pitch": -10, "arms.raise": [40, 40]}, face="shock", keep=True)
fball(b, (0, k, (0.9, 1.6, 0), (0.9, 1.6, 0), 0), (k, s2, (0.9, 1.6, 0), (-5.5, 6.0, 7.0), 1.0), (s2 + 0.001, s3, (4.6, -9, 5.0), (-4.6, -9, 9.0), 1.2),
      (s3 + 0.001, h, (RX + 8, RY + 3.0, 1.0), (RX + 0.6, RY + 0.4, 6.4), 0.8), (h, b.end + 0.1, (RX + 0.6, RY + 0.4, 6.4), (RX + 3.5, RY + 3, 9.5), 0.6), spin=1100)
b.prop("ref_hat", (RX, RY, 6.2), name="hat", show=round(h, 3), scale=1.0, path=[[h, RX, RY, 0, 6.3, 0], [h + 0.1, RX - 0.8, RY, 40, 8.0, 80], [b.end + 0.1, RX - 2.4, RY - 0.4, 120, 9.8, 240]])
b.fx("impact", k, 0.9, 1.8, 0.8).fx("impact", h, RX, RY + 1.4, 6.6).sfx("punch", k, 1.0).sfx("whoosh", s2, 1.0).sfx("punch", h, 1.0).sfx("boing", h + 0.03, 0.9)
b.shot(0, (0.4, 0.6, 0, 6.6, 3, 6.6), 0.6, 0, "ground", kick=k).shot(s2, (0, -9, 3.6, 8.6, 2, 9.2), 0.62, 0, "ground").shot(s3, (RX, RY, 0, 6.0, 3, 9.4), 0.74, 0, kick=h)
b = B("Best shot of my life.", PITCH)
faces(b, bennys="joy").at(bennys=(0, 0.4, 0), danny=(3.8, -3.6, 14), gwen=(-3.9, -3.8, -14)).do("bennys", "jump", 0.08, height=2.4, face="joy").do("bennys", "pose", 0.05, pose="both_arms_up", face="joy", keep=True).do("bennys", "hop", b.w(4), face="joy").do("danny", "pose", 0.1, pose="hands_on_head", face="shock", keep=True).do("gwen", "pose", 0.16, pose="hands_on_head", face="shock", keep=True)
b.prop("ref_hat", (2.4, 1.0, 0), name="fallen", path=[[0, 3.4, 0.6, 0, 9.5, 200], [b.w(3), 2.5, -0.6, 90, 0.0, 0], [b.w(3, 0.12), 2.5, -0.5, 100, 0.8, 14], [b.w(4), 2.5, -0.4, 110, 0.0, 0], [b.end + 0.1, 2.5, -0.4, 110, 0.0, 0]])
b.fx("confetti", 0.1, 0, 1, 6.5).sfx("ui_confirm", 0.05, 0.9).sfx("hit_soft", b.w(3), 0.7).shot(0, (0, -0.6, 0, 8.6, 3, 8.6), 0.58, 0, "ground", punch=b.w(4))
b = B("The referee smiled.", PITCH)
faces(b, refbare="blank").at(refbare=(0, 0, 0)).do("refbare", "face", b.w(2), face="evil").do("refbare", "look", b.w(2), turn=0, nod=-6).sfx("ui_question", b.w(2), 0.6).shot(0, "refbare", 0.98, 6, amount=0.35, punch=b.w(2))
b = B("He reached into his pocket.", PITCH, not_shown={"pocket": "his hand goes into his chest pocket, close up"})
faces(b, refbare="evil", bennys="grin").at(refbare=(2.0, -0.3, 20), bennys=(-2.0, 0.6, -14)).do("refbare", "pose", b.w(1), pose=POCKET, face="evil", keep=True).do("bennys", "pose", 0.1, pose="hips", face="smug", keep=True).sfx("cloth", b.w(1, 0.1), 1.0).sfx("rise", b.w(1), 0.7)
b.shot(0, (0, 0, 0, 7.6, 3, 7.0), 0.56, -8, "ground").shot(b.w(4, -0.05), "refbare", 0.9, 12, amount=0.4)
b = B("And I smiled too. Because that was the plan.", PITCH)
q = b.w(4)
faces(b, bennys="smug").at(bennys=(0, 0.4, 0)).do("bennys", "face", b.w(2), face="grin").do("bennys", "pose", q, pose="arms_crossed", face="grin", keep=True).do("bennys", "pose", b.w(8), pose=FINGER, face="smug", keep=True).fx("sparkle", b.w(8), 1.6, 1.2, 5.4).sfx("ding", b.w(8), 1.0).sfx("sparkle", b.w(2), 0.6)
b.shot(0, "bennys", 1.0, -8, amount=0.3).shot(q - 0.03, (0, 0.4, 0, 5.4, 2, 6.6), 0.64, 0, "ground", punch=b.w(8))
b = B("Red.", PITCH)
faces(b, refbare="evil").at(refbare=(1.6, -4.0, 10)).do("refbare", "pose", 0, pose=CARD_UP, face="evil", keep=True)
b.prop("giant_red_card", (-0.6, -3, 2.4), name="slam", path=[[0, -0.6, -3.4, 14, 3.2, 0, 0.22], [0.12, -0.3, -1.5, 6, 1.6, 0, 0.55], [b.end + 0.05, 0, 2.6, 0, -1.6, 0, 1.2]])
b.sfx("ref_whistle", 0.0, 0.8).sfx("whoosh", 0.0, 1.0).sfx("punch", 0.18, 0.9).shot(0, (0, -3, 0, 7, 3, 7.4), 0.6, 0, kick=0.2)

# ------------------------------------------------------------------ the white nowhere
b = B("Everything went white.", WHITE, flying=dict(bennys=1.4))
faces(b, bennys="shock").at(bennys=(0, 0, 0)).do("bennys", "pose", 0.02, pose=OPEN_ARMS, face="shock", keep=True).do("bennys", "look", 0.15, turn=36, nod=-6).do("bennys", "look", b.w(2), turn=-36, nod=6).fx("flash", 0.0, 0, 0, 0).sfx("ui_glitch", 0.0, 0.5).sfx("rise", 0.05, 0.6).shot(0, (0, 0, 0.6, 6.4, 3, 6.6), 0.62, 0, amount=0.4)
b = B("Then I heard singing.", WHITE)
s = b.w(3)
faces(b, bennys="sus").at(bennys=(0, 0, 0)).do("bennys", "pose", b.w(2), pose={"rarm.swing": 150, "rarm.twist": 26, "head.tilt": -14, "head.turn": 14}, face="shock", keep=True)
for i, (x, z) in enumerate(((3.1, 2.6), (-2.9, 3.4), (2.4, 5.4), (-2.3, 5.8))):
    a = max(0.0, b.w(2) + 0.09 * i)
    b.prop("music_note", (x, -0.6, z), name="singing", scale=0.62, show=round(a, 3), path=[[round(a, 3), x * 1.5, -0.6, 10, z - 0.8, 0, 0.3], [round(a + 0.15, 3), x, -0.6, -8, z, 0, 0.66], [b.end + 0.1, x * 0.92, -0.6, 10, z + 0.7, 0, 0.62]])
b.sfx("crowd_sing", s - 0.1, 0.5).shot(0, (0, 0, 0, 8.4, 3, 7.4), 0.68, 0, punch=s)

# ------------------------------------------------------------------ the lost stadium
b = B("It was a giant stadium, and everybody who ever vanished was in it.", LOST)
v, e = b.w(5), b.w(9)
faces(b, bennys="shock", sid="joy").at(bennys=(0, 5.0, 0), sid=(-10.0, -8.0, 0), milo=(-15.2, -8.6, 0), lily=(-4.8, -8.6, 0)).do("bennys", "look", 0.1, turn=30, nod=-14).do("bennys", "look", b.w(3), turn=-30, nod=-14)
for n_, o in (("sid", 0), ("milo", 0.1), ("lily", 0.2)):
    sway(b, n_, o)
fans(b, -10, -12.5).sfx("whoosh", 0.03, 0.8)
fans(b, 3, -14, "fans2", 1).shot(0, (0, -8, 0, 24, 6, 22), 0.6, 0, "ground", amount=0.5).shot(b.w(4, 0.18), (-10, -8.5, 0, 12.4, 4, 8.6), 0.56, 0, punch=v).shot(e - 0.03, (0, -14, 0, 30, 8, 26), 0.6, -14, "high", amount=0.4)
b = B("My teacher. The postman. The cat.", LOST)
p, c = b.w(2), b.w(4)
b.at(pe=(9, -3, 0), postman=(0, -3, 0))
sway(b, "pe")
sway(b, "postman", p)
b.bird("cat", "cat:sing", at=[-9, -3, 0], scale=1.15, z_keys=[[c, 0], [c + 0.12, 0.7], [c + 0.24, 0]])
fans(fans(fans(b, 9, -8), 0, -8, "fans2", 1), -9, -8).sfx("ui_pop", 0.02, 0.7).sfx("ui_pop", p, 0.7).sfx("ui_pop", c, 0.8)
b.shot(0, (9, -3, 0, 5.4, 3, 6.4), 0.58, 0).shot(p - 0.03, (0, -3, 0, 5.4, 3, 6.4), 0.58, 0).shot(c - 0.03, (-9, -3, 0, 4.6, 3, 4.8), 0.5, 0, punch=c + 0.04)
b = B("And there was Nan, with her back to me.", LOST)
b.at(nanref=(0, -6, 180)).do("nanref", "look", 0, turn=0, nod=0).sfx("rise", 0.1, 0.5).sfx("sparkle", b.w(3), 0.7).shot(0, (0, -8, 0, 11.5, 4, 12.5), 0.58, 0, "ground", amount=0.3).shot(b.w(4, -0.04), (0, -6, 0, 5.4, 2, 6.0), 0.58, 0, amount=0.2)
b = B('"Nan!" I shouted.', LOST, not_shown={"nan": "he calls her name; she fills the shot before and the shot after"})
faces(b, bennys="joy").at(bennys=(0, 0, 0)).do("bennys", "pose", 0.0, pose="both_arms_up", face="joy", keep=True).do("bennys", "hop", 0.02, face="joy").do("bennys", "hop", b.w(2), face="joy").sfx("ui_confirm", 0.03, 0.8).shot(0, "bennys", 0.8, -6, punch=0.06)
b = B("She turned around.", LOST)
b.at(nanref=(0, -6, 180)).do("nanref", "turn", b.w(1, -0.05), yaw=0).do("nanref", "face", 0, face="blank").sfx("whoosh", b.w(1), 0.8).sfx("step_grass", b.w(1, 0.1), 0.8).shot(0, (0, -6, 0, 5.0, 2, 6.0), 0.62, 0, "ground", amount=0.4)
b = B("She was dressed in black. She had a whistle.", LOST)
h = b.w(5)
faces(b, nanref="blank").at(nanref=(0, -6, 0)).do("nanref", "face", b.w(2), face="happy").do("nanref", "hold", h, item="gold_whistle", arm="down").do("nanref", "pose", h, pose=TO_MOUTH, face="happy", keep=True).sfx("thud", b.w(4), 1.0).sfx("ref_whistle", b.w(8), 0.9).fx("sparkle", b.w(8), 0.6, -4.2, 4.6)
b.shot(0, (0, -6, 0, 5.4, 2, 6.2), 0.66, 0, "ground", punch=b.w(4)).shot(h - 0.04, "nanref", 1.0, -10, punch=b.w(8))
b = B("And my own nan showed me a yellow card.", LOST)
c = b.w(4)
faces(b, bennys="worried", nanref="happy").at(bennys=(-2.2, -0.6, -26), nanref=(2.0, -1.0, 24)).do("bennys", "pose", c + 0.1, pose="hands_on_head", face="terror", keep=True).do("bennys", "look", 0.05, turn=-20, nod=0)
card(b, "nanref", c + 0.05, "evil", "yellow_card", loud=0.6)
b.sfx("thud", b.w(7), 0.9).shot(0, "bennys", 0.8, -14).shot(c - 0.05, (0.4, -0.8, 0, 8.8, 3, 7.8), 0.6, 0, "ground", kick=c + 0.05, amount=0.1)
b = B('"One more," she said, "and you\'re one of us."', LOST)
u = b.w(4)
faces(b, nanref="evil", ref="evil", helper1="evil", helper2="evil").at(nanref=(0, -2.0, 0), ref=(3.7, -5.0, 10), helper1=(-3.6, -4.4, -10), helper2=(-6.9, -6.8, -12))
b.do("nanref", "hold", 0, item="yellow_card", arm="down").do("nanref", "pose", 0, pose=dict(CARD_UP, **{"head.tilt": 8}), face="evil", keep=True)
for i, n_ in enumerate(("ref", "helper1", "helper2")):
    b.do(n_, "hold", u + 0.1 * i, item="yellow_card", arm="down").do(n_, "pose", u + 0.1 * i, pose=CARD_UP, face="evil", keep=True).sfx("thud", u + 0.1 * i, 0.8)
b.shot(0, "nanref", 1.0, 8, amount=0.35).shot(u - 0.05, (0, -3.4, 0, 10.0, 4, 8.6), 0.56, 0, "ground", kick=u + 0.1)
b = B("Follow for Episode 2.", LOST)
faces(b, bennys="terror", nanref="evil", ref="evil", helper1="evil").at(bennys=(0, 0.8, 0), nanref=(3.2, -2.8, 6), ref=(-3.2, -3.4, -6), helper1=(7.0, -7.6, 8), helper2=(-7.0, -8.0, -8))
for n_ in ("nanref", "ref", "helper1", "helper2"):
    b.do(n_, "hold", 0, item="yellow_card", arm="down").do(n_, "pose", 0, pose=CARD_UP, face="evil", keep=True)
b.do("bennys", "pose", 0.05, pose="hands_on_head", face="terror", keep=True).do("bennys", "hop", 0.06, face="scream").do("bennys", "look", b.w(2), turn=30, nod=0).do("bennys", "look", b.w(3, 0.3), turn=-30, nod=0)
b.sfx("ui_confirm", b.w(2), 0.7).shot(0, (0, -1.4, 0, 9.4, 4, 8.4), 0.54, 0, "ground", amount=0.15)

for bt in plan_writer.beats:                              # a box must fit the tall frame's width too
    fr = {"prop:" + f["name"]: f["size"] for f in bt.get("frames", [])}
    for sh in bt["shots"]:
        if sh["on"] in fr and not isinstance(sh["size"], str):
            w, _d, h_ = fr[sh["on"]]
            sh["size"] = round(min(sh["size"], 0.56 * h_ / w), 3)

save(CAST, ["ben", "zoe"])
