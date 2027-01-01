"""Made-up people of the true story "The Flight Home" (examples/raducanu). None of them is, or looks like, a real person.

    python tools/flight_cast.py

  emma        the young player: red shirt, white skirt, white visor        emma_cut    the same with a scraped knee
  emma_band   the same with a white bandage round the knee                  emma_exam   the same in a school shirt and tie, no visor
  medal_ace   a champion wearing an Olympic gold medal (teal)               rival       the other finalist (navy and orange)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import painted_cast as P  # noqa: E402

RED, NAVY, WHITE = "#ef2b3d", "#1b2a5e", "#ffffff"


def _emma(role, hat=True, **kw):
    return dict(dict(role=role, height=1.0, skin="#EBB890", hair="nora", hair_tint="#4a2c1c", hat=dict(kind="visor", color=WHITE, brim=WHITE) if hat else None,
                     top=dict(kind="polo", color=RED, trim=WHITE), bottom=dict(kind="skirt", color=WHITE, shoes=WHITE, socks=WHITE)), **kw)


CAST = {
    "emma": _emma("the young player of The Flight Home (red shirt, white visor)"),
    "emma_cut": _emma("the young player with a scraped knee"),
    "emma_band": _emma("the young player with a bandaged knee"),
    "emma_exam": _emma("the young player at school: white shirt, navy tie", hat=False, top=dict(kind="blazer", color=NAVY, trim="#141f47", shirt=WHITE, tie="#ffc21a"),
                       bottom=dict(kind="slacks", color="#3a4258", shoes="#15171f", socks="#15171f")),
    "medal_ace": dict(role="a champion with an Olympic gold medal (teal)", height=1.03, skin="#F5CDB0", hair="mom", hair_tint="#d8a24a", hat=None,
                      top=dict(kind="polo", color="#12a594", trim=WHITE), bottom=dict(kind="skirt", color=WHITE, shoes=WHITE, socks=WHITE)),
    "rival": dict(role="the other finalist (navy and orange)", height=1.0, skin="#C68E62", hair="mia", hat=dict(kind="visor", color="#ff8a1f", brim="#ff8a1f"),
                  top=dict(kind="polo", color=NAVY, trim="#ff8a1f"), bottom=dict(kind="skirt", color=NAVY, shoes=WHITE, socks="#ff8a1f")),
}


def on(part, name, blocks, color):
    return dict(P._acc(name, P._blocks(blocks), color), part=part)


KNEE = {"emma_cut": [on("Left Leg", "scrape", [((0.62, 0.4, 0.05), (0, 0.1, -0.51), 8), ((0.34, 0.2, 0.05), (0.1, -0.16, -0.51), -12)], "#d3222f")],
        "emma_band": [on("Left Leg", "bandage", [((1.09, 0.56, 1.09), (0, 0.06, 0), 0)], "#ffffff"), on("Left Leg", "bandage line", [((1.11, 0.05, 1.11), (0, 0.14, 0), 6), ((1.11, 0.05, 1.11), (0, -0.04, 0), -6)], "#cfd6e2")],
        "medal_ace": [on("Torso", "ribbon", [((0.17, 1.15, 0.05), (0.27, 0.46, -0.52), -24), ((0.17, 1.15, 0.05), (-0.27, 0.46, -0.52), 24)], "#2f7df6"),
                      on("Torso", "medal", [((0.62, 0.62, 0.1), (0, -0.2, -0.56), 45), ((0.62, 0.62, 0.1), (0, -0.2, -0.56), 0)], "#ffc21a"), on("Torso", "medal shine", [((0.32, 0.32, 0.05), (0, -0.2, -0.63), 45)], "#ffe27a")]}


def build(name):
    P.CAST[name] = CAST[name]
    P.build(name)
    p = os.path.join(P.BUILT, name, "avatar.json")
    d = json.load(open(p))
    d["accessories"] += KNEE.get(name, [])
    json.dump(d, open(p, "w"))
    p = os.path.join(P.SPECS, name + ".json")
    d = dict(json.load(open(p)), made_by="tools/flight_cast.py")
    json.dump(d, open(p, "w"), indent=2)


if __name__ == "__main__":
    for n in sys.argv[1:] or CAST:
        build(n)
