"""Writes plan.json for "Fetch!", episode 5 (the last) of the tennis series:
    python examples/tennis5/make_plan.py bounce/clips/tennis5
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from tennis_staging import *  # noqa: E402,F403

open_clip(sys.argv[1])
CAST = dict(specs="specs", specsg="specs_glasses", jax="jax", jax2="jax", mum="mom", umpire="mulligan", baker="lunchlady", baker1="lunchlady", teacher="teacher", teacher1="teacher",
            bare="postman_bare", postman="fogg", mia="mia", kai="kai", milo="milo", lily="lily")
DUSK = dict(look="dusk")
crew = ("mum", "baker", "bare", "mia", "kai")
ROW = dict(mum=(0, 0.6, 0), baker=(2.8, -1.0, 0), bare=(-2.8, -1.0, 0), mia=(4.9, -4.4, 0), kai=(-4.9, -4.4, 0))
CH = (9.2, -13.5, 0)


# ------------------------------------------------------------------ the opening and the rule
b = B("In this town, when the umpire says", HILL)
dog(b, [(0, -3.4, -5.0, -66), (b.end, -0.4, -3.6, -66)], 1.55, carry="school_mini", carry_scale=0.4, reach=1.75)
b.sfx("bark", 0.05, 0.9).sfx("whoosh", 0, 0.8).sfx("thud", 0.3, 0.7).sfx("thud", 0.8, 0.7).sfx("rise", 0.0, 0.5)
faces(b, umpire="scream").at(umpire=(-9.5, -3.2, 90)).do("umpire", "run", 0.1, to=[-4.6, -1.6])
b.sign("PART 5", (1.6, -9, 13.0), 0.3, None, 1.2, GOLD)
b.shot(0, (1.5, -4, 0, 14.6, 6, 10.8), 0.64, 0, "ground", kick=0.3, amount=0.12)
b = B("game, set and match, it's over. Whatever is out stays out. Forever.", COURT)
g, st, m, o, w, f = 0, T(b, "set"), T(b, "match"), T(b, "over"), T(b, "whatever"), T(b, "forever")
faces(b, umpire="angry").at(umpire=CH).do("umpire", "sit", -0.9, on="chair")
for t, e, word in ((g, st, "GAME"), (st, m, "SET"), (m, w - 0.03, "MATCH")):
    b.sign(word, (9.2, -14.6, 13.4), t, e, 0.85, WHT).sfx("thud", t, 1.0)
b.sfx("ui_error", o, 0.7)
b.prop("school_mini", (0, -4, 0), name="school", scale=0.42, show=round(w - 0.03, 3)).prop("bike", (4.0, -1.6, 0), name="bike", yaw=90, show=round(w - 0.03, 3)).prop("bathtub", (-3.6, -1.6, 0), name="tub", scale=0.55, show=round(w - 0.03, 3))
b.sign("OUT!", (0, -4.4, 6.6), T(b, "out"), None, 1.3, RED).sfx("thud", T(b, "out"), 0.9)
puff(b, f, 0, -2.6, 1.3)
puff(b, f + 0.05, 4.0, -0.6, 1.0)
puff(b, f + 0.1, -3.6, -0.6, 1.0)
b.shot(0, (9.2, -13.5, 5.6, 6.0, 3, 8.8), 0.68, 0, punch=st).shot(o - 0.2, (9.2, -13.5, 6.4, 4.6, 3, 5.4), 0.66, 0).shot(w - 0.03, (0, -3, 0, 11.6, 5, 8.6), 0.6, 0, "chest", kick=f)
b = B("That dog has my whole school in his mouth. And he's bringing it back.", HILL)
s, a, k = T(b, "school"), T(b, "and"), T(b, "back")
faces(b, specs="scream").at(specs=(1.7, 0.8, 0)).do("specs", "look", a, turn=30, nod=0).do("specs", "hide", 0).do("specs", "show", a - 0.04).do("specs", "face", k, face="joy")
dog(b, [(0, -7, -8.8, -66), (1.2, -2.6, -6.5, -66), (a - 0.04, -0.4, -5.2, -66)], 1.55, hide=a - 0.04, carry="school_mini", carry_scale=0.4, reach=1.75)
dog(b, [(a - 0.04, -13, -8, -72), (b.end, -6.4, -5.6, -72)], 1.35, name="ace2", show=a - 0.04, carry="school_mini", carry_scale=0.36, reach=1.8)
pose(b, "specs", a, "hands_on_head", "scream")
b.sfx("bark", 0.05, 0.9).sfx("whoosh", 0, 0.8).sfx("thud", 0.3, 0.7).sfx("thud", 0.8, 0.7).sfx("rise", 0.0, 0.5).sfx("sparkle", k, 0.8)
b.shot(0, (-0.6, -7, 0, 15.0, 6, 9.6), 0.64, 0, "ground", kick=0.3, amount=0.12).shot(1.2, (2.4, -5, 0, 13.6, 6, 9.0), 0.62, 0, "ground", punch=s).shot(a - 0.04, (-1.2, -1.5, 0, 11.6, 5, 9.0), 0.62, 0, punch=k)

# ------------------------------------------------------------------ still out there
b = B("The first baker is still out there.", EMPTY_COURT, not_shown={"baker": "the first baker, alone"})
s = T(b, "still")
faces(b, baker1="worried").at(baker1=(0, 0, 0)).sign("1", (0, -0.6, 7.6), 0, None, 0.65, GOLD)
pose(b, "baker1", s, {"rarm.swing": 150, "rarm.raise": -20}, "scream")
b.do("baker1", "wave", s, face="scream").sfx("ui_drop", 0.05, 0.5).shot(0, (0, 0, 0, 7.6, 3, 8.8), 0.6, 0, amount=0.3)
b = B("So is my real teacher.", EMPTY_COURT)
t = T(b, "teacher")
faces(b, teacher1="angry").at(teacher1=(0, 0, 0)).sign("1", (0, -0.6, 7.4), 0, None, 0.65, GOLD).do("teacher1", "hold", 0, item="homework")
pose(b, "teacher1", t - 0.1, {"rarm.swing": 96}, "furious").sfx("ui_drop", 0.05, 0.4).shot(0, (0, 0, 0, 6.8, 3, 8.2), 0.62, 0, amount=0.3)
b = B("So is the real moustache.", EMPTY_COURT)
m = T(b, "moustache")
hopper(b, "moustache", [(0, 1.6, 1.0), (b.end + 0.1, -0.8, 1.0)], 2.6, 0.7, 0.14, z0=1.0).sign("1", (0, -0.8, 5.4), 0, None, 0.6, GOLD).sfx("boing", 0.1, 0.5).sfx("boing", m, 0.7).shot(0, (0.2, 0.8, 0, 6.2, 3, 6.0), 0.6, 0, amount=0.3)

# ------------------------------------------------------------------ but me
b = B("But me? Nobody even knows I'm here. Mum forgot me. Jax forgot me.", COURT)
n, h, m, f, j, f2 = T(b, "nobody"), T(b, "here"), T(b, "mum"), T(b, "forgot"), T(b, "jax"), T(b, "forgot", 0, 2)
c, d = m - 0.05, j - 0.05
faces(b, specs="sad", mia="happy", kai="happy", mum="blank", jax="blank").at(specs=(0, 0, 0), mia=(-8, 2.4, 0), kai=(8, -3.4, 0), mum=(-3.5, -0.4, 0), jax=(-3.5, -0.4, 0))
b.do("specs", "wave", 0.03, face="happy").do("specs", "face", n, face="sad")
b.do("mia", "walk", n - 0.1, to=[8, 2.4]).do("kai", "walk", n - 0.1, to=[-8, -3.4])
b.do("mum", "hide", 0).do("mum", "show", c).do("mum", "hide", d).do("jax", "hide", 0).do("jax", "show", d).do("specs", "turn", c, yaw=0)
b.do("mum", "look", f, turn=-40, nod=0).do("jax", "look", f2, turn=-40, nod=0) .do("specs", "look", c, turn=34, nod=0)
b.do("specs", "face", f, face="teary").do("specs", "face", f2, face="sob").sfx("ui_drop", f, 0.7).sfx("ui_drop", f2, 0.8)
for q, t in (("mum", c), ("jax", d)):
    b.do(q, "face", t, face="blank")
b.shot(0, "specs", 0.9, 5).shot(n - 0.05, (0, 0, 0, 9.0, 4, 8.0), 0.6, 0, amount=0.2).shot(c, (-1.4, 0, 0, 8.4, 3, 7.0), 0.62, 0, punch=f).shot(d, (-1.4, 0, 0, 8.0, 3, 6.6), 0.64, 0, punch=f2)
b = B("And at sunset, the umpire was going to say it. Game. Set. Match.", COURT, **DUSK)
s, u, g, e, m = T(b, "sunset"), T(b, "umpire"), T(b, "game"), T(b, "set"), T(b, "match")
faces(b, umpire="angry").at(umpire=CH).do("umpire", "sit", -0.9, on="chair").do("umpire", "face", m, face="furious")
b.prop("sun_big", (0, -31, 13), name="sun", scale=1.3, hide=round(u - 0.05, 3), path=[[0, 0, -31, 0, 17, 0, 1.3], [u, 0, -31, 0, 11.5, 0, 1.3]])
for i, (t, word) in enumerate(((g, "GAME"), (e, "SET"), (m, "MATCH"))):
    b.sign(word, (9.2, -14.6, 13.4), t, (e, m, None)[i], 1.1, RED).sfx("thud", t, 1.0)
b.shot(0, (0, -30, 0, 24, 6, 26), 0.7, 0, "ground", amount=0.3).shot(u - 0.05, (9.2, -13.5, 0, 8.2, 3, 13.4), 0.68, 0, "ground").shot(g - 0.05, (9.2, -13.5, 5.6, 6.0, 3, 8.8), 0.68, 0, punch=e)

# ------------------------------------------------------------------ the old ball
b = B("Then I found something under the bench.", COURT)
f, u = T(b, "found"), T(b, "under")
faces(b, specs="sus").at(specs=(-5.4, -8.6, 0)).do("specs", "look", 0.05, turn=38, nod=14).do("specs", "face", u, face="shock")
ball(b, (0, b.end + 0.1, (-8.4, -9.6, 0), (-8.0, -9.4, 0), 0), scale=1.7, spin=60)
b.fx("sparkle", u, -8.0, -8.6, 1.7, 0.6).sfx("sparkle", u, 0.9).shot(0, (-7.2, -9.6, 0, 9.6, 4, 7.0), 0.62, 0, amount=0.2).shot(u - 0.05, (-8.2, -9.6, 0, 5.0, 3, 3.4), 0.6, 0, punch=T(b, "bench"))
b = B("An old, chewed tennis ball. It had a name on it. Ace. Jax's dog. The dog I called out.", COURT)
c, i, n, a, j, d, o = T(b, "chewed"), T(b, "it"), T(b, "name"), T(b, "ace"), T(b, "jax's"), T(b, "the"), T(b, "called")
faces(b, specs="shock").at(specs=(1.4, -0.8, 0)).do("specs", "look", 0.05, turn=36, nod=10)
b.prop("ace_ball", (-1.6, 0.4, 1.4), name="aceball", yaw=0, hide=round(j - 0.04, 3), path=[[0, -1.6, 0.4, -50, 1.5, 0, 0.75], [n, -1.6, 0.4, -50, 1.5, 0, 0.75], [a, -1.6, 0.4, 0, 1.5, 0, 0.85], [b.end + 0.1, -1.6, 0.4, 0, 1.5, 0, 0.85]])
b.sfx("ding", a, 1.0).fx("sparkle", a, -0.4, 1.6, 4.6, 0.5)
dog(b, [(0, -1.4, 0.2, 0)], 1.1, wag=6, show=j - 0.04).do("specs", "face", j, face="worried").do("specs", "face", o, face="teary").do("specs", "look", o, turn=0, nod=8)
b.sign("OUT!", (-1.4, -0.8, 5.6), o, None, 0.75, RED).sfx("ui_drop", o, 0.9).sfx("bark", j, 0.6)
b.shot(0, (0, 0, 0, 7.4, 3, 6.6), 0.62, 0, amount=0.2).shot(i - 0.04, (-1.6, 0.4, 0.6, 4.6, 3, 4.6), 0.62, 0, punch=a).shot(j - 0.04, (0, 0, 0, 7.4, 3, 6.8), 0.62, 0, amount=0.2, punch=o)
b = B("And I thought, what does a dog do with a ball?", COURT, not_shown={"dog": "Ace's ball in a thought"})
t, w, d, e = T(b, "thought"), T(b, "what"), T(b, "dog"), T(b, "ball")
faces(b, specs="sus").at(specs=(0, 0, 0))
pose(b, "specs", t - 0.05, "think", "sus")
b.do("specs", "face", e, face="grin").sign("?", (1.6, -0.8, 7.0), w, e - 0.03, 0.55, GOLD).prop("ace_ball", (-1.7, -0.4, 5.6), name="aceball", scale=0.55, show=round(w, 3)).sign("!", (1.6, -0.8, 7.0), e, None, 0.6, GREEN).sfx("ui_question", w, 0.6).sfx("ding", e, 1.0)
b.fx("sparkle", d, -1.7, 0.8, 7.0, 0.4).shot(0, "specs", 0.8, 5).shot(w - 0.05, (0, 0, 1.6, 5.8, 3, 6.6), 0.66, 0, amount=0.3, punch=e)
b = B("So I made a plan.", COURT)
p = T(b, "plan")
faces(b, specs="sus").at(specs=(0, 0, 0))
pose(b, "specs", p - 0.08, FINGER, "grin").sfx("ding", p, 1.0).shot(0, "specs", 0.88, -5, punch=p)

# ------------------------------------------------------------------ the last point
b = B("The whole town came to watch the last point.", COURT, not_shown={"point": "LAST POINT on a sign"}, **DUSK)
c = T(b, "watch") - 0.1
faces(b, **{n: "blank" for n in crew}).at(**ROW)
for i, n in enumerate(crew):
    b.do(n, "hop", 0.05 + 0.1 * i, face="happy")
b.sfx("crowd_cheer", 0.02, 0.8).sign("LAST POINT", (0, -34, 13), T(b, "last"), None, 2.4, GOLD).shot(0, (0, 0, 0, 9.4, 4, 8.6), 0.6, 0, "ground").shot(c, (0, -36, 2, 26, 8, 20), 0.75, 0, "ground")
b = B('"Who\'s playing?" said the umpire. "Me," I said.', COURT, **DUSK)
u, m = T(b, "umpire"), T(b, "me")
c = m - 0.12
holds(faces(b, umpire="sus", specs="happy"), "specs").at(umpire=CH, specs=(0, 0, 0)).do("umpire", "sit", -0.9, on="chair").do("umpire", "look", 0.1, turn=30, nod=14).do("umpire", "look", u, turn=-30, nod=14)
pose(b, "specs", m, {"larm.swing": 160, "larm.raise": 10}, "worried").sfx("ui_question", 0.1, 0.6).shot(0, (9.2, -13.5, 5.8, 5.4, 3, 6.4), 0.66, 0, amount=0.25).shot(c, (0, 0, 0, 7.2, 3, 8.4), 0.62, 0, punch=m)
b = B('"Who\'s he?" said everybody.', COURT, **DUSK)
e = T(b, "everybody")
faces(b, **{n: "blank" for n in crew}).at(**ROW)
for i, n in enumerate(crew):
    pose(b, n, 0.03 + 0.05 * i, "shrug", "sus")
    x, y = ROW[n][:2]
    b.sign("?", (x, y - 0.4, 7.2), 0.1 + 0.08 * i, None, 0.5, GOLD).sfx("ui_pop", 0.1 + 0.08 * i, 0.5)
b.sfx("crowd_gasp", 0.05, 0.6).shot(0, (0, 0, 0, 9.4, 4, 8.6), 0.6, 0, amount=0.3, punch=e)
b = B("I threw Ace's ball up. And I hit it as hard as I could.", COURT, **DUSK)
t, u, h, hd = T(b, "threw"), T(b, "up"), T(b, "hit"), T(b, "hard")
c = T(b, "and") - 0.04
holds(faces(b, specs="sus"), "specs").at(specs=(0, 0, 0))
pose(b, "specs", t, {"larm.swing": 165, "rarm.swing": 40, "head.nod": -10}, "furious")
AB = [[0, 1.6, 0.8, 0, 3.0, 0, 0.45], [t, 1.6, 0.8, 0, 3.4, 0, 0.45], [u + 0.1, 0.9, 0.8, 10, 8.4, 0, 0.45], [c, 0.6, 0.8, 14, 9.6, 0, 0.45], [h, -0.8, 1.0, 0, 6.4, 0, 0.45]]
pose(b, "specs", h - 0.25, BACK, "furious")
pose(b, "specs", h, TOP, "scream")
pose(b, "specs", h + 0.16, THRU, "scream")
b.prop("ace_ball", (1.6, 0.8, 3), name="aceball", scale=0.45, path=[[round(k[0], 3)] + k[1:] for k in AB] + [[round(hd + 0.35, 3), -6, -14, 0, 26, 0, 0.45], [b.end + 0.1, -9, -26, 0, 40, 0, 0.45]])
b.fx("impact", h, -0.8, 1.6, 7.2).sfx("racket_hit", h, 1.0).sfx("punch", h, 1.0).sfx("rise", t, 0.6).sfx("whoosh", h + 0.05, 1.0)
b.shot(0, (0.4, 0, 0, 7.2, 3, 10.4), 0.62, 0, "ground").shot(c, (0, 0, 0, 7.6, 3, 9.6), 0.62, 0, "ground", kick=h)
b = B("Over the net. Over the crowd. Over the edge of the town.", COURT, **DUSK)
n, c, e = T(b, "over"), T(b, "over", 0, 2), T(b, "over", 0, 3)
b.prop("ace_ball", (4, -8, 6), name="aceball", scale=0.7, hide=round(c - 0.04, 3), path=[[0, 3.6, -9, 0, 8.4, 0, 0.7], [c, -3.4, -14, 30, 6.4, 0, 0.7]])
b.prop("ace_ball", (4, -8, 6), name="aceball2", scale=1.4, show=round(c - 0.04, 3), hide=round(e - 0.04, 3), path=[[c - 0.04, 9, -30, 0, 15, 0, 1.4], [(c + e) / 2, 0, -33, 20, 19.5, 0, 1.4], [e, -9, -36, 40, 18, 0, 1.4]])
b.prop("ace_ball", (4, -8, 6), name="aceball3", scale=1.7, show=round(e - 0.04, 3), path=[[e - 0.04, 6, -16, 0, 15, 0, 1.7], [e + 0.35, 2.4, -26, 20, 30, 0, 1.7], [e + 0.8, -1.0, -46, 40, 48, 0, 1.6], [b.end, -4, -75, 60, 66, 0, 1.4], [b.end + 0.1, -4.2, -80, 60, 68, 0, 1.4]])
b.sfx("whoosh", 0, 0.9).sfx("whoosh", c, 0.9).sfx("whoosh", e, 1.0).sfx("crowd_gasp", c, 0.8).sfx("rise", 0, 0.7)
b.shot(0, (0, -13, 0, 11, 4, 11), 0.64, 0, "ground").shot(c - 0.04, (0, -34, 6, 24, 8, 20), 0.72, 0, "ground").shot(e - 0.04, (0, -44, 0, 36, 8, 36), 0.72, 0, "ground", amount=0.3)
b = B('"Out!" shouted the umpire. "I know," I said. "Fetch!"', COURT, **DUSK)
u, i, f = T(b, "umpire"), T(b, "i"), T(b, "fetch")
c = i - 0.05
faces(b, umpire="scream", specs="grin").at(umpire=CH, specs=(0, 0, 0)).do("umpire", "sit", -0.9, on="chair")
b.sign("OUT!", (9.2, -14.6, 13.4), 0.04, c, 1.1, RED).sfx("thud", 0.04, 1.0).do("umpire", "face", u, face="furious").do("specs", "face", i, face="smug")
pose(b, "specs", f - 0.04, SHOUT, "scream").sign("FETCH!", (0, 0.2, 7.7), f, None, 0.8, GREEN).prop("shout_ring", (0, -0.7, 4.4), name="ring", show=round(f, 3), hide=round(f + 0.35, 3), path=[[round(f, 3), 0, -0.7, 0, 4.4, 0, 0.5], [round(f + 0.35, 3), 0, -0.7, 0, 4.5, 0, 2.8]]).sfx("punch", f, 0.9)
b.shot(0, (9.2, -13.5, 5.6, 6.0, 3, 8.8), 0.68, 0, kick=0.05).shot(c, "specs", 0.95, 5).shot(f - 0.1, (0, 0, 0, 7.4, 3, 8.8), 0.62, 0, "ground", kick=f)
b = B('Nothing happened. The umpire stood up. "Game," he said. "Set."', COURT, **DUSK)
u, s, g, t = T(b, "the"), T(b, "stood"), T(b, "game"), T(b, "set")
c = u - 0.05
faces(b, specs="worried", umpire="angry").at(specs=(0, 0, 0), umpire=CH).do("umpire", "sit", -0.9, on="chair").do("umpire", "hop", s, face="angry").do("umpire", "face", t, face="furious")
b.do("specs", "look", 0.1, turn=30, nod=0).do("specs", "look", 0.55, turn=-30, nod=0).sfx("ui_question", 0.2, 0.4)
b.sign("GAME", (9.2, -14.6, 13.6), g, t, 1.1, RED).sign("SET", (9.2, -14.6, 13.6), t, None, 1.1, RED).sfx("thud", g, 1.0).sfx("thud", t, 1.0).sfx("rise", g, 0.7)
b.shot(0, (0, 0, 0, 7.6, 3, 9.0), 0.62, 0, amount=0.2).shot(c, (9.2, -13.5, 0, 8.4, 3, 13.4), 0.68, 0, "ground").shot(g - 0.05, (9.2, -13.5, 5.6, 6.0, 3, 9.0), 0.68, 0, punch=t)

# ------------------------------------------------------------------ Ace
b = B("Woof! A dog came over the hill. He had a ball in his mouth.", HILL)
d, h, m = T(b, "dog"), T(b, "he"), T(b, "mouth")
c = h - 0.05
dog(b, [(0.05, 1.0, -58, 0), (0.55, 0.6, -44, 0), (c, 0.0, -24, 0)], 1.9, hide=c, ground=hill_z)
dog(b, [(c, -1.6, -7, -14), (c + 0.7, 0, -0.6, 0)], 1.25, name="ace2", show=c, carry="ace_ball", carry_scale=0.36, wag=5, reach=0.0)
b.sfx("bark", 0.02, 1.0).sfx("bark", 0.35, 0.8).fx("confetti", d, 0, -20, 12).sfx("sparkle", m, 0.8).shot(0, (0, -40, 0, 20, 10, 20), 0.6, 0, "ground", kick=0.05).shot(d + 0.5, (0, -32, 0, 14, 10, 13), 0.62, 0, "ground").shot(c, (-0.2, -0.4, 0, 7.0, 4, 6.0), 0.62, 0, punch=m)
b = B("And everything he'd ever found was running behind him.", HILL)
e, r = T(b, "everything"), T(b, "running")
faces(b, baker1="joy", teacher1="joy").at(baker1=(4.6, -13, 0), teacher1=(-4.6, -13, 0)).do("baker1", "run", 0, to=[3.4, -3.4]).do("teacher1", "run", 0, to=[-3.4, -3.4])
dog(b, [(0, 0, -11, 0), (b.end, 0, 1.0, 0)], 1.2, carry="ace_ball", carry_scale=0.36, reach=0.0)
hopper(b, "school_mini", [(0, 0, -24), (b.end, 0, -13)], 0.9, 1.3, 0.15)
hopper(b, "ice_van", [(0, -11, -26), (b.end, -9.4, -14)], 0.8, 1.0, 0.14)
hopper(b, "bathtub", [(0, 11, -22), (b.end, 8.6, -11)], 0.8, 1.1, 0.13)
hopper(b, "moustache", [(0, 0.6, -12), (b.end, 0.3, -2.6)], 2.0, 0.7, 0.12, z0=5.6)
b.sfx("bark", 0.1, 0.8).fx("dust", 0.2, 2, -8, 0.4).fx("dust", r, -2, -4, 0.4).shot(0, (0, -14, 0, 19, 8, 17), 0.64, 0, "ground", amount=0.3).shot(r - 0.3, (0, -4, 0, 12.0, 6, 10), 0.6, 0, "ground")
b = B("The baker. My teacher. The moustache. And the whole school. Sorry, everyone.", HILL, not_shown={"baker": "the first baker"})
k, t, m, w, s = T(b, "baker"), T(b, "my"), T(b, "the", 0, 2), T(b, "and"), T(b, "sorry")
t, m, w, s = t - 0.04, m - 0.04, w - 0.04, s - 0.04
faces(b, baker1="joy", teacher1="joy", postman="love", mia="sob", kai="sob").at(baker1=(0, 0, 0), teacher1=(0, 0, 0), postman=(0, 0, 0), mia=(2.5, 0, 0), kai=(-2.5, 0, 0))
for q, a, e in (("baker1", 0, t), ("teacher1", t, m), ("postman", m, w), ("mia", s, None), ("kai", s, None)):
    if a:
        b.do(q, "hide", 0).do(q, "show", a)
    if e:
        b.do(q, "hide", e)
    b.do(q, "hop", a + 0.08, face="sob" if q in ("mia", "kai") else "joy")
for a in (0, t, m):
    b.fx("sparkle", a + 0.05, 1.4, 0.8, 5.8, 0.5).sfx("ding", a + 0.05, 0.8)
b.prop("school_mini", (0, -7, 0), name="school", show=round(w, 3), path=[[w, 0, -7, 0, 6, 0, 1], [w + 0.22, 0, -7, 0, 0, 0, 1], [w + 0.32, 0, -7, 0, 0.6, 0, 1], [w + 0.42, 0, -7, 0, 0, 0, 1], [b.end + 0.1, 0, -7, 0, 0, 0, 1]]).sfx("thud", w + 0.22, 1.0).sfx("ui_drop", s, 0.9)
b.shot(0, "baker1", 0.72, 0, "ground").shot(t, "teacher1", 0.72, 0, "ground").shot(m, "postman", 0.95, 0).shot(w, (0, -6, 0, 13.6, 7, 10), 0.62, 0, "ground", kick=w + 0.22).shot(s, (0, 0, 0, 7.8, 3, 7.0), 0.62, 0, punch=T(b, "everyone"))
b = B("Ace dropped the ball at my feet.", COURT, **DUSK)
d, f = T(b, "dropped"), T(b, "feet")
faces(b, specs="joy").at(specs=(1.9, -0.6, 0)).do("specs", "look", 0.05, turn=34, nod=12)
dog(b, [(0, -1.8, 0.2, -20)], 1.2, wag=6, carry="ace_ball", carry_scale=0.36, reach=0.0, carry_hide=d)
b.prop("ace_ball", (-0.6, 3.2, 1.5), name="drop", scale=0.36, show=round(d, 3), path=[[d, -0.7, 3.2, 0, 1.9, 0, 0.36], [d + 0.16, -0.2, 3.0, 0, 0.54, 0, 0.36], [d + 0.28, 0.4, 2.6, 0, 1.3, 0, 0.36], [d + 0.4, 1.0, 2.2, 0, 0.54, 0, 0.36], [b.end + 0.1, 1.5, 2.0, 0, 0.54, 0, 0.36]])
b.sfx("ball_bounce", d + 0.16, 1.0).sfx("ball_bounce", d + 0.4, 0.6).sfx("bark", 0.02, 0.5).shot(0, (0, 0.4, 0, 8.0, 4, 6.8), 0.62, 0, amount=0.25, punch=d + 0.16)
b = B("That's one point to me. And one isn't love.", COURT, not_shown={"point": "his score goes to 1"}, **DUSK)
o, i, l = T(b, "one"), T(b, "one", 0, 2), T(b, "isn't")
faces(b, specs="happy").at(specs=(0, 0, 0)).do("specs", "face", i, face="joy")
b.sign("0", (0, -0.8, 7.1), 0, o, 0.75, RED).sign("1", (0, -0.8, 7.1), o, l, 0.8, GREEN).sign("1 = NOT LOVE", (0, -0.8, 7.3), l, None, 0.48, GREEN).sfx("ding", o, 1.0).sfx("sparkle", l, 0.8)
pose(b, "specs", i, "both_arms_up", "joy").fx("confetti", i, 0, 0, 8).shot(0, (0, 0, 0.6, 5.6, 3, 7.6), 0.66, 0, punch=o).shot(T(b, "and", -0.04), (0, 0, 0, 7.4, 3, 8.6), 0.64, 0, "ground", punch=l)
b = B('"Specs!" shouted Mum.', COURT, **DUSK)
m = T(b, "mum")
faces(b, mum="joy", specs="joy").at(mum=(-3.6, 0, 0), specs=(1.5, 0, 0)).do("mum", "run", 0, to=[-2.4, 0]).do("mum", "turn", 0.42, yaw=-24).do("specs", "look", 0, turn=30, nod=0)
pose(b, "mum", 0.25, "both_arms_up", "love")
pose(b, "specs", m, "both_arms_up", "joy")
hearts(b, 0.05, 0, 0.8, 5.8, 6).sfx("sparkle", 0.05, 1.0).shot(0, (0, 0, 0, 7.4, 3, 7.6), 0.62, 0, punch=0.1)
b = B("Jax didn't say anything. He was under a very happy dog.", COURT, **DUSK)
h, u, v = T(b, "he"), T(b, "under"), T(b, "happy")
c = h - 0.04
faces(b, jax="shock").at(jax=(0, 0, 0)).do("jax", "face", 0.5, face="teary")
b.at(jax2=(-1.6, 0.4, 90)).do("jax", "hide", c).do("jax2", "hide", 0).do("jax2", "show", c).do("jax2", "fall_back", 0.3).do("jax2", "face", c, face="joy")
dog(b, [(c - 0.45, -6.5, -0.4, -80), (c - 0.05, -0.9, -0.6, -80)], 1.2, show=c - 0.45, hide=c)
dog(b, [(c, -0.7, 0.35, -74)], 1.05, name="ace2", show=c, wag=8, z0=1.15)
hearts(b, u, 0.9, 1.0, 4.4, 6).sfx("bark", c - 0.4, 0.9).sfx("bark", v, 0.7).sfx("thud", c, 0.9).sfx("sparkle", u, 0.8)
b.shot(0, "jax", 0.75, 0, amount=0.2).shot(c, (0.9, 0.2, 0, 7.0, 4, 4.6), 0.62, 0, "high", kick=c + 0.05)
b = B("The numbers went pop. Everybody was a one again.", COURT, not_shown={"pop": "the numbers pop"}, **DUSK)
p, e, o = T(b, "pop"), T(b, "everybody"), T(b, "one")
faces(b, mum="happy", baker="happy", teacher="happy").at(mum=(0, 0, 0), baker=(3.7, -1.2, 0), teacher=(-3.7, -1.2, 0))
for i, q in enumerate(("baker", "mum", "teacher")):
    x = (3.7, 0, -3.7)[i]
    t = p + 0.09 * i
    b.sign("2", (x, -0.6, 7.2), 0, t, 0.6, GOLD).sfx("ui_pop", t, 0.9).fx("impact", t, x, 0.2, 7.2).sign("1", (x, -0.6, 7.2), o, None, 0.6, GREEN).do(q, "hop", e + 0.08 * i, face="joy")
b.sfx("ding", o, 1.0).shot(0, (0, 0, 0, 10.6, 3, 8.4), 0.62, 0, amount=0.2, punch=p).shot(T(b, "everybody", -0.04), (0, 0, 0, 10.4, 3, 8.4), 0.62, 0, "ground", punch=o)
b = B("And I found my glasses. Ace was sitting on them.", COURT, not_shown={"sitting": "Ace is on top of the glasses"}, **DUSK)
f, g, a, s = T(b, "found"), T(b, "glasses"), T(b, "ace"), T(b, "sitting")
faces(b, specs="joy").at(specs=(2.4, -0.6, 0)).do("specs", "point", f, xy=[-1.4, 3], face="joy").do("specs", "look", 0.05, turn=34, nod=12).do("specs", "face", s, face="blank")
dog(b, [(0, -1.4, -1.6, 0)], 1.3, wag=5)
b.prop("glasses", (-1.4, 2.0, 0), name="gl", scale=0.8, yaw=8).fx("sparkle", g, -0.6, 2.8, 1.0, 0.4).sfx("sparkle", g, 0.9).sfx("boing", s, 0.7).sfx("bark", s + 0.2, 0.6)
b.shot(0, (0.4, 0, 0, 8.0, 4, 6.8), 0.62, 0, amount=0.2).shot(a - 0.04, (-1.4, 0.4, 0, 5.4, 4, 5.0), 0.62, 0, punch=s)

# ------------------------------------------------------------------ the last ball
b = B("Then he dropped one more ball at Jax's feet.", COURT, **DUSK)
d, j = T(b, "dropped"), T(b, "jax's")
faces(b, jax="happy").at(jax=(1.9, -0.6, 0)).do("jax", "look", 0.05, turn=34, nod=12)
dog(b, [(0, -1.8, 0.0, -20)], 1.2, wag=6, carry="tennis_basketball", carry_scale=0.62, reach=0.1, carry_hide=d)
b.prop("tennis_basketball", (-0.6, 3.2, 1.0), name="drop", scale=0.62, show=round(d, 3), path=[[d, -0.7, 3.2, 0, 1.9, 0, 0.62], [d + 0.16, -0.3, 3.0, 0, 0.62, 60, 0.62], [d + 0.32, 0.3, 2.6, 0, 1.6, 120, 0.62], [d + 0.48, 0.9, 2.3, 0, 0.62, 180, 0.62], [d + 0.9, 1.5, 2.1, 0, 0.62, 240, 0.62], [b.end + 0.1, 1.5, 2.1, 0, 0.62, 240, 0.62]])
b.sfx("ball_bounce", d + 0.16, 1.0).sfx("ball_bounce", d + 0.48, 0.8).do("jax", "face", j, face="sus").shot(0, (0, 0.4, 0, 8.0, 4, 6.8), 0.62, 0, amount=0.25, punch=d + 0.16)
b = B("It wasn't a tennis ball.", COURT, **DUSK)
t = T(b, "tennis")
faces(b, jax="sus").at(jax=(0, -1.0, 0)).do("jax", "look", 0, turn=0, nod=6)
b.prop("tennis_basketball", (0, 2.4, 1.4), name="bb", scale=1.4, path=[[0, 0, 2.4, 0, 1.4, 0, 1.4], [b.end + 0.1, 0, 2.4, 60, 1.4, 0, 1.4]]).sfx("ui_glitch", t, 0.7).sfx("thud", 0.05, 0.7).shot(0, (0, 2.0, 0, 5.4, 3, 4.6), 0.6, 0, amount=0.4, punch=t)
b = B("And Jax smiled. That smile.", COURT, **DUSK)
s, t = T(b, "smiled"), T(b, "that")
faces(b, jax="blank").at(jax=(0, 0, 0)).do("jax", "look", 0, turn=0, nod=10).do("jax", "look", s - 0.1, turn=0, nod=0).do("jax", "face", s, face="smug").do("jax", "face", t, face="evil")
b.prop("tennis_basketball", (-1.9, 1.0, 3.6), name="bb", scale=0.75, path=[[round(0.3 * i, 3), -1.75, 1.0, 40 * i, (3.7, 0.8)[i % 2], 60 * i, 0.75] for i in range(int(b.end / 0.3) + 2)])
for i in range(int(b.end / 0.6) + 1):
    if 0.3 + 0.6 * i < b.end:
        b.sfx("ball_bounce", 0.3 + 0.6 * i, 0.7)
b.sfx("rise", s, 0.6).sfx("ui_glitch", t, 0.8).shot(0, (-0.5, 0, 0, 6.4, 3, 7.4), 0.64, 0, amount=0.2, punch=s).shot(t - 0.05, (0, 0, 2.6, 3.6, 3, 4.6), 0.68, 0, amount=0.4).shot(t + 1.0, (-0.5, 0, 0, 6.8, 3, 8.6), 0.66, 0, "ground", amount=0.4)

finish(CAST, ("ben", "zoe"))
