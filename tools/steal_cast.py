"""Characters of the basketball episode "Steal": two Zekes who differ only in their shoes, and the thief.

    python tools/steal_cast.py                 (re)build all of them

  zeke_new    the narrator: brand new shoes with a price tag       zeke_moon   the other one: shoes and socks covered in moon dust
  thief_zeke  the thief before the steal: nearly black, only the eyes shine
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import box_cast as BC  # noqa: E402
import hoops_cast as HC  # noqa: E402
import painted_cast as P  # noqa: E402

_leg = P.paint_leg
DUST = [np.array(P.rgb(c)) for c in ("#a9acbd", "#8b8ea2", "#d3d6e4")]


def paint_leg(x, y, z, n, S):
    out = _leg(x, y, z, n, S)
    if S["bottom"].get("dust"):
        top = -0.40 + 0.07 * np.sin(5 * x + 3 * z) + 0.05 * np.sin(11 * x - 7 * z)
        m = y < top
        blot = np.sin(9 * x + 4 * y) * np.sin(8 * y - 5 * z + 2 * x)
        c = np.where((blot > 0.35)[:, None], DUST[1], np.where((blot < -0.45)[:, None], DUST[2], DUST[0]))
        out[m] = (0.9 * c + 0.1 * out)[m]
    return out


P.paint_leg = paint_leg
Z = HC.MINE["zeke"]
NEW = {
    "zeke_new": dict(Z, role="Zeke in Steal (narrator): brand new shoes with a price tag", bottom=dict(Z["bottom"], shoes="#ff5a00", socks="#ffffff")),
    "zeke_moon": dict(Z, role="the other Zeke in Steal: shoes covered in moon dust", bottom=dict(Z["bottom"], dust=True)),
}


def tag():
    """A white price tag on a string at the right shoe."""
    return [BC.part("tag string", BC.tube(BC.smooth([(0.5, -0.66, -0.50), (0.62, -0.72, -0.66), (0.66, -0.62, -0.74)]), 0.035), "#1f2937", "Right Leg"),
            BC.part("price tag", P._blocks([((0.62, 0.40, 0.07), (0.60, -0.42, -0.78), 12)]), "#ffffff", "Right Leg"),
            BC.part("price stripe", P._blocks([((0.40, 0.09, 0.09), (0.60, -0.42, -0.79), 12)]), "#e11d2e", "Right Leg")]


if __name__ == "__main__":
    for name, spec in NEW.items():
        P.CAST[name] = spec
        P.build(name)
        p = os.path.join(P.SPECS, name + ".json")
        json.dump(dict(json.load(open(p, encoding="utf8")), made_by="tools/steal_cast.py"), open(p, "w"), indent=2)
    f = os.path.join(P.ROOT, "assets", "avatars_classic", "zeke_new", "avatar.json")
    d = json.load(open(f))
    d["accessories"] += tag()
    json.dump(d, open(f, "w"))
    BC.shadow("zeke", name="thief_zeke")
    p = os.path.join(P.SPECS, "thief_zeke.json")
    json.dump(dict(json.load(open(p, encoding="utf8")), role="the thief in Steal, before the steal: a living shadow", made_by="tools/steal_cast.py"), open(p, "w"), indent=2)
