"""Writes plan.json for Mini Golf Town, episode 5, the finale (King Putt):  python examples/mini5/make_plan.py bounce/clips/mini5"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from mini_stage import *  # noqa: E402,F401,F403
from mini_stage import B as B_, open_clip  # noqa: E402

open_clip(sys.argv[1])
SHH = {"rarm.swing": 122, "rarm.raise": -26, "head.nod": 6}
PUTTER = dict(item="golf_putter", arm="down")
CUP = (0, -9.0)


def B(text, set_=GREEN_, **kw):
    return B_(text, set_, no_pit=True, **kw)


def legs_off(b, t, x=0.0, y=0.0, t_fall=0.3, face="furious"):
    """The big King turns out to be a tiny man on two pencils; then the pencils fall over."""
    b.d["place"]["king_red"] = [x, y, 0]
    b.do("king_red", "face", 0, face="furious").do("king_red", "hide", t)
    b.d["place"]["king_tiny"] = [x, y + 0.3, 0, -4.5]
    f = t + t_fall
    b.do("king_tiny", "face", 0, face="furious").do("king_tiny", "show", t).do("king_tiny", "face", t + 0.08, face="shock").do("king_tiny", "pose", t + 0.02, pose="both_arms_up", face="shock", keep=True)
    b.do("king_tiny", "sink", f, to=0.0, dur=0.24).do("king_tiny", "pose", f + 0.4, pose={"arms.swing": [30, 30], "arms.raise": [36, 36], "torso.pitch": 8}, face=face, keep=True)
    b.prop("pencil_legs", (x, y, 0), name="legs", show=round(t, 3), path=[[0, x, y, 0, 0, 0, 1.0], [f, x, y, 0, 0, 0, 1.0], [f + 0.24, x, y - 0.5, 0, 0.4, 88, 1.0], [b.end + 0.1, x, y - 0.5, 0, 0.4, 88, 1.0]])
    c = (x + 3.4, y - 0.6)
    b.prop("big_crown", (x, y, 7), name="crown", scale=0.9, show=round(t, 3), path=[[0, x, y - 0.5, 0, 7.4, 0, 0.9], [t, x, y - 0.5, 0, 7.4, 0, 0.9], [t + 0.16, x + 1.6, y - 0.6, 0, 8.4, 40, 0.9], [t + 0.42, c[0], c[1], 0, 0.0, 0, 0.9], [t + 0.52, c[0] + 0.2, c[1], 0, 0.7, 12, 0.9], [t + 0.64, c[0] + 0.3, c[1], 0, 0.0, 0, 0.9], [b.end + 0.1, c[0] + 0.3, c[1], 0, 0.0, 0, 0.9]])
    b.fx("dust", t, x, y + 0.6, 3, 1.3).fx("dust", t, x - 1, y + 0.6, 6, 1.0).fx("dust", f + 0.24, x, y + 0.6, 0.3, 1.0)
    return b.sfx("ui_pop", t, 1.0).sfx("wood_knock", f + 0.2, 1.0).sfx("metal_heavy", t + 0.42, 1.0).sfx("thud", f + 0.24, 0.9)


def gold(b, n, x, y, yaw, t, pose="cover", face="scream"):
    put(b, n, x, y, yaw, face).do(n, "pose", 0, pose=pose, face=face, keep=True).do(n, "hide", t)
    put(b, n + "_gold", x, y, yaw, face).do(n + "_gold", "pose", 0, pose=pose, face=face, keep=True).do(n + "_gold", "show", t)
    return b.fx("sparkle", t, x, y + 1.2, 5.6).fx("sparkle", t + 0.05, x + 1, y + 1.2, 3).fx("dust", t, x, y + 1, 2.4, 1.0).sfx("metal_heavy", t, 0.9).sfx("ding", t, 0.8)


def poof(b, t, x, y, z=2.5, big=0.9):
    return b.fx("dust", t, x, y, z, big).fx("sparkle", t, x, y + 1, z + 3).sfx("ui_pop", t, 1.0)


def putt(b, who, h, x, y, end, face="happy", t1=0.45, scale=1.3, stop=None):
    """`who` stands to the left of the ball at (x, y) and putts it to `end`."""
    b.d["place"][who] = [x + (3.0 if who.startswith("king") else 2.4), y, 90]
    b.do(who, "face", 0, face=face).do(who, "golf_swing", h, putt=True, face=face).sfx("wood_knock", h, 1.0)
    return b


# 0 the hook
b = B("In this town, the King's legs just fell off.")
legs_off(b, 0.14, 0, 0, 0.5)
b.sfx("cannon_boom", 0.1, 0.8).shot(0, (0.6, 0, 0, 10.2, 4, 10.2), 0.6, 0, "ground", kick=0.14)
b = B("And now he's really mad.")
t = b.w(3)
b.d["place"]["king_tiny"] = [-0.9, 1.6, 0]
b.do("king_tiny", "face", 0, face="angry").do("king_tiny", "face", t, face="furious").do("king_tiny", "hop", t, face="furious").do("king_tiny", "hop", t + 0.42, face="furious").do("king_tiny", "pose", 0.02, pose={"arms.swing": [30, 30], "arms.raise": [36, 36], "torso.pitch": 8}, face="angry", keep=True)
b.prop("big_crown", (1.9, -1.4, 0), name="crown", scale=0.75).sfx("ui_error", t, 0.9).shot(0, (0, 1.2, 0, 4.8, 2, 4.0), 0.5, 0, "ground", punch=t)

# 2 the rule
b = B("Here, the smallest number wins. Always.")
t, g = b.w(3), b.w(5)
put(b, "king_putt", 0, -1.2, 0, "smug").do("king_putt", "pose", t, pose="both_arms_up", face="joy", keep=True)
put(b, "teacher", 4.6, 0.6, 10, "neutral").do("teacher", "face", t, face="cry"); put(b, "baker_bald", -4.6, 0.6, -10, "neutral").do("baker_bald", "face", t, face="cry")
b.sign("7", (4.6, 0.6, 6.7), 0.1, size=1.1, color=WHITE).sign("9", (-4.6, 0.6, 6.7), 0.25, size=1.1, color=WHITE).sign("1", (0, 0.2, 12.0), b.w(2), size=1.6, color=GOLD).fx("confetti", t, 0, 1, 9)
b.sfx("ui_confirm", t, 0.9).sfx("ding", b.w(2), 0.8).sfx("thud", g, 0.9).shot(0, (0, 0, 0, 12.6, 4, 13.8), 0.6, 0, "ground", punch=t).shot(g - 0.04, "king_putt", "close", 0)
b = B("So King Putt never loses.")
put(b, "king_putt", 0, 0, 0, "smug").do("king_putt", "pose", 0.03, pose="arms_crossed", face="smug", keep=True).do("king_putt", "look", b.w(3), turn=-18, nod=-6).do("king_putt", "look", b.w(4), turn=18, nod=-6).sfx("ui_confirm", b.w(4), 0.6).shot(0, "king_putt", 0.62, 8, "ground")
b = B("He gets a one, every single time.")
h = 0.3
putt(b, "king_putt", h, 0, -3.4, CUP, "smug").do("king_putt", "face", b.w(4), face="joy")
b.ball((0, h, (0, -3.4, 0), (0, -3.4, 0), 0), (h, h + 0.34, (0, -3.4, 0), (0, -8.8, 0), 0), (h + 0.34, h + 0.5, (0, -8.8, 0), (0, -9.0, -2.4), 0), scale=1.6)
b.sfx("ui_pop", h + 0.36, 1.0)
for i, q in enumerate((b.w(3), b.w(5), b.w(6))):
    b.sign("1", (-4.0 + 0.2 * i, -4.0, 4.6 + 3.0 * i), q, size=1.25, color=GOLD).sfx("ding", q, 0.8)
b.shot(0, (0.6, -4, 0, 11.6, 8, 12.4), 0.6, 0, punch=b.w(6))

# 5 the stakes
b = B("And if I lose, my whole family turns to gold. Forever.")
t, g = b.w(7, -0.05), b.w(10)
gold(b, "mom", 4.5, 0, 10, t); gold(b, "ruby", 0, 0, 0, t + 0.16, "both_arms_up")
b.d["place"]["dad_gold"] = [-4.5, 0, -8]
b.do("dad_gold", "pose", 0, pose=OPEN_ARMS, face="scream", keep=True)
b.sign("FOREVER", (0, -0.8, 8.4), g, size=1.0, color=RED).sfx("thud", g, 1.0).shot(0, (0, 0, 0, 13, 3, 8.6), 0.58, 0, "ground").shot(b.w(6, -0.02), (0, 0, 0, 12.6, 3, 10.4), 0.6, 0, punch=t)

# 6 the King goes first
b = B("The King went first.")
put(b, "king_putt", 5.4, -2.4, 90, "evil").do("king_putt", "hold", 0, **PUTTER).do("king_putt", "walk", 0, to=[0.8, -1.4]).shot(0, (2.0, -2, 0, 10.8, 4, 11.4), 0.6, 0, "ground")
b = B("He putted. Plop. One.")
h, p = b.w(1, -0.04), b.w(2)
putt(b, "king_putt", h, 0, -4.4, CUP, "evil").do("king_putt", "face", p, face="joy")
b.ball((0, h, (0, -4.4, 0), (0, -4.4, 0), 0), (h, p - 0.02, (0, -4.4, 0), (0, -8.7, 0), 0), (p - 0.02, p + 0.16, (0, -8.7, 0), (0, -9.0, -2.4), 0), scale=1.6)
b.sign("1", (0, -7.6, 5.4), b.w(3), size=1.3, color=GOLD).sfx("ui_pop", p, 1.0).sfx("ding", b.w(3), 1.0).fx("confetti", p, 0, -8, 3).shot(0, (1.0, -5, 0, 9.6, 6, 10.6), 0.58, 0).shot(p - 0.12, (0, -8.6, 0, 6.6, 2, 7.0), 0.5, 0, "high", punch=b.w(3))
b = B('"Beat that," he said.')
put(b, "king_putt", 0, 0, 0, "evil").do("king_putt", "point", 0.02, xy=[-1.5, 8], face="evil").do("king_putt", "face", b.w(1), face="joy").sfx("ui_error", b.w(1), 0.5).shot(0, "king_putt", "close", 10, "ground", punch=b.w(1))
b = B("But nothing beats a one.")
put(b, "ollie", 0, 0.8, 0, "worried").do("ollie", "hold", 0, **PUTTER).do("ollie", "look", 0.05, turn=0, nod=-22).do("ollie", "face", b.w(4), face="terror").sign("1", (0, -1.6, 9.0), 0.0, size=2.2, color=GOLD).sfx("thud", b.w(4), 0.9).shot(0, (0, 0, 0, 7.4, 3, 11.0), 0.6, 0, "ground", punch=b.w(4))

# 10 it looks bad
b = B("My hands were shaking.", not_shown={"hands": "his own shaking hands on the putter"})
put(b, "ollie", 0, 0.8, 0, "terror").do("ollie", "hold", 0, **PUTTER)
for i in range(int(b.end / 0.08)):
    b.do("ollie", "pose", 0.08 * i, pose={"arms.swing": [66, 66] if i % 2 else [54, 54], "arms.raise": [-8, -8], "torso.roll": 2.5 if i % 2 else -2.5, "head.nod": 14}, face="terror", keep=True)
b.sfx("rise", 0.05, 0.8).shot(0, (0, 0.8, 0.6, 5.0, 2, 5.4), 0.54, -8)
b = B("I looked at Mom.")
put(b, "ollie", 2.7, 1.0, 10, "worried").do("ollie", "look", b.w(1), turn=-40, nod=-4).do("ollie", "face", b.w(3), face="shock"); put(b, "mom", -2.7, 0.4, -10, "sad").do("mom", "face", b.w(3), face="teary").shot(0, (0, 0.4, 0, 9.0, 3, 7.4), 0.56, 0)
b = B("She was already turning gold.")
t = b.w(2)
gold(b, "mom", 0, 0, 0, t, "hold_forward", "worried").do("mom", "look", 0.05, turn=0, nod=22).do("mom_gold", "face", t + 0.1, face="scream").shot(0, (0, 0, 0, 5.4, 2, 6.8), 0.58, 0, punch=t)

# 13 the idea
b = B("And that's when I realized.")
t = b.w(4)
put(b, "ollie", 0, 0.6, 0, "cry").do("ollie", "face", t, face="shock").do("ollie", "pose", t, pose=FINGER, face="shock", keep=True).fx("sparkle", t, -1.2, 1.2, 6.2).sfx("ding", t, 1.0).shot(0, "ollie", "close", 8, punch=t)
b = B("One isn't the smallest number.")
t = b.w(3)
put(b, "ollie", 0, 0.6, 0, "shock").do("ollie", "face", t, face="grin").do("ollie", "pose", t, pose="hips", face="grin", keep=True)
b.sign("1", (0, -0.4, 8.0), 0.0, t, 1.6, GOLD).sign("?", (0, -0.4, 8.0), t, size=1.8, color=GREEN).sfx("ui_question", t, 0.9).shot(0, (0, 0.4, 0, 6.6, 2, 9.8), 0.6, 0, "ground", punch=t)
b = B("So I put down my putter,")
t = b.w(3)
put(b, "ollie", 0, 0.6, 0, "smug").do("ollie", "hold", 0, until=round(t, 3), **PUTTER).do("ollie", "pose", t - 0.2, pose={"torso.pitch": 24, "arms.swing": [40, 40]}, face="smug", keep=True).do("ollie", "pose", t + 0.25, pose="rest", face="smug", keep=True).sfx("metal", t + 0.05, 1.0).shot(0, (0, 0.6, 0, 5.6, 2, 6.6), 0.58, 8)
b = B("and I whispered to the ant.")
ant(b, "", at=(2.2, -5.4, -26))
put(b, "ollie", -2.6, 0.2, -34, "sus").do("ollie", "pose", 0.1, pose=SHH, face="smug", keep=True).do("ollie", "hop", b.w(5), face="grin")
b.sfx("cloth", 0.1, 0.8).sfx("cloth", 0.4, 0.8).shot(0, (0.2, -2, 0, 10.4, 6, 8.4), 0.58, 0)
b = B("She climbed all the way up,")
b.bird("ant", "ant:happy", at=[0, -30.7, 180], scale=0.85, pitch=90, z_keys=[[0, 9.5], [b.end + 0.1, 24]], legs_on=True, leg_rate=5)
for i in range(6):
    b.sfx("wood_knock", 0.05 + 0.15 * i, 0.5)
b.shot(0, (0, -29, 7, 13, 4, 21), 0.62, 0, "ground")
b = B("and tickled the crocodile's nose.", NINE)
t = b.w(1)
croc(b, "shut", "c1", hide=round(t + 0.15, 3)); croc(b, "shut:tickle", "c2", show=round(t + 0.15, 3), z_keys=shake(t + 0.15, b.end, 0.3))
b.bird("ant", "ant:happy", at=[2.4, -9.0, 62], scale=0.42, z=5.45, legs_on=True, leg_rate=6)
b.sfx("ui_scratch", t, 0.8).sfx("ui_scratch", t + 0.4, 0.8).fx("sparkle", b.w(4), 0, -6, 8).shot(0, (0, -9, 0, 12.4, 6, 14), 0.6, 0, "ground").shot(b.w(3, -0.03), (0.4, -8, 3.6, 7.6, 3, 7.4), 0.54, 0)

# 19 the sneeze and the ball
b = B("Ah. Ah. Achoo!", NINE)
t = b.w(2, 0.06)
snap(b, "half:tickle", "wide:sneeze", t, z_keys=[[0, 0], [t - 0.03, 1.2], [t + 0.08, -0.2], [t + 0.25, 0]])
for i in range(5):
    b.fx("dust", t + 0.04 * i, (0, 2.4, -2.4, 1.2, -1.2)[i], -3 + 1.6 * i, 3.4, 1.4)
b.sfx("cannon_boom", t, 1.0).sfx("whoosh", t, 1.0).sfx("rise", 0.0, 0.8).shot(0, (0, -8, 0, 13, 6, 15), 0.62, 0, "ground", kick=t)
b = B("The wind blew my ball.")
t = b.w(1)
put(b, "ollie", 3.2, 0.0, 20, "shock").do("ollie", "pose", t, pose={"arms.raise": [70, 70], "torso.roll": -12, "head.tilt": -8}, face="scream", keep=True)
put(b, "ruby", 6.2, -2.0, 20, "shock").do("ruby", "pose", t, pose={"arms.raise": [70, 70], "torso.roll": -12}, face="scream", keep=True)
b.ball((0, t + 0.1, (1.0, 1.0, 0), (1.0, 1.0, 0), 0), (t + 0.1, b.end + 0.1, (1.0, 1.0, 0), (-3.4, -1.6, 0), 0), scale=2.0)
for i in range(7):
    b.fx("dust", t + 0.07 * i, 5.5 - 1.7 * i, 1.6 - 0.5 * (i % 3), 1.2 + 1.3 * (i % 3), 0.8)
b.sfx("whoosh", t, 1.0).sfx("whoosh", t + 0.25, 0.9).shot(0, (1.4, 0, 0, 10.8, 4, 8.0), 0.58, 0, "ground", kick=t)
b = B("It rolled. And rolled. Plop.")
a2, p = b.w(2), b.w(4)
b.ball((0, a2, (-4.0, -2.4, 0), (-1.9, -6.0, 0), 0), (a2, p - 0.3, (-1.9, -6.0, 0), (-0.35, -7.95, 0), 0), (p - 0.3, p - 0.04, (-0.35, -7.95, 0), (-0.25, -8.1, 0), 0), (p - 0.04, p + 0.12, (-0.25, -8.1, 0), (0, -9.0, -2.4), 0), scale=1.6)
put(b, "king_putt", 5.0, -10.4, 20, "smug").do("king_putt", "look", 0.05, turn=20, nod=20).do("king_putt", "face", a2, face="worried").do("king_putt", "face", p, face="scream").do("king_putt", "pose", p, pose="hands_on_head", face="scream", keep=True)
b.sfx("rise", 0.05, 0.9).sfx("ui_pop", p, 1.0).sfx("ding", p + 0.05, 1.0).fx("confetti", p, 0, -8, 3).shot(0, (1.2, -7, 0, 12.4, 6, 11.6), 0.6, 0, "ground").shot(a2 + 0.12, (0, -8.4, 0, 5.4, 2, 5.4), 0.48, 0, "high", punch=p)

# 22 zero
b = B('"How many putts?" asked Kevin.')
put(b, "teacher", 0, 0.6, 0, "blank").do("teacher", "hold", 0, item="scorecard").do("teacher", "look", b.w(2), turn=14, nod=0).sign("KEVIN", (0, 0.2, 6.8), b.w(4), size=0.75, color=GOLD).sfx("ui_question", b.w(2), 0.9).shot(0, (0, 0.6, 0, 5.8, 2, 7.6), 0.58, 0)
b = B('"Zero," I said.')
put(b, "ollie", 0, 0.6, 0, "smug").do("ollie", "pose", 0.03, pose="arms_crossed", face="smug", keep=True).do("ollie", "face", b.w(1), face="grin")
b.sign("0", (0, -0.4, 8.0), 0.05, size=2.0, color=GREEN).sfx("thud", 0.05, 1.0).sfx("ui_confirm", 0.15, 1.0).fx("confetti", 0.1, 0, 1, 7).shot(0, (0, 0.4, 0, 6.6, 2, 10.0), 0.6, 0, "ground", punch=0.08)

# 24 the pencils
b = B("The King stomped so hard, his legs fell off.")
s1, t = b.w(2), b.w(6)
legs_off(b, t, 0, 0, 0.24, face="shock")
b.do("king_red", "hop", s1 - 0.05, face="furious").do("king_red", "hop", s1 + 0.4, face="furious").sfx("thud", s1 + 0.15, 1.0).sfx("thud", s1 + 0.6, 1.0).fx("dust", s1 + 0.2, 1.6, 0.6, 0.3, 1.0).fx("dust", s1 + 0.6, -1.6, 0.6, 0.3, 1.0)
b.shot(0, (0, 0, 0, 8.8, 4, 11.2), 0.6, 0, "ground", kick=s1 + 0.15).shot(t - 0.12, (0.8, 0, 0, 10.0, 4, 9.6), 0.6, 0, "ground", kick=t)
b = B("They were pencils.")
t = b.w(2)
b.prop("pencil_leg", (0.6, 0.4, 0), name="pencils", yaw=20, scale=1.0).prop("pencil_leg", (-0.6, -1.4, 0), name="pencils2", yaw=-14, scale=1.0)
b.d["place"]["king_tiny"] = [-3.0, -0.6, -20]
b.do("king_tiny", "face", 0, face="shock").do("king_tiny", "look", b.w(1), turn=-20, nod=14).do("king_tiny", "face", t, face="worried").sfx("wood_knock", 0.05, 0.9).sfx("ui_question", t, 0.9).shot(0, (-0.4, -0.2, 0, 7.8, 3, 4.6), 0.5, 0, punch=t)
b = B("He was the smallest of all.")
t = b.w(3)
b.d["place"]["king_tiny"] = [0, 1.0, 0]
b.do("king_tiny", "face", 0, face="worried").do("king_tiny", "look", b.w(1), turn=-30, nod=-20).do("king_tiny", "look", t, turn=30, nod=-20).do("king_tiny", "face", t + 0.2, face="teary")
for n, x in (("teacher", 6.4), ("ruby", 2.3), ("baker_bald", -6.4), ("kit", -2.3)):
    put(b, n, x, -2.4, 10 if x > 0 else -10, "shock").do(n, "look", b.w(1), turn=12 if x > 0 else -12, nod=24)
b.sfx("ui_drop", t, 0.8).shot(0, (0, -1, 0, 13.4, 4, 7.4), 0.56, 0).shot(b.w(5, -0.03), (0, 1.0, 0, 3.6, 1.5, 3.2), 0.48, 0)
b = B("Even smaller than me.", not_shown={"smaller": "the tiny King stands next to Ollie"})
put(b, "ollie", 1.3, 0.6, 14, "shock").do("ollie", "look", b.w(1), turn=20, nod=26).do("ollie", "face", b.w(3), face="happy")
b.d["place"]["king_tiny"] = [-1.7, 0.9, -14]
b.do("king_tiny", "face", 0, face="sad").do("king_tiny", "look", b.w(1), turn=-20, nod=-26).sfx("ui_question", b.w(3), 0.6).shot(0, (0, 0.6, 0, 6.6, 2, 6.2), 0.56, 0, punch=b.w(3))
b = B('"Don\'t laugh," he said.', not_shown={"laugh": "nobody laughs: that is the point"})
b.d["place"]["king_tiny"] = [0, 0.8, 0]
b.do("king_tiny", "face", 0, face="teary").do("king_tiny", "pose", b.w(1), pose="hands_on_face", face="cry", keep=True).sfx("cloth", b.w(1), 0.7).shot(0, (0, 0.8, 0, 3.4, 1.5, 3.4), 0.52, 0)
b = B("I didn't. I know how that feels.")
t = b.w(4)
put(b, "ollie", 1.5, 0.4, 24, "sad").do("ollie", "look", 0.05, turn=20, nod=20).do("ollie", "pose", t, pose={"rarm.swing": 62, "rarm.raise": -4, "torso.pitch": 14}, face="happy", keep=True)
b.d["place"]["king_tiny"] = [-1.7, 0.9, -24]
b.do("king_tiny", "face", 0, face="teary").do("king_tiny", "look", b.w(2), turn=-20, nod=-24).do("king_tiny", "face", t, face="happy").sfx("ui_confirm", t + 0.1, 0.5).fx("sparkle", t + 0.1, -1.0, 1.4, 4).shot(0, (0, 0.6, 0, 6.6, 2, 6.0), 0.56, 0).shot(b.w(3, -0.02), (0, 0.6, 0, 5.6, 2, 5.6), 0.54, 0, "ground")

# 31 everybody is free
b = B("Then Dad blinked.")
t = b.w(2)
b.d["place"]["dad_gold"] = [0, 0, 0]
b.do("dad_gold", "face", 0, face="shock").do("dad_gold", "pose", 0, pose=OPEN_ARMS, face="shock", keep=True).do("dad_gold", "face", t, face="sleep").do("dad_gold", "hide", t + 0.16)
put(b, "dad", 0, 0, 0, "shock").do("dad", "pose", 0, pose=OPEN_ARMS, face="shock", keep=True).do("dad", "show", t + 0.16).do("dad", "face", t + 0.3, face="joy")
poof(b, t + 0.16, 0, 1, 2.6, 1.2).sfx("ding", t + 0.16, 1.0).shot(0, (0, 0, 0.8, 6.0, 2, 6.0), 0.56, 0, punch=t + 0.16)
b = B("And everybody grew.")
t = b.w(2)
b.d["sizes"] = dict(ollie=0.42, ruby=0.5, mom=0.62, dad=0.66)
for i, (n, x, s_) in enumerate((("dad", 6.6, 1.4), ("mom", 1.8, 1.3), ("ruby", -2.6, 1.15), ("ollie", -6.4, 1.0))):
    put(b, n, x, 0, 6 if x > 0 else -6, "joy").do(n, "grow", t + 0.05 * i, to=s_, dur=0.3).do(n, "pose", t + 0.1, pose="both_arms_up", face="joy", keep=True)
b.sfx("rise", 0.03, 1.0).shot(0, (0, 0, 0, 16.6, 3, 10.4), 0.58, 0, "ground", kick=t + 0.2)
b = B("The crocodile burped us all out.", NINE, sizes=dict(ollie=0.72, ruby=0.86, mom=1.1, dad=1.15))
t = b.w(2)
snap(b, "half", "wide", t, z_keys=[[0, 0], [t - 0.04, -0.4], [t + 0.1, 0.8], [t + 0.35, 0]])
for i, (n, x, y) in enumerate((("dad", 5.0, 0.4), ("ruby", 1.8, 2.4), ("ollie", -1.6, 2.6), ("mom", -4.8, 0.6))):
    q = t + 0.05 * i
    b.d.setdefault("contacts", []).extend([n, m, 0, 9] for m in ("dad", "ruby", "ollie", "mom") if m > n)
    b.d["place"][n] = [x * 0.4, -7.0, 0, -3.4]
    b.do(n, "face", 0, face="scream").do(n, "hide", 0).do(n, "show", q).do(n, "pose", 0.0, pose="both_arms_up", face="scream", keep=True)
    b.do(n, "glide", q, to=[x, y], dur=0.55).do(n, "sink", q, to=-6.0, dur=0.26).do(n, "sink", q + 0.27, to=0.0, dur=0.28).do(n, "face", q + 0.55, face="joy").sfx("thud", q + 0.55, 0.6)
b.sfx("cannon_boom", t, 1.0).sfx("ui_drop", t, 1.0).fx("dust", t, 2, -4, 3, 1.3).shot(0, (0, -5, 0, 12.8, 8, 14), 0.62, 0, "ground", kick=t)
b = B("Only the baker stayed.", TOWN)
put(b, "baker", 0, 0.8, 0, "happy").do("baker", "wave", b.w(1), face="joy").prop("wig", (0, 0.8, 4.45), name="hair").sfx("ui_confirm", b.w(3), 0.6).shot(0, (0, 0, 0, 7.4, 3, 7.8), 0.56, 0)
b = B("He loves his cupcake.", TOWN)
t = b.w(1)
put(b, "baker", -2.6, 0.4, -40, "love").do("baker", "pose", 0.02, pose=OPEN_ARMS, face="love", keep=True).do("baker", "hop", b.w(3), face="love")
b.prop("wig", (-2.6, 0.4, 4.45), name="hair", yaw=-40).prop("cupcake", (1.8, -1.6, 0), name="cupcake", scale=1.5).fx("sparkle", t, 0, 1, 7).fx("sparkle", b.w(3), 2.6, 1, 8).sfx("ding", t, 0.8).shot(0, (0.2, -0.6, 0, 9.4, 4, 9.0), 0.58, 0)

# 36 the ending
b = B("And me?", NINE, sizes=dict(ollie=0.72))
croc(b, "shut")
put(b, "ollie", 0, 2.0, 0, "happy").do("ollie", "point", 0.05, xy=[0.4, 9], face="happy").sfx("ui_question", 0.05, 0.6).shot(0, "ollie", 0.56, 0, punch=b.w(1))
b = B("I'm still the shortest kid in town.", NINE, sizes=dict(ollie=0.72, ruby=0.92, mia=0.95, kai=1.02, ben=0.98))
croc(b, "shut")
for n, x in (("kai", 6.6), ("mia", 2.9), ("ben", -6.6), ("ruby", -2.9)):
    put(b, n, x, 0.6, 8 if x > 0 else -8, "happy").do(n, "look", b.w(3), turn=14 if x > 0 else -14, nod=10)
put(b, "ollie", 0, 1.2, 0, "neutral").do("ollie", "look", b.w(1), turn=26, nod=-16).do("ollie", "look", b.w(3), turn=-26, nod=-16).do("ollie", "look", b.w(5), turn=0, nod=0).do("ollie", "face", b.w(5), face="smug")
b.sfx("ui_pop", b.w(3), 0.7).shot(0, (0, 0.6, 0, 15.4, 3, 7.2), 0.52, 0).shot(b.w(4, -0.02), (0, 1.0, 0, 7.4, 2, 5.8), 0.52, 0)
b = B("But the smallest always wins.", NINE, sizes=dict(ollie=0.72, ruby=0.86, mom=1.1, dad=1.15))
t = b.w(4)
croc(b, "half:laugh", z_keys=shake(0.05, b.end, 0.3))
put(b, "mom", 3.6, -1.0, 10, "joy").do("mom", "hop", t, face="joy"); put(b, "dad", -3.6, -1.0, -10, "joy").do("dad", "pose", t, pose="both_arms_up", face="joy", keep=True)
put(b, "ollie", 0, 1.6, 0, "smug").do("ollie", "pose", t, pose="both_arms_up", face="joy", keep=True).do("ollie", "hop", t, face="joy")
b.sign("0", (0, 0.4, 7.4), b.w(2), size=1.4, color=GREEN).fx("confetti", t, 0, 1, 6).sfx("ui_confirm", t, 1.0).sfx("ding", b.w(2), 0.8).shot(0, (0, 0, 0, 10.6, 4, 9.8), 0.58, 0, "ground", punch=t)

# 39 the cliffhanger
b = B("That night, something tapped on my window.", ROOM, look="hall_night", sizes=dict(ollie=0.72))
t = b.w(3)
b.d["place"]["ollie"] = [-1.6, -2.0, 0]
b.do("ollie", "face", 0, face="sleep").do("ollie", "pose", 0, pose={"head.tilt": 12, "head.nod": 8}, face="sleep", keep=True).do("ollie", "pose", t, pose="rest", face="shock", keep=True).do("ollie", "hop", t, face="shock").do("ollie", "look", b.w(5), turn=30, nod=0).do("ollie", "face", b.w(6), face="terror")
b.prop("night_window", (1.4, -6.6, 1.4), name="window", scale=0.85, show=round(t - 0.04, 3))
for i in range(3):
    b.sfx("wood_knock", t + 0.16 * i, 1.0)
b.shot(0, (-0.4, -2.0, 0, 6.0, 2, 5.0), 0.5, 0).shot(t - 0.04, (0.4, -4, 0, 9.4, 4, 8.4), 0.6, 0, punch=t + 0.02)
b = B("Remember the ant?", ROOM, look="hall_night", sizes=dict(ollie=0.72))
b.prop("night_window", (0, -6.6, 1.4), name="ant window", scale=1.0).sfx("rise", 0.02, 1.0).shot(0, (0, -6.4, 2.0, 9.4, 1, 8.4), 0.6, 0, punch=b.w(2))
b = B("She grew too.", "driveway", look="night")
ant(b, "happy", at=(-6.5, -9, -14), s=2.5, z_keys=[[0, -14], [b.w(1), -12], [b.w(1) + 0.3, 1.0], [b.w(1) + 0.45, 0]])
b.fx("dust", b.w(1), -4, -1, 0.5, 2.0).sfx("cannon_boom", b.w(1), 1.0).sfx("thud", b.w(1) + 0.4, 1.0).shot(0, (-4, -8, 0, 24, 10, 21), 0.62, 0, "ground", kick=b.w(1) + 0.35)
b = B("Follow for what happens next.", "driveway", look="night", sizes=dict(ollie=0.72))
ant(b, "happy", at=(-3.4, -9, -8), s=2.2, z_keys=[[0, 0], [b.w(3), 0], [b.w(3) + 0.2, 0.9], [b.w(3) + 0.4, 0]])
put(b, "ollie", 5.0, 0.4, 10, "shock").do("ollie", "face", b.w(3), face="grin").do("ollie", "wave", b.w(3), face="grin")
b.sign("FOLLOW!", (0, 1.5, 19.5), 0.0, size=1.3).sfx("ui_confirm", b.w(1), 0.9).shot(0, (0.6, -3, 0, 16.6, 8, 22), 0.6, 0, "ground", punch=b.w(3))

finish(extras=("buddy", "jo"))
