"""Boxing kit for the series "Out Cold" (scripts/boxing).

Sets: box_ring (the ring in the middle of town: canvas x -12..12, y -13..7, ropes at the back and the sides, open toward the camera, the
crowd behind it, houses behind the crowd), box_kitchen (a small kitchen wall with room for the props freezer_open / freezer_shut).
Props: big_bell (golden bell in a red frame, 7.4 high; bell_loose = only the bell), ice_block (5 wide, for somebody who sits on the floor),
ice_tall, ice_long (somebody lying along x), ice_shards (grow it with the path's scale), banana, towel, ring_lamp / ring_lamp_on (hangs
over the ring, light cone), pull_rope, shadow_hand (a giant black palm, the top is z = 0), tiny_steps, bow, clock_4 / clock_5,
flat_<name>[_wave|_up|_cry] (somebody who became flat: lies with the feet at y = 0 and the head at y = -5; path pitch -90 stands it up),
shade_milo / shade_jax (a normal shadow on the ground, same shape, black).
"""
import math
import random

import bpy

import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, mat

RED, BLUE, GOLD, WHITE, INK = "#ff1f2e", "#1f5cff", "#ffc21a", "#ffffff", "#141021"


def _lib():
    return __import__("proplib")


# ------------------------------------------------------------------ materials

def _ice_mat():
    """See-through blue ice: clear in the middle, whiter at the edges."""
    m = bpy.data.materials.get("bx_ice")
    if m:
        return m
    m = bpy.data.materials.new("bx_ice")
    m.use_nodes = True
    nt = m.node_tree
    b, out = nt.nodes["Principled BSDF"], nt.nodes["Material Output"]
    b.inputs["Base Color"].default_value = S.hexcol("#8fdcff")
    b.inputs["Roughness"].default_value = 0.12
    b.inputs["Emission Color"].default_value = S.hexcol("#a8e6ff")
    b.inputs["Emission Strength"].default_value = 0.35
    tr, mix, lw, rng = (nt.nodes.new(n) for n in ("ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeLayerWeight", "ShaderNodeMapRange"))
    tr.inputs["Color"].default_value = S.hexcol("#d4f3ff")
    lw.inputs["Blend"].default_value = 0.4
    rng.inputs["To Min"].default_value, rng.inputs["To Max"].default_value = 0.10, 0.62
    nt.links.new(lw.outputs["Facing"], rng.inputs["Value"])
    nt.links.new(rng.outputs[0], mix.inputs[0])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(b.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    try:
        m.surface_render_method = "BLENDED"
    except Exception:
        pass
    return m


def _paint(ob, m):
    ob.data.materials.clear()
    ob.data.materials.append(m)
    return ob


# ------------------------------------------------------------------ ice

def _ice(k, w, d, h, seed=2):
    rng = random.Random(seed)
    _paint(k.box((w, d, h), (0, 0, h / 2), "#8fdcff", bevel=0.22), _ice_mat())
    e = "#e9fbff"
    for sx in (-1, 1):                                                        # white edges
        for sy in (-1, 1):
            k.box((0.13, 0.13, h - 0.3), (sx * (w / 2 - 0.05), sy * (d / 2 - 0.05), h / 2), e, bevel=0.05, emit=0.25)
        k.box((0.13, d - 0.3, 0.13), (sx * (w / 2 - 0.05), 0, h - 0.05), e, bevel=0.05, emit=0.25)
        k.box((w - 0.3, 0.13, 0.13), (0, sx * (d / 2 - 0.05), h - 0.05), e, bevel=0.05, emit=0.25)
    for (x, z, q, a) in ((-w * 0.36, h * 0.72, 0.9, 40), (-w * 0.30, h * 0.60, 0.5, 40), (w * 0.33, h * 0.22, 0.7, 40)):        # shine lines on the front
        k.box((0.1, 0.03, q), (x, d / 2 + 0.03, z), WHITE, rot=(0, a, 0), bevel=0.01, emit=0.5)
    n = int(w * 1.6)
    for i in range(n):                                                         # snow on top, icicles on the front edge
        x = -w / 2 + 0.3 + (w - 0.6) * i / (n - 1)
        k.sphere(rng.uniform(0.34, 0.52), (x, rng.uniform(-0.3, 0.4) * d * 0.7, h), WHITE, scale=(1.3, 1.2, 0.5), rough=1.0)
        q = rng.uniform(0.3, 0.95)
        k.cyl(0.02, q, (x, d / 2 + 0.05, h - q / 2), e, r2=0.13, sides=8, bevel=0, emit=0.2)
    for i in range(int(w * 1.8)):                                              # snow round the foot
        a = 2 * math.pi * i / int(w * 1.8)
        k.sphere(rng.uniform(0.3, 0.55), ((w / 2 + 0.1) * math.cos(a), (d / 2 + 0.1) * math.sin(a), 0.05), WHITE, scale=(1.4, 1.2, 0.6), rough=1.0)


def ice_block(k):
    _ice(k, 5.4, 4.6, 4.9)


def ice_tall(k):
    _ice(k, 5.0, 3.2, 6.6)


def ice_long(k):
    _ice(k, 7.4, 4.8, 2.6)


def ice_shards(k):
    """Pieces of broken ice flying away from the middle: scale 0.3 -> 1.6 with the path."""
    rng = random.Random(8)
    for i in range(26):
        a, u = 2.4 * i, rng.uniform(0.1, 1.0)
        r = rng.uniform(1.6, 3.6)
        q = rng.uniform(0.3, 0.85)
        o = k.box((q, q * 0.6, q * 1.2), (r * math.cos(a), r * math.sin(a) * 0.7, 0.5 + 4.6 * u), "#bff0ff", rot=(rng.uniform(0, 90), rng.uniform(0, 90), rng.uniform(0, 90)), rough=0.15, bevel=0.06, emit=0.25)
        if i % 3 == 0:
            _paint(o, _ice_mat())


# ------------------------------------------------------------------ the bell, the lamp, small things

def _bell(k, z=0.0, s=1.0, face=False):
    """Hangs from z (the top); 3.4 * s high."""
    for (r1, r2, h, dz) in ((1.75, 1.95, 0.35, -3.05), (1.62, 1.35, 0.9, -2.45), (1.35, 1.12, 0.9, -1.55), (1.12, 0.55, 0.65, -0.78)):
        k.cyl(r1 * s, h * s, (0, 0, z + dz * s), GOLD, r2=(r2 if dz > -3 else r1) * s, sides=36, rough=0.22, bevel=0.03)
    k.torus(1.80 * s, 0.17 * s, (0, 0, z - 3.18 * s), "#ffe07a", seg=36, rough=0.2)
    k.torus(1.2 * s, 0.07 * s, (0, 0, z - 1.4 * s), "#e0980a", seg=36, rough=0.3)
    k.torus(0.36 * s, 0.11 * s, (0, 0, z - 0.2 * s), "#e0980a", rot=(90, 0, 0), seg=20, rough=0.3)
    k.sphere(0.45 * s, (0, 0, z - 3.35 * s), "#8a5a10", rough=0.4)


def big_bell(k):
    for sx in (-1, 1):
        k.box((0.6, 0.8, 7.2), (sx * 2.6, 0, 3.6), RED, bevel=0.1)
        k.box((0.9, 2.6, 0.5), (sx * 2.6, 0, 0.25), "#7a1020", bevel=0.1)
    k.box((6.6, 0.9, 0.8), (0, 0, 7.2), RED, bevel=0.12)
    k.box((3.4, 0.2, 0.7), (0, 0.46, 7.2), WHITE, bevel=0.04)
    t = K.text("BELL", (0, 0, 0), 0.62, RED)
    t.parent, t.location = k.root, (0, 0.6, 7.2)
    _bell(k, 6.7, 1.05)


def bell_frame(k):
    """The frame without its bell."""
    for sx in (-1, 1):
        k.box((0.6, 0.8, 7.2), (sx * 2.6, 0, 3.6), RED, bevel=0.1)
        k.box((0.9, 2.6, 0.5), (sx * 2.6, 0, 0.25), "#7a1020", bevel=0.1)
    k.box((6.6, 0.9, 0.8), (0, 0, 7.2), RED, bevel=0.12)


def bell_loose(k):
    _bell(k, 1.8, 1.05)


def _glow(name, color, strength, alpha):
    m = bpy.data.materials.get(name)
    return m or S.emit_mat(name, color, strength, alpha=alpha)


def _lamp(k, on):
    """The big lamp over the ring: the shade hangs at z 17..20, held by two posts at the back."""
    for sx in (-1, 1):
        k.cyl(0.32, 21, (sx * 11.5, -13.5, 10.5), "#334155", sides=14)
    k.box((23.6, 0.6, 0.6), (0, -13.5, 21), "#334155")
    k.box((0.6, 10.5, 0.6), (0, -8.4, 21), "#334155")
    k.cyl(0.14, 1.4, (0, -3.4, 20.4), "#111827", sides=10)
    k.cyl(4.2, 2.6, (0, -3.4, 18.7), RED, r2=0.9, sides=40, rough=0.35)
    k.torus(4.2, 0.18, (0, -3.4, 17.4), WHITE, seg=44)
    k.sphere(2.0, (0, -3.4, 17.5), "#fff6c8" if on else "#9aa3b5", scale=(1, 1, 0.75), emit=6.0 if on else 0.0)
    if on:
        c = _paint(k.cyl(10.5, 17.2, (0, -3.4, 8.7), "#fff2b0", r2=3.6, sides=48, bevel=0), _glow("bx_cone", "#fff2b0", 1.0, 0.13))
        c.visible_shadow = False
        d = _paint(k.cyl(10.4, 0.02, (0, -3.4, 0.10), "#fff2b0", sides=56, bevel=0), _glow("bx_pool", "#fff6c8", 1.0, 0.45))
        d.visible_shadow = False


def ring_lamp(k):
    _lamp(k, False)


def ring_lamp_on(k):
    _lamp(k, True)


def pull_rope(k):
    """Hangs from the lamp down to z 4.4 with a red handle."""
    k.cyl(0.1, 14.0, (0, 0, 12.2), "#f3e3bd", sides=10, bevel=0)
    k.sphere(0.55, (0, 0, 5.0), RED, scale=(1, 1, 1.25), rough=0.35)
    k.torus(0.3, 0.1, (0, 0, 5.75), GOLD, seg=20)


def banana(k):
    y, d = "#ffd91f", "#8a5a10"
    for i, a in enumerate((20, 140, 260)):
        r = math.radians(a)
        for j, (q, z, t) in enumerate(((0.45, 0.42, 38), (0.95, 0.14, 8), (1.4, 0.08, 0))):
            k.box((0.62 - 0.1 * j, 0.62, 0.12), (q * math.cos(r), q * math.sin(r), z), y if j < 2 else "#ffe768", rot=(0, t, a), bevel=0.05)
    k.cyl(0.24, 0.55, (0, 0, 0.75), y, r2=0.13, sides=12)
    k.cyl(0.13, 0.2, (0, 0, 1.08), d, sides=10)


def towel(k):
    """A white towel in the air, 3.4 wide, centre at the origin."""
    n = 9
    for i in range(n):
        x = -1.7 + 3.4 * (i + 0.5) / n
        z = 0.28 * math.sin(i * 1.15)
        a = math.degrees(math.atan2(0.28 * 1.15 * math.cos(i * 1.15), 3.4 / n))
        k.box((3.4 / n + 0.09, 0.16, 2.3), (x, z * 1.1, 0.12 * math.sin(i * 0.8)), RED if i in (1, 7) else "#fbfdff", rot=(0, 0, a), bevel=0.05, rough=0.95, emit=0.12)


def shadow_hand(k):
    """A giant hand, palm up; the palm's top is z = 0, the fingers point to the camera and curl up."""
    c, c2 = "#241b42", "#332757"
    k.box((7.6, 6.4, 1.9), (0, -0.8, -0.95), c, bevel=0.6)
    for i, x in enumerate((-2.85, -0.95, 0.95, 2.85)):
        L = (2.5, 3.1, 3.2, 2.7)[i]
        k.box((1.65, L, 1.5), (x, 2.2 + L / 2, -0.85), c2, rot=(14, 0, 0), bevel=0.5)
        k.box((1.55, 1.5, 1.4), (x, 2.4 + L, -0.05), c2, rot=(48, 0, 0), bevel=0.5)
    k.box((3.4, 1.7, 1.6), (4.6, -1.4, -0.4), c2, rot=(0, -30, 25), bevel=0.55)
    k.box((4.6, 7.0, 2.4), (0, -7.2, -1.3), c, bevel=0.7)


def tiny_steps(k):
    """Two rows of little black footprints along x, from x = 0 to x = -9."""
    for i in range(15):
        s = 1 if i % 2 else -1
        k.cyl(0.17, 0.03, (-0.62 * i, 0.22 * s + 0.25 * math.sin(i * 0.5), 0.05), INK, sides=14, bevel=0).scale = (1.5, 0.95, 1)
        k.cyl(0.1, 0.03, (-0.62 * i - 0.32, 0.22 * s + 0.25 * math.sin(i * 0.5), 0.05), INK, sides=10, bevel=0)


def bow(k):
    """A perfect yellow bow (his shoelace, tied at last), 1.6 wide, facing us."""
    for s in (-1, 1):
        k.torus(0.36, 0.09, (s * 0.45, 0, 0.1), "#ffe600", rot=(90, 0, 0), seg=22)
        k.box((0.14, 0.12, 0.75), (s * 0.28, 0, -0.35), "#ffe600", rot=(0, s * -28, 0), bevel=0.04)
    k.sphere(0.17, (0, 0.04, 0.08), "#ffc800")


def _wall_clock(k, hour):
    k.cyl(3.0, 0.5, (0, 0, 0), RED, rot=(90, 0, 0), sides=44)
    k.cyl(2.65, 0.56, (0, 0.03, 0), WHITE, rot=(90, 0, 0), sides=44)
    for i in range(12):
        a = math.radians(30 * i)
        k.box((0.16, 0.08, 0.5), (-2.25 * math.sin(a), 0.34, 2.25 * math.cos(a)), INK, rot=(0, -30 * i, 0), bevel=0.01)
    k.box((0.2, 0.1, 2.0), (0, 0.38, 0.95), INK, bevel=0.03)
    a = math.radians(30 * hour)
    k.box((0.3, 0.1, 1.5), (-0.7 * math.sin(a), 0.42, 0.7 * math.cos(a)), RED, rot=(0, -30 * hour, 0), bevel=0.03)
    k.cyl(0.25, 0.14, (0, 0.42, 0), GOLD, rot=(90, 0, 0), sides=18)


def clock_4(k):
    _wall_clock(k, 4)


def clock_5(k):
    _wall_clock(k, 5)


def _freezer(k, open_):
    k.box((6.0, 4.4, 6.6), (0, -0.2, 3.3), "#7fd4ff", bevel=0.35, rough=0.35)                             # the fridge below
    k.box((0.3, 0.3, 2.6), (-2.3, 2.15, 4.4), "#f8fafc", bevel=0.1)
    if not open_:
        k.box((6.0, 4.4, 4.0), (0, -0.2, 8.7), "#7fd4ff", bevel=0.35, rough=0.35)
        k.box((0.3, 0.3, 1.8), (-2.3, 2.15, 8.4), "#f8fafc", bevel=0.1)
        return
    for (s_, p_) in (((6.0, 4.2, 0.4), (0, -0.2, 6.9)), ((6.0, 4.2, 0.4), (0, -0.2, 10.5)), ((0.4, 4.2, 4.0), (-2.8, -0.2, 8.7)), ((0.4, 4.2, 4.0), (2.8, -0.2, 8.7)), ((6.0, 0.4, 4.0), (0, -2.1, 8.7))):
        k.box(s_, p_, "#7fd4ff", bevel=0.12, rough=0.35)
    k.box((5.2, 0.1, 3.3), (0, -1.86, 8.7), "#9fe0ff", bevel=0, emit=0.35)
    k.box((5.2, 3.6, 0.12), (0, -0.1, 7.15), "#f2fcff", bevel=0.02, emit=0.05)
    for i in range(9):
        q = 0.35 + 0.4 * ((i * 7) % 5) / 4
        k.cyl(0.03, q, (-2.3 + 0.58 * i, 1.75, 10.3 - q / 2), "#dff7ff", r2=0.15, sides=8, bevel=0, emit=0.3)
        k.sphere(0.4, (-2.3 + 0.58 * i, -1.3, 7.2), WHITE, scale=(1.2, 1, 0.6), rough=1.0)
    k.box((0.5, 4.6, 4.0), (3.25, 4.1, 8.7), "#7fd4ff", bevel=0.15, rot=(0, 0, -12))                         # the door, open to screen left
    k.box((0.1, 4.0, 3.4), (2.95, 4.1, 8.7), "#eafaff", bevel=0.02, rot=(0, 0, -12))


def freezer_open(k):
    _freezer(k, True)


def freezer_shut(k):
    _freezer(k, False)


# ------------------------------------------------------------------ flat people

def _disc(k, x, y, rx, ry, z, col, emit=0.0):
    c = k.cyl(1.0, 0.03, (x, y, z), col, sides=32, bevel=0, emit=emit, rough=0.9)
    c.scale = (rx, ry, 1)
    return c


LOOKS_ = {
    "milo": dict(skin="#8D5A3B", top="#8b2fe0", leg="#a9adb8", hair="#241812", kind="afro", glove=RED),
    "jax": dict(skin="#f5cdb0", top="#1f6dff", leg="#3a3d47", hair="#f0d79a", kind="spiky", glove=GOLD, belt=True),
    "mom": dict(skin="#f5cdb0", top="#17706c", leg="#33363f", hair="#8a6a50", kind="long"),
    "mayor": dict(skin="#f5cdb0", top="#5b2a9d", leg="#4a2378", hair=None, kind=None),
    "teacher": dict(skin="#f5cdb0", top="#f8fafc", leg="#33363f", hair="#aab0ba", kind="spiky", tie=True),
    "fogg": dict(skin="#f5cdb0", top="#a9c8ef", leg="#4a6a94", hair="#6a4a34", kind="stache"),
    "kai": dict(skin="#8a5a3a", top="#e0a51c", leg="#3d5a86", hair="#1c1512", kind="afro"),
    "baker": dict(skin="#f5cdb0", top="#fbfdff", leg="#4a4d57", hair=None, kind="chef"),
}


def _flat(k, who, arms="out", face="worried", ink=None):
    """Head at y -4.55, feet at y 0, right (his left) = +x. arms: out | wave1 | wave2 | up."""
    L = LOOKS_[who]
    c = (lambda q: ink) if ink else (lambda q: q)
    z = 0.10

    def limb(x0, y0, x1, y1, w, col, zz):
        ln, a = math.hypot(x1 - x0, y1 - y0), math.degrees(math.atan2(y1 - y0, x1 - x0))
        k.box((ln, w, 0.04), ((x0 + x1) / 2, (y0 + y1) / 2, zz), col, rot=(0, 0, a), bevel=0.01, rough=0.9)
    if not ink:                                                                 # a dark outline makes him read on every floor
        _flat_outline(k, L, arms, limb, z - 0.02)
    for s in (-1, 1):
        limb(s * 0.52, 0.0, s * 0.52, -2.05, 0.98, c(L["leg"]), z)
        hand = {"out": (s * 2.5, -2.5), "wave1": (s * 2.35, -5.0) if s > 0 else (s * 2.4, -2.6), "wave2": (s * 3.0, -4.3) if s > 0 else (s * 2.4, -2.6),
                "up": (s * 1.55, -5.9) if s > 0 else (s * 2.2, -2.2)}[arms]
        limb(s * 1.15, -3.55, *hand, 0.92, c(L["top"]), z + 0.01)
        if L.get("glove"):
            _disc(k, *hand, 0.72, 0.72, z + 0.03, c(L["glove"]))
        else:
            _disc(k, *hand, 0.47, 0.47, z + 0.03, c(L["skin"]))
    k.box((2.05, 2.05, 0.04), (0, -3.0, z + 0.02), c(L["top"]), bevel=0.01, rough=0.9)
    if L.get("belt"):
        k.box((2.1, 0.34, 0.04), (0, -2.18, z + 0.04), c("#7a1020"), bevel=0.01)
        _disc(k, 0, -2.2, 0.55, 0.38, z + 0.06, c(GOLD))
    if L.get("tie"):
        k.box((0.3, 1.4, 0.04), (0, -3.2, z + 0.04), c(INK), bevel=0.01)
    hz = z + 0.05
    hy = -4.62
    if L["kind"] == "afro":
        for i in range(11):
            a = 2 * math.pi * i / 11
            _disc(k, 1.0 * math.cos(a), hy - 0.32 + 0.85 * math.sin(a), 0.52, 0.52, hz - 0.03, c(L["hair"]))
        _disc(k, 0, hy - 0.32, 1.1, 1.0, hz - 0.02, c(L["hair"]))
    elif L["kind"] == "long":
        k.box((1.75, 1.7, 0.03), (0, hy + 0.1, hz - 0.03), c(L["hair"]), bevel=0.01)
        _disc(k, 0, hy - 0.45, 0.9, 0.55, hz - 0.02, c(L["hair"]))
    if L["kind"] == "chef":
        k.box((1.25, 0.8, 0.04), (0, hy - 0.9, hz), c("#e8edf5"), bevel=0.02)
        _disc(k, 0, hy - 1.4, 0.95, 0.5, hz + 0.01, c("#f8fbff"))
    k.box((1.3, 1.25, 0.04), (0, hy, hz), c(L["skin"]), bevel=0.02, rough=0.9)
    if L["kind"] in ("spiky",):
        for i in range(6):
            limb(-0.62 + 0.25 * i, hy - 0.45, -0.85 + 0.34 * i, hy - 1.05 - 0.12 * (i % 2), 0.36, c(L["hair"]), hz + 0.02)
    elif L["kind"] in ("afro", "long"):
        k.box((1.3, 0.3, 0.03), (0, hy - 0.52, hz + 0.02), c(L["hair"]), bevel=0.01)
    ez, line = hz + 0.05, INK
    if ink and face is None:
        return
    for s in (-1, 1):                                                          # eyes, brows, mouth
        _disc(k, s * 0.3, hy - 0.05, 0.30, 0.30, ez, line)
        _disc(k, s * 0.3, hy - 0.05, 0.25, 0.25, ez + 0.015, WHITE, emit=0.35)
        _disc(k, s * 0.3, hy - 0.02, 0.08, 0.08, ez + 0.03, line)
        if not ink:
            limb(s * 0.12, hy - 0.50, s * 0.5, hy - 0.40, 0.07, line, ez)
    if face == "scream":
        _disc(k, 0, hy + 0.40, 0.2, 0.17, ez, "#5a1020" if not ink else WHITE)
    elif face == "grin":
        k.box((0.6, 0.16, 0.03), (0, hy + 0.38, ez), WHITE, bevel=0.01, emit=0.35)
    else:
        for s in (-1, 1):
            limb(0, hy + 0.34, s * 0.22, hy + 0.43, 0.07, line, ez)
    if L["kind"] == "stache":
        k.box((0.6, 0.16, 0.03), (0, hy + 0.24, ez + 0.02), c(L["hair"]), bevel=0.01)


def _flat_outline(k, L, arms, limb, z):
    g = 0.26
    o = "#1b1730"
    for s in (-1, 1):
        limb(s * 0.52, 0.12, s * 0.52, -2.2, 0.98 + g, o, z)
        hand = {"out": (s * 2.5, -2.5), "wave1": (s * 2.35, -5.0) if s > 0 else (s * 2.4, -2.6), "wave2": (s * 3.0, -4.3) if s > 0 else (s * 2.4, -2.6),
                "up": (s * 1.55, -5.9) if s > 0 else (s * 2.2, -2.2)}[arms]
        limb(s * 1.0, -3.5, *hand, 0.92 + g, o, z)
        _disc(k, *hand, 0.6 + g / 2 + (0.2 if L.get("glove") else 0), 0.6 + g / 2 + (0.2 if L.get("glove") else 0), z, o)
    k.box((2.05 + g, 2.2 + g, 0.04), (0, -3.0, z), o, bevel=0.01)
    k.box((1.3 + g, 1.3 + g, 0.04), (0, -4.62, z), o, bevel=0.01)


def _mk(who, arms="out", face="worried", ink=None):
    return lambda k: _flat(k, who, arms, face, ink)


SHADE = "#1c1634"
FLAT = {"flat_mayor": _mk("mayor"), "flat_mom": _mk("mom"), "flat_teacher": _mk("teacher"), "flat_fogg": _mk("fogg", face="scream"),
        "flat_jax": _mk("jax", "wave1", "scream"), "flat_jax_wave": _mk("jax", "wave2", "scream"), "flat_jax_up": _mk("jax", "up", "scream"), "flat_milo": _mk("milo"),
        "shade_milo": _mk("milo", ink=SHADE, face=None), "shade_milo_eyes": _mk("milo", ink=SHADE, face="grin"), "shade_jax": _mk("jax", ink=SHADE, face=None),
        "flat_kai": _mk("kai"), "flat_baker": _mk("baker", face="scream"), "shade_mom": _mk("mom", ink=SHADE, face=None), "shade_mayor": _mk("baker", ink=SHADE, face=None)}


# ------------------------------------------------------------------ sets

def _star(cx, cy, r, z, m):
    pts = [(cx + q * math.sin(math.pi * i / 5), cy - q * math.cos(math.pi * i / 5), z) for i in range(10) for q in ((r if i % 2 == 0 else r * 0.42),)]
    me = bpy.data.meshes.new("bx_star")
    me.from_pydata([(cx, cy, z)] + pts, [], [(0, 1 + (i + 1) % 10, 1 + i) for i in range(10)])
    me.materials.append(m)
    me.update()
    if me.polygons[0].normal.z < 0:
        me.flip_normals()
    S._link(bpy.data.objects.new("bx_star", me))


def ring(rng):
    """The boxing ring in the middle of town."""
    G.lot(rng)
    S.plane("bx_square", -60, -30, 60, 60, 0.04, S._noise_mat("bx_square", "#d9dde6", "#cdd2de", scale=22.0, rough=0.9, bump=0.05))
    S.plane("bx_apron", -14, -15, 14, 60, 0.05, mat("bx_apron", BLUE, 0.7))
    S.plane("bx_canvas", -12, -13, 12, 60, 0.06, S._noise_mat("bx_canvas", "#eaf3ff", "#dfeaff", scale=16.0, rough=0.85, bump=0.04))
    B = Batch("bx_marks")
    y_, r_ = mat("bx_star", "#ffd21f", 0.7), mat("bx_redm", RED, 0.7)
    for i in range(40):                                                        # a red ring with a yellow star
        a = 2 * math.pi * i / 40
        B.box((6.2 * math.cos(a), -2.5 + 6.2 * math.sin(a), 0.075), (1.05, 0.5, 0.02), r_, math.degrees(a) + 90)
    _star(0, -2.5, 4.9, 0.072, y_)
    for x in (-12.6, 12.6):                                                    # posts and ropes at the back and the sides
        for (y, c) in ((-13.6, RED if x > 0 else BLUE), (-3.4, WHITE), (6.8, BLUE if x > 0 else RED)):
            B.box((x, y, 3.3), (0.9, 0.9, 6.6), mat("bx_p" + c[1:], c, 0.4))
            B.box((x, y, 6.75), (1.15, 1.15, 0.35), mat("bx_gold", GOLD, 0.3))
    for i, c in enumerate((RED, WHITE, BLUE)):
        m, z = mat("bx_r" + c[1:], c, 0.5), 2.0 + 1.55 * i
        B.box((0, -13.6, z), (25.2, 0.26, 0.26), m)
        for x in (-12.6, 12.6):
            B.box((x, -3.4, z), (0.26, 20.4, 0.26), m)
    B.build()
    F, st = Batch("bx_fans"), Batch("bx_stand")
    s1, s2 = mat("bx_s1", "#aab4c8", 0.9), mat("bx_s2", "#98a3ba", 0.9)
    st.box((0, -17.4, 1.0), (64, 0.5, 2.0), mat("bx_wall", RED, 0.6))
    for x in range(-28, 29, 8):
        st.box((x, -17.1, 1.0), (3.0, 0.2, 1.1), mat("bx_star", "#ffd21f", 0.7))
    for r in range(5):
        y, z = -19 - r * 2.0, 1.0 + r * 1.35
        st.box((0, y, z / 2), (64, 2.0, z), s1 if r % 2 else s2)
        for c in range(25):
            if rng.random() < 0.93:
                FK._fan(F, -30.6 + 2.55 * c + rng.uniform(-0.2, 0.2), y + 0.1, z - 0.1, rng, scarf=0.1)
    for sx in (-1, 1):
        for r in range(4):
            x, z = sx * (19 + 2.4 * r), 1.0 + 1.35 * r
            st.box((x, -2, z / 2), (2.4, 24, z), s1 if r % 2 else s2)
            for c in range(9):
                FK._fan(F, x, -12.4 + 2.6 * c, z - 0.1, rng, scarf=0.1)
    st.build()
    F.build()


def kitchen(rng):
    """One bright kitchen corner; the freezer prop goes to (2.6, -5)."""
    S.plane("bk_floor", -40, -9, 40, 40, 0.0, K.checker_mat("bk_tiles", "#ffffff", "#ffd98a", 2.0) if hasattr(K, "checker_mat") else mat("bk_tiles", "#ffe9bd", 0.5))
    B = Batch("bk_wall")
    B.box((0, -9.0, 20), (80, 0.8, 40), mat("bk_wall", "#ffd0dc", 0.8))
    B.box((0, -8.5, 0.5), (80, 0.3, 1.0), mat("bk_skirt", WHITE, 0.6))
    for sx, w in ((-1, 13.0), (1, 9.0)):
        x = -9.0 if sx < 0 else 12.5
        B.box((x, -6.4, 2.0), (w, 4.4, 4.0), mat("bk_cup", "#5fc9b4", 0.6))
        B.box((x, -6.3, 4.15), (w + 0.4, 4.8, 0.4), mat("bk_top", "#fff6e6", 0.4))
        for i in range(int(w // 3)):
            dx = x - w / 2 + 1.7 + 3.1 * i
            B.box((dx, -4.15, 2.0), (2.7, 0.12, 3.2), mat("bk_door", "#74dcc7", 0.6))
            B.box((dx + 0.9, -4.0, 2.6), (0.18, 0.2, 0.7), mat("bk_knob", GOLD, 0.3))
        B.box((x, -7.6, 11.4), (w, 2.6, 4.2), mat("bk_cup", "#5fc9b4", 0.6))
    B.box((-9.0, -8.5, 7.4), (6.4, 0.2, 3.6), mat("bk_win", "#bfeaff", 0.2, 0.7))
    for (x, z, a, b) in ((-9, 9.3, 6.8, 0.3), (-9, 5.5, 6.8, 0.3), (-12.3, 7.4, 0.3, 4.0), (-5.7, 7.4, 0.3, 4.0), (-9, 7.4, 0.2, 3.6)):
        B.box((x, -8.35, z), (a, 0.3, b), mat("bk_frame", WHITE, 0.5))
    B.build()
    k = _lib().Kit("bk_things")
    for i, c in enumerate(("#ef4444", "#facc15", "#38bdf8")):
        k.cyl(0.55, 1.5 - 0.25 * i, (-4.6 - 1.4 * i, -6.8, 5.1), c, sides=20)
    k.sphere(0.6, (-11.5, -6.2, 4.9), "#ff4d4d")
    k.sphere(0.6, (-12.6, -6.4, 4.9), "#7ed957")


PROPS = {f.__name__: f for f in (ice_block, ice_tall, ice_long, ice_shards, big_bell, bell_frame, bell_loose, ring_lamp, ring_lamp_on, pull_rope, banana, towel,
                                 shadow_hand, tiny_steps, bow, clock_4, clock_5, freezer_open, freezer_shut)}
PROPS.update(FLAT)


def tangle(k):
    """Milo's shoelace wound round somebody's feet: 2.6 wide, a loose end toward screen left."""
    c = "#ffe600"
    for i, (r, z, a, q) in enumerate(((1.25, 0.35, 8, 12), (1.32, 0.62, -10, -8), (1.22, 0.9, 12, 5), (1.3, 1.15, -6, -14))):
        t = k.torus(r, 0.09, (0, 0, z), c, rot=(a, q, 20 * i), seg=36)
        t.scale = (1.0, 0.62, 1)
    for i in range(9):
        k.sphere(0.1, (1.2 + 0.24 * i, 0.5 + 0.25 * math.sin(i * 0.9), 0.1), c)
        k.box((0.3, 0.13, 0.13), (1.3 + 0.24 * i, 0.5 + 0.25 * math.sin(i * 0.9 + 0.45), 0.1), c, rot=(0, 0, math.degrees(math.atan(0.9 * math.cos(i * 0.9 + 0.45)))), bevel=0.04)


PROPS["tangle"] = tangle


def long_lace(k):
    """Milo's yellow shoelace, long, lying on the ground along x from 0 to 8 (screen left), a loop at the end."""
    c = "#ffe600"
    P = [(0.25 * i, 0.38 * math.sin(i * 0.62), 0.12) for i in range(30)]
    for (x0, y0, z), (x1, y1, _) in zip(P, P[1:]):
        k.sphere(0.13, (x0, y0, z), c)
        k.box((math.hypot(x1 - x0, y1 - y0) + 0.05, 0.24, 0.2), ((x0 + x1) / 2, (y0 + y1) / 2, z), c, rot=(0, 0, math.degrees(math.atan2(y1 - y0, x1 - x0))), bevel=0.06)
    k.box((0.55, 0.3, 0.26), (7.5, P[-1][1], 0.13), "#f8fafc", bevel=0.06)


def shadow_finger(k):
    """The giant's hand flicking: the finger tip is at the origin, the hand is at +x (screen left)."""
    c, c2 = "#241b42", "#332757"
    k.box((5.2, 1.6, 1.6), (2.7, 0, 0), c2, bevel=0.55)
    k.box((4.6, 5.6, 4.8), (7.2, 0, -0.9), c, bevel=0.8)
    for i in range(3):
        k.box((2.4, 1.5, 1.7), (5.0, 1.7 - 1.6 * i, -2.3), c2, bevel=0.5)
    k.box((2.8, 1.7, 1.7), (5.0, 2.0, 0.2), c2, rot=(0, 0, 24), bevel=0.55)
    k.box((9.0, 4.2, 4.2), (13.4, 0, -0.9), c, bevel=0.8)


PROPS.update(long_lace=long_lace, shadow_finger=shadow_finger)
