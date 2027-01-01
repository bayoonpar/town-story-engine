"""Writes plan.json for the true story "The Napkin" (Lionel Messi, 2000 to 2022):  python examples/napkin/make_plan.py bounce/clips/napkin
No magic: the boy is small (size 0.66), everybody else is normal size."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import plan_writer  # noqa: E402
from football_staging import finish  # noqa: E402
from real_stage import *  # noqa: E402,F401,F403

open_clip(sys.argv[1])
CUP, GROUND, CAFE, SEA, ROOM, DOC = "cup_stadium", "trial_ground", "cafe", "ocean", "auction_room", "doctor_office"
CAST = dict(kid="tiny_kid", boy="tiny_day", club="ten_club", ten="ten_sky", ten0="ten_sky", nine="sky_9", eleven="sky_11", yel="final_yel", wht="final_wht", red="final_red", navy="final_navy", sid="sid", gwen="gwen",
            tri="kid_orange", boss="boss_nap", suit1="mulligan", suit2="principal", doctor="doc_coat", mom="mom", keeper="keeper", seller="principal", b1="gus", b2="dot", b3="earl", b4="jo")
GOLD, WHT, RED, GREEN, SKY = "#facc15", "#ffffff", "#ff2b3d", "#3ee06a", "#7cd0ff"
K = 0.66
SAD, HEAD = "sad", "hands_on_head"

# ------------------------------------------------------------------ 1 the rule
b = B("In this town, if you're too small, nobody signs you.", GROUND)
c, n = T(b, "small") - 0.1, T(b, "nobody")
CUT0 = round(c, 3)
dribble(b, "kid", 3.3, -3.0, 2.0, 0.0, c, s=K)
tackle(b, "sid", -1.4, 2.4, -1.2, 0.0, 0.5)
tackle(b, "gwen", -5.8, -1.9, -1.9, 0.3, 0.6)
put(b, "boy", 0, 0.4, 0, "worried").do("boy", "look", n, turn=0, nod=-6).do("boy", "face", n, face=SAD)
still(b, "rule_small", 0, -5.0, show=round(c, 3))
only(b, c, ["kid", "sid", "gwen"], ["boy"])
b.d["props"][0]["hide"] = round(c, 3)
b.sfx("whoosh", 0, 0.8).sfx("thud", c, 0.9).sfx("ui_error", n, 0.7)
b.shot(0, (0.4, 0, -1.4, 8.6, 4, 8.6), 0.7, 0, "chest", kick=0.3).shot(c, (0, -3, -3.4, 11.4, 6, 17.4), 0.8, 0, "chest", punch=n)

b = B("And this boy is tiny.", GROUND)
t = T(b, "tiny")
still(b, "height_chart", 0, -1.8)
put(b, "kid", 0, 0.2, 0, "worried")
put(b, "sid", 3.7, -0.6, 20, "smug"); put(b, "gwen", -3.7, -0.6, -20, "smug")
for q in ("sid", "gwen"):
    pose(b, q, 0.02, HIPS, "smug").do(q, "look", 0.1, turn=0, nod=16)
b.do("kid", "look", 0.1, turn=25, nod=-14).do("kid", "look", t, turn=-25, nod=-14).do("kid", "face", t, face="shock")
b.sfx("ui_question", 0.05, 0.6).sfx("boing", t, 0.5).shot(0, (0, 0, -1.8, 11.0, 3, 11.2), 0.7, 0, "chest", punch=t)
b = B("He's thirteen.", GROUND)
t = T(b, "thirteen")
put(b, "kid", 0, 0, 8, "happy")
pose(b, "kid", 0.03, HIPS, "happy")
soccer(b, (0, b.end + 0.1, (-1.5, 1.0, 0), (-1.5, 1.0, 0), 0), scale=0.8)
b.sign("13", (0, -0.5, 5.2), t, None, 1.5, GOLD).sfx("ui_confirm", t, 0.9).shot(0, (0, 0, -1.0, 5.0, 3, 8.0), 0.68, 0, "chest", punch=t)

# ------------------------------------------------------------------ 2 the medicine
b = B("He needs medicine to help him grow.", DOC)
m, g = T(b, "medicine"), T(b, "grow")
put(b, "boy", 1.9, 0.6, 0, "worried").do("boy", "look", m, turn=-15, nod=-18).do("boy", "face", m, face="happy")
put(b, "doctor", -2.3, 0.0, 14, "happy")
pose(b, "doctor", 0.05, {"rarm.swing": 70, "rarm.raise": 20, "larm.swing": 20}, "happy")
pop(b, "med_bottle", 0.1, 0.6, 5.0, m, 0.62)
bounce(b, "boy", g, 0.7, "joy")
b.sfx("ui_question", 0.05, 0.5).sfx("rise", g, 0.5).shot(0, (-0.1, 0, -1.8, 9.0, 3, 11.0), 0.7, 0, "chest", punch=m)
b = B("And it costs too much.", DOC)
t = T(b, "too")
still(b, "med_bottle", 3.0, 0.2, s=1.0)
put(b, "boy", 0.2, 0.8, 0, SAD); put(b, "mom", -2.8, 0.0, 10, "worried")
pose(b, "mom", 0.05, "shrug", "worried").do("mom", "face", t, face=SAD).do("boy", "look", t, turn=0, nod=14)
b.sign("TOO MUCH MONEY", (0, -0.6, 7.4), t, None, 0.74, RED).sfx("ui_error", t, 0.8).shot(0, (0, 0, -1.8, 10.0, 3, 11.4), 0.7, 0, "chest", punch=t)

# ------------------------------------------------------------------ 3 the big club
b = B("So he flies across the ocean,", SEA)
e = round(b.end + 0.2, 3)
b.prop("big_plane", (11, -26, 9), name="plane", scale=0.9, path=[[0, 10, -26, 0, 9.0, 0, 0.9], [e, -6, -26, 0, 12.5, 0, 0.9]])
b.sign("2000", (0, -24, 20.5), 0.05, None, 2.6, GOLD)
b.sfx("whoosh", 0, 1.0).sfx("rise", 0.1, 0.5).shot(0, (0, -26, 2, 24, 8, 26), 0.7, 0, "chest")
b = B("to try out for a giant club.", GROUND)
g = T(b, "giant")
put(b, "boy", 0.8, -4, 0, "happy").do("boy", "walk", 0.0, to=[0.4, 0.6]).do("boy", "face", g, face="shock")
still(b, "suitcase", -2.4, 0.6, s=0.62)
b.sfx("ui_question", 0.1, 0.5).sfx("thud", g, 0.9).shot(0, (-0.4, 0, -1.2, 6.4, 3, 7.6), 0.66, 0, "chest").shot(g - 0.05, (0, -12, -2, 17, 10, 20), 0.8, 0, "ground", kick=g)
b = B("The other boys can't stop him.", GROUND)
n = T(b, "can't")
dribble(b, "kid", 7.4, -5.6, 1.6, 0.0, b.end, s=K, step=0.12)
b.do("kid", "face", n, face="joy")
tackle(b, "sid", 2.4, 5.8, -1.2, 0.0, 0.45)
tackle(b, "gwen", -2.0, 1.8, -1.8, 0.25, 0.55)
tackle(b, "tri", -6.4, -2.4, -1.2, 0.7, 0.55)
b.sfx("crowd_gasp", n, 0.6).shot(0, (4.6, 0, -1.4, 8.6, 4, 8.6), 0.7, 0, "chest").shot(n - 0.03, (-1.4, 0, -1.4, 9.6, 4, 9.4), 0.7, 0, "chest", kick=n + 0.1)
b = B("The boss is sure in minutes.", GROUND)
s, m = T(b, "sure"), T(b, "minutes")
put(b, "boss", 1.4, 0, 0, "shock")
pose(b, "boss", 0.02, HEAD, "shock")
pose(b, "boss", s, FIST, "love")
pop(b, "stop_watch", -2.0, -0.2, 4.0, m, 0.62, sound="ding")
b.sfx("ui_confirm", s, 0.9).shot(0, (0, 0, -1.4, 8.4, 3, 10.0), 0.68, 0, "chest", punch=s)
b = B("But the club isn't.", GROUND)
i = T(b, "isn't")
put(b, "suit1", 2.3, 0, -8, "blank"); put(b, "suit2", -2.3, 0, 8, "blank")
for q in ("suit1", "suit2"):
    pose(b, q, 0.02, "arms_crossed", "annoyed")
    b.do(q, "look", i - 0.1, turn=24, nod=0).do(q, "look", i + 0.16, turn=-24, nod=0).do(q, "look", i + 0.42, turn=10, nod=0)
b.sign("TOO SMALL?", (0, -1.0, 8.0), i - 0.05, None, 1.25, RED).sfx("ui_error", i, 0.8).shot(0, (0, 0, -1.6, 9.6, 3, 11.6), 0.7, 0, "chest", punch=i)

# ------------------------------------------------------------------ 4 no contract
b = B("Three months go by.", GROUND)
a1, a2 = b.end * 0.34, b.end * 0.67
for lib, t0, t1 in (("calendar_oct", 0, a1), ("calendar_nov", a1, a2), ("calendar_dec", a2, None)):
    still(b, lib, 0, -2.4, 1.2, s=0.95, show=round(t0, 3), **({"hide": round(t1, 3)} if t1 else {}))
    b.sfx("cloth", t0 + 0.02, 0.9)
put(b, "boy", 0.9, 1.4, 0, "happy").do("boy", "face", a1, face="worried").do("boy", "face", a2, face=SAD)
still(b, "suitcase", -1.5, 1.4, s=0.6)
b.sfx("ui_drop", a2, 0.6).shot(0, (0, -1, -1.8, 10.0, 3, 14.6), 0.76, 0, "chest")
b = B("No contract.", GROUND)
n = T(b, "contract")
put(b, "boy", 0, 0, 0, SAD)
pose(b, "boy", 0.02, "shrug", SAD)
b.sign("NO CONTRACT", (0, -0.6, 5.4), n - 0.05, None, 0.66, RED).sfx("ui_error", n, 0.8).shot(0, (0, 0, -1.0, 6.0, 3, 7.8), 0.68, 0, "chest", punch=n)
b = B("It's time to go home.", GROUND)
t = T(b, "time")
put(b, "boy", 1.4, 0, 0, SAD)
still(b, "suitcase", -1.0, 0.4, s=0.62)
pop(b, "flight_ticket", 0, -0.8, 5.4, t, 0.9, sound="ui_drop")
b.do("boy", "wave", T(b, "home") - 0.1, face="cry").shot(0, (0, 0, -1.2, 7.8, 3, 11.0), 0.7, 0, "chest", punch=t)

# ------------------------------------------------------------------ 5 the napkin
b = B("The boss has to sign him, now!", CAFE)
n = T(b, "now")
still(b, "cafe_table", 0, 0.5)
put(b, "boss", 0, -2.2, 0, "worried").do("boss", "sit", -0.9, on="chair")
cycle(b, "boss", ({"arms.swing": [76, 60]}, {"arms.swing": [60, 76]}), 0.04, n - 0.05, 0.14, "worried")
pose(b, "boss", n, {"arms.swing": [158, 158], "arms.raise": [-26, -26], "head.nod": -4}, "scream")
b.sign("RIGHT NOW!", (0, -3.0, 8.4), n, None, 0.95, RED).sfx("bell_ring", 0.02, 0.6).sfx("thud", n, 1.0)
b.shot(0, (0, 0, -0.6, 8.8, 4, 10.4), 0.7, 0, "chest", kick=n)
b = B("But he has no paper.", CAFE)
p = T(b, "paper")
put(b, "boss", 0, 0, 0, "worried")
cycle(b, "boss", ({"arms.swing": [14, 40], "arms.raise": [26, -10], "head.nod": 16}, {"arms.swing": [40, 14], "arms.raise": [-10, 26], "head.nod": 16}), 0.02, p - 0.05, 0.15, "worried")
pose(b, "boss", p, "shrug", "shock").do("boss", "look", p, turn=0, nod=0)
b.sign("NO PAPER!", (0, -0.8, 8.0), p, None, 0.9, RED).sfx("cloth", 0.05, 0.9).sfx("cloth", 0.4, 0.9).sfx("ui_error", p, 0.8).shot(0, (0, 0, -1.4, 7.6, 3, 11.0), 0.7, 0, "chest", punch=p)
b = B("So he grabs a napkin.", CAFE)
g, n = T(b, "grabs"), T(b, "napkin")
still(b, "cafe_table", 0, 0.5)
put(b, "boss", 0, -2.2, 0, "shock").do("boss", "sit", -0.9, on="chair")
pose(b, "boss", g, {"rarm.swing": 150, "rarm.raise": 20, "larm.swing": 50}, "joy")
pop(b, "napkin_blank", 2.7, -1.2, 4.9, g + 0.05, 0.62, sound="ding")
b.sfx("whoosh", g, 0.9).sfx("ui_confirm", n, 0.8).shot(0, (0.9, 0, -0.6, 8.6, 4, 10.4), 0.7, 0, "chest", punch=n)
b = B("He writes the deal on it.", CAFE)
d = T(b, "deal")
put(b, "boss", 0, -1.2, 0, "happy").do("boss", "look", 0, turn=0, nod=14)
pose(b, "boss", 0.02, {"rarm.swing": 60, "rarm.raise": -16, "larm.swing": 50}, "happy")
still(b, "napkin_blank", 0, 1.0, -0.3, s=0.66, hide=round(d, 3)); still(b, "napkin_deal", 0, 1.0, -0.3, s=0.66, show=round(d, 3))
W = [[0, 1.5, 1.5, 0, 2.0, 24, 0.5]]
while W[-1][0] < b.end + 0.2:
    i = len(W)
    W.append([round(i * 0.085, 3), 1.5 - 2.8 * ((i * 0.16) % 1), 1.5, 0, 2.0 - 0.32 * int(i * 0.16) + (0.14 if i % 2 else 0), 24, 0.5])
b.prop("big_pen", (1.5, 1.5, 2.0), name="pen", scale=0.5, path=W)
for q in range(5):
    b.sfx("ui_scratch", 0.05 + q * 0.2, 0.7)
b.shot(0, (0, 0, -1.6, 6.8, 3, 9.4), 0.7, 0, "chest", punch=d)
b = B("And signs!", CAFE)
s = T(b, "signs")
put(b, "boss", 1.9, -0.6, 0, "joy"); put(b, "boy", -2.0, 0.2, 0, "joy")
pose(b, "boss", 0.02, UPS, "joy"); pose(b, "boy", 0.02, UPS, "joy")
bounce(b, "boy", s, 0.9, "joy")
pop(b, "napkin_signed", 0, -1.6, 5.6, 0.02, 0.95, sound="punch")
b.sfx("ding", s, 1.0).shot(0, (0, 0, -1.4, 9.0, 3, 13.2), 0.74, 0, "chest", kick=s)

# ------------------------------------------------------------------ 6 he grows
b = B("The club pays for the medicine.", DOC, not_shown={"club": "the boss of the club is in the picture"})
p = T(b, "pays")
still(b, "med_bottle", 0, 0.0, s=1.0)
put(b, "boy", 2.7, 0.6, 0, "happy"); put(b, "boss", -3.1, 0.0, 6, "happy")
pose(b, "boss", p, {"rarm.swing": 120, "rarm.raise": 14, "larm.swing": 10}, "joy")
pose(b, "boy", p, UPS, "joy")
bounce(b, "boy", T(b, "medicine"), 0.8, "joy")
b.sign("PAID", (0, -0.4, 6.6), p, None, 1.4, GREEN).sfx("ding", p, 0.9).shot(0, (0, 0, -1.8, 10.4, 3, 11.4), 0.72, 0, "chest", punch=p)
b = B("And the boy becomes the best in the world.", CUP)
c, w = T(b, "becomes"), T(b, "best")
put(b, "kid", 0, 0, 0, "happy"); put(b, "club", 0, 0, 0, "joy")
pose(b, "kid", 0.02, {"rleg.swing": 40, "arms.raise": [40, 40]}, "happy")
soccer(b, (0, c / 2, (-0.5, 1.6, 1.0), (-0.5, 1.6, 3.4), 0.6), (c / 2, c, (-0.5, 1.6, 3.4), (-0.5, 1.6, 1.0), 0.6), scale=0.8, hide=c)
only(b, c, ["kid"], ["club"])
pose(b, "club", c, HIPS, "smug"); pose(b, "club", w, HOLD_UP, "joy")
pop(b, "gold_ball", 0, 0.3, 5.3, w, 0.8, sound="ding")
b.fx("sparkle", c, 0, 1, 3).fx("confetti", w, 0, 0, 9).sfx("rise", c - 0.15, 0.8).sfx("crowd_cheer", c, 0.9)
b.shot(0, (0, 0, -1.4, 6.0, 3, 8.6), 0.68, 0, "chest").shot(c, (0, 0, -2.0, 7.6, 3, 12.6), 0.72, 0, "chest", kick=w)


# ------------------------------------------------------------------ 7 four lost finals
def lost(b, who, year, t, face=SAD, p=HEAD, x=2.4, t0=0.02):
    put(b, "ten", x, 0.6, 0, face); put(b, who, -x, -0.6, 0, "joy")
    early(b, "ten", p, face)
    cheer(b, who, step=0.2)
    still(b, "silver_cup", -x, -0.5, 5.6, s=0.8)
    b.sign(year, (x, -1.0, 7.2), t0, None, 1.0, WHT).sign("LOST", (x, -0.9, 9.05), t, None, 1.0, RED)
    return b.sfx("ui_error", t, 0.9).sfx("crowd_cheer", 0.0, 0.5)


b = B("But for his country, he loses a final.", CUP)
l = T(b, "loses")
put(b, "ten0", 0, 0, 0, "happy")
pose(b, "ten0", 0.03, {"rarm.swing": 70, "rarm.raise": -40}, "happy")
lost(b, "yel", "2007", l + 0.1, t0=l)
only(b, l - 0.04, ["ten0"], ["ten", "yel"])
b.d["props"][-1]["show"] = round(l - 0.04, 3)
b.shot(0, (0, 0, -1.4, 6.0, 3, 8.6), 0.68, 0, "chest").shot(l - 0.04, (0, 0, -1.8, 10.0, 3, 13.4), 0.74, 0, "chest", punch=l + 0.1)
b = B("And another.", CUP)
lost(b, "wht", "2014", 0.12, "cry", "shrug").shot(0, (0, 0, -1.8, 10.0, 3, 13.4), 0.74, 0, "chest", punch=0.12)
b = B("And another.", CUP)
lost(b, "red", "2015", 0.12, "cry", dict(SITF)).shot(0, (0, 0, -1.8, 10.0, 3, 13.4), 0.74, 0, "chest", punch=0.12)


def side(b, t, over=False, keeper=False, speed=0.28):
    """Seen from the side: he kicks at t from the left, the goal stands on the right. over = the ball flies over the bar."""
    put(b, "ten", 3.2, 0.6, 46, "furious")
    still(b, "goal_net", -4.2, -1.6, yaw=-90, s=0.82)
    end = (-8.0, -0.6, 9.8) if over else (-5.3, -2.2, 2.2)
    legs = [(0.0, t, (1.7, 1.2, 0), (1.7, 1.2, 0), 0)] if t > 0.05 else []
    rest = () if over else ((t + speed, t + speed + 0.2, end, (-5.1, -1.6, 0), 0), (t + speed + 0.2, max(b.end, t + speed + 0.3) + 0.1, (-5.1, -1.6, 0), (-5.1, -1.6, 0), 0))
    soccer(b, *legs, (t, t + speed + (0.12 if over else 0), (1.7, 1.2, 0), end, 0.4), *rest, scale=0.9, **({"hide": t + speed + 0.14} if over else {}))
    if keeper:                                               # he dives the wrong way
        put(b, "keeper", -3.0, -1.0, -40, "furious")
        b.do("keeper", "glide", t, to=[-2.9, 2.0], dur=0.3)
        pose(b, "keeper", t, {"arms.swing": [150, 150], "torso.roll": 24, "lleg.raise": 20}, "scream")
    return kick(b, "ten", t)


def spot(b, t, far=-0.4):
    """We look out of the goal (at y 3.6) at the man who kicks: the ball comes at us."""
    still(b, "goal_net", 0, 3.6, yaw=180)
    over = False
    end = (-3.0, 5.6, 1.6)
    legs = [(0.0, t, (-0.7, far + 1.3, 0), (-0.7, far + 1.3, 0), 0)] if t > 0.05 else []
    soccer(b, *legs, (t, t + 0.3, (-0.7, far + 1.3, 0), end, 0.6 if over else 0.9), *(() if over else ((t + 0.3, t + 0.55, end, (-2.9, 5.2, 0), 0), (t + 0.55, max(b.end, t + 0.6) + 0.1, (-2.9, 5.2, 0), (-2.9, 5.2, 0), 0))),
           scale=0.9, **({"hide": t + 0.34} if over else {}))
    return b


b = B("In the fourth, he misses his penalty.", CUP)
m, p = T(b, "misses"), T(b, "penalty")
side(b, m, over=True, speed=0.38)
put(b, "ten0", 0, 0, 0, "shock")
b.sign("2016", (0, -6.0, 11.4), 0.05, m + 0.6, 1.6, WHT)
only(b, p - 0.02, ["ten"], ["ten0"])
pose(b, "ten0", p, HEAD, "cry")
b.sign("MISSED", (0, -0.9, 7.6), p, None, 1.1, RED)
b.sfx("ref_whistle", 0.05, 0.6).sfx("whoosh", m + 0.05, 1.0).sfx("crowd_gasp", m + 0.2, 1.0).sfx("ui_error", p, 0.8)
b.shot(0, (-1.2, 0, -1.6, 13.4, 4, 14.4), 0.74, 0, "chest", kick=m).shot(p - 0.02, (0, 0, -1.6, 6.8, 3, 10.4), 0.7, 0, "chest", punch=p)
b.d["props"][0]["hide"] = b.d["props"][0].get("hide", round(p - 0.02, 3))
b = B("He quits.", CUP)
q = T(b, "quits")
put(b, "ten", 0, 0, 0, "cry")
early(b, "ten", SITF, "cry")
b.sign("HE QUITS", (0, -1.4, 5.6), q, None, 0.85, RED).sfx("ui_drop", 0.05, 0.9).sfx("ui_error", q, 0.6).shot(0, (0, 0.4, -0.8, 6.0, 4, 8.0), 0.68, 0, "chest")
b = B("Then he changes his mind.", CUP)
c, m = T(b, "changes"), T(b, "mind")
put(b, "ten", 0, 0, 0, SAD)
early(b, "ten", SITF, SAD)
pose(b, "ten", c, FIST, "furious")
soccer(b, (0, c, (6.5, 2.0, 0), (6.5, 2.0, 0), 0), (c, m, (6.5, 2.0, 0), (-1.2, 1.4, 0), 0.2), (m, b.end + 0.1, (-1.2, 1.4, 0), (-1.2, 1.4, 0), 0))
b.sfx("rise", c - 0.1, 0.9).sfx("crowd_cheer", c, 0.7).sfx("thud", m, 0.7).shot(0, (0, 0.4, -1.0, 6.4, 4, 8.8), 0.68, 0, "chest", punch=c + 0.1)

# ------------------------------------------------------------------ 8 the world cup final
b = B("Six years later, the World Cup final.", CUP)
w = T(b, "world")
for q, x, y in (("ten", 2.4, 0.8), ("nine", 5.6, -2.0)):
    put(b, q, x, y, 24, "furious")
for q, x, y in (("navy", -2.4, 0.8), ("keeper", -5.6, -2.0)):
    put(b, q, x, y, -24, "furious")
for q in ("ten", "nine", "navy", "keeper"):
    pose(b, q, 0.03, HIPS if q in ("ten", "navy") else "arms_crossed", "furious")
b.sign("2022", (0, -2.6, 10.6), 0.05, None, 1.9, GOLD).sign("WORLD CUP FINAL", (0, -2.5, 8.1), w, None, 0.95, WHT)
b.sfx("crowd_cheer", 0.0, 1.0).sfx("thud", w, 0.9).shot(0, (0, 0, -2.0, 12.0, 4, 15.0), 0.76, 0, "chest", kick=w)
b = B("He scores.", CUP)
s = T(b, "scores")
put(b, "ten", 0, -0.4, 0, "furious")
spot(b, 0.1)
kick(b, "ten", 0.1)
pose(b, "ten", 0.48, UPS, "joy")
b.sign("GOAL!", (0, -6.0, 10.4), 0.4, None, 2.0, GOLD).sfx("crowd_cheer", 0.36, 1.0).sfx("cloth", 0.4, 0.8).shot(0, (0, 0, -1.6, 13.4, 5, 14.0), 0.74, 0, "chest", kick=0.4)
b = B("He scores again!", CUP)
a = T(b, "again")
side(b, 0.24)
b.do("ten", "turn", a, yaw=0)
cheer(b, "ten", t0=max(a, 0.6), step=0.22)
b.sign("GOAL!", (0, -3.4, 9.8), 0.52, None, 2.0, GOLD).sfx("crowd_cheer", 0.46, 1.0).sfx("cloth", 0.5, 0.8).shot(0, (-1.2, 0, -1.6, 13.4, 4, 14.4), 0.74, 0, "chest", kick=0.5)
b = B("Three all.", CUP)
t = T(b, "all")
still(b, "score_3_3", 0, -5.0)
put(b, "ten", 2.4, 0.4, 0, "shock"); put(b, "navy", -2.4, 0.4, 0, "joy")
pose(b, "ten", 0.02, HEAD, "shock")
cheer(b, "navy", step=0.2)
b.sfx("crowd_gasp", 0.02, 1.0).sfx("ui_error", t, 0.6).shot(0, (0, -3, -1.6, 11.6, 6, 16.0), 0.78, 0, "chest", punch=0.1)
b = B("Penalties.", CUP)
still(b, "goal_net", 0, -2.6, s=0.82)
put(b, "keeper", 0, 0, 0, "furious")
cycle(b, "keeper", ({"arms.raise": [84, 84], "torso.roll": 7}, {"arms.raise": [84, 84], "torso.roll": -7}), 0.02, None, 0.15, "furious")
b.sign("PENALTIES", (0, -3.0, 8.4), 0.03, None, 1.3, RED).sfx("ref_whistle", 0.02, 0.8).shot(0, (0, 0, -1.6, 10.8, 3, 12.0), 0.72, 0, "chest", kick=0.05)
b = B("He steps up.", CUP)
s = T(b, "steps")
put(b, "ten", 0, -1.2, 0, "furious").do("ten", "walk", 0.0, to=[0, 0.4])
soccer(b, (0, b.end + 0.1, (-0.8, 2.2, 0), (-0.8, 2.2, 0), 0))
b.sfx("step_grass", s, 1.0).sfx("rise", 0, 0.7).shot(0, (0, 0.4, -0.6, 5.0, 3, 7.6), 0.67, 0, "ground")
b = B("Goal!", CUP)
side(b, 0.1, keeper=True, speed=0.2)
pose(b, "ten", 0.36, UPS, "joy")
b.sign("GOAL!", (0, -6.0, 10.4), 0.3, None, 2.2, GOLD).sfx("crowd_cheer", 0.26, 1.0).sfx("thud", 0.32, 0.8).shot(0, (-1.2, 0, -1.6, 13.4, 4, 14.4), 0.74, 0, "chest", kick=0.3)
TEAM = (("nine", 3.6, -1.6), ("eleven", -3.6, -1.6))


def champions(b, t=None, y=0.4, s=0.9):
    put(b, "ten", 0, y, 0, "joy")
    early(b, "ten", HOLD_UP, "joy")
    z = 5.15
    P = [[0, 0, y + 0.3, 0, z, 0, s], [round(b.end + 0.2, 3), 0, y + 0.3, 0, z, 0, s]] if t is None else [[0, 0, y + 0.3, 0, z, 0, s], [round(t, 3), 0, y + 0.3, 0, z, 0, s], [round(t + 0.12, 3), 0, y + 0.3, 0, z + 0.4, 0, s * 1.08],
                                                                                                        [round(t + 0.3, 3), 0, y + 0.3, 0, z, 0, s], [round(b.end + 0.2, 3), 0, y + 0.3, 0, z, 0, s]]
    b.prop("world_cup", (0, y + 0.3, z), name="cup", scale=s, path=P)
    for q, x, yy in TEAM:
        put(b, q, x, yy, 0, "joy")
    return cheer(b, *[q[0] for q in TEAM])


b = B("They win the World Cup!", CUP)
w = T(b, "world")
champions(b, t=w)
b.fx("confetti", 0.02, 0, 0, 10).fx("confetti", 0.4, 2, 0, 10).sfx("crowd_cheer", 0, 1.0).sfx("ding", w, 0.9).shot(0, (0, 0, -1.8, 10.8, 4, 13.2), 0.74, 0, "ground", kick=w)
b = B("And this really happened.", CUP)
r = T(b, "really")
champions(b)
b.sign("TRUE STORY", (0, -2.6, 12.2), r, None, 1.3, RED).sfx("thud", r, 1.0).sfx("crowd_cheer", 0.0, 0.7).fx("confetti", 0.1, 0, 0, 10)
b.shot(0, (0, 0, -1.8, 9.6, 4, 15.6), 0.77, 0, "chest", kick=r)
b = B("Lionel Messi. Twenty twenty-two.", CUP)
m, y = T(b, "messi"), T(b, "twenty")
put(b, "ten", 0, 0.8, 0, "happy")
pose(b, "ten", 0.02, HIPS, "happy").do("ten", "face", y, face="joy")
for q, x, yy in TEAM:
    put(b, q, x, yy, 0, "happy")
cheer(b, *[q[0] for q in TEAM], poses=CLAP, step=0.16, face="happy")
b.sign("LIONEL", (0, -1.0, 12.9), 0.03, None, 1.2, GOLD).sign("MESSI", (0, -1.0, 11.0), m, None, 1.2, GOLD).sign("WORLD CUP 2022", (0, -1.0, 9.0), y, None, 0.95, WHT)
b.fx("confetti", 0.05, 0, 0, 9).sfx("ui_confirm", m, 0.9).sfx("ding", y, 1.0).sfx("crowd_cheer", 0.05, 0.7)
b.shot(0, (0, 0, -2.4, 9.8, 4, 16.8), 0.76, 0, "chest", punch=y)

# ------------------------------------------------------------------ 9 the napkin is worth a fortune
b = B("And that napkin?", ROOM)
n = T(b, "napkin")
still(b, "napkin_frame", 0, -5.0, 0.6)
put(b, "b1", 3.4, 0, 0, "shock"); put(b, "b2", -3.4, 0, 0, "shock")
for q in ("b1", "b2"):
    pose(b, q, 0.03, {"arms.swing": [40, 40], "arms.raise": [30, 30]}, "shock")
b.fx("sparkle", n, 0, -3, 7).sfx("ui_question", 0.05, 0.8).sfx("sparkle", n, 0.8).shot(0, (0, -3, -1.8, 12.0, 5, 15.8), 0.77, 0, "chest", punch=n)
b = B("Sold, for over three quarters of a million pounds.", ROOM)
q3, m = T(b, "three"), T(b, "million")
CUT37 = round(m, 3)
still(b, "napkin_frame", 0, -5.0, 0.6)
put(b, "seller", 0, 0.6, 0, "scream")
pose(b, "seller", 0.02, {"rarm.swing": 60, "rarm.raise": -4}, "scream")
b.prop("gavel", (1.1, 1.8, 2.4), name="gavel", scale=0.55, path=[[0, 1.1, 1.8, 0, 3.4, 0, 0.55], [0.08, 1.1, 1.8, 0, 2.2, 0, 0.55], [0.3, 1.1, 1.8, 0, 2.6, 0, 0.55], [round(b.end + 0.2, 3), 1.1, 1.8, 0, 2.6, 0, 0.55]])
put(b, "b1", 4.2, -1.0, 0, "shock"); put(b, "b2", -4.2, -1.0, 0, "shock")
pose(b, "b1", 0.03, HEAD, "shock"); pose(b, "b2", 0.03, HEAD, "shock")
cheer(b, "b1", "b2", t0=m, step=0.24)
b.sign("SOLD!", (0, -3.8, 13.6), 0.05, q3, 1.9, RED).sign("£762,400", (0, -3.8, 13.6), q3, None, 1.45, GOLD)
b.sfx("wood_knock", 0.06, 1.0).sfx("thud", 0.06, 1.0).sfx("crowd_gasp", q3, 0.9).sfx("ding", q3, 0.9).sfx("crowd_cheer", m, 0.8)
b.shot(0, (0, -3, -1.8, 11.4, 5, 17.0), 0.8, 0, "chest", kick=0.08).shot(m, (0, -2, -1.6, 11.0, 5, 16.6), 0.79, 0, "chest", punch=m + 0.05)

# ------------------------------------------------------------------ 10 the question
b = B("So, would you have signed him?", GROUND)
y, s = T(b, "you"), T(b, "signed")
end = T(b, "him") + 0.4
put(b, "kid", 0.9, 0, 0, "happy")
still(b, "napkin_blank", -1.9, 0.4, 0.5, s=0.56)
still(b, "big_pen", -3.9, 0.8, 0.3, s=0.62)
soccer(b, (0, b.end + 0.1, (2.5, 0.8, 0), (2.5, 0.8, 0), 0), scale=0.8)
pose(b, "kid", 0.03, HIPS, "happy").do("kid", "face", y, face="worried")
pose(b, "kid", s, {"larm.swing": 76, "larm.raise": 46, "rarm.swing": 12}, "worried")
b.do("kid", "face", end, face="happy")
pose(b, "kid", end + 0.3, {"rarm.swing": 168, "rarm.raise": 12, "larm.swing": 76, "larm.raise": 46}, "joy")
bounce(b, "kid", end + 0.9, 0.7, "joy"); bounce(b, "kid", end + 1.6, 0.7, "joy")
b.sign("SIGN HIM?", (-0.3, -1.0, 7.0), y, end, 1.0, GOLD)
b.sfx("ui_question", 0.1, 0.8).sfx("ding", s, 0.7)
b.shot(0, (-0.3, 0, -1.0, 8.0, 3, 7.8), 0.66, 0, "chest", punch=y).shot(end, (-0.3, 0, -1.6, 8.8, 3, 11.4), 0.7, 0, "chest")

words_at(0.86, {0: [[0, 0.84], [CUT0, 0.67]], 10: 0.62, 12: 0.88, 15: 0.88, 16: 0.88, 17: 0.89, 18: 0.88, 29: 0.66, 35: 0.635, 36: 0.9, 37: [[0, 0.9], [CUT37, 0.68]]})
for bt in plan_writer.beats:
    bt["sizes"] = {w: K for w in ("kid", "boy") if w in bt["place"]}
used = {n for bt in plan_writer.beats for n in bt["place"]}
finish({k: v for k, v in CAST.items() if k in used}, ("buddy", "zoe"))
