"""Writes plan.json for the TRUE story "One Dart" (Luke Littler, the youngest darts world champion, 2025):
    python examples/littler/make_plan.py bounce/clips/littler
Facts and sources: scripts/true-stories/littler-facts.md. Screen left = +x, the camera is at +y. Luke is purple and yellow.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
import mini_stage  # noqa: E402
from football_staging import B, GOLD, OPEN_ARMS, cycle, fans, open_clip, pose  # noqa: E402

open_clip(sys.argv[1])
HALL, ROOM, TOWN, COURT = "dart_hall", "lei_lounge", "town_lot", "tennis_court"
CAST = {n: n for n in ("luke", "luke_six", "luke_baby", "dart_rival", "dart_vet", "dart_pro", "racket_girl", "dad", "santa", "king_putt", "pizza_guy")}
ORDER = (20, 1, 18, 4, 13, 6, 10, 15, 2, 17, 3, 19, 7, 16, 8, 11, 14, 9, 12, 5)
RING = dict(bull=0.0, treble=0.60, double=0.955, miss=1.07)
WALL = dict(lib="dart_wall", at=(-5.6, -4.4, 0), yaw=-50, r=2.35, y=0.66, z=6.1)
TOY = dict(lib="toy_stand", at=(-2.9, -0.9, 0), yaw=-42, r=1.15, y=0.26, z=3.4)
HOME = dict(lib="home_board", at=(-3.9, -1.4, 0), yaw=-42, r=1.75, y=0.24, z=4.4)
AIM = {"rarm.swing": 118, "rarm.twist": -6, "head.nod": -2, "torso.pitch": -4}
BACK = {"rarm.swing": 146, "rarm.twist": -10, "head.nod": -4, "torso.pitch": 2}
THROW = {"rarm.swing": 78, "rarm.twist": 6, "head.nod": 2, "torso.pitch": -10, "larm.swing": -24}
CHEER = ({"arms.swing": [168, 168], "arms.raise": [-12, -12], "arms.twist": [0, 0], "head.nod": -8}, {"arms.swing": [138, 138], "arms.raise": [-2, -2], "arms.twist": [0, 0], "head.nod": 0})
SWAY = ({"arms.swing": [164, 164], "arms.raise": [-22, 8], "torso.roll": 7}, {"arms.swing": [164, 164], "arms.raise": [8, -22], "torso.roll": -7})
CLAP = ({"arms.swing": [80, 80], "arms.raise": [-24, -24]}, {"arms.swing": [80, 80], "arms.raise": [4, 4]})
DOWN = {"head.nod": 34, "arms.swing": [6, 6], "torso.pitch": -8}
HEAD = {"arms.swing": [158, 158], "arms.raise": [-34, -34], "head.nod": 16}


def size(b, **who):
    b.d.setdefault("sizes", {}).update(who)
    return b


def cheer(b, *names, t0=0.0, t1=None, face="joy", step=0.24):
    for i, n in enumerate(names):
        cycle(b, n, CHEER if i % 2 else CHEER[::-1], t0 + 0.03 * i, t1, step, face)
    return b


def put(b, W, name="dartboard"):
    return b.prop(W["lib"], W["at"], name=name, yaw=W["yaw"])


def on(W, lx, lz, out=0.0):
    """A point on a board (lx, lz in radii from the bull), `out` studs in front of it -> (x, y, z)."""
    a, u, v = math.radians(W["yaw"]), lx * W["r"], W["y"] + out
    return (round(W["at"][0] + u * math.cos(a) - v * math.sin(a), 3), round(W["at"][1] + u * math.sin(a) + v * math.cos(a), 3), round(W["at"][2] + W["z"] + lz * W["r"], 3))


def spot(score, ring, da=0.0):
    a = 2 * math.pi * (ORDER.index(score) + da) / 20
    return -math.sin(a) * RING[ring], math.cos(a) * RING[ring]


def stuck(b, W, p, s=1.0, name="dart0", tilt=0):
    return b.prop("dart", on(W, *p), name=name, yaw=W["yaw"] + tilt, scale=s)


def throw(b, W, t, p, T=0.22, s=1.0, name="dart1", start=None, out=16.0, tilt=0, stop=None):
    """A dart that hits p at t. From `start` (a hand) or straight along the board's axis. stop < 1: slow motion, it never arrives."""
    q = on(W, *p)
    o = start or on(W, p[0] + 0.25, p[1] + 0.5, out)
    yaw1 = W["yaw"] + tilt
    yaw0 = math.degrees(math.atan2(q[0] - o[0], o[1] - q[1])) if start else yaw1
    P, n = [], 12
    for i in range(n + 1):
        u = i / n * (stop or 1.0)
        P.append([round(max(0.0, t - T * (1 - i / n)), 3), round(o[0] + (q[0] - o[0]) * u, 3), round(o[1] + (q[1] - o[1]) * u, 3), round(yaw0 + (yaw1 - yaw0) * u, 1),
                  round(o[2] + (q[2] - o[2]) * u + 0.5 * math.sin(math.pi * u), 3), 0, s])
    P = [x for i, x in enumerate(P) if i == len(P) - 1 or P[i + 1][0] > x[0]]
    if P[0][0] > 0:
        P = [[0.0] + P[0][1:]] + P
    b.prop("dart", tuple(P[0][1:3]) + (P[0][4],), name=name, yaw=P[0][3], scale=s, path=P + [[round(b.end + 0.1, 3)] + P[-1][1:]], show=round(max(0.0, t - T), 3))
    if stop is None:
        b.sfx("whoosh", max(0, t - T), 0.6).sfx("wood_knock", t, 1.0).sfx("punch_light", t, 0.7)
    return b


def close(b, t, W, p=(0, 0), w=5.6, h=6.2, k=0.62, dz=0.0, **kw):
    x, y, z = on(W, *p)
    return b.shot(t, (x, y, round(z - h / 2 + dz, 2), w, 2, h), k, W["yaw"], **kw)


def hand(b, who, t0=0.0, t1=None):
    return b.do(who, "hold", t0, item="dart_held", arm="down", **({} if t1 is None else {"until": round(t1, 3)}))


def arch(b, **kw):
    b.prop("dart_arch", (0, -9.4, 0), name="stage")
    for sx in (1, -1):
        F = [[round(i * 0.09, 3), sx * 5.4, -3.6, 0, 0, 0, round(0.85 + 0.28 * math.sin(i * 2.1 + sx), 2)] for i in range(int(b.end / 0.09) + 3)]
        b.prop("flames", (sx * 5.4, -3.6, 0), name="fire%d" % sx, path=F)
        fans(b, sx * 11.0, -1.4, lib="fans_180", phase=sx, name="crowd%d" % sx)
    return b


D2MISS = spot(2, "miss", 0.12)

# ------------------------------------------------------------------ the rule, and the dart in the air
b = B("In this town, if you miss one dart, you can lose everything.", HALL)
m, l = b.w(5), b.w(8)
put(b, WALL)
b.at(luke=(3.7, -3.4, 46)).do("luke", "face", 0, face="shock")
pose(b, "luke", 0, THROW, "shock")
D = [[round(i * 0.05, 3), round(4.4 - 7.6 * (1 - (1 - min(1, i * 0.05 / (m + 0.1))) ** 1.7), 3), 1.4, -86, round(6.2 + 0.25 * math.sin(i * 0.35), 3), 0, 3.0] for i in range(int((m + 0.1) / 0.05) + 1)]
b.prop("dart", (4.4, 1.4, 6.2), name="dart", scale=3.0, path=D, hide=round(m, 3))
throw(b, WALL, l + 0.3, D2MISS, T=l + 0.3 - m, s=1.7, name="slow", out=9.0, stop=0.9)
b.sfx("whoosh", 0.0, 1.0).sfx("crowd_gasp", 0.1, 0.8).sfx("rise", m, 0.8)
b.shot(0, (0.8, -1.6, 0, 10.8, 5, 11.4), 0.66, 0, "ground", amount=0.15)
close(b, m - 0.03, WALL, (-0.35, -0.45), 6.4, 6.8, 0.64, dz=-0.4, amount=0.4)
b.shot(l, "luke", "close", 24, amount=0.35)

b = B("This boy is sixteen.", HALL)
s = b.w(3)
put(b, WALL)
b.at(luke=(0.4, 0, 0)).do("luke", "face", 0, face="worried")
hand(b, "luke")
pose(b, "luke", 0, {"rarm.swing": 60, "head.nod": 0}, "worried")
fans(b, 9.0, -6.0, lib="fans_180", name="crowd1")
b.sign("16", (0.4, -1.4, 8.4), s, size=2.6, color=GOLD).sfx("ding", s, 0.9).fx("sparkle", s, 0.4, 0, 9)
b.shot(0, (0.4, -0.4, 0, 6.2, 3, 10.6), 0.68, 0, "chest", punch=s, amount=0.2)

b = B("And he's about to miss.", HALL)
q = b.w(4)
put(b, WALL)
throw(b, WALL, b.end + 0.25, D2MISS, T=b.end + 0.25, s=1.5, name="slow", out=5.0, stop=0.93)
b.sfx("rise", 0.0, 0.9)
close(b, 0, WALL, (-0.55, -0.75), 4.0, 4.4, 0.66, amount=0.5)

b = B("But go back.", HALL)
g = b.w(1)
put(b, WALL)
h0, q0 = (2.5, -1.2, 5.6), on(WALL, *D2MISS)
b.prop("dart", q0, name="dart", scale=2.2, path=[[round(i * 0.04, 3)] + [round(q0[k] + (h0[k] - q0[k]) * min(1, max(0, (i * 0.04 - 0.1) / 0.42)), 3) for k in (0, 1)] + [-70, round(q0[2] + (h0[2] - q0[2]) * min(1, max(0, (i * 0.04 - 0.1) / 0.42)), 3), 0, 2.2]
                                                for i in range(int(b.end / 0.04) + 3)])
b.at(luke=(3.4, -1.4, 46))
pose(b, "luke", 0, THROW, "shock")
pose(b, "luke", 0.45, BACK, "shock")
b.sign("REWIND", (-0.4, -1.0, 11.2), 0.05, size=1.5, color=GOLD).sfx("ui_scratch", 0.05, 1.0).sfx("whoosh", 0.1, 1.0).shot(0, (-0.8, -2.6, 0, 11.6, 5, 13.0), 0.7, 0, "ground", amount=-0.25)

# ------------------------------------------------------------------ the toy board
b = B("He's one and a half.", ROOM)
s = b.w(1)
size(b, luke_baby=0.42)
b.at(luke_baby=(0, 0, 0)).do("luke_baby", "wave", 0.15, face="grin").do("luke_baby", "face", 0, face="grin")
b.sign("AGE 1 ½", (0, -1.3, 4.5), s, size=0.5, color=GOLD).sfx("ui_pop", s, 0.8).sfx("squeak", 0.05, 0.6)
b.shot(0, (0, -0.4, -0.6, 4.6, 2, 6.2), 0.68, 0, punch=s, amount=0.2)

b = B("He gets a toy dartboard from a pound shop.", TOWN)
g, p = b.w(3), b.w(6)
size(b, luke_baby=0.48, dad=1.05)
b.prop("pound_shop", (0, -9.5, 0), name="shop")
TB = [[0, -3.2, -0.6, 0, 3.0, 0, 0.8], [round(g - 0.1, 3), -3.0, -0.6, 0, 3.2, 0, 0.8], [round(g + 0.12, 3), -0.9, 0.5, 0, 0.35, 0, 0.8], [round(g + 0.2, 3), -0.9, 0.5, 0, 0.1, 0, 0.8], [round(b.end + 0.1, 3), -0.9, 0.5, 0, 0.1, 0, 0.8]]
b.prop("toy_board", (-3.2, -0.6, 3.0), name="toyboard", scale=0.8, path=TB)
b.at(luke_baby=(1.7, 0.3, 14), dad=(-4.0, -1.8, -14)).do("dad", "face", 0, face="happy").do("luke_baby", "face", 0, face="shock")
pose(b, "dad", 0, {"arms.swing": [70, 70]}, "happy")
pose(b, "dad", g + 0.15, {"arms.swing": [30, 30]}, "happy")
pose(b, "luke_baby", g + 0.05, OPEN_ARMS, "love")
b.sfx("bell_ring", 0.05, 0.6).sfx("ui_pop", g, 0.8).sfx("sparkle", g + 0.15, 0.8).fx("sparkle", g + 0.15, -0.9, 1.0, 2.8)
b.shot(0, (-0.8, -0.4, -1.9, 8.6, 4, 8.0), 0.62, 0, amount=0.15).shot(p, (0, -7.0, 0, 14.0, 5, 12.2), 0.7, 0, "ground", amount=0.25)

b = B("He throws. He loves it!", ROOM)
t, l = b.w(1), b.w(3)
size(b, luke_baby=0.48)
put(b, TOY)
b.at(luke_baby=(2.3, 0.4, 42)).do("luke_baby", "face", 0, face="grin")
hand(b, "luke_baby", 0, t + 0.06)
pose(b, "luke_baby", 0, BACK, "grin")
pose(b, "luke_baby", t + 0.02, THROW, "grin")
throw(b, TOY, t + 0.3, (-0.42, 0.3), T=0.24, s=0.85, start=(1.6, 0.6, 2.4))
cycle(b, "luke_baby", CHEER, l - 0.05, None, 0.16, "love")
b.sfx("ding", t + 0.32, 0.7).fx("sparkle", t + 0.32, -2.0, 0.4, 4.4).sfx("squeak", l, 0.7)
b.shot(0, (-0.5, -0.4, -2.0, 7.9, 4, 7.6), 0.64, 0, amount=0.1).shot(l - 0.06, "luke_baby", "close", 20, punch=l)

# ------------------------------------------------------------------ one hundred and eighty
T20 = [spot(20, "treble", d) for d in (-0.3, 0.0, 0.3)]
b = B("At six, he hits one hundred and eighty.", ROOM)
s, h, o, e = b.w(1), b.w(3), b.w(5), b.w(7)
size(b, luke_six=0.72)
put(b, HOME)
b.at(luke_six=(3.0, 0.2, 42)).do("luke_six", "face", 0, face="happy")
for t in (h, o):
    pose(b, "luke_six", max(0, t - 0.3), BACK, "smug")
    pose(b, "luke_six", t - 0.12, THROW, "smug")
hand(b, "luke_six", 0, h - 0.1)
throw(b, HOME, h, T20[0], T=0.2, s=0.75, name="dartA", start=(2.2, 0.6, 3.9), tilt=-9)
throw(b, HOME, o, T20[1], T=0.2, s=0.75, name="dartB")
throw(b, HOME, e, T20[2], T=0.2, s=0.75, name="dartC", tilt=9)
b.sign("AGE 6", (2.1, -1.0, 6.3), s, hide=o, size=0.7, color=GOLD).sfx("ui_pop", s, 0.7)
b.shot(0, (-0.2, -0.6, -1.4, 9.9, 4, 9.4), 0.64, 0, amount=0.12)
close(b, h + 0.16, HOME, (0, 0.1), 5.4, 6.0, 0.64, dz=-0.8, punch=e, amount=0.2)

b = B("Three darts.", ROOM)
put(b, HOME)
for i, n in enumerate("ABC"):
    stuck(b, HOME, T20[i], 0.75, "dart" + n, (-9, 0, 9)[i])
b.sfx("ui_confirm", b.w(1), 0.9).fx("sparkle", b.w(1), *on(HOME, 0, 0.75, 0.8))
b.shot(0, on(HOME, 0, 0.45)[:2] + (2.7, 2.6, 2, 3.4), 0.6, HOME["yaw"] + 8, punch=b.w(1), amount=0.2)

b = B("The most you can get.", ROOM)
q = b.w(1)
size(b, luke_six=0.78)
put(b, HOME)
for i, n in enumerate("ABC"):
    stuck(b, HOME, T20[i], 0.75, "dart" + n, (-9, 0, 9)[i])
b.at(luke_six=(0.9, 1.0, 10))
cheer(b, "luke_six", step=0.2)
b.sign("180!", (0.9, -0.2, 6.8), 0.05, size=1.25, color=GOLD).fx("confetti", 0.1, 1.5, 0.6, 7).sfx("ding", 0.05, 1.0).sfx("crowd_cheer", 0.1, 0.5)
b.shot(0, (0.2, -0.2, 0, 7.6, 4, 9.2), 0.68, 0, punch=q, amount=0.15)

# ------------------------------------------------------------------ sixteen: the biggest show
b = B("At sixteen, he walks into the biggest darts show on earth.", HALL)
w, g = b.w(3), b.w(5)
arch(b)
size(b, luke=1.0)
b.at(luke=(0, -8.0, 0)).do("luke", "walk", 0.05, to=[0, -0.6], dur=b.end - 0.2).do("luke", "face", 0, face="shock").do("luke", "face", g, face="happy")
b.sfx("crowd_cheer", 0.0, 0.9).sfx("whoosh", 0.05, 0.8).sfx("crowd_sing", g, 0.6).fx("confetti", g + 0.1, 4, -3, 13).fx("confetti", g + 0.2, -4, -3, 13)
b.shot(0, (0, -4.4, -1.2, 8.6, 6, 8.8), 0.64, 0, "ground", amount=0.15).shot(g - 0.04, (0, -5.0, 0, 15.6, 8, 17.5), 0.74, 0, "ground", amount=0.2)

b = B("His first time ever.", HALL)
f = b.w(1)
arch(b)
b.at(luke=(0, 0, 0)).do("luke", "look", 0.05, turn=32, nod=-14).do("luke", "look", f + 0.2, turn=-32, nod=-14).do("luke", "face", 0, face="shock")
b.sfx("crowd_cheer", 0.0, 0.5).shot(0, "luke", "close", 18, "chest", amount=0.4)

b = B("He wins!", HALL)
w = b.w(1)
put(b, WALL)
size(b, luke=1.0)
b.at(luke=(1.0, 0, 6))
cheer(b, "luke", step=0.16)
b.fx("confetti", 0.05, 0.4, 0, 9).fx("confetti", 0.1, 2.4, -1, 8).sfx("crowd_cheer", 0.0, 1.0).sfx("punch", w, 0.8).shot(0, (0.6, -0.4, 0, 6.6, 3, 7.8), 0.66, 0, "ground", kick=w, amount=0.1)

b = B("And the whole crowd sings, you've got school in the morning!", HALL)
c, y, k = b.w(3), b.w(5), b.w(7)
CROWD = (("santa", 5.0, -1.2), ("king_putt", 0, -1.6), ("pizza_guy", -5.0, -1.2))
size(b, king_putt=0.95, santa=1.0, pizza_guy=1.0)
for i, (n, x, yy) in enumerate(CROWD):
    b.at(**{n: (x, yy, 0)})
    cycle(b, n, SWAY, 0.0, None, 0.3, "scream" if i % 2 else "joy")
b.prop("school_banner", (0, -4.2, 0), name="school", path=[[round(0.15 * i, 3), 0, -4.2, 0, 0.25 * (i % 2) + (2.5 if 0.15 * i > y else -3.2 * (1 - 0.15 * i / y)), 0] for i in range(int(b.end / 0.15) + 3)])
for sx in (1, -1):
    fans(b, sx * 13.0, -6.4, lib="fans_180", phase=sx, name="crowd%d" % sx)
b.sfx("crowd_sing", 0.0, 1.0).sfx("bell_ring", k, 0.7)
b.shot(0, (0, -1.6, 0, 12.6, 3, 7.4), 0.6, 0, "ground", amount=0.15).shot(y - 0.04, (0, -3.2, 0, 13.4, 4, 13.2), 0.7, 0, "ground", punch=k, amount=0.12)

b = B("So he has a kebab.", TOWN, look="poolnight")
k = b.w(4)
b.prop("kebab_shop", (0, -9.0, 0), name="shop")
b.at(luke=(0.3, 0.4, 0)).do("luke", "hold", 0, item="kebab", arm="down").do("luke", "face", 0, face="love")
pose(b, "luke", 0, {"rarm.swing": 84, "rarm.raise": 26}, "love")
pose(b, "luke", k, {"rarm.swing": 100, "rarm.raise": 30, "head.turn": 24}, "love")
b.sfx("ding", k, 0.8).sfx("sparkle", 0.05, 0.5).fx("sparkle", k, -0.8, 1.4, 4.6).shot(0, (0.3, -1.0, -3.2, 7.0, 4, 12.2), 0.72, 0, "chest", punch=k, amount=0.2)

# ------------------------------------------------------------------ he keeps winning
b = B("Then he wins again.", HALL)
t = b.w(2)
put(b, WALL)
throw(b, WALL, t, (0.0, 0.0), T=0.3, s=1.4)
b.fx("sparkle", t + 0.02, *on(WALL, 0.2, 0.3, 1.0)).sfx("crowd_cheer", t, 0.8)
close(b, 0, WALL, (0, 0), 6.6, 7.0, 0.64, dz=-0.5, kick=t, amount=0.2)

b = B("And again.", HALL)
t = b.w(1)
put(b, WALL)
stuck(b, WALL, (0.0, 0.0), 1.4)
throw(b, WALL, t, spot(20, "treble"), T=0.2, s=1.4)
b.sfx("crowd_cheer", t, 0.8)
b.shot(0, on(WALL, 0, 0.3)[:2] + (4.6, 4.4, 2, 5.0), 0.62, WALL["yaw"] + 30, "chest", kick=t, amount=0.1)

b = B("He even beats a five time champion.", HALL)
h, f, c = b.w(2), b.w(4), b.w(6)
size(b, dart_vet=1.05)
b.at(luke=(2.3, 0, 38), dart_vet=(-2.3, 0, -38))
for i in range(5):
    x = -6.6 + 3.3 * i
    b.prop("trophy", (x, -4.2, 0), name="trophy%d" % i, scale=0.62, show=round(f + 0.05 * i, 3), path=[[round(f + 0.05 * i, 3), x, -4.2, 0, 5.4, 0, 0.1], [round(f + 0.05 * i + 0.12, 3), x, -4.2, 0, 7.2, 0, 0.8], [round(f + 0.05 * i + 0.2, 3), x, -4.2, 0, 7.0, 0, 0.62], [round(b.end + 0.1, 3), x, -4.2, 0, 7.0, 0, 0.62]])
pose(b, "dart_vet", 0, "arms_crossed", "smug")
pose(b, "luke", 0, {"rarm.swing": 40}, "happy")
b.do("dart_vet", "face", h, face="shock")
cheer(b, "luke", t0=h, t1=c - 0.1, step=0.2)
cycle(b, "dart_vet", CLAP, c - 0.2, None, 0.16, "happy")
pose(b, "luke", c, {"rarm.swing": 76, "larm.swing": 0, "arms.raise": [4, 4]}, "joy")
b.sfx("ding", h, 0.8).sfx("crowd_cheer", h, 0.7).sfx("sparkle", f, 0.9)
b.shot(0, (0, 0, 0, 9.0, 4, 6.6), 0.6, 0, "ground", punch=h, amount=0.1).shot(f - 0.04, (0, -2.4, -2.2, 15.4, 4, 12.0), 0.7, 0, "ground", amount=0.15)

# ------------------------------------------------------------------ the final, and the miss
b = B("Now he's in the final.", HALL)
f = b.w(4)
b.prop("score_42", (0, -6.6, 0), name="score")
b.at(luke=(3.9, -0.8, 14), dart_rival=(-3.9, -0.8, -14)).do("luke", "face", 0, face="happy").do("dart_rival", "face", 0, face="worried")
hand(b, "luke")
pose(b, "luke", 0, {"rarm.swing": 46}, "happy")
pose(b, "dart_rival", 0, "arms_crossed", "worried")
b.sfx("thud", 0.05, 0.8).sfx("crowd_gasp", 0.0, 0.5).sfx("ui_confirm", f, 0.8).shot(0, (0, -4.0, 0, 12.6, 6, 13.2), 0.72, 0, "ground", punch=f, amount=0.15)

b = B("One dart to go five two up.", HALL)
d, u = b.w(1), b.w(4)
put(b, WALL)
b.at(luke=(2.6, -0.6, 36))
hand(b, "luke")
pose(b, "luke", 0, AIM, "worried")
pose(b, "luke", u, BACK, "worried")
b.sign("5 - 2?", (0.9, -2.6, 9.6), u, size=1.3, color=GOLD).sfx("rise", 0.0, 0.9).sfx("ui_question", u, 0.6)
b.shot(0, "luke", 0.7, 14, "chest", amount=0.3).shot(u - 0.05, (0.4, -1.6, 0, 9.0, 4, 12.4), 0.7, 0, "ground", amount=0.15)

b = B("He misses.", HALL)
t = b.w(1, 0.08)
put(b, WALL)
throw(b, WALL, t, D2MISS, T=0.26, s=1.35, tilt=4)
b.fx("impact", t, *on(WALL, D2MISS[0], D2MISS[1], 0.7)).sfx("ui_error", t + 0.05, 1.0).sfx("crowd_gasp", t + 0.05, 1.0)
close(b, 0, WALL, (-0.5, -0.72), 3.6, 4.0, 0.64, dz=-0.3, kick=t, amount=0.15)

b = B("And he loses.", HALL)
l = b.w(2)
put(b, WALL)
stuck(b, WALL, D2MISS, 1.35, tilt=4)
b.at(luke=(1.0, 0, 0)).do("luke", "face", 0, face="shock")
pose(b, "luke", 0.02, HEAD, "shock")
pose(b, "luke", l + 0.1, DOWN, "sad")
b.sfx("ui_drop", l, 0.9).shot(0, "luke", 0.72, 0, "chest", amount=0.35)

b = B("Seven four.", HALL)
s = b.w(1)
b.prop("score_47", (0, -6.6, 0), name="score")
b.prop("trophy", (-0.6, -1.0, 0), name="cup", scale=0.8)
b.at(luke=(3.1, -0.6, 8), dart_rival=(-3.2, -0.8, 0))
pose(b, "luke", 0, DOWN, "sad")
pose(b, "dart_rival", 0, {"arms.swing": [160, 160], "arms.raise": [-14, -14]}, "joy")
b.fx("confetti", 0.05, -3.4, -1, 11).sfx("ui_error", 0.02, 0.6).sfx("crowd_cheer", 0.1, 0.5).sfx("thud", s, 0.7).shot(0, (0, -4.0, 0, 11.4, 6, 13.2), 0.72, 0, "ground", punch=s, amount=0.12)

# ------------------------------------------------------------------ one year later
b = B("But one year later, he's back.", HALL)
y, k = b.w(1), b.w(5)
arch(b)
size(b, luke=1.1)
b.at(luke=(0, -7.4, 0)).do("luke", "walk", 0.0, to=[0, -0.6], dur=b.end - 0.1).do("luke", "face", 0, face="smug")
b.sign("1 YEAR LATER", (0, -3.0, 8.05), y, size=1.0, color=GOLD).sfx("ui_confirm", y, 0.8).sfx("crowd_cheer", 0.0, 1.0).sfx("thud", k, 0.7).fx("confetti", k, 3, -3, 12).fx("confetti", k, -3, -3, 12)
b.shot(0, (0, -4.6, -2.8, 11.6, 7, 12.6), 0.7, 0, "ground", punch=k, amount=0.25)

b = B("Same stage.", HALL)
q = b.w(1)
put(b, WALL)
size(b, luke=1.1)
b.at(luke=(2.4, -1.0, 36)).do("luke", "face", 0, face="smug")
hand(b, "luke")
pose(b, "luke", 0, {"rarm.swing": 50}, "smug")
b.sfx("metal_heavy", 0.05, 0.6).sfx("crowd_cheer", 0.0, 0.5).shot(0, (-0.5, -2.6, 0, 11.8, 6, 15.0), 0.74, 0, "ground", punch=q, amount=0.25)

b = B("Same final.", HALL)
q = b.w(1)
size(b, luke=1.1)
b.prop("score_00", (0, -6.6, 0), name="score")
b.at(luke=(3.9, -0.8, 14), dart_pro=(-3.9, -0.8, -14)).do("dart_pro", "face", 0, face="smug")
hand(b, "luke")
pose(b, "luke", 0, {"rarm.swing": 46}, "smug")
pose(b, "dart_pro", 0, "arms_crossed", "smug")
b.sfx("thud", 0.03, 0.8).shot(0, (0, -4.0, 0, 12.6, 6, 13.2), 0.72, 0, "ground", punch=q, amount=0.12)

b = B("One nil. Two nil. Three nil. Four nil!", HALL)
n = [b.w(i) for i in (0, 2, 4, 6)]
size(b, luke=1.1)
SC = ("score_10", "score_20", "score_30", "score_40")
for i, lib in enumerate(SC):
    b.prop(lib, (0, -6.6, 0), name="score" + str(i), show=round(n[i], 3), **({"hide": round(n[i + 1], 3)} if i < 3 else {}))
b.at(luke=(4.0, -1.4, 20), dart_pro=(-4.0, -1.4, -14))
hand(b, "luke")
for i in range(4):
    pose(b, "luke", n[i], THROW, "smug")
    if i < 3:
        pose(b, "luke", n[i] + 0.28, BACK, "smug")
    b.sfx("wood_knock", n[i] + 0.02, 1.0).sfx("ding", n[i] + 0.04, 0.6 + 0.12 * i)
pose(b, "luke", n[3] + 0.16, {"rarm.swing": 172, "rarm.raise": 6, "head.nod": -8}, "joy")
for i, fc in enumerate(("worried", "shock", "terror", "dizzy")):
    b.do("dart_pro", "face", n[i], face=fc)
pose(b, "dart_pro", n[2], HEAD, "terror")
b.fx("confetti", n[3], 0, -4, 13).sfx("crowd_cheer", n[3], 1.0)
b.shot(0, (0, -4.0, 0, 13.2, 6, 13.6), 0.72, 0, "ground", kick=n[1]).shot(n[2] - 0.02, (0, -4.6, 0.4, 13.2, 4, 13.0), 0.7, 0, "ground", kick=n[3], amount=0.1)

b = B("And this time, he doesn't let go.", HALL)
l = b.w(5)
put(b, WALL)
size(b, luke=1.1)
b.at(luke=(1.6, 0, 26))
hand(b, "luke")
pose(b, "luke", 0, AIM, "smug")
pose(b, "luke", l, BACK, "smug")
b.sfx("rise", 0.0, 0.9).shot(0, "luke", "close", 12, "chest", amount=0.45)

b = B("He wins.", HALL)
w = b.w(1)
put(b, WALL)
throw(b, WALL, w, spot(16, "double"), T=0.24, s=1.4)
b.sfx("crowd_cheer", w, 1.0).fx("sparkle", w, *on(WALL, 0.7, -0.6, 1.0)).fx("confetti", w + 0.05, *on(WALL, 0, 0.6, 2.0))
close(b, 0, WALL, (0.25, -0.35), 5.6, 6.0, 0.64, dz=-0.3, kick=w, amount=0.15)

b = B("At seventeen.", HALL)
s = b.w(1)
size(b, luke=1.1)
b.at(luke=(0, 0, 0))
pose(b, "luke", 0, {"arms.swing": [168, 168], "arms.raise": [-14, -14], "head.nod": -10}, "joy")
b.sign("17", (0, -1.0, 8.8), s - 0.1, size=2.4, color=GOLD).fx("confetti", 0.02, 1, -0.5, 10).fx("confetti", 0.1, -2, -0.5, 9).sfx("ding", s, 1.0).sfx("crowd_cheer", 0.0, 1.0)
b.shot(0, (0, -0.4, 0, 6.8, 3, 11.6), 0.7, 0, "ground", punch=s, amount=0.15)

b = B("The youngest darts world champion ever.", HALL)
y, w = b.w(1), b.w(3)
arch(b)
size(b, luke=1.1)
b.at(luke=(0, -1.0, 0))
pose(b, "luke", 0, {"arms.swing": [166, 166], "arms.raise": [-12, -12], "head.nod": -8}, "joy")
b.prop("trophy", (0, -0.7, 6.3), name="trophy", scale=1.0, path=[[0, 0, -0.7, 0, 5.4, 0, 0.7], [0.16, 0, -0.7, 0, 6.7, 0, 1.12], [0.26, 0, -0.7, 0, 6.3, 0, 1.0], [round(b.end + 0.1, 3), 0, -0.7, 24, 6.4, 0, 1.0]])
for i in range(5):
    b.fx("confetti", 0.05 + 0.3 * i, (-4, 3, 0, -2, 4)[i], -1, 13)
b.sfx("ui_confirm", 0.0, 1.0).sfx("crowd_cheer", 0.0, 1.0).sfx("sparkle", w, 0.8)
b.shot(0, (0, -0.8, 0.8, 7.4, 3, 11.4), 0.7, 0, "ground", amount=0.12).shot(w - 0.03, (0, -5.0, 0, 15.0, 8, 17.0), 0.74, 0, "ground", punch=w + 0.05, amount=0.12)

# ------------------------------------------------------------------ the reveal
b = B("And this really happened.", HALL)
r = b.w(2)
O = lambda t, z: [round(t, 3), 0, -6, 0, z, 0]  # noqa: E731
b.prop("luke_board", (0, -6, 0), name="board", path=[O(0, 30), O(r - 0.2, 30), O(r, 3.4), O(r + 0.08, 4.0), O(r + 0.16, 3.4), O(b.end + 0.1, 3.4)])
size(b, luke=0.85)
b.at(luke=(0, 0, 0)).do("luke", "face", 0, face="happy")
pose(b, "luke", r + 0.2, OPEN_ARMS, "joy")
b.fx("dust", r, 5, -5, 0.2, 0.6).fx("dust", r, -5, -5, 0.2, 0.6).fx("sparkle", r + 0.2, 4, -4, 12).sfx("whoosh", r - 0.2, 0.9).sfx("thud", r, 1.0).sfx("ui_confirm", r + 0.1, 1.0)
b.shot(0, (0, -3, -1.7, 14.6, 5, 16.6), 0.72, 0, "ground", kick=r, amount=0.05)

b = B("Luke Littler. Twenty twenty-five.", HALL)
y = b.w(2)
b.prop("luke_board", (0, -6, 3.4), name="board")
b.prop("trophy", (3.9, -2.4, 0), name="trophy", scale=0.7)
size(b, luke=0.85)
b.at(luke=(0, -1.0, 0))
cheer(b, "luke")
for sx in (1, -1):
    fans(b, sx * 9.6, -8.6, lib="fans_180", phase=sx, name="crowd%d" % sx)
b.fx("confetti", 0.05, 0, -3, 13).fx("confetti", y, 3, -3, 12).fx("confetti", y + 0.05, -3, -3, 12).sfx("ding", 0.0, 0.9).sfx("crowd_cheer", 0.05, 0.8).sfx("ding", y, 1.0)
b.shot(0, (0, -4, -1.7, 14.8, 5, 16.6), 0.72, 0, "ground", amount=0.05).shot(y - 0.05, (0, -5.8, 0.4, 14.4, 1, 13.6), 0.68, 0, punch=y, amount=0.12)

# ------------------------------------------------------------------ the tease
b = B("But how do you win a tennis trophy with your flight home already booked?", COURT)
w, t, f, h = b.w(4), b.w(7), b.w(10), b.w(13)
b.at(racket_girl=(0, 0, 0)).do("racket_girl", "hold", 0, item="racket", arm="down").do("racket_girl", "face", 0, face="happy")
pose(b, "racket_girl", 0, {"rarm.swing": 150, "rarm.raise": 6}, "happy")
b.prop("trophy", (3.6, -1.6, 0), name="trophy", scale=1.0, path=[[0, 4.0, -1.6, 0, 0, 0, 1.0], [round(t, 3), 4.0, -1.6, 0, 0, 0, 1.0], [round(t + 0.1, 3), 4.0, -1.6, 0, 0.5, 0, 1.15], [round(t + 0.2, 3), 4.0, -1.6, 0, 0, 0, 1.0], [round(b.end + 0.1, 3), 4.0, -1.6, 0, 0, 0, 1.0]])
b.prop("home_suitcase", (-3.0, 0.2, 0), name="suitcase", scale=0.95, yaw=-14)
TK = lambda q, z, k: [round(q, 3), 0, -2.6, 0, z, 0, k]  # noqa: E731
b.prop("home_ticket", (0, -2.6, 9.4), name="ticket", scale=0.95, show=round(f - 0.05, 3), path=[TK(f - 0.05, 14.0, 0.95), TK(f + 0.12, 8.6, 0.95), TK(f + 0.22, 9.2, 0.95), TK(b.end + 0.1, 9.4, 0.95)])
b.do("racket_girl", "look", f, turn=0, nod=-14).do("racket_girl", "face", f, face="shock").do("racket_girl", "face", h, face="worried")
pose(b, "racket_girl", f - 0.1, {"rarm.swing": 24, "rarm.raise": 10})
b.sfx("racket_hit", 0.05, 0.8).sfx("sparkle", t, 0.9).sfx("whoosh", f - 0.05, 0.9).sfx("ui_question", h, 0.9).fx("sparkle", t, 3.6, -0.6, 5)
b.shot(0, (0.4, -0.6, 0, 9.4, 4, 6.8), 0.6, 0, "ground", punch=t, amount=0.12).shot(f - 0.08, (0, -1.4, 0, 9.6, 4, 12.4), 0.7, 0, "ground", punch=f + 0.12, amount=0.12)

mini_stage.BIG.clear()
mini_stage.finish(cast=CAST, extras=("ben", "zoe"))
