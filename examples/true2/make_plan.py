"""Writes plan.json for the true story of Eric Moussambani, Sydney 2000 (no magic in this one):  python examples/true2/make_plan.py bounce/clips/true2

The facts and where they come from: scripts/true-stories/eric-facts.md."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from true_stage2 import *  # noqa: E402,F401,F403
from swim_poses import CRAWL, DOGGY, KICK, SINK  # noqa: E402

open_clip(sys.argv[1])
TREAD = [{"arms.swing": [58, 58], "arms.raise": [58, 58], "legs.swing": [16, -16], "head.nod": -6}, {"arms.swing": [58, 58], "arms.raise": [84, 84], "legs.swing": [-16, 16], "head.nod": -6}]
SLOW = [dict(p, **{"torso.pitch": 50, "head.nod": -46, "torso.roll": p["torso.roll"] * 0.8}) for p in CRAWL]
FLAP = [{"arms.swing": [150, 70], "arms.raise": [40, 50], "head.nod": -10, "torso.roll": 7}, {"arms.swing": [70, 150], "arms.raise": [50, 40], "head.nod": -10, "torso.roll": -7}]
HEAVY = [dict(p, **{"torso.pitch": 34, "head.nod": -34, "torso.roll": p["torso.roll"]}) for p in CRAWL]

# 0 the hook: one man, one gigantic pool
b = B("In this town, a man is swimming in an Olympic race.", OLY)
swim(b, "eric", CRAWL, (0, -27), (0, -15.5), 0.24, "furious", wash=1.3, loud=0.5)
b.d["props"] = [p for p in b.d["props"] if p.get("name") != "sign"]                                # room for the big words
SS.splash(b, 0.02, 3.6, -29.5, 1.1)
SS.splash(b, 0.3, -3.6, -28.5, 1.0)
b.sfx("crowd_cheer", 0, 0.5).shot(0, (0, -20.5, -4.8, 7.4, 9, 8.6), 0.52, 0, "chest").shot(b.w(7, -0.03), (0, -17.5, -2.4, 6.2, 5, 5.0), 0.42, 24, "ground")
b = B("And nobody else is in the pool.", OLY, roof=False)
swim(b, "eric", CRAWL, (0, -24), (0, -18), 0.26, "worried", wash=1.6)
b.sfx("ui_question", b.w(1), 0.7).shot(0, (0, -30, -6, 36, 40, 40), 0.66, 0, "high")

b = B("His name is Eric.", OLY)
n = b.w(3)
swim(b, "eric", TREAD, (0, -10), None, 0.34, "happy", depth=2.5)
b.do("eric", "face", n, face="joy")
b.sign("ERIC", (0, -10, 6.4), n, size=1.1, color=GOLD).sfx("ding", n, 0.7).shot(0, (0, -10, -3.9, 6.0, 4, 8.8), 0.6, 0, "chest", punch=n)
b = B("A year ago, he couldn't swim.", HOTEL)
c = b.w(4)
swim(b, "shorts", FLAP, (0, -8.6), (0, -8.0), 0.16, "terror", wash=1.3, loud=0.4, depth=2.6)
for i in range(4):
    b.do("shorts", "sink", 0.34 * i, to=3.3 if i % 2 else 2.2, dur=0.3)
for i in range(4):
    SS.splash(b, 0.1 + 0.33 * i, 1.8 if i % 2 else -1.8, -10.5, 0.8, loud=0.5)
b.sign("1 YEAR AGO", (0, -9, 8.0), 0.05, size=0.85, color=GOLD).sfx("ui_pop", 0.05, 0.6).shot(0, (0, -8, -5.2, 8.0, 6, 11.0), 0.6, 0, "chest")
b = B("And this is a true story.", OLY)
s = b.w(4)
put(b, "eric", 0, 0, 0, "happy")
pose(b, "eric", 0, {"arms.swing": [20, 20], "arms.raise": [44, 44]}, "happy")
b.do("eric", "face", s, face="joy")
b.sign("TRUE STORY", (0, 0.4, 7.4), s, size=0.68, color=RED).sfx("thud", s, 0.9).sfx("ding", s, 0.6).shot(0, (0, 0, -1.4, 6.6, 3, 9.4), 0.6, 0, "chest", punch=s)

# 5 where he came from
b = B("Eric came from Equatorial Guinea, in Africa.", HOTEL)
q = b.w(3)
b.prop("africa_map", (0, -1.0, 0), name="map")
drop_pin(b, (0, -1.0, 0), q)
put(b, "shorts", 3.6, 1.4, 0, "happy")
b.do("shorts", "wave", 0.2).do("shorts", "hide", q - 0.28)
b.sign("EQUATORIAL GUINEA", (0.0, 0.4, 6.4), q + 0.1, size=0.4, color=GOLD).sfx("sparkle", 0.05, 0.5)
b.shot(0, (0, -1, 0, 14.0, 3, 15.4), 0.68, 0, "chest").shot(q - 0.28, (0.6, -0.4, 5.2, 7.2, 1, 7.6), 0.5, 0, "chest", kick=q)
b = B("His country had no Olympic pool.", HOTEL)
o = b.w(3)
b.prop("africa_map", (0, -6.0, 0), name="map").prop("map_pin", (PIN[0], -6.0 + PIN[1], PIN[2]), name="pin", scale=1.25)
put(b, "shorts", 0, 1.0, 0, "happy")
pose(b, "shorts", o, SHRUG, "sad")
b.sign("OLYMPIC POOLS: 0", (0, 1.4, 7.7), o, size=0.5, color=RED).sfx("ui_error", o, 0.7).shot(0, (0, 1, -1.6, 7.0, 3, 9.6), 0.62, 0, "chest", punch=o)
b = B("So he trained in a little hotel pool.", HOTEL)
h = b.w(6)
swim(b, "shorts", SLOW, (0, -13.6), (0, -7.4), 0.3, "grin", t1=1.35, wash=1.1)
b.prop("lane_float", (3.9, -8.0, 0), name="duck", path=[[0.2 * i, 3.9, -8.0, 200 + 6 * i, -0.45 + (0.12 if i % 2 else 0), 0, 0.9] for i in range(12)])
b.sfx("quack", 1.2, 0.5).shot(0, (0, -11, 0, 15.0, 13, 13.0), 0.66, 0, "high").shot(h - 0.03, (0, -12, -1, 13.0, 8, 12.5), 0.62, 0, "chest")

# 8 the first twist: the real thing
b = B("Then he got to the Olympics.", OLY)
SS.walk(put(b, "shorts", 0, -1.6, 0, "joy"), "shorts", (0, 1.6), 0, b.end, sound="step_tile")
pose(b, "shorts", b.w(3), {"arms.swing": [24, 24], "arms.raise": [66, 66]}, "joy")
b.sfx("crowd_cheer", 0, 0.9).sfx("rise", 0, 0.5).shot(0, (0, 0.6, -2.0, 7.4, 3, 9.6), 0.6, 0, "chest")
b = B("And the pool was the biggest he'd ever seen.", OLY, roof=5)
g = b.w(5)
put(b, "shorts", 0, -2.0, 0, "shock")
pose(b, "shorts", 0, {"arms.swing": [40, 40], "arms.raise": [30, 30]}, "shock")
b.do("shorts", "look", 0.1, turn=38).do("shorts", "look", 0.45, turn=-38)
b.sfx("ui_question", 0.05, 0.4).sfx("crowd_gasp", g, 0.7).sfx("whoosh", g - 0.05, 0.8).shot(0, (0, -2, -1.2, 4.4, 3, 7.0), 0.6, 0, "chest").shot(g - 0.04, (0, -22, -6, 38, 50, 42), 0.7, 0, "high")
b = B("Even his shorts were wrong.", OLY)
w = b.w(4)
put(b, "shorts", 0, 0, 0, "happy")
b.do("shorts", "look", 0.15, turn=0, nod=26)
pose(b, "shorts", w, {"arms.swing": [22, 22], "arms.raise": [36, 36], "torso.pitch": 4}, "blushing")
b.do("shorts", "look", w, turn=0, nod=0)
b.sign("OOPS!", (0, 0.4, 7.4), w, size=1.0, color=RED).sfx("ui_scratch", w, 0.8).shot(0, (0, 0, -1.6, 5.8, 3, 9.2), 0.62, 0, "chest", punch=w)
b = B("A coach there gave him real trunks and goggles.", OLY)
g, t, e = b.w(3), b.w(6), b.w(8)
put(b, "coach", 2.7, 0, 24, "happy")
pose(b, "coach", 0, {"arms.swing": [70, 70], "arms.raise": [4, 4]}, "happy")
put(b, "shorts", -2.5, 0, -24, "worried")
pose(b, "shorts", g, {"arms.swing": [84, 84], "arms.raise": [6, 6]}, "shock")
x = e + 0.12
b.do("shorts", "hide", x)
b.d["place"]["eric"] = [-2.5, 0, -10]
b.do("eric", "hide", 0).do("eric", "show", x)
pose(b, "eric", x, {"arms.swing": [30, 30], "arms.raise": [92, 92]}, "joy")
fly(b, "swim_trunks", [(0, 1.9, 2.1, 3.0), (t - 0.15, 1.9, 2.1, 3.0), (t, 0.6, 2.3, 4.4), (t + 0.15, -0.9, 2.3, 4.0), (t + 0.3, -1.9, 2.1, 3.1)], "trunks", 0.8, 0, hide=round(x, 3))
fly(b, "swim_goggles", [(e - 0.3, 1.9, 2.1, 3.6), (e - 0.15, 0.7, 2.3, 5.4), (e, -1.0, 2.3, 5.4), (x, -2.3, 1.7, 4.7)], "goggles", 0.8, 0, show=round(e - 0.3, 3), hide=round(x, 3))
b.fx("sparkle", x, -2.5, 1.2, 3.4).sfx("whoosh", t - 0.1, 0.6).sfx("ui_pop", t + 0.3, 0.6).sfx("whoosh", e - 0.25, 0.6).sfx("sparkle", x, 0.9)
b.shot(0, (0, 0.6, -1.4, 9.6, 3, 9.0), 0.56, 0, "chest", punch=x)

# 12 race day
b = B("Race day.", OLY)
for i, (who, xx, f) in enumerate((("lred", 3.7, "smug"), ("eric", 0, "worried"), ("lblue", -3.7, "smug"))):
    SS.walk(put(b, who, xx, -3.0, 0, f), who, (xx, 0.2), 0.02 * i, b.end, step=0.2, sound="step_tile")
b.sign("RACE DAY", (0, 0.2, 7.8), 0.05, size=0.9, color=GOLD).sfx("crowd_cheer", 0, 1.0).sfx("thud", 0.05, 0.8).shot(0, (0, -1, -1.6, 11.4, 4, 9.8), 0.56, 0, "chest")
b = B("Three swimmers lined up.", OLY)
l = b.w(2)
for i, (who, xx, f) in enumerate((("lred", 6, "smug"), ("eric", 0, "worried"), ("lblue", -6, "smug"))):
    on_block(b, who, xx, f)
    pose(b, who, l + 0.07 * i, READY)
b.sfx("crowd_cheer", 0, 0.4).sfx("ref_whistle", l, 0.6).shot(0, (0, -104, 0, 16.4, 4, 12), 0.54, 0, "chest")
b = B("Two of them moved too early.", OLY)
m = b.w(3)
for i, (who, xx) in enumerate((("lred", 6), ("lblue", -6))):
    on_block(b, who, xx, "grin", READY)
    dive(b, who, m + 0.08 * i, xx, -97.5, 0.46)
on_block(b, "eric", 0, "worried", READY)
pose(b, "eric", m + 0.3, dict(STAND, **{"arms.swing": [40, 40], "arms.raise": [34, 34]}), "shock")
b.sfx("ui_scratch", m + 0.2, 0.7).shot(0, (0, -102, -0.6, 16.4, 8, 12), 0.54, 0, "chest", kick=m + 0.45)
b = B("They were out!", OLY)
o = b.w(2)
for who, xx in (("lred", 3.2), ("lblue", -3.2)):
    swim(b, who, TREAD, (xx, -97), None, 0.34, "shock", depth=2.6, loud=0.2)
    b.do(who, "face", o, face="sad").sign("OUT", (xx, -97, 6.2), o, size=0.95, color=RED)
b.sfx("ui_error", o, 0.9).sfx("crowd_gasp", 0, 0.7).shot(0, (0, -97, -3.4, 11.0, 3, 8.6), 0.56, 0, "chest", punch=o)
b = B("So Eric had to race alone.", OLY)
a = b.w(5)
on_block(b, "eric", 0, "worried")
b.do("eric", "look", 0.1, turn=40).do("eric", "look", 0.5, turn=-40).do("eric", "look", a, turn=0)
pose(b, "eric", a, STAND, "shock")
b.sfx("ui_question", 0.1, 0.5).sfx("gulp", a + 0.05, 0.9).shot(0, (0, -105, 0, 17.0, 4, 12), 0.52, 0, "chest").shot(b.w(2, -0.03), (0, -105.6, 1.4, 4.6, 3, 6.8), 0.6, 0, "chest", punch=a)
b = B("He dived in.", OLY)
d = b.w(1)
on_block(b, "eric", 0, "furious", READY)
dive(b, "eric", d + 0.1, 0, -96.5, 0.5, "scream", 1.1)
b.shot(0, (0, -101.5, -0.6, 8.6, 8, 10.4), 0.6, 0, "chest", kick=d + 0.53)
b = B("The first length was great.", OLY)
g = b.w(4)
swim(b, "eric", CRAWL, (0, -64), (0, -49), 0.2, "joy", wash=1.4, loud=0.5)
b.sfx("crowd_cheer", 0, 0.7).sfx("whoosh", 0.1, 0.6).sfx("ding", g, 0.6).shot(0, (0, -54, -4.2, 7.6, 11, 8.0), 0.5, 0, "chest")
b = B("But he had never swum this far before.", OLY, roof=5)
f = b.w(5)
swim(b, "eric", SLOW, (0, -52), (0, -47), 0.32, "worried", wash=1.0)
b.sfx("ui_question", f, 0.6).shot(0, (0, -49.4, -2.4, 5.8, 5, 5.0), 0.42, 0, "chest").shot(f - 0.03, (0, -34, -6, 34, 46, 40), 0.68, 0, "high")

# 20 the second twist: his body gives up, he does not
b = B("His legs went stiff.", UNDER)
l = b.w(1)
b.d["place"]["eric"] = [0, 0, 0, -7.0]
pose(b, "eric", 0, {"torso.pitch": 20, "arms.swing": [120, 60], "arms.raise": [16, 30], "legs.swing": [18, -18]}, "worried")
i, t = 0, l
while t < b.end:
    pose(b, "eric", t, {"arms.swing": [150, 110] if i % 2 else [110, 150], "arms.raise": [26, 26], "legs.swing": [4 if i % 2 else -2, -2 if i % 2 else 4], "legs.raise": [3, 3], "torso.pitch": 6}, "pain")
    i, t = i + 1, t + 0.09
b.do("eric", "sink", l, to=-5.8, dur=round(b.end - l, 3))
for k in range(3):
    SS.bubble(b, 2.0 - 2.0 * k, -1.5, 6.0 + k, 0.1 + 0.2 * k, 7.0, 0.8)
b.sfx("bubbles", 0, 0.9).sfx("hit_soft", l, 0.6).shot(0, (0, 0, 4.6, 6.4, 3, 8.4), 0.6, 0, "ground", punch=l)
b = B("He got slower.", OLY)
swim(b, "eric", SLOW, (0, -30), (0, -28.4), 0.4, "pain", wash=0.8)
b.sfx("ui_drop", b.w(2), 0.6).shot(0, (0, -29.2, -2.4, 6.0, 5, 5.2), 0.44, 26, "chest")
b = B("And slower.", OLY)
swim(b, "eric", HEAVY, (0, -28), (0, -27.4), 0.55, "terror", wash=0.7, depth=2.2)
b.sfx("ui_drop", b.w(1), 0.8).shot(0, (0, -27.7, -2.6, 4.8, 4, 5.0), 0.5, -22, "chest")
b = B("People were scared he wouldn't make it.", OLY)
s = b.w(2)
SS.foam(b, [(0, 1.4, -30), (b.end + 0.1, 1.4, -29)], 1.0)
for i, (who, xx, y) in enumerate((("mia", 4.0, 0.4), ("coach", 0, -0.4), ("ben", -4.0, 0.4))):
    put(b, who, xx, y, 0, "worried")
    pose(b, who, s + 0.08 * i, WORRY if who != "coach" else "hands_on_head", "terror" if i % 2 else "shock")
b.sfx("crowd_gasp", s, 1.0).shot(0, (0, 0, -1.6, 12.4, 4, 9.4), 0.54, 0, "chest")
b = B("Then the crowd began to roar.", OLY)
r = b.w(5)
for i, (who, xx, y) in enumerate((("mia", 4.0, 0.4), ("coach", 0, -0.4), ("ben", -4.0, 0.4))):
    put(b, who, xx, y, 0, "shock")
    cheer(b, who, 0.12 + 0.09 * i, i)
b.sfx("crowd_cheer", 0.05, 1.0).sfx("crowd_cheer", r - 0.1, 1.0).sfx("crowd_sing", 0.1, 0.5).shot(0, (0, 0, -1.8, 12.4, 4, 9.8), 0.56, 0, "chest").shot(b.w(2, -0.02), (0, -106, 0, 26, 8, 20), 0.6, 0, "chest", kick=r)
b = B("He touched the wall!", OLY)
w = b.w(3)
swim(b, "eric", SLOW, (0, -8.4), (0, -6.3), 0.3, "furious", t1=w - 0.05, depth=2.1, wash=1.1)
b.d["do"] = [k for k in b.d["do"] if not (k["do"] == "pose" and k["at"] > w - 0.12)]
pose(b, "eric", w - 0.1, {"torso.pitch": 20, "larm.swing": 60, "larm.raise": 40, "rarm.swing": 118, "rarm.raise": -4, "head.nod": -14, "torso.roll": 0}, "scream")
b.do("eric", "face", w + 0.2, face="joy")
SS.splash(b, w, -2.6, -7.4, 0.6)
b.sfx("thud", w, 1.0).sfx("crowd_cheer", w, 1.0).shot(0, (0, -5.6, -2.8, 5.6, 3, 7.0), 0.56, 0, "chest", kick=w)
b = B("It was the slowest hundred metres in Olympic history.", OLY)
s = b.w(3)
b.prop("time_board", (0, -1.2, 0), name="board")
put(b, "eric", 3.0, 1.8, 0, "pain")
for i in range(5):
    pose(b, "eric", 0.38 * i, dict(PANT, **{"torso.pitch": 28 if i % 2 else 20}), "dizzy")
b.sfx("ui_confirm", s, 0.6).sfx("ding", b.w(4), 0.7).shot(0, (0, 0, -0.6, 13.6, 4, 13.4), 0.62, 0, "chest").shot(b.w(4, -0.03), (0, -1, 0.6, 13.4, 1, 12.4), 0.5, 0, "chest", punch=b.w(4) + 0.1)
b = B("And he won his race!", OLY)
w = b.w(2)
put(b, "eric", 0, 0, 0, "shock")
pose(b, "eric", 0, {"arms.swing": [20, 20], "arms.raise": [40, 40]}, "shock")
cheer(b, "eric", w)
b.sign("1ST!", (0, 0.4, 7.9), w, size=1.2, color=GOLD).sfx("crowd_cheer", 0, 1.0).sfx("ding", w, 0.9).sfx("sparkle", w, 0.7)
confetti(b, w)
b.shot(0, (0, 0, -1.6, 6.4, 3, 9.8), 0.62, 0, "chest", punch=w)

# 28 and then?
b = B("But Eric didn't stop there.", HOTEL, "dusk")
swim(b, "eric", CRAWL, (0, -14), (0, -7.2), 0.22, "furious", wash=1.3, loud=0.5)
b.sfx("whoosh", 0.05, 0.6).shot(0, (0, -9.6, -4.4, 8.0, 9, 9.0), 0.54, 0, "chest")
b = B("Four years later, he was almost twice as fast.", TOWNPOOL)
f = b.w(5)
swim(b, "eric", CRAWL, (0, -31), (0, -9.5), 0.14, "joy", t1=f, wash=1.6, loud=0.5)
b.prop("then_now", (0, 24, 0), name="board")
b.sfx("whoosh", 0.05, 1.0).sfx("whoosh", 0.7, 0.8).sfx("ding", f, 0.8).sfx("ui_confirm", b.w(8), 0.7)
b.shot(0, (0, -16, -4.4, 8.4, 13, 9.0), 0.54, 0, "chest").shot(f - 0.03, (0, 24.4, 0.2, 14.0, 1, 13.4), 0.54, 0, "chest")
b = B("Then he became the coach of his country's team.", TOWNPOOL)
c, t = b.w(4), b.w(8)
put(b, "boss", 4.6, 0.6, 14, "happy")
pose(b, "boss", c - 0.1, {"rarm.swing": 118, "rarm.raise": -14, "larm.swing": 20, "larm.raise": 40}, "happy")
pose(b, "boss", t, {"larm.swing": 40, "larm.raise": 60, "rarm.swing": 160, "rarm.raise": 12}, "joy")
for i, (who, xx, y) in enumerate((("kid1", 0.4, -0.4), ("kid2", -2.8, 0.4), ("kid3", -6.0, -0.4))):
    put(b, who, xx, y, 0, "happy")
    cheer(b, who, t + 0.07 * i, i)
b.sfx("ref_whistle", c - 0.05, 0.7).sfx("crowd_cheer", t, 0.5).shot(0, (4.0, 0.4, -1.6, 6.0, 3, 9.2), 0.6, 0, "chest").shot(b.w(6, -0.03), (-0.7, 0, -3.4, 14.2, 3, 10.0), 0.54, 0, "chest")
b = B("Eric Moussambani. Sydney, two thousand.", OLY)
y = b.w(2)
b.prop("eric_board", (0, -4 + 2.4, 0), name="board")
put(b, "eric", 3.4, 1.4, 0, "happy")
pose(b, "eric", 0, {"rarm.swing": 160, "rarm.raise": 20}, "happy")
b.do("eric", "wave", 0.3).do("eric", "face", y, face="joy")
confetti(b, 0.05, 14.0, -1)
b.sfx("sparkle", 0, 0.8).sfx("ding", y, 0.9).sfx("crowd_cheer", 0, 0.7).shot(0, (0, -1, -0.8, 14.0, 4, 14.2), 0.64, 0, "chest")

# 33 the tease
b = B("But how do you win an Olympic marathon with no shoes on?", ROAD)
m, n = b.w(7), b.w(9)
b.prop("run_shoes", (2.5, 0.2, 0), name="shoes", yaw=10, scale=0.9, show=round(n - 0.04, 3))
go(b, "runner", (0, -14.0), (0, -0.4), 0, n - 0.1, step=0.17, lift=46, face="happy", dust=False, loud=0.6)
pose(b, "runner", n - 0.06, STAND, "happy")
b.do("runner", "look", n, turn=8, nod=16)
for i in range(3):
    pose(b, "runner", n + 0.12 + 0.2 * i, {"rleg.swing": 0 if i % 2 else 34, "arms.raise": [30, 30]})
b.do("runner", "look", n + 0.62, turn=0, nod=-8).do("runner", "face", n + 0.55, face="shock")
b.sfx("ui_question", 0.1, 0.5).sfx("ui_question", n + 0.55, 0.8).shot(0, (0, -8, -1.4, 7.0, 9, 9.6), 0.56, 0, "chest").shot(n - 0.04, (0.9, -0.2, -1.9, 6.0, 3, 8.6), 0.58, 0, "chest", punch=n + 0.55)

finish()
