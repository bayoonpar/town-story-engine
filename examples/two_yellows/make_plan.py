"""Writes plan.json for "Two Yellows", episode 2 of the football series:
    python examples/two_yellows/make_plan.py bounce/clips/two_yellows
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from football_staging import *  # noqa: E402,F403

open_clip(sys.argv[1])
CAST = dict(benny="benny_scarf", nan="nan_ref", oldnan="nan", nanred="nan_red", nanpur="nan_purple", ref="referee", pe="pe_teacher", peref="pe_ref",
            postman="fogg", postref="postman_ref", helper1="helper1", helper2="helper2", milo="milo", mia="mia", kai="kai", sid="sid")

# ------------------------------------------------------------------ the opening and the rule
b = B("My PE teacher just turned into a referee.", LOST)
faces(b, pe="scream", benny="shock").at(pe=(7.0, -0.6, -90), peref=(1.9, 0, 0), benny=(-2.2, 0.4, 12)).do("pe", "run", 0, to=[1.9, 0]).do("benny", "backwards", 0.5, dist=1.0, dur=0.5)
become(b, "pe", "peref", 0.62, 1.9, 0)
pose(b, "benny", 0.6, "hands_on_head", "scream")
card(b, "peref", b.w(5), "evil").sfx("rise", 0.05, 0.7).sfx("boing", 0.72, 0.7)
b.shot(0, (0.4, 0, 0, 8.4, 3, 7.6), 0.6, 0, "ground", kick=0.62, amount=0.1).shot(b.w(4), "peref", 0.82, -6, "ground", punch=b.w(7))
b = B("And my nan is next.", LOST)
faces(b, nan="worried", benny="worried").at(nan=(1.6, 0, 0), benny=(-1.8, 0.5, 10), peref=(5.4, -4.2, -10))
b.do("peref", "hold", 0, item="yellow_card", arm="down")
pose(b, "peref", 0, CARD_UP, "evil")
b.do("nan", "look", b.w(2), turn=-30, nod=0).sfx("thud", b.w(4), 0.9).shot(0, (1.0, 0, 0, 8.0, 3, 7.0), 0.58, 0).shot(b.w(2), "nan", 0.95, 0, punch=b.w(4))
b = B("In the lost stadium, if you moan twice, you turn into a referee. Forever.", LOST)
m, t, f = b.w(4), b.w(9), b.w(13)
faces(b, milo="angry", mia="sad", kai="sad", helper1="evil", helper2="evil", ref="happy").at(milo=(0, 0, 0), helper1=(0, 0, 0), mia=(5.2, -3.4, 0), kai=(-5.2, -3.4, 0), ref=(3.4, -6.4, 0), helper2=(-3.4, -6.4, 0))
pose(b, "milo", 0.02, OPEN_ARMS, "angry").do("milo", "hop", b.w(5), face="furious").do("milo", "hop", b.w(7), face="furious")
b.sign("1", (2.6, -0.8, 6.6), b.w(6), t, 0.95, GOLD).sign("2", (-2.6, -0.8, 6.6), b.w(7), t, 0.95, GOLD).sfx("ding", b.w(6), 0.7).sfx("ding", b.w(7), 0.9)
become(b, "milo", "helper1", t, 0, 0)
card(b, "helper1", b.w(11), "evil", loud=0.4).sign("FOREVER", (0, -1.0, 8.2), f, size=0.85, color=RED).sfx("thud", f, 1.0)
fans(b, 9, -13).shot(0, (0, -6, 0, 20, 6, 19), 0.6, 0, "ground", amount=0.4).shot(m, (0, 0, 0, 7.6, 3, 8.0), 0.6, 0, kick=t).shot(b.w(11) - 0.05, (0, 0, 0, 7.4, 3, 9.6), 0.6, 0, "ground", punch=f)

# ------------------------------------------------------------------ teacher, postman, cat
b = B("My teacher moaned about the fog. Yellow card.", LOST)
c = b.w(6)
faces(b, pe="angry", ref="happy").at(pe=(2.0, 0, 16), ref=(-2.2, -0.4, -10))
pose(b, "pe", 0.02, OPEN_ARMS, "angry").do("pe", "hop", b.w(2), face="furious").do("pe", "face", c, face="shock")
for i, (x, y) in enumerate(((5.0, 2.4), (-0.4, 2.9), (4.6, -3.6), (-5.0, -3.2))):
    b.prop("cloud", (x, y, 0), name="fog", scale=0.42, path=[[0, x + 1.6, y, 0, -0.35 + 0.2 * (i % 2)], [b.end + 0.1, x - 1.4, y, 0, -0.35 + 0.2 * (i % 2)]])
card(b, "ref", c, "happy").sfx("ui_error", b.w(2), 0.5).shot(0, (0.8, 0, 0, 8.6, 3, 6.8), 0.56, 0).shot(c - 0.08, (0, 0, 0, 7.6, 3, 7.8), 0.6, 0, "ground", kick=c, punch=b.w(7))
b = B("Then he moaned about the yellow card. Referee.", LOST)
t = b.w(7)
faces(b, pe="furious", ref="evil").at(pe=(2.0, 0, -30), peref=(2.0, 0, 0), ref=(-2.2, -0.4, -10)).do("ref", "hold", 0, item="yellow_card", arm="down")
pose(b, "ref", 0, CARD_UP, "evil").do("pe", "point", b.w(1), xy=[-2, 1], face="furious").do("pe", "hop", b.w(2), face="scream").do("pe", "hop", b.w(5), face="scream").do("ref", "face", b.w(6), face="grin")
become(b, "pe", "peref", t - 0.3, 2.0, 0, life=0.4).shot(0, (0, 0, 0, 7.8, 3, 7.8), 0.58, 0, amount=0.2).shot(t - 0.4, (1.6, 0, 0, 6.0, 3, 7.2), 0.62, 0, "ground", kick=t - 0.28, punch=t)
b = B("The postman said his sandwich was cold. Yellow card.", LOST)
c = b.w(7)
faces(b, postman="sad", ref="happy").at(postman=(1.7, 0, 38), ref=(-2.2, -0.4, -10)).do("postman", "hold", 0, item="sandwich").do("postman", "look", 0.1, turn=0, nod=14).do("postman", "face", b.w(5), face="angry").do("postman", "face", c, face="shock")
card(b, "ref", c, "happy").shot(0, (2.0, 0, 0, 6.2, 3, 6.4), 0.6, 0).shot(b.w(5), (0, 0, 0, 7.6, 3, 7.8), 0.6, 0, kick=c)
b = B("Then he said it was too small. Referee.", LOST)
t = b.w(7)
faces(b, postman="furious", ref="evil").at(postman=(1.7, 0, 38), postref=(1.7, 0, 0), ref=(-2.2, -0.4, -10)).do("postman", "hold", 0, item="sandwich", until=round(t - 0.25, 3)).do("postman", "hop", b.w(5), face="furious").do("postman", "face", b.w(6), face="scream")
b.do("ref", "hold", 0, item="yellow_card", arm="down")
pose(b, "ref", 0, CARD_UP, "evil")
become(b, "postman", "postref", t - 0.3, 2.0, 0, life=0.4).shot(0, (0, 0, 0, 7.8, 3, 7.8), 0.58, 0, amount=0.2).shot(t - 0.4, (1.6, 0, 0, 6.0, 3, 7.2), 0.62, 0, "ground", kick=t - 0.28, punch=t)
b = B("Even the cat hissed twice.", LOST)
t = b.w(4)
b.at(ref=(2.6, -1.6, 0))
faces(b, ref="happy").do("ref", "look", 0, turn=24, nod=14)
b.bird("cat", "cat:mad", at=[-1.0, 0.6, 0], scale=1.05, z_keys=[[b.w(3), 0], [b.w(3, 0.1), 0.6], [b.w(3, 0.2), 0], [t, 0], [t + 0.1, 0.6], [t + 0.2, 0]])
puff(b, t + 0.12, -1.0, 0.4, 0.7, lib="black_puff").prop("ref_hat", (-1.0, 0.9, 3.75), name="cathat", scale=0.85, show=round(t + 0.2, 3), path=[[t + 0.2, -1.0, 0.9, 0, 5.2, 10], [t + 0.36, -1.0, 0.8, 0, 3.55, 0], [b.end + 0.1, -1.0, 0.8, 0, 3.55, 0]])
b.sfx("ui_scratch", b.w(3), 0.9).sfx("ui_scratch", t, 0.9).shot(0, (0.2, 0, 0, 7.0, 3, 6.6), 0.58, 0).shot(b.w(3, -0.03), (-1.0, 0.6, 0, 4.6, 3, 5.2), 0.62, 0, punch=t + 0.2)

# ------------------------------------------------------------------ Nan
b = B("And Nan already had one yellow card.", LOST)
c = b.w(4)
faces(b, nan="worried").at(nan=(1.7, 0.4, 0)).do("nan", "face", c, face="shock").do("nan", "look", c + 0.05, turn=30, nod=0)
b.prop("giant_yellow_card", (-1.7, -2.2, 0), name="card", path=[[0, -1.7, -2.2, 14, 14, 20], [c - 0.12, -1.7, -2.2, 14, 14, 20], [c + 0.06, -1.7, -2.2, 0, 0, 0], [c + 0.14, -1.7, -2.2, 0, 0.5, -4], [c + 0.22, -1.7, -2.2, 0, 0, 0], [b.end + 0.1, -1.7, -2.2, 0, 0, 0]])
b.fx("dust", c + 0.06, -1.0, -1.0, 0.3).sfx("whoosh", c - 0.1, 0.9).sfx("thud", c + 0.06, 1.0).shot(0, "nan", 0.85, 6).shot(b.w(3), (0.1, 0, 0, 8.2, 3, 8.6), 0.6, 0, "ground", kick=c + 0.06, punch=b.w(6))
b = B("My nan. The loudest nan in town.", PITCH)
s = b.w(3)
NX, NY = -17.0, -19.0
faces(b, oldnan="happy", mia="happy", kai="happy").at(oldnan=(NX, NY, 0), mia=(NX - 3.5, NY - 0.9, 0), kai=(NX + 3.5, NY - 0.9, 0)).do("oldnan", "wave", 0.05, face="joy")
pose(b, "oldnan", s - 0.05, SHOUT, "scream")
for q in ("mia", "kai"):
    pose(b, q, s + 0.04, "hands_on_head", "scream").do(q, "backwards", s + 0.05, dist=3.0, dur=0.6)
rings(b, s, NX, NY + 1.0).shot(0, "oldnan", 0.75, 8).shot(s - 0.06, (NX, NY - 0.5, 0, 8.4, 3, 8.4), 0.58, 0, "ground", kick=s)

# ------------------------------------------------------------------ the gate
b = B("There was only one way home.", GATE)
faces(b, benny="sad", nan="worried").at(benny=(-2.3, 0.4, 0), nan=(2.1, 0, 0)).do("benny", "look", b.w(2), turn=20, nod=-8).do("benny", "face", b.w(4), face="shock").do("nan", "face", b.w(4), face="happy").do("benny", "point", b.w(4), xy=[6, 6], face="shock")
b.sfx("sparkle", b.w(4), 0.8).shot(0, (0, 0, 0, 7.8, 3, 6.8), 0.56, 0).shot(b.w(3), "benny", 0.85, -8, punch=b.w(5))
b = B("A golden gate, on the far side of the pitch.", GATE)
gate(b, -22).fx("sparkle", 0.15, -5, -20, 11).fx("sparkle", 0.5, 5, -20, 6).fx("sparkle", 0.9, 0, -20, 13).sfx("sparkle", 0.1, 0.9).sfx("rise", b.w(3), 0.5)
b.at(benny=(-2.1, 13, 180), nan=(2.1, 13, 180)).shot(0, (0, -22, 0, 14.5, 3, 16), 0.72, 0, "ground", amount=0.4).shot(b.w(4), (0, 0, 0, 16, 26, 17), 0.62, 0, "high", amount=0.3)
b = B("And nobody had ever reached it without moaning.", GATE)
k = b.w(6)
gate(b, -15).at(helper1=(6.2, -6.4, 8), helper2=(-6.2, -6.4, -8), peref=(2.0, -4.6, 0), postref=(-2.0, -4.6, 0))
for i, n in enumerate(("peref", "postref", "helper1", "helper2")):
    pose(b, n, 0.02, "arms_crossed", "evil").do(n, "hold", k + 0.08 * i, item="yellow_card", arm="down")
    pose(b, n, k + 0.08 * i, CARD_UP, "evil").sfx("thud", k + 0.08 * i, 0.7)
b.sfx("ref_whistle", k, 0.4).shot(0, (0, -5, 0, 11.5, 4, 11), 0.6, 0, "ground", amount=0.35, kick=k).shot(b.w(6, -0.05), (0, -4.6, 0, 7.6, 3, 8.0), 0.6, 0, "ground", punch=b.w(7))
b = B("So we walked. And the referee walked with us.", LOST)
a = b.w(3)
faces(b, benny="worried", nan="happy", ref="happy").at(benny=(-1.9, -7.5, 0), nan=(1.4, -7.5, 0), ref=(6.3, -10.0, 0))
for n, x in (("benny", -1.9), ("nan", 1.4)):
    b.do(n, "walk", 0, to=[x, 1.5], stop=False)
b.do("ref", "walk", 0, to=[6.0, 0.8], stop=False).do("benny", "look", a + 0.1, turn=-34, nod=0).do("benny", "face", a + 0.2, face="shock").do("nan", "look", a + 0.2, turn=-30, nod=0)
for i in range(6):
    b.sfx("thud", 0.1 + 0.28 * i, 0.35)
b.shot(0, ["benny", "nan"], 0.56, 0, "ground", follow=True).shot(a, ["benny", "nan", "ref"], 0.56, 0, "chest", follow=True)

# ------------------------------------------------------------------ three tests
def lovely(face, prop=None, twitch=False, end="joy"):
    b = B('"Lovely," said Nan.', LOST)
    faces(b, nan=face).at(nan=(0.6, 0, 0), ref=(-3.6, -1.6, 0), benny=(4.6, -1.8, 0)).do("nan", "face", 0.12, face=end).do("ref", "face", 0, face="happy").do("benny", "face", 0, face="worried")
    if prop:
        b.do("nan", "hold", 0, item=prop)
    if twitch:
        cycle(b, "nan", ({"head.tilt": 7, "torso.roll": 2}, {"head.tilt": -7, "torso.roll": -2}), 0.1, step=0.12, face=end)
    b.sign("LOVELY!", (0.6, -1.2, 7.1), 0.0, size=0.5, color="#ff5fa8").sfx("ding", 0.02, 0.8)
    return b.shot(0, "nan", 0.92, 5 if not twitch else -6, punch=0.06, amount=0.3)


b = B("He gave Nan a cup of cold tea.", LOST)
g = b.w(4)
faces(b, ref="happy", nan="neutral", benny="worried").at(ref=(-2.1, 0, -30), nan=(2.0, 0, 30), benny=(5.0, -2.6, 0)).do("ref", "hold", 0, item="mug", until=round(g, 3)).do("ref", "face", g, face="evil").do("nan", "hold", g, item="mug").do("nan", "look", g + 0.05, turn=0, nod=18).do("nan", "face", b.w(6), face="shock")
b.sign("COLD", (2.0, -1.0, 7.0), b.w(6), size=0.75, color=BLUE).sfx("cloth", g, 0.8).sfx("ui_glitch", b.w(6), 0.5).shot(0, (0, 0, 0, 7.8, 3, 7.0), 0.57, 0).shot(b.w(5), "nan", 0.8, 8, punch=b.w(6))
lovely("pain", "mug")
b = B("He ate her sandwich.", LOST)
faces(b, ref="happy", nan="shock").at(ref=(-2.0, 0, -6), nan=(2.0, -0.2, 8)).do("ref", "hold", 0, item="sandwich").do("ref", "eat", 0.02, item="sandwich", until=round(b.end, 3)).do("nan", "look", 0.05, turn=30, nod=0).do("nan", "face", b.w(3), face="furious")
b.sfx("ui_scratch", 0.1, 0.8).sfx("ui_scratch", 0.45, 0.8).shot(0, (0, 0, 0, 7.6, 3, 7.0), 0.58, 0, punch=b.w(3))
lovely("furious", None, True)
b = B("He told her that football is better without fans.", LOST, not_shown={"fans": "the singing fans fill the back of the picture"})
q = b.w(7)
faces(b, ref="happy", nan="blank", mia="happy", kai="happy", milo="happy").at(ref=(-2.0, 0, 10), nan=(2.0, -0.2, 0), mia=(4.9, -6, 0), kai=(-5.4, -6, 0), milo=(0, -7, 0)).do("nan", "face", b.w(4), face="angry").do("nan", "face", q, face="furious").do("ref", "face", b.w(6), face="evil")
pose(b, "ref", 0.05, {"torso.pitch": 8, "torso.roll": -10, "rarm.swing": 40}, "happy")
for n in ("mia", "kai", "milo"):
    pose(b, n, q, "hands_on_head", "scream").do(n, "hop", q, face="scream")
fans(fans(b, 8, -12), -8, -12, "fans2", 1).sfx("ui_error", q, 0.9).shot(0, (0, -1, 0, 8.6, 4, 7.4), 0.58, 0, amount=0.3).shot(b.w(6), (0, -4, 0, 12.5, 6, 9.0), 0.55, 0, "chest", punch=q)
b = B("Nan went red. Nan went purple.", LOST)
r, p = b.w(2), b.w(5)
b.at(nan=(0, 0, 0), nanred=(0, 0, 0), nanpur=(0, 0, 0))
faces(b, nan="furious").do("nan", "hide", r).do("nanred", "show", r).do("nanred", "face", r, face="furious").do("nanred", "hide", p).do("nanpur", "show", p).do("nanpur", "face", p, face="furious")
cycle(b, "nan", ({"torso.roll": 3}, {"torso.roll": -3}), 0, r, 0.09, "furious")
cycle(b, "nanred", ({"torso.roll": 4, "arms.swing": [30, 30]}, {"torso.roll": -4, "arms.swing": [30, 30]}), r, p, 0.09, "furious")
cycle(b, "nanpur", ({"torso.roll": 6, "arms.swing": [44, 44]}, {"torso.roll": -6, "arms.swing": [44, 44]}), p, None, 0.09, "furious")
for i in range(4):
    b.fx("dust", r + 0.25 * i, (-1.3, 1.3)[i % 2], -0.8, 5.9, 0.16)
b.sfx("ding", r, 0.8).sfx("ding", p, 1.0).sfx("rise", 0.05, 0.8).sfx("fire_alarm", p, 0.18).shot(0, "nan", 0.8, 0, amount=0.2).shot(r - 0.02, "nanred", 0.9, 0, amount=0.2, punch=r).shot(p - 0.03, "nanpur", 1.0, 0, "ground", punch=p + 0.02, amount=0.35)
b = B("I stopped breathing.", LOST)
faces(b, benny="terror").at(benny=(0, 0, 0))
pose(b, "benny", 0.03, {"arms.swing": [16, 16], "arms.raise": [16, 16], "torso.pitch": -5}, "terror").sfx("rise", 0.0, 0.7).shot(0, "benny", 0.98, 6, amount=0.5)
lovely("pain", None, True, "love")
b = B("The referee stopped smiling.", LOST)
faces(b, ref="happy").at(ref=(0, 0, 0)).do("ref", "face", b.w(2), face="angry").do("ref", "look", b.w(2), turn=0, nod=8).sfx("ui_drop", b.w(2), 0.8).shot(0, "ref", 1.0, 5, amount=0.35, punch=b.w(3))

# ------------------------------------------------------------------ so close
def steps(text, n, y0, y1, front):
    b = B(text, GATE)
    gate(b, -20)
    if front:
        faces(b, benny="grin", nan="joy").at(benny=(-1.7, y0, 0), nan=(1.7, y0, 0))
        for w in ("benny", "nan"):
            b.do(w, "walk", 0, to=[b.d["place"][w][0], y1], stop=False)
        b.sign(n, (0, y0 - 1.5, 8.0), 0.0, size=1.2, color=GOLD).shot(0, (0, (y0 + y1) / 2, 0, 7.6, 3, 8.2), 0.6, 0, "ground")
    else:
        b.at(benny=(-1.9, y0, 180), nan=(1.9, y0, 180))
        for w in ("benny", "nan"):
            b.do(w, "walk", 0, to=[b.d["place"][w][0], y1], stop=False)
        b.sign(n, (0, y0 - 2, 9.0), 0.0, size=1.3, color=GOLD).shot(0, (0, (y0 - 20) / 2, 0, 9.6 if y0 > -8 else 9.0, 4, 13), 0.66, 0, "ground")
    return b.sfx("ding", 0.02, 0.9).sfx("thud", 0.1, 0.4)


steps("Ten steps to go.", "10", 0, -3.5, False)
steps("Five steps.", "5", -3, 0.5, True)
steps("One step.", "1", -14, -16.2, False)
b = B("Then the referee smiled again.", GATE)
faces(b, ref="angry").at(ref=(0, 0, 0)).do("ref", "face", b.w(3), face="evil").do("ref", "look", b.w(3), turn=0, nod=-6).sfx("ui_question", b.w(3), 0.8).sfx("rise", 0.1, 0.7).shot(0, "ref", 1.02, -6, amount=0.4, punch=b.w(3))
b = B("And he stepped on her foot.", GATE)
h = b.w(5)
gate(b, -14)
faces(b, nan="joy", ref="evil", benny="shock").at(nan=(1.8, 0, 0), ref=(-1.9, 0.2, 10), benny=(5.8, -2.4, -10))
pose(b, "ref", 0.05, {"rleg.swing": 74, "rleg.raise": -16, "torso.pitch": -6}, "evil")
pose(b, "ref", h - 0.12, {"rleg.swing": 16, "rleg.raise": -20, "torso.pitch": 8}, "evil").do("nan", "face", h, face="pain")
pose(b, "benny", h + 0.05, "hands_on_head", "scream").fx("impact", h, 0.2, 1.4, 0.7).sfx("whoosh", h - 0.12, 1.0).sfx("thud", h, 1.0).sfx("punch", h, 1.0).sfx("ui_scratch", h + 0.06, 0.8)
b.shot(0, (0.4, 0, 0, 8.0, 3, 7.4), 0.58, 0, "ground").shot(b.w(2), (0, 0.5, 0, 5.4, 3, 4.0), 0.55, 0, "ground", kick=h)
b = B("Follow for Episode 3.", GATE)
gate(b, -15)
faces(b, nanred="pain", benny="terror", ref="evil").at(nanred=(0, 0.6, 0), benny=(3.5, -1.6, 14), ref=(-3.4, -1.8, 0))
cycle(b, "nanred", ({"torso.roll": 4, "arms.swing": [40, 40]}, {"torso.roll": -4, "arms.swing": [40, 40]}), 0, 1.0, 0.09, "furious")
pose(b, "nanred", 1.0, {"arms.swing": [60, 60], "arms.raise": [30, 30], "torso.pitch": -14, "head.nod": -14}, "scream")
pose(b, "benny", 0.05, "hands_on_head", "terror")
ending(b, ("ref",)).fx("dust", 0.3, -1.2, -0.4, 5.8, 0.18).fx("dust", 0.6, 1.2, -0.4, 5.8, 0.18).sfx("rise", 0.3, 1.0).shot(0, (0, 0, 0, 9.0, 4, 8.6), 0.56, 0, "ground", amount=0.3)

finish(CAST, ["ben", "zoe", "lily"])
