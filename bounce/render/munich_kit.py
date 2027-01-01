"""Kit for the true story of Lasse Viren, Munich 1972 (examples/true4).  Sets (camera on +y, people near the origin) and props: bounce/parts/munich.md"""
import math

import football_kit as FK
import golf_kit as G
import rome_kit as R
import sets as S
import sets_school as K
from sets import Batch, mat

NAVY, GOLD, WHITE, INK, RED = R.NAVY, R.GOLD, R.WHITE, R.INK, R.RED
write, board = R._write, R._board


def track(rng, lk):
    """The running track of rome_kit, with the see-through tent roof of Munich behind the far stand."""
    R.track(rng, lk)
    k = __import__("proplib").Kit("mu_tents")
    for i, (x, h, r) in enumerate(((-88, 44, 34), (-44, 54, 36), (0, 47, 34), (44, 56, 36), (88, 45, 34))):
        k.cyl(r, h - 16, (x, -168, 16 + (h - 16) / 2), ("#cfe6f5", "#bcdcf0")[i % 2], r2=0.6, sides=8, bevel=0, rough=0.25)
        k.cyl(0.7, h + 8, (x, -168, (h + 8) / 2), "#e5e9f2", sides=10)


def _spruce(B, x, y, h):
    """A dark spruce with snow on every step."""
    B.box((x, y, h * 0.08), (1.1, 1.1, h * 0.16), mat("mu_trunk", "#6b4a30", 0.95))
    n = 6
    for i in range(n):
        w, z = h * 0.46 * (1 - i / n) + 0.5, h * (0.15 + 0.82 * i / n)
        B.box((x, y, z + h * 0.055), (w, w, h * 0.11), mat("mu_sp%d" % (i % 2), ("#1f6b4a", "#287a55")[i % 2], 0.95), 22 * i)
        B.box((x, y, z + h * 0.117), (w * 0.9, w * 0.9, h * 0.02), mat("mu_snow", "#f6fbff", 0.9), 22 * i)


def finland(rng, lk):
    """A snowy little police station in the woods of Finland: front wall at y -14, a cleared path in front."""
    snow = mat("mu_snow", "#f6fbff", 0.9)
    S.plane("mu_ground", -900, -900, 900, 900, 0.0, S._noise_mat("mu_gr", "#eef6ff", "#dfeaf8", scale=9.0, rough=0.95, bump=0.12))
    S.plane("mu_path", -4.2, -13, 4.2, 40, 0.03, S._noise_mat("mu_path", "#c9d3e0", "#b9c5d6", scale=22.0, rough=0.9, bump=0.1))
    B = Batch("mu_home")
    red, white, dk, gl = mat("mu_red", "#c0392b", 0.85), mat("mu_white", "#ffffff", 0.7), mat("mu_dark", "#3b2a22", 0.8), mat("mu_win", "#ffe7a0", 0.3, 0.7)
    B.box((0, -19, 4.5), (24, 10, 9), red)
    for i in range(12):
        B.box((-11 + 2 * i, -13.95, 4.5), (0.18, 0.12, 9), mat("mu_red2", "#a93226", 0.9))
    for x in (-12, 12):
        B.box((x, -13.9, 4.5), (0.9, 0.4, 9), white)
    for i in range(6):                                                                # the roof, thick with snow
        B.box((0, -19, 9.5 + 0.9 * i), (27 - 0.6 * i, 13 - 2.1 * i, 1.0), (snow, dk)[i == 0])
    B.box((0, -13.7, 3.4), (4.2, 0.5, 6.8), white)
    B.box((0, -13.5, 3.2), (3.4, 0.4, 6.2), mat("mu_door", "#24408f", 0.5))
    B.box((1.2, -13.2, 3.2), (0.3, 0.2, 0.5), mat("mu_gold", GOLD, 0.3))
    for x in (-7.6, 7.6):
        B.box((x, -13.8, 4.6), (4.2, 0.4, 4.0), white)
        for q in (-0.95, 0.95):
            for z in (3.7, 5.5):
                B.box((x + q, -13.6, z), (1.6, 0.2, 1.5), gl)
        B.box((x, -13.3, 2.4), (4.6, 1.0, 0.5), snow)
    B.box((0, -13.6, 8.1), (10.6, 0.5, 2.3), mat("mu_bd", GOLD, 0.4))
    B.box((0, -13.4, 8.1), (10.1, 0.4, 1.9), mat("mu_bd2", "#1b2d66", 0.5))
    for sx in (-1, 1):                                                                # snow banks along the path
        for i in range(12):
            B.box((sx * (5.6 + rng.uniform(-0.3, 0.3)), -12 + 3.2 * i, 0.4), (2.6, 3.6, rng.uniform(0.8, 1.5)), snow, rng.uniform(-15, 15))
    for (x, y, h) in ((-19, -14, 17), (19, -12, 15), (-25, -24, 24), (26, -25, 22), (-14, -34, 26), (15, -36, 28), (0, -42, 30), (-34, -36, 28), (35, -38, 27), (-31, -8, 18), (31, -6, 19), (-46, -26, 26), (46, -24, 25)):
        _spruce(B, x, y, h)
    for i in range(26):
        _spruce(B, -100 + 8 * i, -66 - 7 * (i % 3), 27 + 5 * ((i * 7) % 3))
    B.build()
    K.text("POLICE", (0, -13.15, 8.1), 1.7, WHITE, emit=0.9).name = "mu_police"
    k = __import__("proplib").Kit("mu_hills")
    for (x, y, a, b, h) in ((-130, -300, 120, 40, 34), (110, -320, 140, 40, 42), (0, -380, 160, 40, 34)):
        k.sphere(1.0, (x, y, -3), "#e4eefb", scale=(a, b, h), rough=1.0)


def city_road(rng, lk):
    """The marathon through the city: a wide road (x -8..8), barriers, people and tall buildings on both sides."""
    S.plane("mc_far", -900, -900, 900, 900, 0.0, mat("mc_pave", "#c9ccd6", 0.9))
    S.plane("mc_road", -8, -900, 8, 200, 0.03, S.asphalt_mat("mc_asphalt"))
    B = Batch("mc")
    for i in range(50):
        B.box((0, 20 - 9 * i, 0.05), (0.34, 4.2, 0.02), mat("mc_line", "#2f7bff", 0.6, 0.3))
    for sx in (-1, 1):
        B.box((sx * 8.3, -150, 0.25), (0.6, 400, 0.5), mat("mc_kerb", "#e8e9ef", 0.8))
        for i in range(34):
            B.box((sx * 9.4, 8 - 5.0 * i, 1.5), (0.25, 4.7, 2.2), mat("mc_bar%d" % (i % 2), ("#ffffff", RED)[i % 2], 0.6))
    cols = ("#e07a5f", "#7aa6c2", "#f2cc8f", "#9a8fbf", "#81b29a", "#d98b73", "#6f8fb5")
    gl = mat("mc_gl", "#bfe6ff", 0.2, 0.15)
    for sx in (-1, 1):
        for i in range(13):
            y, h, w = -14 - 17 * i, 26 + 9 * ((i * 5 + (sx > 0) * 3) % 5), 15.5
            x = sx * 30
            B.box((x, y, h / 2), (18, w, h), mat("mc_b%d" % ((i * 3 + (sx > 0)) % 7), cols[(i * 3 + (sx > 0)) % 7], 0.85))
            B.box((x, y, h + 0.5), (19, w + 1, 1.0), mat("mc_top", "#f5f1e6", 0.8))
            for f in range(int(h / 5)):
                for q in (-4.6, 0, 4.6):
                    B.box((x - sx * 9.05, y + q, 3.6 + 5 * f), (0.2, 2.6, 3.0), gl)
                    if i < 4:
                        B.box((x + 2 * q * 0.62, y + w / 2 + 0.05, 3.6 + 5 * f), (2.6, 0.2, 3.0), gl)
    B.build()
    F = Batch("mc_fans")
    for sx in (-1, 1):
        for r in range(3):
            for i in range(34):
                if rng.random() < 0.9:
                    FK._fan(F, sx * (11.2 + 2.3 * r) + rng.uniform(-0.2, 0.2), 4 - 2.8 * i + rng.uniform(-0.3, 0.3), 0.0, rng, scarf=0.0)
    F.build(shadows=False)
    T = Batch("mc_trees")
    G._trees(rng, lambda x, y: abs(x) < 50 or y > -60)
    T.build()


# ------------------------------------------------------------------ things

def _sign(k, body):
    """Origin = the middle, faces +y, 45 wide."""
    k.box((45, 0.5, 8.2), (0, -0.7, 0), GOLD, bevel=0.3)
    k.box((44, 0.7, 7.2), (0, -0.4, 0), NAVY, bevel=0.3)
    write(k, body, (0, 0.05, 0), 5.0, WHITE, 0.9)


def munich_sign(k):
    _sign(k, "MUNICH 1972")


def montreal_sign(k):
    _sign(k, "MONTREAL 1976")


def record_27(k):
    """27:38, the fastest 10,000 metres ever run (then)."""
    board(k, 12.6, 6.6, 9.2)
    write(k, "10,000 METRES", (0, 0.42, 11.1), 1.15, "#bfe3ff", 0.8)
    write(k, "27:38", (0, 0.42, 8.9), 3.2, "#ffe27a", 1.0)
    write(k, "WORLD RECORD", (0, 0.42, 6.9), 1.1, WHITE, 0.9)


def lasse_board(k):
    board(k, 12.6, 7.4, 9.4)
    write(k, "LASSE", (0, 0.42, 11.6), 2.1, "#ffe27a", 0.9)
    write(k, "VIREN", (0, 0.42, 9.4), 2.1, "#ffe27a", 0.9)
    write(k, "MUNICH 1972", (0, 0.42, 7.0), 1.35, WHITE, 0.9)


def jump_bar(k):
    """A high jump: the bar is 10 wide at z 6.2 along x, y 0; the soft mat lies behind it (y -1.2 to -9.2, 2.2 high)."""
    for sx in (-1, 1):
        k.cyl(0.16, 8.4, (sx * 5.2, 0, 4.2), WHITE, sides=14)
        k.box((1.4, 1.4, 0.25), (sx * 5.2, 0, 0.12), "#aab4c8", bevel=0.05)
    for i in range(10):
        k.box((1.02, 0.2, 0.2), (-4.6 + 1.02 * i, 0, 6.2), (RED, WHITE)[i % 2], bevel=0.03, emit=0.3)
    k.box((12, 8, 2.2), (0, -5.2, 1.1), "#1d6bff", bevel=0.4)
    k.box((12.05, 8.05, 0.5), (0, -5.2, 1.5), "#ffc21a", bevel=0.2)


PROPS = {f.__name__: f for f in (munich_sign, montreal_sign, record_27, lasse_board, jump_bar)}
