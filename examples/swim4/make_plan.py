"""Writes plan.json for "The Man in the Chair", episode 4 of the swimming series:
    python examples/swim4/make_plan.py bounce/clips/swim4
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "bounce", "tools"))
from swim_staging import *  # noqa: E402,F403

open_clip(sys.argv[1])
DARK = dict(look="pooldark")


def croc(b, state, t0, t1, x, y, yaw, z=0.0, s=0.5, to=None, step=0.16, tilt=3, name=None):
    """The crocodile (yaw like the dog: 0 = to the camera, -84 = to the left); to = (x, y) crawls there."""
    lib = {"half": "swim_croc", "shut": "swim_croc_shut", "open": "swim_croc_open", "wide": "swim_croc_wide"}[state]
    P, t, i = [], t0, 0
    q = to or (x, y)
    while t <= t1 + 1e-6 or not P:
        u = min(1.0, (t - t0) / max(0.01, t1 - t0))
        go = to is not None and u < 1
        P.append([round(t, 3), round(x + (q[0] - x) * u, 3), round(y + (q[1] - y) * u, 3), round(yaw + ((tilt if i % 2 else -tilt) if go else 0), 2), round(z + (0.25 * s if i % 2 and go else 0), 3), 0, s])
        t, i = t + step, i + 1
    P.append([round(t1 + 0.1, 3), q[0], q[1], yaw, z, 0, s])
    kw = {} if t1 >= b.end else {"hide": round(t1, 3)}
    return b.prop(lib, (x, y, z), name=name or "croc%d" % len(b.d.get("props", [])), path=P, scale=s, show=round(t0, 3), **kw)


def snap(b, t0, t1, x, y, yaw, s=0.5, z=0.0, every=0.22, states=("wide", "shut")):
    """Its jaws go open, shut, open, shut."""
    t, i = t0, 0
    while t < t1 - 0.03:
        e = min(t1, t + every)
        croc(b, states[i % len(states)], t, e if e < t1 - 0.03 else t1, x, y, yaw, z, s)
        if states[i % len(states)] == "shut":
            b.sfx("wood_knock", t, 0.9)
        t, i = e, i + 1
    return b


def carry(b, x, y, face="worried", bface="happy", who="milo"):
    """Milo with his baby brother in his arms."""
    faces(b, **{who: face, "baby": bface}).at(**{who: (x, y, 0), "baby": (x, y + 1.05, 0, -0.55)})
    sizes(b, **{who: 0.70})
    touch(b, (who, "baby"))
    pose(b, who, -0.4, CARRY, face)
    return pose(b, "baby", -0.4, {"arms.swing": [30, 30], "arms.raise": [30, 30], "legs.swing": [60, 60]}, bface)


# ------------------------------------------------------------------ the rule
b = B("In this town, if you swim front crawl, you come out crawling. With teeth.", POOL)
y, w = T(b, "you", 0, 2), T(b, "with")
c = y - 0.05
faces(b, real="joy")
swim(b, "real", CRAWL, (5.0, -9.0), (1.0, -8.0), 0, 0.5, step=0.13, yaw=-34, face="joy", wash=1.2, loud=0.5, depth=0.9)
b.do("real", "hide", 0.46)
splash(b, 0.0, 6.4, -10.6, 1.2)
poof(b, 0.38, 0.6, -12.6, 0.4, 1.3)
splash(b, 0.46, 3.0, -9.4, 1.5)
splash(b, 0.5, -3.4, -9.4, 1.3, loud=0.4)
P = []
for i in range(int((c - 0.46) * 24) + 2):
    u = min(1.0, i / 9)
    P.append([round(0.46 + i / 24, 3), 0.2, round(-11.5 + 2.0 * u, 3), 24, round(-5.5 + 5.6 * u + 0.5 * math.sin(math.pi * u), 3), round(22 * (1 - u), 1), 0.55])
b.prop("swim_croc_wide", (0.2, -11.5, -5.5), name="croc", path=P, scale=0.55, show=0.46, hide=round(c, 3))
b.sfx("rise", 0, 0.5).sfx("thud", 0.55, 1.3).sfx("punch", 0.6, 0.9)
b.sign("PART 4", (0, -13, 9.6), 0.75, c, 0.75, GOLD)
croc(b, "half", c, w - 0.04, -5.0, -0.8, -72, s=0.55, to=(1.6, 0.6), step=0.12, tilt=5, name="crawl")
for i in range(6):
    b.sfx("thud", c + 0.12 + 0.2 * i, 0.6)
snap(b, w - 0.04, b.end + 0.02, 1.0, -1.6, -28, 0.55, every=0.2)
b.shot(0, (1.2, -8.4, -0.5, 8.6, 4, 7.0), 0.58, 0, "chest", kick=0.46, amount=0.1).shot(c, (-1.0, 0, 0, 13, 6, 7.0), 0.6, 0, "chest", move="hold").shot(w - 0.04, (0, 2.4, 0.4, 6.6, 4, 6.2), 0.6, 0, "chest", kick=w)
b = B("And this one has been down here for ten years.", BOTTOM, **DARK)
t = T(b, "ten")
croc(b, "shut", 0, b.end, 1.2, -5.4, -24, s=0.62)
b.sign("10 YEARS", (0, -11.5, 9.6), t, None, 0.8, GOLD)
b.sfx("thud", 0.1, 0.8).sfx("ui_drop", t, 0.7).sfx("bubbles", 0.5, 0.4).shot(0, (0.4, -2, 0, 9.4, 6, 9.4), 0.62, 0, "chest", amount=0.35)
b = B("I was holding a baby. The baby was my big brother.", BOTTOM)
h, t, g = T(b, "holding"), T(b, "the"), T(b, "big")
carry(b, 0, 1.0, "worried", "happy")
b.do("milo", "face", t, face="sad").do("baby", "face", g, face="grin")
b.sfx("ui_question", h, 0.5).sfx("squeak", g, 0.7).sfx("boing", g + 0.05, 0.4)
b.shot(0, (0, 1.4, 0, 4.4, 3, 4.6), 0.54, 0).shot(t - 0.05, (0, 1.9, 1.0, 2.6, 2, 3.0), 0.54, 0, punch=g)
b = B("The crocodile opened its mouth.", BOTTOM)
o, m = T(b, "opened"), T(b, "mouth")
carry(b, 2.6, 1.8, "terror", "shock")
croc(b, "shut", 0, o, -3.6, -7.4, -28, s=0.58)
croc(b, "half", o, m, -3.6, -7.4, -28, s=0.58)
croc(b, "wide", m, b.end + 0.02, -3.6, -7.4, -28, s=0.58)
shake(b, "milo", 0, b.end, 3, 0.07, "terror")
b.sfx("rise", o, 0.8).sfx("wood_knock", o, 0.8).sfx("thud", m, 1.1)
b.shot(0, (-0.4, -2, 0, 9.4, 6, 8.0), 0.62, 0, "chest", punch=m)
b = B("I closed my eyes.", BOTTOM)
c_ = T(b, "closed")
carry(b, 0, 1.0, "terror", "shock")
b.do("milo", "face", c_ - 0.05, face="sleep").do("milo", "look", c_ - 0.05, turn=20, nod=-8)
b.sfx("ui_drop", c_, 0.4).shot(0, (0, 1.4, 0.2, 3.8, 3, 4.2), 0.54, 0, amount=0.4)
b = B("And it put something in my hand. A whistle.", BOTTOM)
p, h, w = T(b, "put"), T(b, "hand"), T(b, "whistle")
faces(b, milo="sleep").at(milo=(2.2, 1.2, -20))
sizes(b, milo=0.70)
pose(b, "milo", 0, {"rarm.swing": 84, "rarm.raise": 6, "head.nod": 8}, "sleep")
croc(b, "half", 0, h, -4.7, -5.4, -50, s=0.46)
croc(b, "shut", h, b.end + 0.02, -4.7, -5.4, -50, s=0.46)
arc(b, "gold_whistle", (0, p, (-0.6, 0.2, 2.6), (-0.6, 0.2, 2.6), 0, 40, 40, 0, 0), (p, h, (-0.6, 0.2, 2.6), (1.4, 3.1, 1.75), 1.4, 40, 50, 0, 0), scale=1.15, name="whistle")
b.do("milo", "face", h + 0.1, face="shock").do("milo", "look", h + 0.1, turn=0, nod=14)
b.sfx("ui_pop", h, 0.9).sfx("ding", w, 0.8).fx("sparkle", w, 1.6, 3.6, 3.0)
b.shot(0, (0, 0.6, 0, 7.6, 5, 6.0), 0.6, 0, "chest", punch=h)
b = B("A real lifeguard's whistle.", BOTTOM)
r, w = T(b, "real"), T(b, "whistle")
P = [[round(i / 12, 3), 0, 2.0, round(60 + 50 * i / (b.end * 12), 1), round(1.4 + 0.1 * math.sin(i * 0.6), 3), 0, 4.4] for i in range(int(b.end * 12) + 3)]
b.prop("gold_whistle", (0, 2.0, 1.4), name="whistle", path=P, scale=4.4)
b.fx("sparkle", r, 1.6, 3.4, 5.4).fx("sparkle", w, -1.6, 3.4, 4.6).sfx("sparkle", 0.05, 0.8).sfx("ref_whistle", r + 0.1, 0.5)
b.shot(0, (0, 2.0, 1.2, 4.4, 4, 5.0), 0.56, 0, punch=w)
b = B("Wait. This was the real lifeguard?", BOTTOM)
t, r = T(b, "this"), T(b, "real")
faces(b, milo="shock").at(milo=(3.0, 1.0, -36))
sizes(b, milo=0.70)
croc(b, "shut", 0, r, -3.4, -6.4, -28, s=0.52)
croc(b, "half", r, b.end + 0.02, -3.4, -6.4, -28, s=0.52)
pose(b, "milo", t, "hands_on_head", "scream")
b.sfx("ui_question", 0.05, 0.8).sfx("wood_knock", r, 0.8).sfx("ding", r, 0.7).shot(0, (0.4, -1, 0, 8.6, 6, 7.6), 0.62, 0, "chest", punch=r)

# ------------------------------------------------------------------ the man in the chair
b = B("Then who was the man in the chair?", MOON)
w, c_ = T(b, "who"), T(b, "chair")
faces(b, guard="smug").at(guard=(18, -11.0, 0)).do("guard", "sit", -0.9, on="chair").do("guard", "face", c_, face="evil")
b.do("guard", "look", 0, turn=0, nod=12).sfx("rise", w, 0.6).sfx("thud", c_, 1.2)
b.shot(0, (18, -11, 0, 8.6, 4, 12.4), 0.66, -18, "ground", punch=c_)
b = B('"I\'m the man who can\'t swim," he said.', MOON)
m, c_, h = T(b, "man"), T(b, "can't"), T(b, "he")
faces(b, guard="evil").at(guard=(18, -11.0, 0)).do("guard", "sit", -0.9, on="chair").do("guard", "face", c_, face="sad").do("guard", "look", c_, turn=-14, nod=2)
b.sfx("ui_drop", c_, 0.9).shot(0, (18, -10.6, 6.6, 4.4, 3, 4.6), 0.54, -18, punch=c_)
b = B('"One day, everybody laughed at me.', POOL)
e, l = T(b, "everybody"), T(b, "laughed")
faces(b, guard="cry", ben="joy", zoe="joy", mia="joy").at(guard=(0, -8.4, 0, 2.6), ben=(4.3, -2.8, 140), zoe=(-4.3, -3.0, -140), mia=(5.2, -9.6, -60, 2.2))
cycle(b, "guard", (DOGGY[0], DOGGY[1]), 0, b.end, 0.16, "cry")
for n in ("guard",):
    pose(b, n, 0, {"torso.pitch": 0, "head.nod": 0, "arms.swing": [170, 120], "arms.raise": [20, 30]}, "cry")
b.d["do"] = [d_ for d_ in b.d["do"] if not (d_["who"] == "guard" and d_["do"] == "pose")]
cycle(b, "guard", ({"arms.swing": [170, 120], "arms.raise": [14, 34]}, {"arms.swing": [120, 170], "arms.raise": [34, 14]}), 0, b.end, 0.14, "cry")
foam(b, [(0, 0, -8.4), (b.end, 0, -8.4)], 1.0)
b.prop("lane_float", (-2.6, -6.6, -0.4), name="duck", scale=1.0, path=[[round(i / 6, 3), -2.6, -6.6, 10 * (-1) ** i, -0.4 + 0.15 * (i % 2), 0, 1.0] for i in range(int(b.end * 6) + 3)])
for n in ("ben", "zoe"):
    pose(b, n, l - 0.3, {"rarm.swing": 100, "torso.pitch": 8}, "joy")
    shake(b, n, l - 0.2, b.end, 5, 0.1, "joy")
pose(b, "mia", l - 0.3, {"rarm.swing": 100}, "joy")
b.sign("HA HA HA!", (0, -10.6, 6.8), l, None, 0.8, GOLD)
b.sfx("crowd_cheer", l - 0.2, 0.8).sfx("boing", l, 0.6).sfx("splash", 0.1, 0.5).sfx("quack", 0.3, 0.5)
b.shot(0, (0, -7, -0.4, 12.8, 6, 8.4), 0.6, 0, "chest", punch=l)
b = B('So now, nobody swims. Ever."', MOON)
n, e = T(b, "nobody"), T(b, "ever")
faces(b, guard="furious").at(guard=(0, -1.0, 0)).do("guard", "hold", 0, item="bug_net", arm="down")
pose(b, "guard", 0, {"rarm.swing": 150, "rarm.raise": 14, "larm.swing": 20}, "furious").do("guard", "face", e, face="evil")
b.sign("NO SWIMMING", (0, -2.6, 11.0), n, e - 0.06, 0.6, RED).sfx("thud", n, 1.0).sfx("thud", e, 1.3).sfx("ui_error", e, 0.6)
b.shot(0, (0, -1, 0, 6.8, 3, 9.6), 0.62, 0, "ground").shot(e - 0.05, (0, -1, 3.4, 4.0, 3, 3.6), 0.56, 0, "chest", kick=e)

# ------------------------------------------------------------------ the old sign
b = B("Then the crocodile pointed at the wall. There was an old sign.", BOTTOM, not_shown={"pointed": "the crocodile turns its nose to the wall"})
p, t, o = T(b, "pointed"), T(b, "there"), T(b, "old")
faces(b, milo="worried").at(milo=(3.4, 0.6, -40))
sizes(b, milo=0.70)
croc(b, "shut", 0, p, -2.8, -3.4, -30, s=0.5)
P = [[round(p, 3), -2.8, -3.4, -30, 0, 0, 0.5], [round(p + 0.2, 3), -2.8, -3.4, -150, 0, 0, 0.5], [round(b.end + 0.1, 3), -2.8, -3.4, -150, 0, 0, 0.5]]
b.prop("swim_croc_shut", (-2.6, -3.4, 0), name="crocb", path=P, scale=0.5, show=round(p, 3), hide=round(t - 0.05, 3))
b.prop("old_sign", (0, -13.4, 3), name="sign", yaw=0)
b.do("milo", "turn", p + 0.2, yaw=170).do("milo", "hide", t - 0.05).sfx("whoosh", p, 0.7).sfx("ui_question", t, 0.7)
b.shot(0, (0.2, -1, 0, 8.8, 6, 6.8), 0.6, 0, "chest", punch=p).shot(t - 0.05, (0, -13.4, 2.6, 13.4, 2, 10.6), 0.62, 0, "chest", amount=0.4)
b = B("Butterfly. Doggy paddle. Backstroke. Front crawl.", BOTTOM)
q = [0.0, T(b, "doggy"), T(b, "backstroke"), T(b, "front")]
b.prop("old_sign", (0, -13.4, 3), name="sign")
e = q[1:] + [b.end + 0.02]
ends = [round(x - 0.03, 3) for x in e]
flyer(b, "fly_baker", [(0, 3.4, -7.0, 1.6, -10), (q[1], 2.6, -7.0, 2.6, -10)], 1.7, hide=ends[0], flap=5)
dog(b, [(q[1], 2.0, -6.4, 30), (q[2], 2.0, -6.4, 30)], scale=1.1, wag=8, show=q[1], hide=ends[1])
faces(b, kidgran="joy").at(kidgran=(1.6, -6.6, 0)).do("kidgran", "hide", 0).do("kidgran", "show", q[2]).do("kidgran", "hide", ends[2]).do("kidgran", "hop", q[2] + 0.1).do("kidgran", "hop", q[2] + 0.55)
snap(b, q[3], b.end + 0.02, 1.4, -9.0, -20, 0.42)
for k_, t in enumerate(q):
    b.sfx(("whoosh", "bark", "boing", "thud")[k_], t, 0.9).sfx("ui_confirm", t, 0.6)
b.shot(0, (0.6, -8, 0, 9.4, 4, 11.4), 0.68, 0, "chest").shot(q[1] - 0.03, (0.6, -7, 0, 8.0, 4, 9.4), 0.66, 0, "chest").shot(q[2] - 0.03, (0.4, -7, 0, 7.0, 4, 9.4), 0.66, 0, "chest").shot(q[3] - 0.03, (0.4, -7, 0, 8.6, 4, 9.6), 0.66, 0, "chest", kick=q[3])
b = B("And one more line, painted over. I scratched at the paint.", BOTTOM)
o, p, i_, s = T(b, "one"), T(b, "painted"), T(b, "i"), T(b, "scratched")
b.prop("old_sign", (0, -13.4, 0.6), name="sign")
faces(b, milo="angry").at(milo=(0.6, -11.6, 172)).do("milo", "hide", 0).do("milo", "show", i_ - 0.04)
sizes(b, milo=0.70)
cycle(b, "milo", ({"arms.swing": [130, 90], "torso.roll": 4}, {"arms.swing": [90, 130], "torso.roll": -4}), i_, b.end, 0.1, "angry")
for i in range(8):
    if s + 0.13 * i < b.end:
        b.sfx("cloth", s + 0.13 * i, 0.9)
b.sfx("ui_question", p, 0.7)
b.shot(0, (0, -13.2, 0.6, 9.0, 2, 4.4), 0.6, 0, "chest", punch=p).shot(i_ - 0.04, (0.4, -12.4, 0, 8.4, 3, 5.6), 0.6, 0, "chest")
b = B('F. R. E. E. "Free what?" I said.', BOTTOM)
L = [b.w(i) for i in range(4)]
w, x = T(b, "free"), T(b, "what")
b.prop("old_sign_free", (0, -13.4, 0.6), name="sign")
c = w - 0.05
faces(b, milo="shock").at(milo=(-2.6, -11.0, 160))
sizes(b, milo=0.70)
for i, (t, ch) in enumerate(zip(L, "FREE")):
    b.sign(ch, (4.6 - 3.0 * i, -11.6, 7.4), t, c, 1.15, RED).sfx("thud", t, 1.0)
b.do("milo", "turn", c, yaw=10).do("milo", "face", x, face="worried")
pose(b, "milo", x, {"arms.swing": [30, 30], "arms.raise": [60, 60], "head.tilt": 10}, "worried")
b.sfx("ui_question", x, 0.8)
b.shot(0, (0, -12, 0.6, 12.4, 3, 9.4), 0.64, 0, "chest", move="hold").shot(c, (-1.2, -11.6, 0, 6.4, 3, 5.2), 0.58, 0, "chest", punch=x)

# ------------------------------------------------------------------ the water
b = B("Then the man in the chair turned on the water.", MOON)
t, w = T(b, "turned"), T(b, "water")
faces(b, guard="evil").at(guard=(3.2, -1.2, -40))
b.prop("wave_lever", (0, -1.8, 0), name="lever").prop("lever_arm", (0, -0.9, 2.2), name="arm", path=[[0, 0, -0.9, 90, 2.2, 30, 1.0], [round(t, 3), 0, -0.9, 90, 2.2, 30, 1.0], [round(t + 0.3, 3), 0, -0.9, 90, 2.2, -46, 1.0], [round(b.end + 0.1, 3), 0, -0.9, 90, 2.2, -46, 1.0]])
pose(b, "guard", 0, {"arms.swing": [120, 120], "arms.raise": [-6, -6]}, "evil")
pose(b, "guard", t, {"arms.swing": [80, 80], "torso.pitch": -14}, "furious")
for i in range(5):
    splash(b, t + 0.35 + 0.12 * i, (-4, 4, -7, 7, 0)[i], -7.0, 1.5, loud=0.5)
b.sfx("metal", t + 0.1, 1.0).sfx("water_rush", t + 0.3, 1.3).shot(0, (1.3, -1.4, 0, 9.0, 3, 7.4), 0.6, 0, punch=w)
b = B("All the jars fell in.", BOTTOM)
j, f = T(b, "jars"), T(b, "fell")
faces(b, milo="scream", baby="shock").at(milo=(3.4, 1.0, -30), baby=(3.0, 2.0, -20, -0.55))
sizes(b, milo=0.70)
touch(b, ("milo", "baby"))
pose(b, "milo", -0.4, CARRY, "scream")
hz = [[0, 9, 0], [0.42, 0, 4], [0.5, 0.8, 0], [0.62, 0, 0], [b.end + 0.1, 0.25, 2]]
b.prop("jar_heap", (-2.0, -5.0, 9), name="heap", scale=1.0, path=[[round(t, 3), -2.0, -5.0, 0, z, p, 1.0] for t, z, p in hz])
b.prop("flood_water", (0, 0, 0.25), name="flood", path=[[0, 0, 0, 0, 0.25], [round(b.end + 0.1, 3), 0, 0, 0, 0.6]])
for i, (x, t) in enumerate(((-6, 0.38), (1.0, 0.42), (-2, 0.4), (-8, 0.5))):
    splash(b, t, x, -7.4, 0.9, z=0.2, loud=0.6)
b.sfx("plate", 0.42, 0.9).sfx("glass_tink", 0.5, 1.0).sfx("glass_tink", 0.7, 0.9).sfx("water_rush", 0, 0.8).shot(0, (0, -1, 0, 11.0, 6, 8.4), 0.62, 0, "chest", kick=0.42)


def rising(b, keys):
    n = int(b.end * 8) + 2
    return b.prop("flood_water", (0, 0, keys[0][1]), name="flood", path=[[round(i / 8, 3), round(0.3 * math.sin(i * 0.5), 3), 0, 0, round(at_(keys, i / 8) + 0.05 * math.sin(i * 0.9), 3)] for i in range(n + 1)])


b = B("The water came up to my knees. My tummy. My chin.", BOTTOM)
k, t, c_ = T(b, "knees"), T(b, "tummy"), T(b, "chin")
carry(b, 0, 1.0, "scream", "shock")
rising(b, [(0, 0.5), (k, 1.0), (t - 0.1, 1.1), (t + 0.15, 1.7), (c_ - 0.1, 1.8), (c_ + 0.15, 2.5), (b.end + 0.3, 2.6)])
b.do("milo", "look", 0.1, turn=0, nod=14)
for q_ in (k, t, c_):
    b.sfx("splash", q_, 0.7).sfx("ui_drop", q_, 0.7)
    b.do("milo", "face", q_, face="scream")
b.do("baby", "sink", t, to=-1.6, dur=0.3).do("baby", "sink", c_, to=-2.4, dur=0.3)
pose(b, "milo", t, {"arms.swing": [110, 110]}, "scream")
pose(b, "milo", c_, {"arms.swing": [150, 150], "arms.raise": [-8, -8], "torso.pitch": 0}, "scream")
b.sfx("water_rush", 0, 0.8).shot(0, (0, 1.2, 0, 5.4, 3, 6.0), 0.58, 0, "chest", punch=t).shot(t - 0.05, (0, 1.2, 0.4, 4.8, 3, 5.8), 0.58, 0, "chest", punch=c_)
b = B("I held my brother up high. At least I had my armbands.", BOTTOM)
u, a, m = T(b, "up"), T(b, "at"), T(b, "armbands")
faces(b, milo="terror", baby="shock").at(milo=(0, 1.0, 0), baby=(0, 0.7, 0, -3.5))
sizes(b, milo=0.70)
touch(b, ("milo", "baby"))
pose(b, "milo", 0, {"arms.swing": [160, 160], "arms.raise": [-8, -8]}, "terror")
b.do("baby", "sink", u, to=-4.3, dur=0.2).do("milo", "sink", a, to=-0.5, dur=0.4).do("milo", "face", a, face="grin")
pose(b, "milo", u, {"arms.swing": [176, 176], "arms.raise": [-10, -10]}, "terror")
pose(b, "baby", u, {"arms.swing": [90, 90], "arms.raise": [40, 40]}, "shock")
rising(b, [(0, 2.5), (b.end + 0.3, 3.0)])
b.sfx("water_rush", 0, 0.7).sfx("squeak", m, 0.9).sfx("squeak", m + 0.3, 0.8).sfx("ding", m, 0.5)
b.shot(0, (0, 1.2, 1.4, 5.0, 3, 5.6), 0.58, 0, "chest", punch=u).shot(a - 0.05, (0, 1.2, 1.8, 4.2, 3, 6.4), 0.6, 0, "chest", punch=m)
b = B("Pop. Pop. Now I didn't.", BOTTOM, not_shown={"pop": "his armbands burst"})
p2, n, d = T(b, "pop", 0, 2), T(b, "now"), T(b, "didn't")
faces(b, milo="shock", bare="shock", baby="shock").at(milo=(0, 1.0, 0, -0.5), bare=(0, 1.0, 0, -0.5), baby=(0, 0.7, 0, -4.7))
sizes(b, milo=0.70, bare=0.70)
touch(b, ("milo", "baby"), ("bare", "baby"), ("milo", "bare"))
b.do("bare", "hide", 0).do("bare", "show", p2).do("milo", "hide", p2)
for q_ in ("milo", "bare"):
    pose(b, q_, -0.4, {"arms.swing": [176, 176], "arms.raise": [-10, -10]}, "shock")
pose(b, "baby", -0.4, {"arms.swing": [90, 90], "arms.raise": [40, 40]}, "shock")
puff_ = dict(z=2.4, s=0.32)
poof(b, 0.0, 1.0, 1.6, 2.3, 0.3)
poof(b, p2, -1.0, 1.6, 2.3, 0.3)
b.d["fx"] = []
b.sfx("plug_pop", 0, 1.3).sfx("squeak", 0.05, 0.7).sfx("plug_pop", p2, 1.4).sfx("squeak", p2 + 0.05, 0.7)
b.do("bare", "face", n, face="terror").do("bare", "sink", d + 0.1, to=1.6, dur=round(b.end - d - 0.5, 3)).do("bare", "face", d + 0.4, face="scream")
b.do("baby", "sink", d + 0.1, to=-2.8, dur=round(b.end - d - 0.5, 3)).do("baby", "face", d + 0.6, face="cry")
rising(b, [(0, 3.0), (b.end + 0.3, 3.4)])
b.prop("bubbles", (0.4, 2.2, 2.0), name="bub", scale=0.8, show=round(d + 0.7, 3), path=[[round(d + 0.7, 3), 0.4, 2.2, 0, 1.6, 0, 0.5], [round(b.end + 0.1, 3), 0.4, 2.2, 60, 3.2, 0, 0.9]])
b.sfx("ui_drop", n, 0.8).sfx("rise", d, 0.8).sfx("bubbles", d + 0.5, 1.0).sfx("bubbles", d + 1.2, 0.9)
b.shot(0, (0, 1.2, 1.8, 4.2, 3, 6.4), 0.6, 0, "chest", kick=0.03, punch=p2).shot(n - 0.05, (0, 1.2, 1.4, 5.0, 3, 6.2), 0.6, 0, "chest", amount=0.3)
finish()
