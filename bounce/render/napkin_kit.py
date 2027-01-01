"""Places and things of the true story "The Napkin" (football, 2000 to 2022). Normal sizes, no magic. Camera on +y.

Sets:
  cup_stadium    the biggest stadium: striped grass, a full stand in sky blue and white. No goal: put the prop goal_net where you need it
                 (yaw 180 at y 3 = we look out of the net at the kicker; yaw -90 = seen from the side, open towards +x).
  trial_ground   the training ground of a big club: grass, white fence, club house, trees
  cafe           the restaurant: sit on "chair" (0, -2.2), the table (prop cafe_table) at (0, 0.4)
  ocean          the sea from above, with a strip of land: for the prop big_plane
  auction_room   red curtains and a stage
Props: see PROPS at the bottom; sizes in core/propinfo.py.
"""
import math

import bag_kit as BK
import flight_kit as FL
import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
from flight_kit import _label, _room, _screen
from sets import Batch, emit_mat, mat, plane

NAVY, RED, GOLD, WHITE, INK = "#13255c", "#ef2b3d", "#ffc928", "#ffffff", "#1d2a6b"
STAND = {"fp_wall": NAVY, "fp_seat": "#6fc0f5", "fp_seat2": "#ffffff", "fp_roof2": "#6fc0f5", "fp_stair": "#dfe5f2"}


def _turf():
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    g = (G._turf("nk_g1", "#55bd33", 0.8), G._turf("nk_g2", "#74d145", 0.8))
    for i in range(16):
        plane("nk_mow", -64 + i * 8, -22, -56 + i * 8, 70, 0.012, g[i % 2])


def cup_stadium(rng, lk):
    _turf()
    B, wh = Batch("nk_marks"), mat("nk_line", "#ffffff", 0.6, 0.18)
    B.box((0, -15, 0.04), (128, 0.4, 0.05), wh)
    B.box((0, 10, 0.04), (128, 0.4, 0.05), wh)
    B.build()
    b = Batch("nk_boards")
    for i in range(7):
        b.box((-39 + i * 13, -19.6, 1.3), (12.8, 0.4, 2.6), mat("nk_b%d" % (i % 2), (NAVY, "#2a7fd0")[i % 2], 0.6))
    b.build()
    for i, n in enumerate(("FOOTBALL", "THE FINAL", "FOOTBALL", "THE FINAL", "FOOTBALL", "THE FINAL", "FOOTBALL")):
        K.text(n, (-39 + i * 13, -19.36, 1.3), 1.5, "#ffffff")
    was = FK.mat
    FK.mat = lambda n, c, *a, **kw: was(n, STAND.get(n, c), *a, **kw)
    try:
        FK._stand(rng, rows=11, half=58, y0=-23.0, crowd=True, clock=False)
    finally:
        FK.mat = was


def trial_ground(rng, lk):
    _turf()
    B, wh = Batch("nk_fence"), mat("nk_rail", "#ffffff", 0.5)
    for i in range(23):
        B.box((-55 + i * 5, -15, 1.5), (0.3, 0.3, 3.0), wh)
    for z in (1.4, 2.7):
        B.box((0, -15, z), (112, 0.2, 0.3), wh)
    w, roof, win = mat("nk_house", "#f5ead2", 0.85), mat("nk_roof", "#1e3fae", 0.7), mat("nk_glass", "#9fd6ff", 0.2)
    B.box((0, -30, 6.0), (40, 10, 12), w)
    B.box((0, -29.6, 12.6), (43, 13, 1.3), roof)
    B.box((0, -24.7, 9.4), (20, 0.5, 3.6), mat("nk_sign", "#c01f3f", 0.6))
    for x in (-16, -12, 12, 16):
        B.box((x, -24.9, 6.2), (2.9, 0.3, 4.4), wh)
        B.box((x, -24.7, 6.2), (2.3, 0.3, 3.8), win)
    B.box((0, -24.9, 3.4), (5.4, 0.3, 6.8), mat("nk_door", "#1e3fae", 0.6))
    B.build()
    K.text("THE BIG CLUB", (0, -24.4, 9.4), 2.2, "#ffffff")
    G._trees(rng, lambda x, y: y > -19 or (abs(x) < 24 and y > -40))


def ocean(rng, lk):
    plane("nk_sea", -900, -900, 900, 900, 0.0, S._noise_mat("nk_seam", "#1f8fe0", "#1778c6", scale=0.25, rough=0.25, bump=0.2))
    B, foam = Batch("nk_waves"), mat("nk_foam", "#d8f1ff", 0.7)
    for _ in range(150):
        x, y = rng.uniform(-70, 70), rng.uniform(-90, 14)
        B.box((x, y, 0.08), (rng.uniform(1.5, 4.5), 0.35, 0.1), foam)
    B.build()
    L = Batch("nk_coast")
    for i in range(9):
        L.cone((-80 + i * 20, -125, 0), 16, 5, rng.uniform(5, 12), mat("nk_hill%d" % (i % 2), ("#5bb45a", "#79c560")[i % 2], 0.9), 12)
    L.build()


def cafe(rng, lk):
    def back(B, y):
        wh, wood, dk = mat("cf_white", "#fff8ec", 0.5), mat("cf_wood", "#8a5a34", 0.6), mat("cf_dark", "#4a2c18", 0.6)
        for x in (-10.5, 10.5):
            B.box((x, y + 0.1, 8.2), (7.4, 0.2, 5.6), wh)
            B.box((x, y + 0.2, 8.2), (6.8, 0.12, 5.0), emit_mat("cf_sky", "#bfe2ff", 1.0))
            B.box((x, y + 0.3, 8.2), (0.2, 0.1, 5.0), wh)
        B.box((0, y + 0.8, 1.9), (11, 1.6, 3.8), wood)                                # the bar, with bottles and cups
        B.box((0, y + 0.9, 3.9), (11.6, 2.0, 0.3), dk)
        for z in (6.4, 8.8):
            B.box((0, y + 0.5, z), (10, 1.0, 0.25), dk)
            for i in range(9):
                B.box((-4.3 + i * 1.07, y + 0.5, z + 0.75), (0.45, 0.45, 1.2), mat("cf_bt%d" % (i % 4), ("#3ba55d", "#ef8a2b", "#f6e7c1", "#c0392b")[i % 4], 0.3))
    _room("cf", "#f7d9a4", "#b5533c", K.checker_mat("cf_floorm", "#f5ead2", "#c8643f", 2.4, rough=0.3), back)
    K.text("RESTAURANT", (0, -13.6, 11.2), 1.3, "#8a2f1c")
    B, wood = Batch("cf_chairs"), mat("cf_wood", "#8a5a34", 0.6)
    for (x, y) in ((0, -2.4), (-10, -6.0), (10, -6.0)):
        B.box((x, y, 1.5), (2.2, 2.0, 0.25), wood)
        B.box((x, y - 1.0, 2.9), (2.2, 0.2, 2.8), wood)
        for sx in (-0.9, 0.9):
            for sy in (-0.8, 0.8):
                B.box((x + sx, y + sy, 0.75), (0.2, 0.2, 1.5), wood)
        if x:
            B.cone((x, y + 3.0, 2.6), 2.4, 2.4, 0.22, mat("cf_cloth", "#ffffff", 0.9), 28)
            B.cone((x, y + 3.0, 0.0), 0.3, 0.3, 2.6, wood, 12)
    B.build()


def auction_room(rng, lk):
    def back(B, y):
        for i in range(17):
            B.box((-16 + i * 2.0, y + 0.5 + 0.25 * (i % 2), 8.0), (1.9, 0.6, 16.0), mat("au_c%d" % (i % 2), ("#a3122c", "#8a0e24")[i % 2], 0.9))
        B.box((0, y + 1.0, 15.6), (34, 0.8, 1.6), mat("au_gold", "#e0a91f", 0.35))
        B.box((0, y + 2.6, 0.35), (30, 7.0, 0.7), mat("au_stage", "#8a5a34", 0.5))
    _room("au", "#4a1626", "#2f0d18", S._noise_mat("au_floorm", "#6e1f33", "#611a2c", scale=8.0, rough=0.95), back)


def build(name, rng, lk):
    dict(cup_stadium=cup_stadium, trial_ground=trial_ground, ocean=ocean, cafe=cafe, auction_room=auction_room)[name](rng, lk)


# ------------------------------------------------------------------ things

def _napkin(k, z0=0.0, writing=0, s=1.0, y=0.0):
    """A paper napkin, 6 x 6 (times s), standing up and facing the camera. writing: 0 empty, 1 the deal, 2 signed."""
    def b(size, loc, c, **kw):
        k.box((size[0] * s, size[1], size[2] * s), (loc[0] * s, loc[1] + y, loc[2] * s + z0), c, **kw)
    b((6, 0.12, 6), (0, 0, 3), "#fffdf6", bevel=0.05, rough=1.0)
    for a in (0.28, 5.72):                                                              # the pressed edge of a paper napkin
        b((5.6, 0.16, 0.07), (0, 0, a), "#d9dde8", bevel=0)
        b((0.07, 0.16, 5.6), (a - 3, 0, 3), "#d9dde8", bevel=0)
    b((0.05, 0.14, 5.9), (0, 0, 3), "#ebedf3", bevel=0)
    b((5.9, 0.14, 0.05), (0, 0, 3), "#ebedf3", bevel=0)
    if writing:
        _label(k, "THE DEAL", (0, 0.1 + y, 4.95 * s + z0), 0.95 * s, INK)
        for i, (w, x) in enumerate(((4.4, 0.2), (4.0, 0.4), (4.5, 0.15), (3.0, 0.9))):
            n = 9
            for j in range(n):                                                          # a wavy line of handwriting
                if j not in (3, 6):
                    b((w / n * 1.05, 0.17, 0.09), (x + w / 2 - w / n * (j + 0.5), 0, 4.05 - i * 0.55), INK, rot=(0, 24 if j % 2 else -24, 0), bevel=0)
    if writing > 1:
        for j in range(8):                                                              # somebody's wild signature
            b((0.95, 0.18, 0.13), (1.9 - j * 0.48, 0, 1.3), RED, rot=(0, 58 if j % 2 else -52, 0), bevel=0)
        b((4.2, 0.18, 0.1), (0.1, 0, 0.75), RED, rot=(0, -3, 0), bevel=0)


def napkin_blank(k):
    _napkin(k)


def napkin_deal(k):
    _napkin(k, writing=1)


def napkin_signed(k):
    _napkin(k, writing=2)


def napkin_frame(k):                                         # 8.4 wide, 11.4 high: the napkin in a golden frame on a stand
    k.box((3.6, 1.8, 2.4), (0, 0, 1.2), "#5a2a18", bevel=0.1)
    k.box((4.2, 2.1, 0.4), (0, 0, 2.5), GOLD, bevel=0.08, rough=0.3)
    for (s, c) in (((8.4, 0.5, 0.9), (0, 0, 3.15)), ((8.4, 0.5, 0.9), (0, 0, 10.65)), ((0.9, 0.5, 8.4), (-3.75, 0, 6.9)), ((0.9, 0.5, 8.4), (3.75, 0, 6.9))):
        k.box(s, c, GOLD, bevel=0.14, rough=0.3)
    k.box((7.2, 0.3, 7.2), (0, -0.1, 6.9), "#1b2a5e", bevel=0.0)
    _napkin(k, z0=3.95, writing=2, s=0.98, y=0.12)


def big_pen(k):                                              # 5 long, the tip at z 0
    k.cyl(0.05, 0.5, (0, 0, 0.25), "#c9ced8", r2=0.22, sides=16)
    k.cyl(0.28, 3.6, (0, 0, 2.3), INK, sides=20)
    k.cyl(0.3, 0.9, (0, 0, 4.5), GOLD, sides=20, rough=0.3)
    k.box((0.12, 0.2, 1.3), (0, 0.32, 4.2), GOLD, bevel=0.03)


def med_bottle(k):                                           # 3 wide, 5 high
    k.cyl(1.5, 3.7, (0, 0, 1.85), "#ff8a1f", sides=32, rough=0.25)
    k.cyl(1.56, 2.3, (0, 0, 1.85), WHITE, sides=32, rough=0.8)
    k.cyl(1.25, 1.1, (0, 0, 4.3), WHITE, sides=24, rough=0.5)
    k.box((0.34, 0.2, 1.0), (0, 1.56, 2.3), RED, bevel=0.03)
    k.box((1.0, 0.2, 0.34), (0, 1.56, 2.3), RED, bevel=0.03)
    _label(k, "MEDICINE", (0, 1.62, 1.25), 0.42, NAVY)


def height_chart(k):                                         # a measuring board: 4.4 wide, 8.2 high
    k.box((4.4, 0.4, 8.2), (0, 0, 4.1), "#fff3d0", bevel=0.1)
    k.box((4.4, 0.5, 0.3), (0, 0, 8.05), "#e5940c", bevel=0.05)
    for i in range(1, 16):
        k.box((1.2 if i % 2 else 1.9, 0.46, 0.09), (2.0 - (0.6 if i % 2 else 0.95), 0.02, i * 0.5), "#8a6a34", bevel=0)


def stop_watch(k):                                           # 4.4 wide, 5.4 high
    k.cyl(2.2, 0.7, (0, 0, 2.3), GOLD, rot=(90, 0, 0), sides=36, rough=0.3)
    k.cyl(1.85, 0.76, (0, 0, 2.3), WHITE, rot=(90, 0, 0), sides=36)
    k.cyl(0.35, 0.8, (0, 0, 4.9), GOLD, sides=16, rough=0.3)
    for i, (x, z) in enumerate(((0, 1.5), (1.5, 0), (0, -1.5), (-1.5, 0))):
        k.box((0.16, 0.9, 0.36) if not i % 2 else (0.36, 0.9, 0.16), (x, 0, 2.3 + z), INK, bevel=0)
    k.box((0.18, 0.96, 1.5), (-0.4, 0, 2.95), RED, rot=(0, -32, 0), bevel=0)
    k.cyl(0.2, 0.98, (0, 0, 2.3), RED, rot=(90, 0, 0), sides=12)


def cafe_table(k):                                           # 5.4 wide, 2.85 high, a white cloth, a cup and a plate
    k.cyl(0.35, 2.6, (0, 0, 1.3), "#5a3820", sides=16)
    k.cyl(1.3, 0.2, (0, 0, 0.1), "#5a3820", sides=24)
    k.cyl(2.7, 0.25, (0, 0, 2.7), WHITE, sides=40, rough=0.9)
    k.cyl(2.72, 0.7, (0, 0, 2.3), WHITE, r2=2.7, sides=40, rough=0.9)
    k.cyl(0.8, 0.1, (1.5, 0.6, 2.88), "#dfe7f3", sides=28)
    k.cyl(0.34, 0.5, (1.5, 0.6, 3.15), WHITE, r2=0.42, sides=20)
    k.cyl(0.9, 0.1, (-1.5, 0.5, 2.88), "#dfe7f3", sides=28)
    k.cyl(0.55, 0.14, (-1.5, 0.5, 2.96), "#e0a04a", sides=18)


def gold_ball(k):                                            # a golden football on a stone: best player in the world
    k.box((1.9, 1.7, 0.9), (0, 0, 0.45), "#3a2416", bevel=0.1)
    k.cyl(0.9, 0.5, (0, 0, 1.1), GOLD, r2=0.5, sides=28, rough=0.25)
    k.sphere(1.3, (0, 0, 2.5), GOLD, rough=0.22)
    for (a, e) in [(90, 0)] + [(90 + 72 * i, 38) for i in range(5)] + [(54 + 72 * i, -30) for i in range(5)] + [(0, 90)]:      # the dark patches of a football
        q, p = math.radians(a), math.radians(e)
        k.cyl(0.4, 0.12, (1.25 * math.cos(p) * math.cos(q), 1.25 * math.cos(p) * math.sin(q), 2.5 + 1.25 * math.sin(p)), "#b57a08", rot=(0, 90 - e, a), sides=5, rough=0.3, bevel=0.0)


def world_cup(k):
    """A made-up golden cup with two handles and a star, 4.2 wide, 5 high."""
    BK._cup(k, GOLD, "#ffdf70")
    k.sphere(0.62, (0, 0, 4.1), "#ffe27a", rough=0.25)


def rule_small(k):                                           # the scoreboard with the rule: 11 wide, 13 high
    _screen(k, 11, 6.0, 7.0)
    _label(k, "TOO SMALL?", (0, 0.56, 11.35), 1.45, "#ffffff", 0.8)
    _label(k, "NO DEAL", (0, 0.56, 8.75), 1.95, "#ff5964", 0.8)


def _vs(k, a, b):
    _screen(k, 11, 6.0, 7.0)
    k.box((2.6, 0.2, 1.1), (3.0, 0.5, 11.9), "#6fc0f5", bevel=0.05)
    k.box((0.85, 0.22, 1.1), (3.0, 0.52, 11.9), WHITE, bevel=0.0)
    k.box((2.6, 0.2, 1.1), (-3.0, 0.5, 11.9), "#2b46b5", bevel=0.05)
    _label(k, a, (3.0, 0.56, 9.2), 3.0, "#ffffff", 0.8)
    _label(k, "-", (0, 0.56, 9.2), 2.4, GOLD, 0.8)
    _label(k, b, (-3.0, 0.56, 9.2), 3.0, "#ffffff", 0.8)


def score_3_3(k):
    _vs(k, "3", "3")


def score_1_0(k):
    _vs(k, "1", "0")


def score_3_2(k):
    _vs(k, "3", "2")


def calendar_oct(k):
    BK._calendar(k, "OCT", "#f08a1c")


def calendar_nov(k):
    BK._calendar(k, "NOV", "#2f62c9")


def calendar_dec(k):
    BK._calendar(k, "DEC", RED)


def gavel(k):                                                # the hammer of an auction: 4 long, the head at x 0
    k.cyl(0.75, 2.2, (0, 0, 1.1), "#7a4526", sides=24, rough=0.4)
    for z in (0.35, 1.85):
        k.cyl(0.8, 0.25, (0, 0, z), GOLD, sides=24, rough=0.3)
    k.cyl(0.2, 3.6, (1.9, 0, 1.1), "#7a4526", rot=(0, 90, 0), sides=14, rough=0.4)


PROPS = {f.__name__: f for f in (napkin_blank, napkin_deal, napkin_signed, napkin_frame, big_pen, med_bottle, height_chart, stop_watch, cafe_table, gold_ball, world_cup, rule_small,
                                 score_3_3, score_1_0, score_3_2, calendar_oct, calendar_nov, calendar_dec, gavel)}
