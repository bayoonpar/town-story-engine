"""Swimming kit for the series "Sink or Swim": the town pool, the lifeguard's hut, the deep end, butterfly people, jars, a crocodile.

Sets (actors around the origin, camera on +y):
  swim_pool    the town pool on a sunny day. The deck is z 0; the hole is x -14..14, y -34..-4, 9 deep and EMPTY: put the prop
               pool_water in it at z -0.3 (it can go up and down). Lifeguard's chair at (18, -12) (sit on "chair"), hut at (-20, -11).
  swim_moon    the same at night (prop pool_water_night, it glows).
  swim_hut     inside the hut: shelves full of jars, one small window, a dog flap in the wall at x 11 (left on the screen), a chair ("chair").
  swim_bottom  the bottom of the empty deep end: tiled walls, the plughole at (4, -5). Old sign: prop old_sign at (0, -13.4, 3).
  swim_deep    the same place full of water: blue, light rays, the surface far above.
Props: see PROPS at the bottom; sizes in core/propinfo.py.
"""
import math
import os
import random

import bpy

import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch

ORANGE, RED, YEL, BLUE, WHITE, DARK = "#ff7a1a", "#e11d2e", "#ffd21f", "#1d6bff", "#ffffff", "#171b26"
W, Y0, Y1, DEEP = 14.0, -34.0, -4.0, -9.0                      # the pool: x -W..W, y Y0..Y1, floor at DEEP
_CACHE = {}


def mat(*a, **kw):
    return _once(("mat",) + a + tuple(sorted(kw.items())), lambda: S.mat(*a, **kw))


def emit_mat(*a, **kw):
    return _once(("emit",) + a + tuple(sorted(kw.items())), lambda: S.emit_mat(*a, **kw))


def _label(k, body, loc, size, color, emit=0.0, rot=None):
    o = K.text(body, loc, size, color, emit=emit) if rot is None else K.text(body, loc, size, color, rot, emit=emit)
    o.parent = k.root
    return o


def _once(name, make):
    if name not in _CACHE:
        _CACHE[name] = make()
    return _CACHE[name]


# ------------------------------------------------------------------ materials

def tiles(name, c1, c2, grout, size=2.0, axes="xy", rough=0.35):
    """Square tiles on a flat surface; axes = which two directions the tiles run along."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    tc, sep, com = (nt.nodes.new(n) for n in ("ShaderNodeTexCoord", "ShaderNodeSeparateXYZ", "ShaderNodeCombineXYZ"))
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset, br.squash = 0.0, 1.0
    for n, v in (("Color1", S.hexcol(c1)), ("Color2", S.hexcol(c2)), ("Mortar", S.hexcol(grout)), ("Scale", 1.0), ("Mortar Size", 0.045),
                 ("Mortar Smooth", 0.1), ("Brick Width", size), ("Row Height", size)):
        br.inputs[n].default_value = v
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    for i, a in enumerate(axes):
        nt.links.new(sep.outputs["xyz".index(a)], com.inputs[i])
    nt.links.new(com.outputs[0], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
    return m


def water_mat(name, deep="#1597e0", light="#e9fbff", alpha=0.8, emit=0.0, scale=0.32):
    """Cartoon pool water: a flat blue with a net of bright lines, partly see-through."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.12
    tc, nz, add, vo, ramp = (nt.nodes.new(n) for n in ("ShaderNodeTexCoord", "ShaderNodeTexNoise", "ShaderNodeMixRGB", "ShaderNodeTexVoronoi", "ShaderNodeValToRGB"))
    nz.inputs["Scale"].default_value = scale * 1.4
    add.inputs[0].default_value = 0.55
    add.blend_type = "ADD"
    vo.feature = "DISTANCE_TO_EDGE"
    vo.inputs["Scale"].default_value = scale
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0.0, S.hexcol(light)
    e[1].position, e[1].color = 0.10, S.hexcol(deep)
    mid = ramp.color_ramp.elements.new(0.035)
    mid.color = [(p + q) / 2 for p, q in zip(S.hexcol(light), S.hexcol(deep))]
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], add.inputs[1])
    nt.links.new(nz.outputs["Color"], add.inputs[2])
    nt.links.new(add.outputs[0], vo.inputs["Vector"])
    nt.links.new(vo.outputs["Distance"], ramp.inputs[0])
    nt.links.new(ramp.outputs[0], b.inputs["Base Color"])
    if emit:
        nt.links.new(ramp.outputs[0], b.inputs["Emission Color"])
        b.inputs["Emission Strength"].default_value = emit
    out = nt.nodes["Material Output"]
    tr, mix = nt.nodes.new("ShaderNodeBsdfTransparent"), nt.nodes.new("ShaderNodeMixShader")
    mix.inputs[0].default_value = alpha
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(b.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    m["no_haze"] = True
    return m


def _lamp(loc, energy, color, size=1.0):
    li = bpy.data.lights.new("sw_lamp", "POINT")
    li.energy, li.color, li.shadow_soft_size = energy, S.hexcol(color)[:3], size
    o = bpy.data.objects.new("sw_lamp", li)
    o.location = loc
    return S._link(o)


def _sheet(k, x0, y0, x1, y1, m, step=1.6, amp=0.10):
    """A wavy sheet of water at z 0."""
    nx, ny = int((x1 - x0) / step) + 1, int((y1 - y0) / step) + 1
    V = []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny
            V.append((x, y, amp * (math.sin(x * 0.9 + 0.5 * y) + math.sin(y * 1.1 - 0.4 * x + 1.0)) / 2))
    F = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new("water")
    me.from_pydata(V, [], F)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(m)
    o = S._link(bpy.data.objects.new("water", me))
    o.parent = k.root
    o.visible_shadow = False
    return o


# ------------------------------------------------------------------ the pool

def _pool_shell(night=False):
    deck = tiles("sw_deck", "#fff3dc", "#ffecca", "#e3cda2", 3.0)
    B = Batch("sw_pool")
    big = 60
    B.box((0, (Y1 + big) / 2, DEEP / 2), (2 * big, big - Y1, -DEEP), deck)
    B.box((0, (Y0 - big) / 2, DEEP / 2), (2 * big, big + Y0, -DEEP), deck)
    for sx in (-1, 1):
        B.box((sx * (W + big) / 2, (Y0 + Y1) / 2, DEEP / 2), (big - W, Y1 - Y0, -DEEP), deck)
    edge, blue = mat("sw_edge", "#ffffff", 0.4), mat("sw_edge2", "#1597e0", 0.4)
    for (c, s) in (((0, Y1 + 0.5, 0.1), (2 * W + 2, 1.0, 0.3)), ((0, Y0 - 0.5, 0.1), (2 * W + 2, 1.0, 0.3)),
                   ((W + 0.5, (Y0 + Y1) / 2, 0.1), (1.0, Y1 - Y0, 0.3)), ((-W - 0.5, (Y0 + Y1) / 2, 0.1), (1.0, Y1 - Y0, 0.3))):
        B.box(c, s, edge)
    B.build()
    floor = tiles("sw_floor", "#8fe3ff", "#7bd8fb", "#d8f6ff", 2.0)
    S.plane("sw_bottom", -W, Y0, W, Y1, DEEP + 0.02, floor)
    L = Batch("sw_walls")
    w1, w2 = tiles("sw_wallx", "#8fe3ff", "#7bd8fb", "#d8f6ff", 1.5, "xz"), tiles("sw_wally", "#8fe3ff", "#7bd8fb", "#d8f6ff", 1.5, "yz")
    L.box((0, Y0 + 0.1, DEEP / 2), (2 * W, 0.2, -DEEP), w1)
    for sx in (-1, 1):
        L.box((sx * (W - 0.1), (Y0 + Y1) / 2, DEEP / 2), (0.2, Y1 - Y0, -DEEP), w2)
        for x in (sx * 4.7,):
            L.box((x, (Y0 + Y1) / 2, DEEP + 0.06), (0.8, Y1 - Y0 - 4, 0.06), blue)
    L.build()
    far = G._turf("rough", "#4fae2c", 0.62)
    for (a, b, c, d) in ((-900, -900, 900, -big), (-900, big, 900, 900), (-900, -big, -big, big), (big, -big, 900, big)):
        S.plane("sw_grass", a, b, c, d, -0.02, far)


def _guard_chair(B, x=18.0, y=-12.0):
    wh, rd = mat("sw_white", "#ffffff", 0.5, 0.05), mat("sw_red", RED, 0.5)
    for sx in (-1, 1):
        for sy in (-1, 1):
            B.box((x + sx * 1.35, y + sy * 1.25, 2.9), (0.34, 0.34, 5.8), wh)
        B.box((x + sx * 1.4, y + 0.1, 7.0), (0.3, 2.6, 0.3), rd)
        B.box((x + sx * 1.4, y + 1.2, 6.4), (0.3, 0.3, 1.4), rd)
    for z in (1.2, 2.6, 4.0):
        B.box((x, y + 1.3, z), (2.7, 0.3, 0.3), rd)
    B.box((x, y, 5.75), (3.1, 2.8, 0.3), wh)
    B.box((x, y - 1.3, 7.9), (3.1, 0.28, 4.4), rd)
    B.box((x, y - 0.2, 12.9), (5.4, 4.6, 0.3), rd)
    B.box((x, y - 0.2, 13.2), (3.6, 3.0, 0.3), wh)
    B.box((x, y - 1.4, 10.6), (0.3, 0.3, 4.8), wh)


def _hut_front(B, x=-20.0, y=-11.0):
    """The lifeguard's hut from outside, 10 wide; the door with the dog flap faces +y at (x, y)."""
    w1, w2, rd = mat("sw_plank", "#c98a4b", 0.85), mat("sw_plank2", "#b97a3d", 0.85), mat("sw_red", RED, 0.5)
    for i in range(10):
        B.box((x - 4.5 + i, y - 4, 4.4), (0.98, 8, 8.8), w1 if i % 2 else w2)
    B.box((x, y - 3.6, 9.3), (11.6, 10.4, 0.9), rd)
    B.box((x, y - 3.8, 10.1), (8.6, 8.6, 0.9), rd)
    B.box((x, y - 4.0, 10.9), (5.4, 6.4, 0.9), rd)
    B.box((x, y + 0.08, 3.3), (4.4, 0.25, 6.6), mat("sw_white", "#ffffff", 0.5, 0.05))
    B.box((x, y + 0.16, 3.2), (3.8, 0.25, 6.2), mat("sw_door", "#2f7df6", 0.6))
    B.box((x, y + 0.2, 1.45), (2.7, 0.3, 2.9), mat("sw_flapf", "#ffd21f", 0.6))
    B.box((x, y + 0.24, 1.4), (2.2, 0.3, 2.5), mat("sw_dark", "#120d0a", 0.9))


def pool(rng, night=False):
    _pool_shell(night)
    B = Batch("sw_deckthings")
    _guard_chair(B)
    _hut_front(B)
    wood, wh = mat("sw_board", "#5bc8ff", 0.5), mat("sw_white", "#ffffff", 0.5, 0.05)
    B.box((0, Y0 - 2.0, 1.8), (3.0, 3.0, 3.6), wh)                                  # the diving board at the far end
    B.box((0, Y0 + 1.6, 3.8), (2.4, 9.0, 0.3), wood)
    cols = ("#ff4d6d", "#ffd21f", "#22c1c3", "#8b5cf6", "#ff8c2b", "#22c55e")
    for i in range(7):                                                              # starting blocks
        x = -12 + 4 * i
        if abs(x) > 2:
            B.box((x, Y0 - 1.6, 0.9), (2.0, 1.8, 1.8), mat("sw_blk%d" % (i % 6), cols[i % 6], 0.5))
    for i, (x, y) in enumerate(((22.5, -24), (22.5, -33), (-22.5, -27), (-22.5, -36))):   # parasols and loungers
        c = mat("sw_blk%d" % i, cols[i], 0.6)
        B.box((x, y, 3.6), (0.25, 0.25, 7.2), wh)
        for j in range(3):
            B.box((x, y, 7.2 + 0.45 * j), (6.4 - 2.0 * j, 6.4 - 2.0 * j, 0.5), c if j % 2 == 0 else wh)
        B.box((x + 1.0, y + 0.6, 0.9), (2.2, 5.6, 0.35), c)
        B.box((x + 1.0, y - 2.4, 1.8), (2.2, 0.4, 2.2), c)
    B.build()
    n = K.text("TOWN POOL", (0, -40.4, 7.2), 4.0, "#ffffff", emit=0.5)
    n.name = "sw_name"
    S.box("sw_namebar", (0, -40.9, 7.2), (31, 0.7, 5.6), mat("sw_navy", "#1b4fd6", 0.5), bevel=0.2)
    F = Batch("sw_bunting")
    for row, (y, z) in enumerate(((-37.5, 13.5), (-39.5, 16.0))):
        for i in range(46):
            x = -45 + 2 * i
            F.box((x, y, z - 2.0 * math.sin(math.pi * ((x + 45) % 30) / 30)), (1.1, 0.1, 1.2), mat("sw_flag%d" % ((i + row) % 6), cols[(i + row) % 6], 0.6, 0.1))
    F.build(shadows=False)
    if not night:
        FK._stand(rng, rows=9, half=44, y0=-42.0, crowd=True, clock=False)
    else:
        for x in (-16.8, 16.8):
            for y in (-6, -22):
                S.box("sw_post", (x, y, 4), (0.4, 0.4, 8), mat("sw_postm", "#334155", 0.5))
                S.box("sw_glow", (x, y, 8.4), (1.2, 1.2, 1.2), emit_mat("sw_glowm", "#ffe3a0", 4.0), bevel=0.3)
                _lamp((x, y, 7.4), 1500, "#ffd9a0", 1.0)
        for y in (-10, -20, -30):
            _lamp((0, y, -5), 2600, "#5fd8ff", 2.0)
    G._trees(rng, lambda x, y: abs(x) < 62 and -62 < y < 62, n=110, r0=62, r1=130)


# ------------------------------------------------------------------ butterfly people

FACES = os.path.join(S.ROOT, "assets", "generated", "faces")


def _poly(name, pts, y, m, parent, th=0.09):
    n = len(pts)
    V = [(x, y - th, z) for x, z in pts] + [(x, y + th, z) for x, z in pts]
    F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new(name)
    me.from_pydata(V, [], F)
    me.materials.append(m)
    o = S._link(bpy.data.objects.new(name, me))
    o.parent = parent
    return o


def _round(pts, n=2):
    for _ in range(n):
        q = []
        for (a, b) in zip(pts, pts[1:] + pts[:1]):
            q += [(a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25), (a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75)]
        pts = q
    return pts


UPPER = [(0, 0.1), (0.5, 1.7), (1.9, 3.3), (3.7, 4.1), (4.7, 3.5), (4.4, 2.0), (3.3, 0.7), (1.7, -0.1)]
LOWER = [(0, 0), (1.7, 0.0), (3.1, -0.5), (3.6, -1.7), (2.7, -3.1), (1.5, -3.2), (0.6, -1.8)]


def wings(root, c1="#ff8a1c", c2="#ffc23a", at=(0, -0.62, 4.3), s=1.0, tilt=22):
    """Two pairs of butterfly wings on pivots that flap by themselves when the prop has a path."""
    edge, m1, m2, dot = mat("sw_wedge", "#1d1420", 0.6), mat("sw_w" + c1, c1, 0.5, 0.25), mat("sw_w" + c2, c2, 0.5, 0.25), mat("sw_wdot", "#ffffff", 0.5, 0.3)
    for sx, nm in ((1, "L"), (-1, "R")):
        piv = bpy.data.objects.new("bugwing_" + nm, None)
        S._link(piv)
        piv.parent, piv.location, piv["side"] = root, (at[0] + sx * 0.3 * s, at[1], at[2]), sx
        hold = bpy.data.objects.new("wing_hold", None)
        S._link(hold)
        hold.parent, hold.scale = piv, (sx * s, s, s)
        hold.rotation_euler = (0, math.radians(sx * tilt), 0)
        for pts, m in ((UPPER, m1), (LOWER, m2)):
            pts = _round(pts)
            cx, cz = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
            _poly("wing", pts, 0, edge, hold, 0.07)
            _poly("wing_in", [(cx + (x - cx) * 0.80, cz + (z - cz) * 0.80) for x, z in pts], 0, m, hold, 0.12)
        for (x, z, r) in ((4.15, 3.35, 0.2), (3.55, 3.75, 0.16), (4.25, 2.55, 0.16), (3.25, -1.5, 0.17), (2.8, -2.45, 0.17)):
            _poly("wing_dot", [(x + r * math.cos(a), z + r * math.sin(a)) for a in (math.pi * i / 6 for i in range(12))], 0, dot, hold, 0.15)


def bfly_wings(k):
    """Worn on the back: the prop stands where the person stands."""
    wings(k.root)


def magic_puff(k):
    """Somebody turns into something: a white and blue puff with drops flying off."""
    import football_kit
    football_kit.red_puff(k, ("#ffffff", "#bfeaff", "#5cc8ff"), "#7fd8ff")


def bfly_blue(k):
    wings(k.root, "#38bdf8", "#bfe9ff")


def _folk(k, avatar, face=None, h=1.0, arms=150, name=None):
    """A whole little person (not animated) as part of a prop: h = size (1 = a normal kid, 5.3 tall)."""
    import rbx_import
    rig = rbx_import.import_avatar(os.path.join(S.ROOT, "assets", "avatars_classic", avatar), name or "folk_" + avatar)
    r = rig["root"]
    r.parent, r.scale = k.root, (h, h, h)
    P, J = rig["parts"], rig["joints"]
    if face:
        for m in P["Head"].data.materials:
            for n in m.node_tree.nodes:
                if n.type == "TEX_IMAGE":
                    n.image = bpy.data.images.load(os.path.join(FACES, face + ".png"), check_existing=True)
    for sx, a in ((1, "Left Arm"), (-1, "Right Arm")):
        if a in J:
            J[a].rotation_euler = (0, math.radians(sx * arms), 0)
    return rig


def _tiny(avatar, face="happy", c1="#ff8a1c", c2="#ffc23a", h=0.42, arms=60, ws=1.15):
    def fn(k):
        _folk(k, avatar, face, h, arms)
        wings(k.root, c1, c2, at=(0, -0.62 * h, 4.2 * h), s=h * ws)
    fn.__doc__ = "A person who is a butterfly now, %.1f tall." % (5.3 * h)
    return fn


TINY = dict(fly_kai=_tiny("kai_swim"), fly_kai_scared=_tiny("kai_swim", "scream", arms=130), fly_kai_sad=_tiny("kai_swim", "sad", arms=25),
            fly_baker=_tiny("lunchlady", "sad", "#ff5fa8", "#ffc1dd"), fly_postman=_tiny("fogg", "worried", "#38bdf8", "#bfe9ff"),
            fly_mia=_tiny("mia", "sad", "#a855f7", "#e2c6ff"), fly_mayor=_tiny("mayor", "sad", "#8b5cf6", "#ffd21f"),
            fly_zoe=_tiny("zoe", "worried", "#22c55e", "#c9f7a5"), fly_gary=_tiny("gary", "sad", "#ef4444", "#ffb4b4"))


INJAR = {"in_" + n: _tiny(a, f, c, d, 0.50, 95, 0.42) for n, a, f, c, d in (                                      # folded up small enough for a jar
    ("kai", "kai_swim", "scream", "#ff8a1c", "#ffc23a"), ("baker", "lunchlady", "sad", "#ff5fa8", "#ffc1dd"), ("postman", "fogg", "worried", "#38bdf8", "#bfe9ff"),
    ("mia", "mia", "sad", "#a855f7", "#e2c6ff"), ("mayor", "mayor", "sad", "#8b5cf6", "#ffd21f"), ("zoe", "zoe", "worried", "#22c55e", "#c9f7a5"),
    ("gary", "gary", "sad", "#ef4444", "#ffb4b4"))}


# ------------------------------------------------------------------ jars

def _jar(k, label=None, lid=True, r=1.25, h=3.4, glow=0.13):
    gl, rim, hi = emit_mat("sw_glass", "#9fdcf5", 0.55, alpha=glow), mat("sw_rim", "#dff6ff", 0.1, 0.35), emit_mat("sw_shine", "#ffffff", 1.4, alpha=0.6)
    n = 28
    V = [(r * math.cos(2 * math.pi * i / n) * q, r * math.sin(2 * math.pi * i / n) * q, z) for q, z in ((0.96, 0.05), (1, 0.3), (1, h - 0.5), (0.86, h - 0.1)) for i in range(n)]
    F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)]
    me = bpy.data.meshes.new("jar")
    me.from_pydata(V, [], F)
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(gl)
    o = S._link(bpy.data.objects.new("jar", me))
    o.parent, o.visible_shadow = k.root, False
    k.cyl(r * 0.98, 0.14, (0, 0, 0.07), "#9fdcf5", rough=0.15)
    for R, z, t in ((r * 0.97, 0.16, 0.06), (r * 0.88, h - 0.1, 0.09)):
        k.torus(R, t, (0, 0, z), "#e6f8ff", rough=0.1, emit=0.35, seg=32)
    for a, w in ((62, 0.12), (74, 0.06)):                                                    # two streaks of light on the glass
        x, y = r * 1.01 * math.cos(math.radians(a)), r * 1.01 * math.sin(math.radians(a))
        q = S.box("shine", (x, y, h * 0.5), (w, 0.03, h * 0.62), hi, yaw=a - 90, bevel=0)
        q.parent = k.root
    if lid:
        k.cyl(r * 0.98, 0.42, (0, 0, h + 0.12), RED, rough=0.35)
        k.cyl(r * 0.8, 0.1, (0, 0, h + 0.36), "#ff6b78", rough=0.35)
        for i in range(3):
            k.cyl(0.07, 0.04, (-0.35 + 0.35 * i, 0.3, h + 0.42), "#3b0a10", sides=10, bevel=0)
    if label:
        w = 0.46 * len(label) + 0.35
        k.box((w, 0.05, 0.8), (0, r + 0.03, 0.85), "#fffbe8", bevel=0.03)
        _label(k, label, (0, r + 0.08, 0.85), 0.62, "#e11d2e")


def jar(k):
    _jar(k)


def jar_open(k):
    _jar(k, lid=False)


def jar_kai(k):
    _jar(k, "KAI")


def jar_milo(k):
    _jar(k, "MILO", lid=False)


def jar_lid(k):
    k.cyl(1.22, 0.42, (0, 0, 0), RED, rough=0.35)
    k.cyl(1.0, 0.1, (0, 0, 0.24), "#ff6b78", rough=0.35)


def _full(who, label=None):
    def fn(k):
        _jar(k, label)
        INJAR["in_" + who](_Sub(k, 0.2))
    return fn


class _Sub:
    """A corner of a prop with its own origin."""

    def __init__(self, k, z):
        self.root = S._link(bpy.data.objects.new("sub", None))
        self.root.parent, self.root.location = k.root, (0, 0, z)


FULL = {"jar_" + n: _full(n) for n in ("baker", "postman", "mia", "mayor", "zoe", "gary")}


def jar_heap(k):
    """Lots of closed jars falling together, about 12 wide."""
    rng = random.Random(4)
    ns = list(FULL)
    import proplib
    for i in range(9):
        q = proplib.build(ns[i % len(ns)], parent=k.root)
        q.location = (-5.2 + 1.3 * i, rng.uniform(-2, 1.5), rng.uniform(-3, 3))
        q.rotation_euler = (rng.uniform(-0.5, 0.5), rng.uniform(-0.7, 0.7), 0)
        q.scale = (0.8,) * 3


# ------------------------------------------------------------------ the hut

def hut(rng):
    f1, f2 = mat("sw_plankf", "#9a6a3c", 0.85), mat("sw_plankf2", "#8a5c32", 0.85)
    w1, w2 = mat("sw_inw", "#a87443", 0.9), mat("sw_inw2", "#97663a", 0.9)
    B = Batch("sw_hutin")
    for i in range(24):
        B.box((-17.2 + 1.5 * i, 12, -0.1), (1.46, 50, 0.2), f1 if i % 2 else f2)
        B.box((-17.2 + 1.5 * i, -7.4, 14), (1.46, 0.4, 28), w1 if i % 2 else w2)
    for sx in (-1, 1):
        for i in range(16):
            B.box((sx * 11.2, -6.6 + 1.5 * i, 14), (0.4, 1.46, 28), w1 if i % 2 else w2)
    beam = mat("sw_beam", "#5d3b20", 0.9)
    for z in SHELVES:
        B.box((0, -5.9, z - 0.18), (21.6, 2.8, 0.36), beam)
    for x in (-10.6, 0.0, 10.6):
        B.box((x, -7.0, 13), (0.5, 0.6, 26), beam)
    B.box((11.0, -1.0, 1.7), (0.3, 3.4, 3.4), mat("sw_flapf", "#ffd21f", 0.6))                       # the dog flap (left on screen)
    B.box((10.9, -1.0, 1.5), (0.3, 2.7, 2.8), mat("sw_dark", "#0b1020", 0.9))
    B.box((7.0, -2.4, 0.9), (2.4, 2.2, 0.3), beam)                                                  # his chair
    for sx in (-1, 1):
        for sy in (-1, 1):
            B.box((7.0 + sx * 1.0, -2.4 + sy * 0.9, 0.45), (0.25, 0.25, 0.9), beam)
    B.box((7.0, -3.5, 2.6), (2.4, 0.3, 3.2), beam)
    B.build()
    import proplib
    names, k0 = [n for n in FULL], 0
    for si, z in enumerate(SHELVES):
        for j in range(7):
            x = -9.3 + 3.1 * j
            if (si, j) in GAPS:
                continue
            r = proplib.build(names[(k0 * 5 + si) % len(names)])
            k0 += 1
            r.location, r.scale = (x + rng.uniform(-0.15, 0.15), -5.7, z), (0.98,) * 3
            r.rotation_euler = (0, 0, rng.uniform(-0.25, 0.25))
    S.box("sw_glow", (0, 1.5, 23.5), (1.4, 1.4, 1.6), emit_mat("sw_glowm", "#ffd98a", 5.0), bevel=0.3)
    _lamp((0, 2.5, 12.0), 2600, "#ffcf8a", 1.2)
    _lamp((8, 3.0, 6.0), 700, "#8fb4ff", 1.2)
    for i, z in enumerate(SHELVES):
        _lamp((-6 + 6 * (i % 3), -2.6, z + 1.6), 110, "#9fe6ff", 0.6)


SHELVES = (1.4, 5.6, 9.8, 14.0)
GAPS = {(1, 3), (3, 2), (0, 5), (0, 6)}                      # (shelf, place): empty spots; place j is at x -9.3 + 3.1 j


# ------------------------------------------------------------------ the deep end

def bottom(rng, deep=False):
    f = tiles("sw_dfloor", "#5fb8cf", "#54aac3", "#b9e6ea", 2.0)
    S.plane("sw_dfl", -18, -14, 18, 40, 0.0, f)
    B = Batch("sw_dwalls")
    w1, w2 = tiles("sw_dwx", "#6cc4da", "#60b8d0", "#c4edf0", 1.5, "xz"), tiles("sw_dwy", "#6cc4da", "#60b8d0", "#c4edf0", 1.5, "yz")
    H = 40.0 if deep else 15.0
    B.box((0, -14.3, H / 2), (38, 0.6, H), w1)
    for sx in (-1, 1):
        B.box((sx * 18.3, 13, H / 2), (0.6, 55, H), w2)
        if not deep:
            B.box((sx * 18.3, 13, H + 0.2), (1.6, 55, 0.4), mat("sw_edge", "#ffffff", 0.4))
    if not deep:
        B.box((0, -14.4, H + 0.2), (38, 1.6, 0.4), mat("sw_edge", "#ffffff", 0.4))
    B.box((-9.4, 8, 0.03), (1.4, 42, 0.05), mat("sw_dline", "#1b4f8f", 0.5))
    B.box((9.4, 8, 0.03), (1.4, 42, 0.05), mat("sw_dline", "#1b4f8f", 0.5))
    met = mat("sw_rail", "#e2e8f0", 0.2)
    for sx in (-0.9, 0.9):
        B.box((-14 + sx, -13.6, H / 2 + 1), (0.25, 0.25, H + 2), met)
    for i in range(int(H / 1.6)):
        B.box((-14, -13.6, 1 + 1.6 * i), (1.8, 0.25, 0.25), met)
    alg = [mat("sw_alg%d" % i, c, 0.95) for i, c in enumerate(("#2f8f5a", "#3aa864", "#1f7a4d"))]
    for i in range(60):
        x = rng.uniform(-17, 17)
        B.box((x, -13.9, rng.uniform(0.2, 1.0)), (rng.uniform(0.3, 0.9), 0.3, rng.uniform(0.8, 3.0)), alg[i % 3])
    for i in range(26):
        x, y = rng.uniform(-16, 16), rng.uniform(-12.5, -7)
        B.box((x, y, 0.06), (rng.uniform(0.5, 1.0), rng.uniform(0.4, 0.7), 0.07), alg[i % 3], yaw=rng.uniform(0, 180))
    B.cone((4, -5, 0.03), 1.7, 1.7, 0.06, mat("sw_rail", "#e2e8f0", 0.2), 28)
    B.cone((4, -5, 0.06), 1.3, 1.3, 0.06, mat("sw_hole", "#05080d", 0.9), 28)
    B.build()
    if deep:
        surf = S.plane("sw_surface", -60, -60, 60, 60, 30.0, water_mat("sw_surfm", "#2fb4f5", "#ffffff", 1.0, 1.1, 0.16))
        surf.visible_shadow = False
        ray = emit_mat("sw_raym", "#dff8ff", 1.0, alpha=0.07)
        for i in range(7):
            x = -13 + 4.4 * i
            o = S.box("sw_ray", (x, -9 + rng.uniform(-3, 2), 15), (rng.uniform(0.8, 2.0), 0.2, 40), ray, bevel=0)
            o.rotation_euler = (0, math.radians(14), 0)
            o.visible_shadow = False
    else:
        for x in (-12.0, 12.0):
            r = S.box("sw_wlamp", (x, -13.9, 6.6), (2.0, 0.3, 2.0), emit_mat("sw_wlampm", "#d6fbff", 3.0), bevel=0.4)
            del r
            _lamp((x, -11.5, 6.6), 1700, "#a9ecff", 1.0)
        G._trees(rng, lambda x, y: False, n=0)


# ------------------------------------------------------------------ props: water

def pool_water(k):
    _sheet(k, -W - 0.8, Y0 - 0.8, W + 0.8, Y1 + 0.8, water_mat("sw_water", alpha=0.72))
    _ropes(k)


def pool_water_night(k):
    _sheet(k, -W - 0.8, Y0 - 0.8, W + 0.8, Y1 + 0.8, water_mat("sw_watern", "#0f7fd6", "#c8f6ff", 0.8, 0.45))
    _ropes(k)


def _ropes(k):
    B = Batch("sw_ropes")
    for x in (-4.7, 4.7):
        for i in range(int((Y1 - Y0) / 1.0)):
            B.box((x, Y0 + 0.5 + i, 0.1), (0.5, 0.86, 0.5), mat("sw_rp%d" % (i // 3 % 2), (RED, "#ffffff")[i // 3 % 2], 0.4))
    for o in B.build() or []:
        o.parent = k.root


def flood_water(k):
    _sheet(k, -18, -14, 18, 38, water_mat("sw_flood", "#1597e0", "#e9fbff", 0.62, 0.25, 0.3))


def town_water(k):
    _sheet(k, -140, -90, 140, 60, water_mat("sw_town", "#1c9fe6", "#f2fdff", 0.86, 0.05, 0.22), step=2.4, amp=0.18)


def foam(k):
    """White water round a swimmer, 5 wide."""
    rng = random.Random(7)
    for i in range(22):
        a = i * 2.4
        q = rng.uniform(1.2, 2.5)
        k.sphere(rng.uniform(0.16, 0.42), (q * math.cos(a), q * math.sin(a) * 0.8, rng.uniform(-0.05, 0.25)), ("#ffffff", "#e6f8ff")[i % 2], rough=0.5, emit=0.12)


def big_wave(k):
    """A cartoon wave that rolls towards the camera: 27 wide, 6 high."""
    rows, n = [], 30
    prof = [(-6.0, 0.0), (-4.0, 1.0), (-2.2, 2.8), (-0.8, 4.8), (0.8, 5.9), (2.2, 5.7), (2.6, 4.9), (1.7, 4.4), (0.8, 3.2), (0.6, 1.4), (1.4, 0.0)]
    for i in range(n + 1):
        x = -13.6 + 27.2 * i / n
        s = 1 + 0.07 * math.sin(i * 1.3)
        rows.append([(x, y + 0.3 * math.sin(i * 0.8), z * s) for y, z in prof])
    m = len(prof)
    me = bpy.data.meshes.new("wave")
    me.from_pydata([p for r in rows for p in r], [], [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n) for j in range(m - 1)])
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(mat("sw_wave", "#2aa8ee", 0.2, 0.12))
    S._link(bpy.data.objects.new("wave", me)).parent = k.root
    rng = random.Random(3)
    for i in range(46):
        x = -13.4 + 26.8 * i / 45
        k.sphere(rng.uniform(0.35, 0.75), (x, 2.0 + rng.uniform(-0.5, 0.7), 5.4 + rng.uniform(-0.6, 0.5)), "#ffffff", rough=0.6, emit=0.15)


def whirl(k):
    """The water going round and round and down: 9 wide, spin it with the yaw."""
    m = emit_mat("sw_whirl", "#eafcff", 1.1, alpha=0.9)
    for arm in range(3):
        for i in range(26):
            u = i / 25
            a, r = arm * 2.094 + u * 5.2, 4.5 * (1 - u) + 0.5
            o = S.box("whirl", (r * math.cos(a), r * math.sin(a), 0.16 - 2.2 * u ** 3), (0.9 * (1 - 0.6 * u), 0.26, 0.12), m, yaw=math.degrees(a) + 100, bevel=0)
            o.parent = k.root
    k.cyl(1.1, 0.1, (0, 0, -1.2), "#06314f", rough=0.6)
    k.cyl(2.4, 1.5, (0, 0, -0.62), "#0b6fb5", r2=3.0, rough=0.3, bevel=0)


def bubbles(k):
    rng = random.Random(9)
    for i in range(16):
        r = rng.uniform(0.12, 0.42)
        x, y, z = rng.uniform(-1.4, 1.4), rng.uniform(-0.8, 0.8), rng.uniform(0, 5)
        k.sphere(r, (x, y, z), "#d9f6ff", rough=0.05, emit=0.5)
        k.sphere(r * 0.3, (x + r * 0.4, y + r * 0.8, z + r * 0.4), "#ffffff", emit=1.5)


def rain_curtain(k):
    rng = random.Random(2)
    m = emit_mat("sw_rain", "#cfeeff", 1.0, alpha=0.55)
    B = Batch("sw_rainb")
    for i in range(420):
        B.box((rng.uniform(-16, 16), rng.uniform(-16, 8), rng.uniform(0, 40)), (0.07, 0.07, rng.uniform(1.2, 2.6)), m)
    for o in B.build(shadows=False) or []:
        o.parent = k.root


# ------------------------------------------------------------------ props: things

def float_board(k):
    """A swimming float, 2.6 wide, 3.4 tall, faces +y."""
    k.box((2.6, 0.5, 2.6), (0, 0, 1.3), ORANGE, bevel=0.2, rough=0.8)
    k.cyl(1.3, 0.5, (0, 0, 2.5), ORANGE, rot=(90, 0, 0), sides=32, rough=0.8, bevel=0.12)
    k.box((1.7, 0.56, 0.5), (0, 0, 0.9), "#ffffff", bevel=0.05, rough=0.8)
    k.box((1.7, 0.56, 0.24), (0, 0, 1.7), "#ffffff", bevel=0.05, rough=0.8)


def float_blue(k):
    k.box((2.6, 0.5, 2.6), (0, 0, 1.3), "#2f7df6", bevel=0.2, rough=0.8)
    k.cyl(1.3, 0.5, (0, 0, 2.5), "#2f7df6", rot=(90, 0, 0), sides=32, rough=0.8, bevel=0.12)
    k.box((1.7, 0.56, 0.5), (0, 0, 0.9), YEL, bevel=0.05, rough=0.8)


def flippers(k):
    """On two feet that point to +y."""
    for sx in (-1, 1):
        k.box((1.1, 1.2, 0.5), (sx * 0.55, 0.1, 0.25), "#0f9d6b", bevel=0.15, rough=0.5)
        for j in (-1, 0, 1):
            k.box((0.52, 2.8, 0.16), (sx * 0.62 + j * 0.42, 1.9, 0.12), ("#22c55e", "#0f9d6b")[j == 0], rot=(0, 0, -j * 8 - sx * 4), bevel=0.05, rough=0.5)


def bug_net(k):
    """Held like the golf club: the grip at z 0, the hoop at the far end."""
    k.cyl(0.13, 5.6, (0, 0, 2.2), "#c98a4b", sides=12)
    k.torus(1.35, 0.12, (0, 0, 6.3), RED, rot=(90, 0, 0), seg=32, ring=8)
    m = emit_mat("sw_netm", "#ffffff", 0.9, alpha=0.75)
    B = Batch("sw_netb")
    for i in range(12):
        a = 2 * math.pi * i / 12
        for j in range(6):
            u, v = j / 6, (j + 1) / 6
            r0, r1 = 1.35 * math.sqrt(1 - u ** 2), 1.35 * math.sqrt(max(0, 1 - v ** 2))
            p, q = (r0 * math.cos(a), -2.6 * u, 6.3 + r0 * math.sin(a)), (r1 * math.cos(a), -2.6 * v, 6.3 + r1 * math.sin(a))
            B.box(tuple((p[t] + q[t]) / 2 for t in range(3)), (0.05 + abs(p[0] - q[0]), 0.05 + abs(p[1] - q[1]), 0.05 + abs(p[2] - q[2]) * 0.3), m)
    for o in B.build(shadows=False) or []:
        o.parent = k.root


def dog_lead(k):
    """From a hand at (0, 0, 0) down to a collar at (4.2, 0, -1.4)."""
    for i in range(14):
        u, v = i / 14, (i + 1) / 14
        p, q = [(4.2 * t, 0, -1.4 * t - 1.1 * math.sin(math.pi * t)) for t in (u, v)]
        L = math.dist(p, q)
        k.box((L + 0.06, 0.16, 0.16), ((p[0] + q[0]) / 2, 0, (p[2] + q[2]) / 2), RED, rot=(0, -math.degrees(math.atan2(q[2] - p[2], q[0] - p[0])), 0), bevel=0.03)
    k.torus(0.36, 0.1, (-0.1, 0, 0.1), RED, rot=(90, 0, 0))


def wave_lever(k):
    """A machine with WAVES on it; the arm is the prop lever_arm at (0, 0.5, 2.6)."""
    k.box((4.4, 1.6, 4.6), (0, -0.6, 2.3), "#ffd21f", bevel=0.2, rough=0.5)
    k.box((3.8, 0.2, 1.2), (0, 0.26, 3.8), "#1b2f6b", bevel=0.05)
    _label(k, "WAVES", (0, 0.42, 3.8), 0.95, "#ffffff", emit=0.8)
    k.cyl(0.7, 0.4, (0, 0.3, 1.9), "#334155", rot=(90, 0, 0))
    for sx in (-1, 1):
        k.sphere(0.24, (sx * 1.6, 0.3, 0.8), RED, emit=0.8)


def lever_arm(k):
    k.box((0.36, 0.36, 3.4), (0, 0.1, 1.7), "#cbd5e1", bevel=0.08, rough=0.3)
    k.sphere(0.62, (0, 0.1, 3.6), RED, rough=0.3, emit=0.2)


def picket_fence(k):
    """White garden fence, 11 wide, 3 tall."""
    for i in range(11):
        k.box((0.72, 0.16, 2.7), (-5 + i, 0, 1.35), "#f8fafc", bevel=0.05, rough=0.8)
        k.box((0.5, 0.15, 0.5), (-5 + i, 0, 2.7), "#f8fafc", rot=(0, 45, 0), bevel=0.04, rough=0.8)
    for z in (0.8, 2.1):
        k.box((11, 0.14, 0.34), (0, -0.14, z), "#dbe4ee", bevel=0.04, rough=0.8)


def big_plug(k):
    """The plug of the pool: 3 wide, with a ring and a chain up to z 7."""
    k.cyl(1.5, 0.9, (0, 0, 0.45), "#1b1d24", r2=1.75, rough=0.6)
    k.cyl(1.9, 0.3, (0, 0, 1.0), "#2b2f3a", rough=0.6)
    for i in range(9):
        k.torus(0.42, 0.12, (0, 0, 1.6 + 0.66 * i), "#e2e8f0", rot=(90, 0, 90 * (i % 2)), rough=0.2)


LINES = ("BUTTERFLY", "DOGGY PADDLE", "BACKSTROKE", "FRONT CRAWL")


def _old_sign(k, last):
    k.box((13.0, 0.5, 10.4), (0, -0.3, 5.2), "#7a4a2c", bevel=0.15, rough=0.9)
    k.box((12.2, 0.4, 9.6), (0, 0, 5.2), "#f4ead2", bevel=0.08, rough=0.9)
    for i, t in enumerate(LINES):
        _label(k, t, (0, 0.24, 9.0 - 1.75 * i), 1.35, ("#d9480f", "#8a5a2b", "#1d4ed8", "#15803d")[i])
    if last in ("paint", "free"):
        rng = random.Random(6)
        for i in range(26):
            x = -5.2 + 10.4 * (i / 25)
            if last == "free" and x > -0.2:                  # (screen left = +x: the first letters are free)
                continue
            k.box((1.0, 0.16, rng.uniform(1.5, 2.0)), (x, 0.28 + 0.01 * (i % 3), 1.75 + rng.uniform(-0.1, 0.1)), ("#8b95a5", "#7d8797")[i % 2], rot=(0, rng.uniform(-8, 8), 0), bevel=0.05, rough=0.9)
    if last == "free":
        _label(k, "FREE", (3.0, 0.24, 1.75), 1.75, RED, emit=0.5)
    if last == "style":
        _label(k, "FREESTYLE", (0, 0.24, 1.75), 1.95, RED, emit=0.9)


def old_sign(k):
    _old_sign(k, "paint")


def old_sign_free(k):
    _old_sign(k, "free")


def old_sign_style(k):
    _old_sign(k, "style")


# ------------------------------------------------------------------ props: animals

def _wear_front(k, color):
    k.sphere(0.3, (0, 1.12, 1.78), color, rough=0.25)


def milo_dog(k, bow=False):
    """Milo as a dog: brown, his big black hair, orange armbands. Mouth at (0, 2.7, 1.95)."""
    __import__("creatures").dog(k, "#8d5a3b")
    rng = random.Random(5)
    for i in range(26):
        a, b = i * 2.4, math.asin(-0.1 + 1.1 * i / 26)
        k.sphere(rng.uniform(0.28, 0.38), (0.66 * math.cos(b) * math.cos(a), 1.35 + 0.55 * math.cos(b) * math.sin(a), 3.0 + 0.62 * math.sin(b)), ("#16110f", "#241b17")[i % 2], rough=1.0)
    for sx in (-1, 1):
        k.torus(0.32, 0.17, (sx * 0.4, 0.95, 0.72), ORANGE, rough=0.4)
    if bow:
        for sx in (-1, 1):
            k.box((0.62, 0.22, 0.5), (sx * 0.4, 1.9, 1.52), "#2f7df6", rot=(0, sx * 14, 0), bevel=0.08)
        k.box((0.24, 0.26, 0.28), (0, 1.94, 1.52), "#ffd21f", bevel=0.06)


def milo_dog_bow(k):
    milo_dog(k, True)


def teacher_dog(k):
    """The teacher: grey hair, glasses, a tie."""
    __import__("creatures").dog(k, "#b9b4ac")
    for i in range(14):
        a = i * 2.4
        k.sphere(0.24, (0.42 * math.cos(a), 1.4 + 0.42 * math.sin(a), 2.95 + 0.1 * (i % 3)), "#a7a9ad", rough=1.0)
    for sx in (-1, 1):
        k.torus(0.22, 0.05, (sx * 0.29, 2.2, 2.6), "#111827", rot=(90, 0, 0))
    k.box((0.3, 0.12, 0.8), (0, 1.36, 1.35), "#1f2937", rot=(-8, 0, 0), bevel=0.04)


def mayor_dog(k):
    """The Mayor: a top hat and a purple sash."""
    __import__("creatures").dog(k, "#d8b48a")
    k.cyl(0.85, 0.12, (0, 1.4, 2.95), "#111827")
    k.cyl(0.55, 1.1, (0, 1.4, 3.5), "#111827")
    k.cyl(0.57, 0.22, (0, 1.4, 3.1), "#38bdf8")
    k.box((1.42, 0.5, 1.3), (0, 0.3, 1.55), "#7c3aed", rot=(0, 0, 0), bevel=0.1)


def _croc(jaw, face="", arms=True):
    def fn(k):
        import mini_kit
        mini_kit.croc(k, jaw, face)
        bpy.context.view_layer.update()
        for o in list(k.root.children):                       # not hole nine any more: no flag, no cup
            x, y, z = o.location
            if (o.type == "FONT") or (y < -17 and z > 11) or (abs(x) < 0.01 and abs(y - 1.5) < 0.01 and abs(z - 2.29) < 0.02):
                bpy.data.objects.remove(o, do_unlink=True)
        z = 6.1                                                    # what is left of a lifeguard: his old yellow cap
        k.sphere(2.1, (0, -2.6, z), YEL, scale=(1, 1, 0.72), rough=0.8)
        k.cyl(2.12, 0.5, (0, -2.6, z + 0.05), RED, sides=32, rough=0.8)
    fn.__doc__ = "The real lifeguard, for ten years a crocodile (front lip at y 6.8, 24 long)."
    return fn


CROCS = {"swim_croc": _croc("half"), "swim_croc_shut": _croc("shut"), "swim_croc_open": _croc("open"), "swim_croc_wide": _croc("wide")}


def croc_eyes(k):
    """Two big yellow eyes in the dark, 9 wide; open them with the path's scale."""
    for sx in (-1, 1):
        k.sphere(1.5, (sx * 2.1, 0, 1.6), "#ffc81e", scale=(1, 0.4, 0.8), emit=2.6)
        k.sphere(0.95, (sx * 1.95, 0.5, 1.6), "#0a0f0a", scale=(0.36, 0.3, 1.15), rough=0.3)
        k.sphere(0.2, (sx * 1.95 + 0.35, 0.75, 2.2), "#ffffff", emit=3.0)


def jax_fish(k):
    """The fastest fish in the world... with Jax's head on it: 4 long, centre at the origin, swims to +y."""
    rig = _folk(k, "jax_swim", "scream", 0.9)
    for n, o in rig["parts"].items():
        if n != "Head":
            if o.type == "MESH":
                o.data = bpy.data.meshes.new("nothing")
    rig["root"].location = (0, 0.6, -4.05)
    o1, o2 = "#ff8a1c", "#ffc23a"
    k.sphere(1.0, (0, -0.7, 0), o1, scale=(0.72, 1.5, 0.85), rough=0.4)
    for sx in (-1, 1):
        k.box((0.9, 0.7, 0.1), (sx * 0.9, -0.4, -0.2), o2, rot=(0, sx * 25, sx * -25), bevel=0.04)
    for q in (-1, 1):
        k.box((0.12, 1.4, 0.8), (0, -2.5, q * 0.42), o2, rot=(q * 32, 0, 0), bevel=0.05)
    k.box((0.12, 1.3, 0.6), (0, -0.7, 0.95), o2, rot=(12, 0, 0), bevel=0.05)


def fish_bowl(k):
    """A round bowl of water, 6 wide (put jax_fish inside at z 2.8)."""
    gl, wa = emit_mat("sw_glassb", "#bfeaff", 0.9, alpha=0.06), emit_mat("sw_bowlw", "#38b6f5", 0.8, alpha=0.13)
    for (r, c, z0, z1, m) in ((3.1, 2.9, -1.35, 0.95, gl), (2.95, 2.8, -1.35, 0.42, wa)):
        n, rows = 36, 14
        V = [(r * math.cos(b) * math.cos(a), r * math.cos(b) * math.sin(a), c + r * math.sin(b)) for b in (z0 + (z1 - z0) * j / rows for j in range(rows + 1)) for a in (2 * math.pi * i / n for i in range(n))]
        F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(rows) for i in range(n)]
        if m is wa:
            F.append(tuple(rows * n + i for i in range(n)))
        me = bpy.data.meshes.new("bowl")
        me.from_pydata(V, [], F)
        for p in me.polygons:
            p.use_smooth = True
        me.materials.append(m)
        o = S._link(bpy.data.objects.new("bowl", me))
        o.parent, o.visible_shadow = k.root, False
    k.torus(3.1 * math.cos(0.95), 0.13, (0, 0, 2.9 + 3.1 * math.sin(0.95)), "#e6f8ff", emit=0.4, rough=0.1)
    for i in range(16):
        a = i * 2.4
        k.sphere(0.24, (0.33 * math.sqrt(i) * math.cos(a), 0.33 * math.sqrt(i) * math.sin(a), 0.25), ("#ff5fa8", "#38bdf8", "#ffd21f")[i % 3], rough=0.6)


def lane_float(k):
    """A rubber duck to keep the deep end company."""
    k.sphere(0.8, (0, 0, 0.6), YEL, scale=(1, 1.2, 0.75))
    k.sphere(0.55, (0, 0.6, 1.5), YEL)
    k.box((0.42, 0.4, 0.16), (0, 1.15, 1.42), ORANGE, bevel=0.05)
    for sx in (-1, 1):
        k.sphere(0.09, (sx * 0.22, 1.06, 1.66), "#111111")


PROPS = {f.__name__: f for f in (foam, picket_fence, magic_puff, bfly_blue, bfly_wings, jar, jar_open, jar_kai, jar_milo, jar_lid, jar_heap, pool_water, pool_water_night, flood_water, town_water, big_wave, whirl, bubbles,
                                 rain_curtain, float_board, float_blue, flippers, bug_net, dog_lead, wave_lever, lever_arm, big_plug, old_sign, old_sign_free, old_sign_style,
                                 milo_dog, milo_dog_bow, teacher_dog, mayor_dog, croc_eyes, jax_fish, fish_bowl, lane_float)}
PROPS.update(TINY)
PROPS.update(FULL)
PROPS['jar_kai_in'] = _full('kai', 'KAI')
PROPS.update(CROCS)
