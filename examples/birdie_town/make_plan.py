"""Writes plan.json for "birdie_town" (the golf story) from the words' real times in timings.json.

    python examples/birdie_town/make_plan.py bounce/clips/birdie_town
"""
import json
import math
import os
import sys

clip = sys.argv[1]
tm = json.load(open(os.path.join(clip, "timings.json")))
SCRIPT = [w for w in tm["words"]]
CUP = (4.0, -1.0)
beats, cursor = [], 0


class B:
    def __init__(self, text, set_, life=(0, 0), **kw):
        global cursor
        ws = text.split()
        assert [w.strip('"') for w in SCRIPT[cursor:cursor + len(ws)]] == [w.strip('"') for w in ws], (text, SCRIPT[cursor:cursor + len(ws)])
        self.t0 = 0.0 if not beats else tm["times"][cursor][0]
        self.times = [t[0] for t in tm["times"][cursor:cursor + len(ws)]]
        cursor += len(ws)
        self.end = (tm["times"][cursor][0] if cursor < len(SCRIPT) else tm["duration"]) - self.t0
        self.d = dict(text=" ".join(SCRIPT[cursor - len(ws):cursor]), set=set_, life=list(life), place={}, do=[], shots=[], **kw)
        self.boxes = {}
        beats.append(self.d)

    def w(self, i, off=0.0):
        """Seconds from the beat's start at word i."""
        return round(max(0.0, self.times[i] - self.t0 + off), 3)

    def at(self, **who):
        self.d["place"].update({k: list(v) for k, v in who.items()})
        return self

    def do(self, who, verb, t=0.0, **kw):
        self.d["do"].append(dict(who=who, do=verb, at=round(t, 3), **kw))
        return self

    def shot(self, t, on, size="medium", az=0, height="chest", **kw):
        if isinstance(on, tuple):                       # (x, y, z, width, depth, height): frame that box
            nm = "spot%d" % len(self.boxes)
            self.boxes[nm] = on
            self.d.setdefault("frames", []).append(dict(name=nm, pos=list(on[:3]), size=list(on[3:])))
            on = "prop:" + nm
        self.d["shots"].append(dict(at=round(t, 3), on=on, size=size, az=az, height=height, world_az=True, **kw))
        return self

    def ball(self, *legs, show=0.0, scale=1.25):
        """legs: (t0, t1, (x, y, z), (x, y, z), arc height) one after the other."""
        path = []
        for (a, b, p, q, h) in legs:
            n = max(2, int((b - a) * 24))
            for i in range(n + 1):
                u = i / n
                t = a + (b - a) * u
                if path and t <= path[-1][0]:
                    continue
                z = p[2] + (q[2] - p[2]) * u + 4 * h * u * (1 - u) + 0.36 * scale
                path.append([round(t, 3), round(p[0] + (q[0] - p[0]) * u, 3), round(p[1] + (q[1] - p[1]) * u, 3), 0, round(z, 3),
                             round(-600 * t % 360, 1)])
        self.d.setdefault("props", []).append(dict(prop="golf_ball", name="ball", pos=list(legs[0][2]), path=path, show=show, scale=scale))
        return self

    def prop(self, lib, pos, **kw):
        self.d.setdefault("props", []).append(dict(prop=lib, pos=list(pos), **kw))
        return self

    def bird(self, id, style, **kw):
        self.d.setdefault("turkeys", []).append(dict(id=id, style=style, **kw))
        return self

    def sign(self, text, pos, t, hide=None, size=1.0, color="#facc15"):
        d = dict(text=text, pos=list(pos), show=round(t, 3), size=size, color=color)
        if hide is not None:
            d["hide"] = round(hide, 3)
        self.d.setdefault("signs", []).append(d)
        return self

    def fx(self, kind, t, x, y, z):
        self.d.setdefault("fx", []).append([kind, round(t, 3), x, y, z])
        return self

    def sfx(self, name, t, g=0.6):
        self.d.setdefault("sfx", []).append([name, round(t, 3), g])
        return self


def rise(t, h, d=0.9, z0=0.0):
    return [[round(t, 3), z0], [round(t + d, 3), h]]


BIRDS = dict(buddy="bird:#ffd23f:#1f8a4c", dot="bird:#a873ff:#ffffff", earl="bird:#ff8c2b:#ffffff", gus="bird:#ff5a5a:#1e3a8a",
             fogg="bird:#8c94a3:#3b82f6", pops="bird:#c08a5a:#8a5a34:stache")
CUPBOX = (4.0, -1.0, 0.0, 2.6, 2.6, 1.7)

# 0 -------------------------------------------------------------- hook: three golfers go poof, poof, poof
b = B("In this town, if you make a birdie, you turn into a bird.", "golf_green")
b.at(buddy=(-6, 2.6, 0), dot=(-8.9, -0.9, 0), earl=(-3.1, -0.9, 0), gus=(9.4, -3.2, 0))
for k, (n, t) in enumerate((("buddy", 0.16), ("dot", 0.46), ("earl", 0.76))):
    b.do(n, "pose", 0.0, pose="both_arms_up", face="joy", keep=True).do(n, "hop", 0.0).do(n, "turkey", t, id=n)
    b.bird(n, BIRDS[n], scale=1.0, z_keys=rise(t + 0.08, 10.0 + k, 1.1), hover=0.1)
tb = b.w(6)
b.ball((0.0, max(0.4, tb - 0.45), (9.2, -1, 0.04), (9.2, -1, 0.04), 0), (max(0.4, tb - 0.45), tb + 0.12, (9.2, -1, 0.04), (4, -1, 0.04), 0),
       (tb + 0.12, tb + 0.3, (4, -1, 0.04), (4, -1, -1.6), 0))
b.do("gus", "hold", 0.0, item="golf_putter", until=b.w(7), arm="down").do("gus", "pose", b.w(7), pose="both_arms_up", face="joy", keep=True)
b.do("gus", "hop", b.w(7)).do("gus", "face", b.w(8, 0.1), face="shock").do("gus", "turkey", b.w(9), id="gus")
b.bird("gus", BIRDS["gus"], z_keys=rise(b.w(10, 0.1), 5.0, 0.9), hover=0.1)
b.shot(0, (-6, 1.0, 0.4, 7.6, 5, 8.2), 0.6, 0, "ground", amount=0.3, kick=0.16)
b.shot(tb - 0.42, CUPBOX, 0.42, 25, "high").shot(b.w(7), "gus", "medium", 12, punch=b.w(9))
b.shot(b.w(10), (9.4, -3.2, 1.0, 5, 4, 5.4), 0.6, -15, "ground")
b.sfx("ui_drop", tb + 0.15).sfx("bird", 0.6, 0.6).sfx("bird", b.w(11), 0.8)

# 1
b = B("Forever.", "golf_green")
b.at(buddy=(-30, 20, 0)).do("buddy", "hide", 0)
for n, x, y, yaw in (("buddy", -6, 2.6, 0), ("dot", -9.0, -0.4, 15), ("earl", -3.0, -0.4, -15)):
    b.bird(n, BIRDS[n], at=[x, y, yaw], pecks=[0.2 + 0.1 * abs(x)])
b.shot(0, (-6, 1.0, 0, 7.0, 4, 5.4), 0.42, 5, "chest").sfx("bird", 0.1, 0.8)

# 2
b = B("The mailman made one on Monday. Now he's a pigeon.", "golf_club", (1, 1))
b.at(fogg=(0, 1, 0)).prop("mailbag", (2.4, 0.6, 0), scale=1.2)
b.do("fogg", "hold", 0, item="golf_putter", until=b.w(2), arm="down").do("fogg", "pose", b.w(2), pose="both_arms_up", face="joy").do("fogg", "hop", b.w(3))
b.sign("MONDAY", (0, 0.4, 8.6), b.w(5), b.w(6, 0.12)).do("fogg", "face", b.w(5, 0.1), face="shock").do("fogg", "turkey", b.w(6, 0.12), id="fogg")
b.bird("fogg", BIRDS["fogg"], pecks=[b.w(9, 0.15)], hover=0.12)
b.shot(0, "fogg", "medium", -18).shot(b.w(4), "fogg", 0.42, 16, "ground").shot(b.w(6, 0.35), (0, 1, 0, 3.4, 3, 4.3), 0.52, -12)
b.sfx("bird", b.w(9), 0.9)

# 3
b = B("My teacher made three in a row. Turkey.", "golf_green", (2, 1))
b.at(teacher=(-6, 0.5, 0)).do("teacher", "hold", 0, item="golf_putter", until=b.w(3), arm="down")
for k, wi in enumerate((3, 4, 6)):
    b.sign(str(k + 1), (-4.0 - 2.0 * k, 0.2, 7.9), b.w(wi), b.w(7), 0.62).do("teacher", "hop", b.w(wi))
b.do("teacher", "pose", b.w(3), pose="both_arms_up", face="joy", keep=True).do("teacher", "turkey", b.w(7), id="t")
b.bird("t", "turkey", scale=1.15, pecks=[b.w(7, 0.35)])
b.shot(0, "teacher", 0.44, 12).shot(b.w(7, -0.05), (-6, 0.5, 0, 4, 3, 4.6), 0.55, -15)

# 4
b = B("And if you make a bogey? The Bogeyman climbs out of the sand.", "golf_green")
b.at(dot=(8.2, -3.2, 0)).do("dot", "golf_swing", 0.55, putt=True, until=b.w(7), face="happy")
b.ball((0, 0.55, (8.2, -0.9, 0.04), (8.2, -0.9, 0.04), 0), (0.55, b.w(5, 0.25), (8.2, -0.9, 0.04), (1.5, 1.2, 0.04), 0))
b.do("dot", "shock", b.w(5)).do("dot", "face", b.w(5, 0.1), face="terror")
b.bird("bm", "bogeyman:up:mad", at=[-7, -15, 0], scale=1.55, z_keys=[[b.w(6), -14], [b.w(9), -5], [b.w(12), 0]])
b.sfx("rise", b.w(6), 0.7).sfx("thud", b.w(9), 0.9).fx("dust", b.w(7), -7, -12.5, 0).fx("dust", b.w(9), -9, -12.5, 0).fx("dust", b.w(12), -5, -12.5, 0)
b.shot(0, (5.6, -1.4, 0, 7.5, 5, 5.2), "group", 8).shot(b.w(5), "dot", "close", 10).shot(b.w(6), (-7, -15, 0, 9, 5, 13), 0.62, 12, "ground")
b.shot(b.w(10), (-7, -14.5, 7.6, 5.5, 4, 5.6), 0.5, -8, "chest", punch=b.w(12))

# 5
b = B("And he makes you rake it. Forever.", "golf_green")
b.at(dot=(-4.6, -13.4, 10)).do("dot", "hold", 0, item="golf_rake", arm="down").do("dot", "loop", 0, kind="scrub").do("dot", "face", 0, face="sob")
b.bird("bm", "bogeyman:down", at=[-10.2, -17, -15], scale=1.25)
b.shot(0, (-6.8, -14.5, 0, 9.5, 5, 9.5), 0.62, 5).shot(b.w(5), "dot", "medium", -15)

# 6
b = B("So everybody here plays for par. Every single hole.", "golf_green", (3, 2))
b.at(buddy=(-8.2, -3.4, 0), earl=(-4.5, 1.0, 0), gus=(-0.8, -3.4, 0))
for n, x, y in (("buddy", -8.2, -3.4), ("earl", -4.5, 1.0), ("gus", -0.8, -3.4)):
    b.do(n, "golf_swing", b.w(3), putt=True, face="neutral").do(n, "nod", b.w(6)).do(n, "face", b.w(5), face="smug")
    b.prop("golf_ball", (x, y + 2.3, 0.5), scale=1.25, path=[[0, x, y + 2.3, 0, 0.5], [b.w(3), x, y + 2.3, 0, 0.5], [b.w(3, 0.7), x - 2.4, y + 2.4, 0, 0.5]])
b.sign("PAR = SAFE", (-4.5, -4.2, 9.6), b.w(5), size=0.85, color="#4ade80")
b.shot(0, (-4.5, -1.2, 0, 9.0, 5, 7), 0.55, 10).shot(b.w(5), (-4.5, -1.2, 0, 9.4, 5, 10), 0.54, -8, "ground")

# 7
b = B("Everybody except me. I'm Chip, and I'm the worst golfer in town.", "golf_tee", (0, 1))
b.at(chip=(0, -1.9, 0)).do("chip", "face", 0, face="sad").do("chip", "wave", b.w(3)).sign("CHIP", (0, -2.6, 7.4), b.w(4), b.w(6))
b.do("chip", "golf_swing", b.w(9), miss=True, **{"from": b.w(6)}, face="grin").do("chip", "fall", b.w(10, 0.25), face="dizzy")
b.prop("golf_tee_peg", (0, 0.4, 0.03)).prop("golf_ball", (0, 0.4, 0.68))
b.shot(0, "chip", "close", 8).shot(b.w(3), "chip", "medium", -10).shot(b.w(6), "chip", 0.42, 28, "chest", kick=b.w(10, 0.25))

# 8
b = B("My last shot went backwards. It hit the Mayor.", "golf_tee")
b.at(chip=(-2, -1.9, 0), mayor=(9.5, 0.6, 12)).do("chip", "golf_swing", b.w(2, 0.1), face="grin").do("chip", "shock", b.w(4))
t1, t2 = b.w(2, 0.1), b.w(6, 0.05)
b.ball((0, t1, (-2, 0.4, 0.3), (-2, 0.4, 0.3), 0), (t1, t2, (-2, 0.4, 0.3), (9.5, 1.5, 5.6), 4.5), (t2, t2 + 0.6, (9.5, 1.5, 5.6), (11.5, 4.5, 0.04), 2.2))
b.do("mayor", "pose", 0, pose="hips", face="smug", keep=True).do("mayor", "face", t2, face="dizzy").do("mayor", "fall_back", t2 + 0.05)
b.fx("impact", t2, 9.5, 1.7, 5.8).sfx("punch", t2, 0.9)
b.shot(0, "chip", 0.45, 15).shot(b.w(4), "mayor", 0.44, -14, kick=t2)

# 9
b = B("But there's one secret rule. A hole in one turns every bird back.", "golf_green", (2, 0))
b.at(chip=(-7.6, 0.5, -38), penny=(-4.6, 0.5, 38), fogg=(0, 1.0, 0), gus=(-9, -30, 0))
b.do("penny", "pose", 0.1, pose={"rarm.swing": 78, "rarm.twist": 30, "torso.roll": -7}, face="sus", hold=1.4).do("chip", "face", b.w(3), face="shock")
t1, t2 = b.w(5), b.w(8)
b.ball((0, t1, (13, 4, 7), (13, 4, 7), 0), (t1, t2 - 0.12, (13, 4, 7), (5.6, -0.5, 0.05), 1.5), (t2 - 0.12, t2 + 0.1, (5.6, -0.5, 0.05), (4, -1, 0.05), 0.5),
       (t2 + 0.1, t2 + 0.25, (4, -1, 0.05), (4, -1, -1.6), 0))
b.fx("confetti", t2 + 0.2, 4, -1, 1.5).sfx("ui_drop", t2 + 0.1).sfx("sparkle", t2 + 0.2, 0.7)
b.bird("fogg", BIRDS["fogg"], at=[0, 1.0, 0], hover=0.2, show=b.w(8, 0.45)).do("fogg", "unturkey", b.w(11), id="fogg").do("fogg", "pose", b.w(11, 0.05), pose="both_arms_up", face="joy", keep=True)
b.do("gus", "hide", 0)
b.shot(0, ["chip", "penny"], "group", 0).shot(b.w(3), "penny", "close", 12).shot(b.w(5), CUPBOX, 0.36, 25, "high").shot(b.w(9), "fogg", "medium", -10)

# 10
b = B("Nobody has ever made one. Not even my dad, the best golfer in town.", "golf_club", (2, 1))
b.at(buddy=(-6, 2.4, 0), dot=(-9.2, -0.9, 0), earl=(-2.8, -0.9, 0), pops=(7.5, -0.5, 0))
b.sign("HOLES IN ONE: 0", (-6, -1.8, 9.5), 0.05, b.w(5), 0.55, "#ef4444")
for n, t in (("buddy", 0.15), ("dot", 0.45), ("earl", 0.75)):
    b.do(n, "pose", t, pose="shrug", face="sad", keep=True)
b.do("pops", "golf_swing", b.w(9, -0.1), face="smug", until=b.w(10), **{"from": b.w(5)}).do("pops", "pose", b.w(10), pose="hips", keep=True).do("pops", "face", b.w(11), face="grin")
b.ball((0, b.w(9, -0.1), (7.5, 1.8, 0.04), (7.5, 1.8, 0.04), 0), (b.w(9, -0.1), b.w(9, 0.5), (7.5, 1.8, 0.04), (-14, 4, 16), 3))
b.shot(0, (-6, 0.6, 0, 8.4, 5, 8.6), 0.62, 0).shot(b.w(5), "pops", 0.47, 18, "ground").shot(b.w(10, 0.12), "pops", "close", -12)

# 11
b = B("Then on Sunday, my dad tried to miss an easy putt.", "golf_green")
b.at(pops=(8.6, -3.4, 0), chip=(1.6, -4.6, -20)).sign("SUNDAY", (8.6, -4, 8.6), b.w(2), b.w(4))
b.do("pops", "golf_swing", b.w(9), putt=True, face="worried").do("chip", "face", 0, face="worried")
b.ball((0, b.w(9), (8.4, -0.9, 0.04), (8.4, -0.9, 0.04), 0), (b.w(9), b.end + 0.05, (8.4, -0.9, 0.04), (3.4, 1.0, 0.04), 0))
b.shot(0, "pops", "medium", 14).shot(b.w(5), (5.6, -2.6, 0, 8.4, 4, 6.2), 0.55, 6).shot(b.w(8), (5.8, -1.6, 0, 6, 4, 5.8), 0.6, -22)

# 12
b = B("The ball bounced off a frog, and dropped right in.", "golf_green")
b.at(pops=(8.6, -3.4, 0), chip=(0.6, -3.6, -20)).do("chip", "face", 0, face="worried").do("pops", "shock", b.w(7)).do("chip", "shock", b.w(7, 0.05)).do("pops", "face", b.w(7, 0.1), face="terror")
t1, t2 = b.w(2, 0.1), b.w(7, 0.1)
b.prop("frog", (1.0, 1.7, 0.03), yaw=-70, path=[[0, 1.0, 1.7, -70, 0.03], [t1, 1.0, 1.7, -70, 0.03], [t1 + 0.14, 1.0, 1.7, -70, 1.2], [t1 + 0.3, 1.0, 1.7, -70, 0.03]])
b.ball((0, t1, (3.9, 1.0, 0.04), (2.2, 1.5, 0.04), 0), (t1, t2, (2.2, 1.5, 0.04), (4, -1, 0.04), 2.6), (t2, t2 + 0.16, (4, -1, 0.04), (4, -1, -1.6), 0))
b.sfx("boing", t1, 0.8).sfx("ui_drop", t2 + 0.05, 0.8)
b.shot(0, (1.9, 1.5, 0, 3.8, 2.4, 2.4), 0.36, 10).shot(b.w(6), CUPBOX, 0.36, 20, "high").shot(b.w(8, 0.05), "pops", "close", 6)

# 13
b = B('Birdie. Dad looked at me and said, "Tweet."', "golf_green")
b.at(pops=(6.2, 1.5, 0), chip=(2.4, 1.5, -45)).sign("BIRDIE!", (6.2, 0.8, 8.4), 0.0, b.w(1, 0.1), 0.62, "#ef4444")
b.do("pops", "face", 0, face="terror").do("pops", "turkey", b.w(1), id="pops").do("chip", "face", 0, face="shock").do("chip", "face", b.w(4), face="teary")
b.bird("pops", BIRDS["pops"], at=[6.2, 1.5, 25], scale=1.05, hover=0.3)
b.shot(0, "pops", "medium", 5).shot(b.w(1, 0.12), (4.3, 1.5, 0, 6.6, 3, 5.6), "group", 0).shot(b.w(4), "chip", "close", -22).shot(b.w(6), (6.2, 1.5, 1.4, 3.4, 3, 3.6), 0.55, 22, punch=b.w(7))
b.sfx("bird", b.w(7, 0.05), 1.0)

# 14
b = B("I grabbed his club and ran.", "golf_green")
b.at(chip=(9, 1.5, 60)).do("chip", "hold", b.w(1), item="golf_club", arm="down").do("chip", "face", 0, face="furious").do("chip", "run", b.w(3), to=[-13, 2.5]).do("chip", "face", b.w(3, 0.05), face="furious")
b.bird("pops", BIRDS["pops"], at=[12.0, -4.2, 60], z=1.6, hover=0.4, walk=[[b.w(3, 0.12), -8, -3.4]], speed=10)
b.shot(0, "chip", "medium", 40).shot(b.w(3), "chip", 0.44, 62, "ground", follow=True)

# 15
b = B("Hole one, I made a bogey.", "golf_green")
b.at(chip=(8.4, -3.2, 0)).do("chip", "golf_swing", b.w(2), putt=True, face="worried").do("chip", "face", b.w(4), face="pain")
b.ball((0, b.w(2), (8.2, -0.9, 0.04), (8.2, -0.9, 0.04), 0), (b.w(2), b.end, (8.2, -0.9, 0.04), (1.0, 0.9, 0.04), 0))
b.sign("HOLE 1: BOGEY", (6.4, -4, 7.2), b.w(5), size=0.46, color="#ef4444").shot(0, (6.4, -1.9, 0, 6.6, 4, 6.6), 0.6, 8)

# 16
b = B("Hole two, another bogey.", "golf_green")
b.at(chip=(-4, 0.2, 0)).do("chip", "golf_swing", b.w(2), putt=True, face="worried").do("chip", "face", b.w(3, 0.12), face="sob")
b.ball((0, b.w(2), (-4, 2.5, 0.04), (-4, 2.5, 0.04), 0), (b.w(2), b.end, (-4, 2.5, 0.04), (-9, 4.0, 0.04), 0))
b.sign("HOLE 2: BOGEY", (-4, -0.4, 7.2), b.w(3), size=0.46, color="#ef4444").shot(0, "chip", 0.44, -16)

# 17
b = B("And the Bogeyman was right behind me.", "golf_tee")
b.at(chip=(9, 1.5, 90)).do("chip", "run", 0, to=[-13, 1.5]).do("chip", "face", 0, face="scream")
b.bird("bm", "bogeyman:reach:mad", at=[16.6, 0.8, 90], scale=1.5, walk=[[0.0, -9, 0.8]], speed=11)
b.shot(0, "chip", 0.40, 66, "ground", follow=True).shot(b.w(4), "chip", 0.33, 74, "ground", follow=True)
for k in range(5):
    b.sfx("thud", 0.1 + 0.4 * k, 0.6)

# 18
b = B("One more, and he'd get me.", "golf_tee")
b.at(chip=(-9, 3, 90)).do("chip", "hide", 0).bird("bm", "bogeyman:reach:mad", at=[2, -3, 10], scale=1.3, walk=[[0.0, 1, 2.5]], speed=3.5)
b.shot(0, (1.6, -1, 5.2, 5, 4, 6.0), 0.46, 6, "ground", amount=0.5).sfx("thud", 0.3, 0.8).sfx("thud", 0.8, 0.9)

# 19
b = B("Hole three. One ball. One swing.", "golf_tee")
b.at(chip=(0, -1.9, 0)).prop("golf_tee_peg", (0, 0.4, 0.03)).prop("golf_ball", (0, 0.4, 0.68), name="ball")
b.do("chip", "face", 0, face="angry").do("chip", "golf_swing", b.end + 0.6, face="angry")
b.shot(0, (7, -7, 0.6, 7, 1.5, 5.8), "group", 6).shot(b.w(2), (0, 0.4, 0, 1.2, 1.2, 1.3), 0.3, 20, "high").shot(b.w(4), "chip", "close", 10)

# 20
b = B('My best friend Penny yelled, "Chip, don\'t look back!"', "golf_tee")
b.at(penny=(-10, 2.2, -90), chip=(0, -1.9, 0)).do("penny", "face", 0, face="terror").do("penny", "run", 0, to=[-5.4, 2.0], stop=True).do("penny", "turn", b.w(4, -0.1), yaw=-25)
b.do("penny", "pose", b.w(4), pose="both_arms_up", face="scream", keep=True).do("penny", "hop", b.w(5)).do("penny", "face", b.w(5, 0.03), face="scream")
b.do("chip", "hold", 0, item="golf_club")
b.shot(0, "penny", "medium", -55, follow=True).shot(b.w(4), "penny", "close", 20, punch=b.w(5)).shot(b.w(7), "penny", "xclose", 12)

# 21
b = B("I looked back.", "golf_tee")
b.at(chip=(0, -0.5, 0)).do("chip", "face", 0, face="worried").do("chip", "hold", 0, item="golf_club").do("chip", "look", 0.0, turn=-55).do("chip", "look", b.w(2, -0.1), turn=0).do("chip", "face", b.w(2, -0.1), face="terror")
b.bird("bm", "bogeyman:up:mad", at=[1.8, -8.5, 0], scale=1.45, walk=[[0.0, 1.2, -6.8]], speed=2.0)
b.shot(0, (1.0, -4, 0, 8, 5, 11.5), 0.66, 4, "ground").shot(b.w(2, -0.05), "chip", "close", 0).sfx("rise", 0, 0.7)

# 22
b = B("I closed my eyes and swung.", "golf_tee")
b.at(chip=(0, -1.9, 0)).do("chip", "golf_swing", b.w(5, 0.05)).do("chip", "face", 0, face="worried").do("chip", "face", b.w(1), face="pain").prop("golf_tee_peg", (0, 0.4, 0.03))
b.ball((0, b.w(5, 0.05), (0, 0.4, 0.3), (0, 0.4, 0.3), 0), (b.w(5, 0.05), b.w(5, 0.5), (0, 0.4, 0.3), (-20, 1.5, 11), 1))
b.shot(0, "chip", "close", 6).shot(b.w(4), "chip", 0.44, 24, "ground", kick=b.w(5, 0.05))

# 23
b = B("The ball hit a tree. It hit the golf cart. It bounced off the Bogeyman's head.", "golf_tee")
b.at(chip=(12, 5, 60)).do("chip", "hide", 0).prop("golf_cart", (-9, -4.5, 0), yaw=70, name="cart").bird("bm", "bogeyman:reach:mad", at=[3, -6.5, 10], scale=1.35, pecks=[b.w(12)])
a1, a2, a3 = b.w(2, 0.1), b.w(6, 0.12), b.w(12)
TR, CT, HD = (-19.0, -5.9, 4.4), (-9, -4.2, 6.2), (2.8, -4.9, 11.2)
b.ball((0, a1, (-8, 0, 6.0), TR, 0.6), (a1, a2, TR, CT, 4.0), (a2, a3, CT, HD, 5.0), (a3, b.end, HD, (-14, 2, 10), 6.0), scale=1.9)
b.fx("impact", a1, *TR).fx("impact", a2, *CT).fx("impact", a3, *HD).sfx("wood_knock", a1, 1.0).sfx("metal", a2, 0.9).sfx("boing", a3, 0.9)
b.shot(0, (-17.6, -5.6, 0.5, 6.5, 4, 8), 0.6, 6, kick=a1).shot(b.w(5), (-9, -4.4, 0, 8.5, 4, 8.5), 0.55, -12, kick=a2).shot(b.w(10), (3, -6, 5.5, 6, 4, 7.0), 0.5, 10, "chest", kick=a3)

# 24
b = B("And it rolled, and rolled, and dropped.", "golf_green")
t3 = b.w(6, 0.08)
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)
b.ball((0, b.w(3, -0.03), (-12.2, 3.6, 0.04), (-9.0, 3.4, 0.04), 0), (b.w(3, -0.03), b.w(3), (-9, 3.4, 0.04), (-4.0, 3.0, 0.04), 0),
       (b.w(3), b.w(5, -0.03), (-4, 3.0, 0.04), (0.6, 1.6, 0.04), 0), (b.w(5, -0.03), b.w(5), (0.6, 1.6, 0.04), (2.0, 0.8, 0.04), 0), (b.w(5), t3, (2, 0.8, 0.04), (4, -1, 0.04), 0),
       (t3, t3 + 0.16, (4, -1, 0.04), (4, -1, -1.6), 0))
b.shot(0, (-10.5, 3.5, 0, 6, 1.5, 1.2), 0.2, 20, "chest").shot(b.w(3), (-1.5, 2.0, 0, 7, 3, 1.6), 0.24, 10, "high").shot(b.w(5), CUPBOX, 0.4, 15, "high", punch=t3)
b.sfx("ui_drop", t3 + 0.05, 1.0)

# 25
b = B("Hole in one!", "golf_green", (0, 2))
b.at(chip=(-0.5, 1.2, 0), penny=(-5.4, 1.2, 0)).sign("HOLE IN ONE!", (-2.9, 0.4, 8.6), 0.05, size=0.8)
for n in ("chip", "penny"):
    b.do(n, "pose", 0, pose="both_arms_up", face="joy", keep=True).do(n, "jump", 0.1, height=2.2)
b.fx("confetti", 0.05, -4, 1, 6).fx("confetti", 0.2, 0, 1, 6).sfx("ui_confirm", 0.05, 0.9).shot(0, ["chip", "penny"], "group", 0, "ground")

# 26
b = B("The Bogeyman turned to sand.", "golf_green")
t1, t2 = b.w(2), b.w(4, 0.1)
b.at(chip=(-30, 20, 0)).do("chip", "hide", 0)
b.bird("bm", "bogeyman:up", at=[-7, -13.5, 0], scale=1.4, z_keys=[[t1, 0], [t2, -9.5]], hide=round(t2 + 0.1, 3)).prop("sand_pile", (-7, -13.5, 0), scale=1.7, show=round(t1 + 0.12, 3))
for k, x in enumerate((-9, -5, -7, -8)):
    b.fx("dust", t1 + 0.14 * k, x, -11.5, 0.5 + k)
b.sfx("whoosh", t1, 0.8).sfx("thud", t2, 0.8).shot(0, (-7, -13.5, 0, 9, 5, 12), 0.6, 8, "ground").shot(b.w(3, 0.12), (-7, -13.5, 0, 9, 6, 4), 0.35, -10)

# 27
b = B("Every bird in town turned back, and my dad gave me a hug.", "golf_club", (0, 1), not_shown={"gave": "the hug itself is on screen"})
b.at(fogg=(-8.2, 2.4, 0), dot=(-11.4, -0.9, 0), buddy=(-3.7, 2.4, 0), earl=(-0.6, -0.9, 0), pops=(8.4, 1, -45), chip=(11.2, 1, 45))
for k, n in enumerate(("fogg", "dot", "buddy", "earl")):
    x, y, _ = b.d["place"][n]
    t = b.w(4) + 0.13 * k
    b.bird(n, BIRDS[n], at=[x, y, 0], hover=0.3, scale=0.95).do(n, "unturkey", t, id=n).do(n, "pose", t + 0.05, pose="both_arms_up", face="joy", keep=True).do(n, "hop", t + 0.05)
b.do("chip", "face", 0, face="joy").do("pops", "hug", b.w(9), to="chip", until=b.end + 1)
b.shot(0, (-6, 1.0, 0, 9.2, 5, 8), 0.44, 0).shot(b.w(6), ["pops", "chip"], "group", 0).shot(b.w(10), ["pops", "chip"], 0.62, 0)

# 28
b = B("Then the Mayor looked at my scorecard, and his face went white.", "golf_tee")
b.at(mayor=(2.6, -1.0, -8), chip=(-1.6, -0.8, -35)).do("mayor", "hold", b.w(2), item="scorecard", face="happy").do("mayor", "look", b.w(3), nod=16).do("mayor", "face", b.w(8), face="terror").do("mayor", "look", b.w(8), nod=0)
b.do("chip", "face", 0, face="joy").do("chip", "face", b.w(10), face="confused")
b.shot(0, ["mayor", "chip"], "group", 0).shot(b.w(5), "mayor", "medium", 22).shot(b.w(8), "mayor", "xclose", 0, punch=b.w(10))

# 29
b = B('"Chip," he said, "this hole is a par three. A hole in one on a par three...', "golf_tee")
b.at(mayor=(2.6, -1.0, 15), chip=(-1.6, -0.8, -35)).do("mayor", "face", 0, face="talk").do("mayor", "point", b.w(3), xy=[7, -6]).do("mayor", "face", b.w(9), face="worried").do("chip", "face", 0, face="sus")
b.do("mayor", "pose", b.w(9), pose="hands_on_head", keep=True).do("chip", "look", b.w(4), turn=-25).do("chip", "look", b.w(12), turn=0).do("chip", "face", b.w(13), face="worried")
b.shot(0, "mayor", "close", 8).shot(b.w(3), (7, -7, 0.6, 7, 1.5, 5.8), "group", 8).shot(b.w(9), "mayor", "medium", -8).shot(b.w(13), "chip", "close", -22)

# 30
b = B('is called an eagle."', "golf_tee", not_shown={"eagle": "the EAGLE! sign; Chip becomes the eagle in the next line"})
b.at(mayor=(2.6, -1.0, 0)).do("mayor", "face", 0, face="scream").do("mayor", "shock", b.w(3))
b.sign("EAGLE!", (2.6, -1.8, 9.2), b.w(3), size=1.0, color="#ef4444").shot(0, "mayor", "xclose", 0).shot(b.w(3, -0.03), "mayor", 0.46, 0, "ground").sfx("thud", b.w(3), 0.9)

# 31
b = B("And that's when I grew feathers.", "golf_tee")
b.at(chip=(-1, 0, 0), penny=(-5.2, -3.0, -20), mayor=(3.4, -3.0, 20)).do("chip", "look", 0.05, turn=-35, nod=15).do("chip", "face", 0, face="shock")
b.do("chip", "pose", b.w(2), pose={"arms.raise": [80, 80]}, face="terror", keep=True).do("chip", "turkey", b.w(4), id="eagle")
b.bird("eagle", "eagle", at=[-1, 0, 0], scale_keys=[[b.w(4), 0.5], [b.w(4, 0.35), 1.2]], hover=0.25)
b.do("penny", "shock", b.w(4)).do("mayor", "shock", b.w(4)).fx("confetti", b.w(4), -1, 0.5, 3).sfx("whoosh", b.w(4), 0.9)
b.shot(0, "chip", "medium", 0).shot(b.w(4, -0.1), (-1, 0, 0, 9.5, 3, 6.2), "group", 0, "ground")

# 32
b = B("Follow for Episode 2.", "golf_green", (0, 1))
b.at(penny=(-10.4, -2.4, 0), mayor=(-3.4, -2.4, 0)).do("penny", "wave", b.w(1)).do("mayor", "face", 0, face="shock")
b.bird("eagle", "eagle", at=[-7, 0.6, 0], scale=1.35, z_keys=[[0, 0.3], [b.end, 3.2]], hover=0.3)
b.sign("FOLLOW!", (-7, 0.2, 12.6), 0.0, b.w(2), 1.0).sign("EPISODE 2", (-7, 0.2, 12.6), b.w(2), size=1.0).fx("confetti", b.w(2), -7, 1, 9).sfx("bird", 0.1, 1.0).sfx("ui_confirm", b.w(2), 0.7)
b.shot(0, (-7, -0.4, 0.3, 10.4, 3, 13.6), 0.66, 0, "chest", amount=0.2)

assert cursor == len(SCRIPT), (cursor, len(SCRIPT))
json.dump(dict(cast=dict(chip="chip", penny="penny", pops="pops", mayor="mulligan", fogg="fogg", teacher="teacher", buddy="buddy", dot="dot",
                         earl="earl", gus="gus"), extras=["kit", "wren", "jo", "max"], beats=beats), open(os.path.join(clip, "plan.json"), "w"), indent=1)
print(len(beats), "beats", sum(len(x["shots"]) for x in beats), "shots")
