"""Made-up people of the true story "The Napkin" (examples/napkin). None of them is, or looks like, a real person; no badges.

    python tools/napkin_cast.py

  tiny_kid, tiny_day     the small boy: football shirt / everyday clothes (play him at size 0.66)
  ten_club, ten_sky      the same boy grown up: blue and red stripes / sky blue and white stripes, number 10
  sky_9, sky_11          two team mates in sky blue          final_yel, final_wht, final_red, final_navy   the other finalists
  kid_orange             one more orange player (with sid and gwen)          boss_nap    the club's boss (navy blazer, moustache)
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import football_cast as FC  # noqa: E402
import painted_cast as P  # noqa: E402

BROWN, SKIN = "#b9784a", "#F0C6A0"
SKY, WHITE, NAVY = "#6fc0f5", "#ffffff", "#14234f"
_kit = P.paint_top


def paint_top(part, x, y, z, n, S):
    """Football shirts with upright stripes: top["stripe"] = the second colour, top["ink"] = the colour of the number."""
    t = S["top"]
    if not t.get("stripe"):
        return _kit(part, x, y, z, n, S)
    keep, FC._number = FC._number, lambda *a, **k: None
    a = _kit(part, x, y, z, n, S)
    b = _kit(part, x, y, z, n, dict(S, top=dict(t, color=t["stripe"])))
    FC._number = keep
    w = 0.4 if part != "arm" else 0.34
    u = x if abs(n[2]) > 0.5 or abs(n[1]) > 0.5 else z
    m = np.floor((u + w / 2) / w) % 2 == 1
    a[m] = b[m]
    if part != "arm" and abs(n[2]) > 0.5:
        front = n[2] < -0.5
        FC._number(a, x, y, t["number"], P.rgb(t["ink"]), 1 if front else -1, cy=-0.08 if front else 0.0)
    return a


P.paint_top = paint_top


def player(name, role, skin, hair, number, color, trim, shorts, socks=None, stripe=None, ink=WHITE, tint=None, height=1.0, cut=0.1):
    FC.CAST[name] = dict(role=role, height=height, skin=skin, hair=hair, hat=None, **(dict(hair_tint=tint, fringe=0.36) if tint else {}),
                         top=dict(kind="kit", color=color, trim=trim, number=str(number), cut=cut, **(dict(stripe=stripe, ink=ink) if stripe else {})),
                         bottom=dict(kind="kit", color=shorts, shoes="#1b1f2a", socks=socks or color, trim=trim))


player("tiny_kid", "the small boy of The Napkin, in football clothes", SKIN, "remy", 7, "#2f62c9", WHITE, WHITE, tint=BROWN, cut=-0.3)
player("ten_club", "the small boy grown up: blue and red stripes, number 10", SKIN, "remy", 10, "#1e3fae", "#ffc928", "#1e3fae", stripe="#c01f3f", ink="#ffd83a", tint=BROWN)
player("ten_sky", "the small boy grown up: sky blue and white stripes, number 10", SKIN, "remy", 10, SKY, WHITE, "#1b2130", WHITE, stripe=WHITE, ink=NAVY, tint=BROWN)
player("sky_9", "a team mate in sky blue and white, number 9", "#EAB892", "jax", 9, SKY, WHITE, "#1b2130", WHITE, stripe=WHITE, ink=NAVY)
player("sky_11", "a team mate in sky blue and white, number 11", "#C68E62", "ben", 11, SKY, WHITE, "#1b2130", WHITE, stripe=WHITE, ink=NAVY)
player("final_yel", "a finalist in yellow", "#A0704B", "kai", 9, "#ffd21f", "#15803d", "#2563eb", WHITE)
player("final_wht", "a finalist in white", "#F5CDB0", "ben", 11, "#eef2f8", "#1b1f2a", "#1b1f2a", "#eef2f8", stripe="#eef2f8", ink="#1b1f2a")
player("final_red", "a finalist in red", "#EAB892", "theo", 7, "#dc2626", WHITE, "#1d4ed8", WHITE)
player("final_navy", "a finalist in navy blue", "#8A5A3C", "kai", 8, "#1d2f7a", WHITE, WHITE, "#dc2626")
player("kid_orange", "football player, orange team, number 3", "#EAB892", "theo", 3, FC.ORANGE, WHITE, FC.NAVY)
OTHERS = {
    "tiny_day": dict(role="the small boy of The Napkin, everyday clothes", height=1.0, skin=SKIN, hair="remy", hair_tint=BROWN, fringe=0.36, hat=None,
                     top=dict(kind="polo", color="#22b07d", trim=WHITE), bottom=dict(kind="slacks", color="#3b5b8f", shoes=WHITE, socks=WHITE)),
    "boss_nap": dict(role="the boss of the big club (navy blazer, moustache)", height=1.15, skin="#EAB892", hair="principal", hair_tint="#c9ced8", hat=None,
                     top=dict(kind="blazer", color="#1b2a5e", trim="#141f47", shirt=WHITE, tie="#ef2b3d"), bottom=dict(kind="slacks", color="#6b7280", shoes="#2b1a10", socks="#2b1a10")),
    "doc_coat": dict(role="a doctor in a long white coat", height=1.1, skin="#C68E62", hair="mom", hair_tint="#3a2418", hat=None,
                     top=dict(kind="blazer", color="#f4f7fb", trim="#c7d2e0", shirt="#8fd3e8", tie="#1e7fb5"), bottom=dict(kind="slacks", color="#33527a", shoes=WHITE, socks=WHITE)),
}

if __name__ == "__main__":
    todo = ["tiny_kid", "ten_club", "ten_sky", "sky_9", "sky_11", "final_yel", "final_wht", "final_red", "final_navy", "kid_orange"]
    for name in sys.argv[1:] or todo + list(OTHERS):
        if name in OTHERS:
            P.CAST[name] = OTHERS[name]
            P.build(name)
        else:
            FC.build(name)
        p = os.path.join(P.SPECS, name + ".json")
        d = dict(json.load(open(p)), made_by="tools/napkin_cast.py")
        json.dump(d, open(p, "w"), indent=2)
