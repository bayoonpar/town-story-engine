"""The five football openings: every episode starts with the voice AND the text saying "In this town" (the owner's rule), and
the rule already happens to somebody in the first second. Each one is a small clip of its own, <episode>_open:

    python examples/football_openings/make_plan.py bounce/clips/two_yellows_open
    python bounce/tools/join_opening.py bounce/clips/two_yellows_open bounce/clips/two_yellows <out> --skip 2
(--skip = the number of the story's beat that said the rule before; it is said in the opening now)
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from football_staging import *  # noqa: E402,F403

CLIP = sys.argv[1].rstrip("/")
WHICH = os.path.basename(CLIP).replace("_open", "")
p = os.path.join(CLIP, "timings.json")
tm = json.load(open(p))
if not tm.get("tail"):                                                        # a short breath before the story goes on
    tm["duration"], tm["tail"] = round(tm["duration"] + 0.14, 3), True
    json.dump(tm, open(p, "w"), indent=0)
# the first caption is the whole phrase, on screen from the very first picture
json.dump(dict(words=["In this town"] + tm["words"][3:], times=[[0.0, tm["times"][2][1]]] + tm["times"][3:]), open(os.path.join(CLIP, "captions.json"), "w"))
open_clip(CLIP)
CAST = dict(ref="referee", helper1="helper1", helper2="helper2", mia="mia", kai="kai", milo="milo", lily="lily", sid="sid", danny="danny", gwen="gwen",
            postman="fogg", postref="postman_ref", dave="dave", keeper="keeper")
PITCH = "foot_pitch"

if WHICH == "sent_off":
    b = B("In this town, if you get a red card, you vanish. Forever.", PITCH)
    i, c, t, f = b.w(3), b.w(7), b.w(10), b.w(11)
    faces(b, ref="happy", danny="shock", sid="angry", mia="happy", kai="happy").at(ref=(2.1, -0.4, 0), danny=(-1.7, 0.4, 0), sid=(-1.8, 0.4, -14), mia=(6.4, -6.5, 0), kai=(-6.4, -6.5, 0))
    pose(b, "danny", 0.0, "hands_on_head", "scream")
    card(b, "ref", 0.05, "happy", item="red_card")
    b.prop("giant_red_card", (0.3, -4.2, 0), name="card", hide=round(i - 0.03, 3), path=[[0, 2.2, -4.2, 24, 8.5, 34], [0.24, 0.3, -4.2, 0, 0, 0], [0.31, 0.3, -4.2, 0, 0.7, -5], [0.4, 0.3, -4.2, 0, 0, 0], [b.end + 0.1, 0.3, -4.2, 0, 0, 0]])
    b.sfx("whoosh", 0.0, 1.0).sfx("metal_heavy", 0.24, 0.8)
    b.do("danny", "hide", 0.3)
    puff(b, 0.3, -1.7, 0.4, life=0.32)
    b.do("sid", "hide", 0).do("sid", "show", i - 0.03)
    pose(b, "sid", i, OPEN_ARMS, "furious").do("sid", "hop", i + 0.1, face="furious")
    pose(b, "sid", c, "hands_on_head", "terror")
    b.sfx("ref_whistle", c, 0.5)
    gone(b, "sid", t, -1.8, 0.4)
    pose(b, "mia", t, "hands_on_head", "scream")
    pose(b, "kai", t, "hands_on_head", "scream")
    b.sign("FOREVER", (0.0, -2.5, 8.0), f, size=0.8, color=RED).sfx("thud", f, 1.0)
    b.shot(0, (0.3, 0, 0, 8.0, 3, 7.6), 0.6, 0, "ground", kick=0.32, amount=0.1).shot(i - 0.03, (0.5, 0, 0, 9.4, 3, 7.4), 0.58, 0, punch=c).shot(t - 0.1, (0.5, 0, 0, 9.6, 3, 8.8), 0.58, 0, "ground", kick=t, punch=f)

elif WHICH == "two_yellows":
    b = B("In this town, if you moan twice, you turn into a referee. Forever.", LOST)
    i, m, t, f = b.w(4), b.w(5), b.w(8), b.w(12)
    faces(b, postman="furious", ref="happy", milo="angry", mia="sad", kai="sad").at(postman=(3.0, 0.2, -90), postref=(0, 0.2, 0), ref=(4.0, -4.6, 0), helper2=(-4.0, -4.6, 0), milo=(0, 0.2, 0), helper1=(0, 0.2, 0), mia=(6.2, -3.4, 0), kai=(-6.2, -3.4, 0))
    b.do("postman", "look", 0, turn=-50, nod=0).do("postman", "run", 0, to=[0, 0.2])
    become(b, "postman", "postref", 0.18, 0, 0.2, life=0.34)
    b.sfx("whoosh", 0.0, 0.9)
    card(b, "postref", 0.32, "evil", loud=0.4).do("postref", "hide", i - 0.03)
    b.do("milo", "hide", 0).do("milo", "show", i - 0.03)
    pose(b, "milo", i, OPEN_ARMS, "angry").do("milo", "hop", m, face="furious").do("milo", "hop", b.w(6), face="furious")
    b.sign("1", (2.7, -0.8, 6.4), m, t, 0.85, GOLD).sign("2", (-2.7, -0.8, 6.4), b.w(6), t, 0.85, GOLD).sfx("ding", m, 0.7).sfx("ding", b.w(6), 0.9)
    become(b, "milo", "helper1", t, 0, 0.2)
    card(b, "helper1", b.w(11) - 0.1, "evil", loud=0.4).sign("FOREVER", (0, -1.0, 8.6), f, size=0.85, color=RED).sfx("thud", f, 1.0)
    b.shot(0, (0, 0, 0, 7.4, 3, 7.8), 0.6, 0, "ground", kick=0.18, amount=0.15).shot(i - 0.03, (0, 0, 0, 8.4, 3, 7.6), 0.6, 0, punch=b.w(6)).shot(t - 0.08, (0, 0, 0, 7.8, 3, 9.6), 0.6, 0, "ground", kick=t, punch=f)

elif WHICH == "offside_trap":
    b = B("In this town, if you're offside, the ground opens. And you're gone.", LOST)
    i, o, t, g = b.w(3), b.w(5), b.w(8), b.w(11)
    b.prop("chalk_line", (0, 0, 0), name="line", yaw=90)
    faces(b, danny="happy", milo="happy", mia="shock", kai="shock").at(danny=(2.4, 0.2, -60), milo=(5.6, 0, -90), mia=(-6.2, -4.4, 0), kai=(6.4, -4.4, 0))
    b.do("danny", "run", 0, to=[-1.5, 0.2])
    b.do("danny", "look", 0.0, turn=-50, nod=0)
    swallow(b, "danny", 0.34, 0.34)
    next(q for q in b.d["props"] if q.get("name") == "hole")["hide"] = round(i - 0.05, 3)      # one hole at a time
    b.do("milo", "hide", 0).do("milo", "show", i - 0.05).do("milo", "walk", i - 0.05, to=[-2.4, 1.6]).do("milo", "look", i, turn=-50, nod=0)
    b.sign("OFFSIDE", (-0.2, -1.6, 7.4), o, size=0.8, color=RED).sfx("ui_error", o, 0.9)
    swallow(b, "milo", t, 0.42)
    for n in ("mia", "kai"):
        pose(b, n, t + 0.05, "hands_on_head", "scream")
    b.shot(0, (0.2, 0, 0, 8.4, 3, 7.4), 0.6, 0, "ground", kick=0.34, amount=0.1).shot(i - 0.05, (0.6, 0.6, 0, 9.4, 3, 8.4), 0.58, 0, kick=t).shot(g - 0.45, (-2.0, 1.0, 0, 6.6, 5, 5.0), 0.5, 0, "high", punch=g)

elif WHICH == "penalties":
    b = B("In this town, if you miss a penalty, you swap places with the ball.", GATE)
    i, k, s, e = b.w(3), b.w(5), b.w(9), b.w(13)
    b.prop("goal_net", (0, -16, 0), name="goal")
    faces(b, sid="furious", milo="furious", lily="shock", kai="shock").at(sid=(0.9, -0.4, 0), milo=(1.2, -0.4, 10), lily=(5.6, -5, 0), kai=(-5.6, -5, 0))
    b.do("milo", "hide", 0).do("milo", "show", i - 0.03)
    pose(b, "sid", 0.0, "hands_on_head", "scream")
    b.do("sid", "hide", 0.2)
    puff(b, 0.2, 0.9, -0.4, life=0.42)
    fly(b, "ball_dave", (0.24, 0.5, (0.9, 1.0, 3.0), (-0.9, 1.6, 0), 1.0), (0.5, 0.9, (-0.9, 1.6, 0), (-0.9, 1.6, 0), 0), show=0.24, hide=i - 0.03, scale=1.6, spin=800, name="firstball")
    b.sfx("hit_soft", 0.5, 0.9)
    kick_ball(b, "milo", k)
    fly(b, "football", (i - 0.03, k, (0.6, 1.5, 0), (0.6, 1.5, 0), 0), (k, k + 0.5, (0.6, 1.5, 0), (-7.5, 3.0, 7.5), 0.6), show=i - 0.03, hide=k + 0.5, spin=1100)
    b.do("milo", "face", k + 0.3, face="shock")
    gone(b, "milo", s, 1.2, -0.4)
    fly(b, "ball_dave", (s + 0.1, s + 0.45, (1.2, 1.0, 3.0), (0.4, 1.4, 0), 1.0), (s + 0.45, b.end + 0.1, (0.4, 1.4, 0), (0.4, 1.4, 0), 0), show=s + 0.1, scale=1.4, spin=800, name="newball")
    b.fx("impact", k, 0.6, 1.8, 0.8).sfx("ui_error", b.w(7, 0.1), 0.8).sfx("hit_soft", s + 0.45, 0.9)
    b.shot(0, (0.2, 0.4, 0, 7.4, 4, 7.0), 0.6, 0, "ground", kick=0.2, amount=0.1).shot(i - 0.03, (0.4, 0, 0, 7.6, 4, 7.6), 0.6, 0, "ground", kick=k).shot(s - 0.1, (0.6, 0.4, 0, 6.6, 4, 7.0), 0.6, 0, kick=s).shot(e - 0.1, (0.4, 1.4, 0, 3.6, 2, 3.6), 0.6, 0, punch=e + 0.05)

elif WHICH == "full_time":
    b = B("In this town, nobody goes home until the match is over.", GATE)
    n0, u = b.w(3), b.w(6)
    y, shut_t = -9.0, 0.3
    b.prop("gate_frame", (0, y, 0), name="gate")
    for sx in (-1, 1):                                                        # the gate slams in their faces
        sh = 0 if sx < 0 else 180
        b.prop("gate_leaf", (sx * 4.4, y, 0), name="leaf", yaw=sh - sx * 80,
               path=[[0, sx * 4.4, y, sh - sx * 80, 0, 0], [shut_t, sx * 4.4, y, sh, 0, 0], [shut_t + 0.08, sx * 4.4, y, sh - sx * 7, 0, 0], [shut_t + 0.17, sx * 4.4, y, sh, 0, 0], [b.end + 0.1, sx * 4.4, y, sh, 0, 0]])
    spots = dict(mia=6.3, dave=2.1, keeper=-2.1, kai=-6.3)
    for j, (n, x) in enumerate(spots.items()):
        b.at(**{n: (x, -7.2 + 0.5 * (j % 2), 0)}).do(n, "run", 0.02, to=[x, 1.0 + 0.5 * (j % 2)]).do(n, "face", 0, face="scream")
        pose(b, n, n0 + 0.05 * j, {"arms.swing": [6, 6], "head.nod": 14, "torso.pitch": 7}, "cry")
    b.sign("CLOSED", (0, y + 1.6, 9.2), shut_t, size=1.2, color=RED).sfx("metal_heavy", shut_t, 1.0).sfx("thud", shut_t, 1.0).fx("dust", shut_t, 0, y + 1.5, 0.3).sfx("ui_error", b.w(8), 0.6)
    b.shot(0, (0, -3, 0, 13.6, 4, 12.0), 0.62, 0, "ground", kick=shut_t, amount=0.15).shot(n0 - 0.04, (0, 1, 0, 9.6, 3, 6.8), 0.58, 0, punch=b.w(5)).shot(u, (0, -30, 15.5, 21, 2, 13), 0.36, 0, amount=0.4)

used = {n for bt in plan_writer.beats for n in bt["place"]}
finish({n: a for n, a in CAST.items() if n in used})
