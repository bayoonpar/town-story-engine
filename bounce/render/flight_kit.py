"""Places and things of the true story "The Flight Home" (tennis, 2021). Everything is normal size and looks real: no magic.

Sets (the camera is on +y and sees the court from the SIDE, so both players show their faces: the net stands at x 0, a player at x 6 and one at x -6):
  big_court     the big blue stadium, full of people, city behind it. Umpire's chair: sit on "chair" (0, -11.5).
  outer_court   the same blue court far outside: a hedge, trees, the city in the distance, no stand.
  city_square   pavement, a hedge, trees, the city: for the gate, the suitcase and the plane
  exam_hall     rows of school desks and a clock: sit on "desk" (0, -1.2), put the prop exam_desk at (0, 0.9)
  change_room   lockers and a bench: sit on "bench" (0, -4.6)
Props: see PROPS at the bottom; sizes in core/propinfo.py.
"""
import math

import football_kit as FK
import golf_kit as G
import sets as S
import sets_school as K
from sets import Batch, cutaway, emit_mat, mat, plane

BLUE, GREEN, NAVY, RED, GOLD, WHITE = "#2f62c9", "#3f8f5c", "#13255c", "#ef2b3d", "#ffc928", "#ffffff"


STAND = {"fp_wall": NAVY, "fp_seat": "#2f62c9", "fp_seat2": "#4b7ce0", "fp_roof2": "#2f62c9", "fp_stair": "#dfe5f2"}


def _label(k, body, loc, size, color, emit=0.0):
    o = K.text(body, loc, size, color, emit=emit)
    o.parent = k.root
    return o


# ------------------------------------------------------------------ the court

def _court():
    plane("fl_out", -60, -14.5, 60, 60, 0.012, S._noise_mat("fl_outm", GREEN, "#3a8655", scale=24.0, rough=0.9, bump=0.03))
    plane("fl_in", -16, -9.5, 16, 5.5, 0.02, S._noise_mat("fl_inm", BLUE, "#2b5bbd", scale=24.0, rough=0.85, bump=0.03))
    B, m = Batch("fl_lines"), mat("fl_line", "#ffffff", 0.6, 0.18)
    for y in (-9.5, 5.5):
        B.box((0, y, 0.05), (32.3, 0.34, 0.05), m)
    for x in (-16, 16):
        B.box((x, -2, 0.05), (0.5, 15.3, 0.05), m)
    for x in (-9, 9):
        B.box((x, -2, 0.05), (0.34, 15, 0.05), m)
    B.box((0, -2, 0.05), (18, 0.34, 0.05), m)
    wh, net, post = mat("fl_tape", "#ffffff", 0.5, 0.1), mat("fl_mesh", "#1b2740", 0.8), mat("fl_post", "#1e6b45", 0.5)
    for y in (-10.6, 3.4):
        B.box((0, y, 1.45), (0.35, 0.35, 2.9), post)
    B.box((0, -3.6, 2.68), (0.2, 14.0, 0.4), wh)
    for i in range(28):
        B.box((0, -10.4 + i * 0.5, 1.3), (0.06, 0.06, 2.5), net)
    for j in range(6):
        B.box((0, -3.6, 0.2 + j * 0.44), (0.06, 14, 0.06), net)
    B.build()


def _chair():
    B = Batch("fl_chair")
    wood, wh = mat("fl_wood", "#1e6b45", 0.6), mat("fl_tape", "#ffffff", 0.5, 0.1)
    for sx in (-1.35, 1.35):
        for sy in (-1.2, 1.2):
            B.box((sx, -12.1 + sy, 2.9), (0.3, 0.3, 5.8), wood)
        B.box((sx, -12.1, 7.0), (0.25, 2.4, 0.25), wood)
    for z in (1.2, 2.6, 4.0):
        B.box((0, -10.9, z), (2.7, 0.3, 0.28), wh)
    B.box((0, -12.1, 5.75), (3.0, 2.7, 0.3), wood)
    B.box((0, -13.3, 7.8), (3.0, 0.25, 4.2), wood)
    B.build()


def _city(y=-95, low=0.0):
    B = Batch("fl_city")
    win = emit_mat("fl_win", "#fff3c4", 0.5)
    H = (38, 52, 44, 64, 40, 58, 78, 48, 60, 42, 70, 50, 46, 62, 40)
    C = ("#8ea6c9", "#a9b9d4", "#7f97bd", "#c2b6b0", "#97accc")
    for i, h in enumerate(H):
        x, h = -105 + i * 15, h - low
        B.box((x, y - (i % 3) * 6, h / 2), (12.5, 10, h), mat("fl_b%d" % (i % 5), C[i % 5], 0.8))
        if i % 4 == 2:
            B.box((x, y - (i % 3) * 6, h + 5), (0.8, 0.8, 10), mat("fl_b0", C[0], 0.8))
        for a in range(4):
            for c in range(int(h / 6)):
                if (a * 7 + c * 5 + i) % 3:
                    B.box((x - 4.5 + a * 3, y - (i % 3) * 6 + 5.05, 4 + c * 6), (1.5, 0.1, 2.6), win)
    B.build(shadows=False)


def big_court(rng, lk):
    S.plane("rough", -900, -900, 900, 900, 0.0, mat("fl_ground", "#7f8fa8", 0.9))
    _court()
    _chair()
    B = Batch("fl_boards")
    for i in range(7):
        B.box((-39 + i * 13, -14.6, 1.15), (12.8, 0.4, 2.3), mat("fl_board", NAVY, 0.6))
    B.build()
    for i, n in enumerate(("TENNIS", "NEW YORK", "TENNIS", None, "TENNIS", "NEW YORK", "TENNIS")):
        if n:
            K.text(n, (-39 + i * 13, -14.36, 1.12), 1.35, "#ffffff")
    was = FK.mat
    FK.mat = lambda n, c, *a, **kw: was(n, STAND.get(n, c), *a, **kw)                 # the same stand in the colours of this court
    try:
        FK._stand(rng, rows=11, half=58, y0=-18.0, crowd=True, clock=False)
    finally:
        FK.mat = was
    _city()


def outer_court(rng, lk):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    _court()
    B = Batch("fl_fence")
    for i in range(11):
        B.box((-50 + i * 10, -15, 2.6), (9.8, 0.25, 5.0), mat("fl_screen", "#1e6b45", 0.8))
        B.box((-45 + i * 10, -15, 2.8), (0.3, 0.4, 5.6), mat("fl_postw", "#e8ecf6", 0.6))
    B.build()
    for x in (-26, 0, 26):
        K.text("TENNIS", (x, -14.8, 2.7), 1.6, "#ffffff")
    G._trees(rng, lambda x, y: y > -24 or abs(x) > 70 or y < -60)
    _city(-110)


def city_square(rng, lk):
    S.plane("rough", -900, -900, 900, 900, 0.0, G._turf("rough", "#4fae2c", 0.62))
    plane("fl_pave", -70, -16, 70, 60, 0.012, K.checker_mat("fl_pavem", "#dfe3ec", "#cfd5e2", 4.0, rough=0.8))
    B = Batch("fl_hedge")
    for i in range(15):
        B.box((-56 + i * 8, -17.4, 1.5), (7.6, 2.2, 3.0), mat("fl_hedge", "#3c9a4a", 0.9))
    B.build()
    G._trees(rng, lambda x, y: y > -22 or y < -60)
    _city(-110)


# ------------------------------------------------------------------ indoors

def _room(name, wall, low, floor, back):
    X, Y0, Y1, H = 17.0, -14.0, 14.0, 24.0
    plane(name + "_floor", -X - 30, Y0 - 30, X + 30, Y1 + 30, 0.0, floor)
    w, lo, trim = mat(name + "_wall", wall, 0.85), mat(name + "_low", low, 0.7), mat(name + "_trim", "#ffffff", 0.5)
    for (c, s, p, n, f) in (((0, Y0 - 0.25), (2 * X, 0.5), (0, Y0, 0), (0, 1, 0), back), ((0, Y1 + 0.25), (2 * X, 0.5), (0, Y1, 0), (0, -1, 0), None),
                            ((-X - 0.25, 0), (0.5, Y1 - Y0), (-X, 0, 0), (1, 0, 0), None), ((X + 0.25, 0), (0.5, Y1 - Y0), (X, 0, 0), (-1, 0, 0), None)):
        B = Batch(name + "_w%d%d" % (n[0], n[1]))
        B.box((c[0], c[1], 1.9), (s[0], s[1], 3.8), lo)
        B.box((c[0], c[1], 3.8 + (H - 3.8) / 2), (s[0], s[1], H - 3.8), w)
        B.box((c[0], c[1], 3.8), (s[0] + 0.1, s[1] + 0.1, 0.25), trim)
        if f:
            f(B, Y0)
        cutaway(B.build(), p, n)


def exam_hall(rng, lk):
    def back(B, y):
        wh, dk = mat("ex_white", "#ffffff", 0.5), mat("ex_dark", "#1d2433", 0.6)
        for x in (-11.5, 11.5):                                                       # windows
            B.box((x, y + 0.1, 8.0), (6.6, 0.2, 5.0), wh)
            B.box((x, y + 0.2, 8.0), (6.0, 0.12, 4.4), emit_mat("ex_sky", "#bfe2ff", 1.1))
            B.box((x, y + 0.3, 8.0), (0.2, 0.1, 4.4), wh)
        B.box((0, y + 0.1, 9.4), (3.4, 0.2, 3.4), dk)                                  # the clock
        B.box((0, y + 0.22, 9.4), (3.0, 0.1, 3.0), wh)
        B.box((0, y + 0.32, 9.95), (0.2, 0.06, 1.2), dk)
        B.box((0.4, y + 0.32, 9.4), (0.9, 0.06, 0.2), dk)
        B.box((0, y + 0.1, 5.7), (9.4, 0.2, 2.6), mat("ex_board", NAVY, 0.6))
    _room("ex", "#f3ead6", "#8fb7dc", K.checker_mat("ex_floorm", "#e7c391", "#deb57d", 3.0, rough=0.35), back)
    K.text("EXAM IN PROGRESS", (0, -13.75, 5.7), 0.92, "#ffffff")
    B = Batch("ex_desks")
    for r in (-10.2, -6.0):
        for x in (-10.5, -5.25, 0, 5.25, 10.5):
            _desk(lambda s, c, m: B.box((c[0] + x, c[1] + r, c[2]), s, m))
    for x in (-10.5, -5.25, 5.25, 10.5):
        _desk(lambda s, c, m: B.box((c[0] + x, c[1] + 0.9, c[2]), s, m))
    B.build()


def _desk(box, stool=True):
    """A small desk at y 0, the chair behind it (the seat is at y -2.1)."""
    wood, met, seat, paper = mat("ex_wood", "#d99a55", 0.55), mat("ex_metal", "#7b8798", 0.4), mat("ex_seat", "#2f62c9", 0.6), mat("ex_paper", "#ffffff", 0.8)
    box((3.4, 1.9, 0.2), (0, 0, 3.05), wood)
    for sx in (-1.5, 1.5):
        for sy in (-0.75, 0.75):
            box((0.16, 0.16, 3.0), (sx, sy, 1.5), met)
    box((1.1, 1.4, 0.05), (-0.3, 0, 3.19), paper)
    box((1.9, 1.7, 0.18), (0, -2.1, 1.45), seat)
    box((1.9, 0.16, 1.3), (0, -3.0, 2.7), seat)
    for sx in (-0.8, 0.8):
        for sy in (-2.8, -1.4):
            box((0.14, 0.14, 1.45), (sx, sy, 0.72), met)


def change_room(rng, lk):
    def back(B, y):
        d1, d2, dk, met = mat("cr_l1", "#2f62c9", 0.4), mat("cr_l2", "#3f77e2", 0.4), mat("cr_dark", "#12203f", 0.6), mat("cr_met", "#dfe5f2", 0.3)
        for i in range(11):
            x = -13.5 + i * 2.7
            B.box((x, y + 0.75, 4.6), (2.6, 1.5, 9.0), dk)
            B.box((x, y + 1.55, 4.6), (2.3, 0.14, 8.6), d1 if i % 2 else d2)
            for z in (7.4, 7.8, 8.2):
                B.box((x, y + 1.66, z), (1.2, 0.06, 0.14), dk)
            B.box((x + 0.8, y + 1.7, 4.8), (0.16, 0.16, 0.8), met)
        B.box((0, y + 2.6, 0.2), (30, 2.2, 0.1), met)
    _room("cr", "#eef3fb", "#c7d6ee", K.checker_mat("cr_floorm", "#dfe7f3", "#c5d2e6", 2.4, rough=0.25), back)
    B, wood, met = Batch("cr_bench"), mat("ex_wood", "#d99a55", 0.55), mat("ex_metal", "#7b8798", 0.4)
    B.box((0, -4.9, 1.45), (15, 1.9, 0.26), wood)
    for x in (-6.8, 0, 6.8):
        B.box((x, -4.9, 0.7), (0.3, 1.5, 1.4), met)
    B.build()


def build(name, rng, lk):
    dict(city_square=city_square, big_court=big_court, outer_court=outer_court, exam_hall=exam_hall, change_room=change_room)[name](rng, lk)


# ------------------------------------------------------------------ things

def exam_desk(k):
    def box(s, c, m):
        k.box(s, c, {"ex_wood": "#d99a55", "ex_metal": "#7b8798", "ex_seat": "#2f62c9", "ex_paper": "#ffffff"}[m.name.split(".")[0]], bevel=0.05)
    _desk(box)


def court_bench(k):                                          # 5 wide, the seat is 1.5 high
    k.box((5.0, 1.7, 0.3), (0, 0, 1.38), "#ffffff", bevel=0.08)
    k.box((5.0, 0.25, 1.3), (0, -0.85, 2.7), "#2f62c9", bevel=0.08)
    for sx in (-2.1, 2.1):
        k.box((0.3, 1.5, 1.3), (sx, 0, 0.65), NAVY, bevel=0.05)
        k.box((0.25, 0.25, 2.0), (sx, -0.85, 2.0), NAVY, bevel=0.05)


def suitcase(k):
    for sx in (-1.0, 1.0):
        k.cyl(0.22, 0.3, (sx, 0, 0.22), "#1d2433", rot=(0, 90, 0), sides=16)
    k.box((3.0, 1.3, 3.9), (0, 0, 2.35), "#ffb01f", bevel=0.35, rough=0.5)
    for x in (-0.9, -0.3, 0.3, 0.9):
        k.box((0.12, 1.36, 3.2), (x, 0, 2.35), "#e5940c", bevel=0.05, rough=0.5)
    for sx in (-0.75, 0.75):
        k.box((0.14, 0.14, 2.2), (sx, -0.3, 5.2), "#7b8798", bevel=0.03)
    k.box((1.7, 0.3, 0.3), (0, -0.3, 6.3), "#1d2433", bevel=0.1)


def flight_ticket(k):
    """A big paper plane ticket, 7.4 wide, facing the camera (it floats: give it a height)."""
    k.box((7.4, 0.16, 3.6), (0, 0, 1.8), "#ffffff", bevel=0.08, rough=0.8)
    k.box((7.4, 0.2, 0.95), (0, 0, 3.15), NAVY, bevel=0.05)
    k.box((0.08, 0.22, 2.5), (-1.9, 0, 1.3), "#b9c4d8", bevel=0)
    _label(k, "PLANE TICKET", (0.9, 0.12, 3.15), 0.6, "#ffffff")
    _label(k, "FLIGHT", (0.95, 0.1, 2.15), 0.66, NAVY)
    _label(k, "HOME", (0.95, 0.1, 1.2), 1.12, RED)
    for i, h in enumerate((1.5, 1.1, 1.5, 1.3, 1.5, 1.0, 1.5)):
        k.box((0.12 if i % 2 else 0.2, 0.2, h), (-3.3 + i * 0.2 + 0.05, 0.02, 1.3), "#1d2433", bevel=0)
    k.box((0.55, 0.2, 0.55), (-2.35, 0.02, 2.3), RED, bevel=0.05)


def big_plane(k):
    """An airliner seen from its side, nose to -x (it flies to the right of the screen), 24 long."""
    k.cyl(1.9, 18, (0, 0, 0), WHITE, rot=(0, 90, 0), sides=32, rough=0.35)
    k.sphere(1.9, (-9, 0, 0), WHITE)
    k.cyl(1.9, 4.6, (11.2, 0, 0.25), WHITE, rot=(0, 90, 0), r2=0.7, sides=32, rough=0.35)
    k.box((18, 3.86, 0.5), (0, 0, -0.75), "#2f62c9", bevel=0.1)
    for i in range(12):
        k.box((0.6, 3.86, 0.75), (-6.2 + i * 1.3, 0, 0.45), "#1b2a5e", bevel=0.1)
    k.box((1.5, 2.7, 0.7), (-9.6, 0, 0.85), "#1b2a5e", bevel=0.2)
    k.box((3.4, 0.4, 4.6), (11.4, 0, 2.9), "#2f62c9", rot=(0, 24, 0), bevel=0.15)
    for sy in (-1, 1):
        k.box((3.6, 11, 0.4), (1.4, sy * 6.6, -0.6), "#e4e9f2", rot=(0, 0, sy * 24), bevel=0.15)
        k.cyl(0.85, 2.6, (-0.6, sy * 4.8, -1.6), "#1b2a5e", rot=(0, 90, 0), sides=20)
        k.box((2.0, 4.2, 0.3), (12.2, sy * 2.4, 0.7), "#e4e9f2", rot=(0, 0, sy * 24), bevel=0.1)


def entry_gate(k):
    """The way into the tournament: 15 wide, 12.4 high, three empty boxes on top. The doors are separate (gate_door)."""
    for sx in (-1, 1):
        k.box((1.5, 1.6, 9.0), (sx * 5.6, 0, 4.5), NAVY, bevel=0.15)
    k.box((14.0, 1.7, 3.6), (0, 0, 10.6), NAVY, bevel=0.2)
    for i in (-1, 0, 1):
        k.box((2.5, 0.2, 2.5), (-i * 3.6, 0.9, 10.6), "#ffffff", bevel=0.1)
        k.box((2.0, 0.22, 2.0), (-i * 3.6, 0.95, 10.6), "#dfe6f3", bevel=0.05)


def gate_door(k):                                            # hinge at x 0, 4.9 wide to +x
    k.box((4.8, 0.4, 8.6), (2.4, 0, 4.35), "#c8d2e4", bevel=0.1)
    for i in range(6):
        k.box((0.25, 0.5, 8.0), (0.5 + i * 0.77, 0, 4.35), "#5b6b8c", bevel=0.05)
    k.box((4.4, 0.6, 0.6), (2.4, 0, 4.4), RED, bevel=0.1)


def tick(k):                                                 # 2.2 wide, faces the camera
    k.box((1.0, 0.3, 0.42), (0.62, 0, 0.62), "#17a34a", rot=(0, -45, 0), bevel=0.08)
    k.box((2.1, 0.3, 0.42), (-0.36, 0, 0.98), "#17a34a", rot=(0, 48, 0), bevel=0.08)


def earphones(k):
    """Two white earphones, big (2.6 wide), for close-ups."""
    for sx in (-0.75, 0.75):
        k.sphere(0.5, (sx, 0, 1.75), WHITE)
        k.cyl(0.2, 1.3, (sx, 0.05, 0.95), WHITE, sides=16)
        k.cyl(0.21, 0.14, (sx, 0.05, 0.3), "#b9c4d8", sides=16)
        k.sphere(0.27, (sx, 0.36, 1.78), "#39445c")


def ear_case(k):
    """The little white box for the earphones: open and empty, 2.4 wide."""
    k.box((2.4, 1.2, 1.5), (0, 0, 0.75), WHITE, bevel=0.35, rough=0.3)
    k.box((2.4, 0.35, 1.2), (0, -0.55, 2.0), WHITE, rot=(-14, 0, 0), bevel=0.16, rough=0.3)
    for sx in (-0.5, 0.5):
        k.cyl(0.32, 0.08, (sx, 0.1, 1.5), "#39445c", sides=20)


def kit_bag(k):
    """A long tennis bag, 5.4 wide, open on top."""
    k.box((5.4, 1.9, 1.9), (0, 0, 1.0), RED, bevel=0.35, rough=0.8)
    k.box((4.6, 1.2, 0.3), (0, 0, 1.92), "#6d0f1a", bevel=0.1)
    k.box((5.5, 0.3, 0.3), (0, 0.9, 1.1), WHITE, bevel=0.05)
    for sx in (-1, 1):
        k.box((0.3, 2.0, 1.95), (sx * 1.5, 0, 1.0), NAVY, bevel=0.05)


def towel(k):
    k.box((2.2, 1.3, 0.35), (0, 0, 0.18), WHITE, bevel=0.12, rough=1.0)
    k.box((0.3, 1.34, 0.37), (0.6, 0, 0.18), "#2f62c9", bevel=0.05, rough=1.0)


def _screen(k, w, h, z0):
    for sx in (-w / 2 + 1, w / 2 - 1):
        k.box((0.6, 0.6, z0 + 1), (sx, -0.3, (z0 + 1) / 2), "#39445c", bevel=0.05)
    k.box((w, 0.9, h), (0, 0, z0 + h / 2), "#0d1424", bevel=0.2, rough=0.4)
    k.box((w - 0.5, 0.2, h - 0.5), (0, 0.42, z0 + h / 2), "#152248", bevel=0.05, rough=0.4)


def rule_screen(k):                                          # the scoreboard with the rule: 11 wide, 13 high
    _screen(k, 11, 6.0, 7.0)
    _label(k, "LOSE?", (0, 0.56, 11.35), 2.1, "#ffffff", 0.8)
    _label(k, "FLY HOME", (0, 0.56, 8.75), 1.75, "#ff5964", 0.8)


def _score(k, a, b):
    _screen(k, 11, 6.0, 7.0)
    for name, z, col, nums in (("HER", 11.4, GOLD, a), ("RIVAL", 8.7, WHITE, b)):
        o = _label(k, name, (4.9, 0.56, z), 1.5, col, 0.8)
        o.data.align_x = "LEFT"
        for x, n in zip((-1.6, -4.0), nums):
            _label(k, n, (x, 0.56, z), 2.0, col, 0.8)


def score_53(k):
    _score(k, "65", "43")


def score_63(k):
    _score(k, "66", "43")


def sets_screen(k):                                          # numbers come as signs at x -3.3
    _screen(k, 11, 6.0, 7.0)
    for name, z, col in (("SETS WON", 11.4, GOLD), ("SETS LOST", 8.7, WHITE)):
        o = _label(k, name, (4.9, 0.56, z), 1.12, col, 0.8)
        o.data.align_x = "LEFT"


PROPS = {f.__name__: f for f in (exam_desk, court_bench, suitcase, flight_ticket, big_plane, entry_gate, gate_door, tick, earphones, ear_case, kit_bag, towel, rule_screen, score_53, score_63, sets_screen)}
