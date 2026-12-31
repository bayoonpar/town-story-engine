"""Made-up people of the true story "The Shrinking Team" (examples/leicester). None of them is, or looks like, a real person.

    python tools/leicester_cast.py

  pia, bo        two more players of the purple team (numbers 5 and 3): with benny, danny and tansy they make five
  skate_last     a wobbly skater in a yellow helmet          skate_1 ... skate_4   the four fast ones
"""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import football_cast as FC  # noqa: E402
import painted_cast as P  # noqa: E402

ME = "tools/leicester_cast.py"


def helmet(color):
    """A round skating helmet with a white stripe."""
    dome = [P._ring(0.80, 0.86, 0.16, 0.03)] + [P._ring(0.82 * math.cos(q) ** 0.6, 0.88 * math.cos(q) ** 0.6, 0.18 + 0.68 * math.sin(q), 0.03) for q in np.linspace(0, 1.54, 10)]
    band = [P._ring(r, r * 1.07, y, 0.03) for r, y in ((0.80, 0.14), (0.86, 0.14), (0.86, 0.27), (0.80, 0.27), (0.80, 0.14))]
    return [P._acc("helmet", P._shell(dome), color), P._acc("helmet band", P._shell(band), "#ffffff")]


def blades():
    out = []
    for w in ("Left Leg", "Right Leg"):
        out.append(dict(P._acc("skate blade", P._blocks([((0.16, 0.24, 1.9), (0, -0.86, -0.05), 0), ((0.7, 0.1, 1.2), (0, -0.7, 0), 0)]), "#f1f5f9"), part=w))
    return out


def finish(name, extra=()):
    p = os.path.join(P.BUILT, name, "avatar.json")
    d = json.load(open(p))
    d["accessories"] += list(extra)
    json.dump(d, open(p, "w"))
    keep = {a["texture"] for a in d["accessories"] if a.get("texture")}
    for f in os.listdir(os.path.dirname(p)):                                      # pictures of hair nobody wears any more
        if f.startswith("acc_") and f not in keep:
            os.remove(os.path.join(os.path.dirname(p), f))
    p = os.path.join(P.SPECS, name + ".json")
    d = dict(json.load(open(p)), made_by=ME)
    json.dump(d, open(p, "w"), indent=2)


FC._player("pia", "football player, purple team, number 5 (true stories)", "#A0704B", "nora", 5)
FC._player("bo", "football player, purple team, number 3 (true stories)", "#EAB892", "dex", 3)
SK = (("skate_last", "a wobbly skater far behind (true stories)", "#F5CDB0", "ben", "#ffd21f", "#14b8a6"), ("skate_1", "a fast skater, red (true stories)", "#A0704B", "dex", "#ef4444", "#ef4444"),
      ("skate_2", "a fast skater, blue (true stories)", "#F5CDB0", "jax", "#2563eb", "#2563eb"), ("skate_3", "a fast skater, orange (true stories)", "#6B4430", "kai", "#ff7a1a", "#ff7a1a"),
      ("skate_4", "a fast skater, pink (true stories)", "#EAB892", "zoe", "#ff5fa8", "#ff5fa8"))

if __name__ == "__main__":
    for n in ("pia", "bo"):
        FC.build(n)
        finish(n)
    for n, role, skin, hair, hat, suit in SK:
        P.CAST[n] = dict(role=role, height=1.0, skin=skin, hair=hair, hat=None, top=dict(kind="polo", color=suit, trim="#ffffff", cut=-0.62),
                         bottom=dict(kind="slacks", color=suit, shoes="#1d2027", socks=suit))
        P.build(n)
        p = os.path.join(P.BUILT, n, "avatar.json")
        d = json.load(open(p))
        d["accessories"] = []                                                     # the hair is inside the helmet
        json.dump(d, open(p, "w"))
        finish(n, helmet(hat) + blades())
