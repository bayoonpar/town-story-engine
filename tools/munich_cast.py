"""The people of the true story of Lasse Viren (examples/true4). Made-up blocky people on purpose: nobody's real face, number or badge is copied.

    python tools/munich_cast.py

Lasse in running clothes is `fall_runner` (tools/rome_cast.py).
  lasse_police  the same runner as a policeman      munich_champ  the Olympic champion who falls over him
  munich_run1, munich_run2, munich_run3  other runners      flop_jumper  jumps backwards (next story)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rome_cast as R  # noqa: E402

P = R.P
WHITE, INK, GOLD, RED = R.WHITE, R.INK, R.GOLD, R.RED
NAVY = "#24408f"
CAST = {
    "lasse_police": R.uniform("the falling runner as a policeman in Finland", R.PALE, "ben", NAVY, "#c9d4f2", dict(kind="cap", color=NAVY, brim=INK), legs="#1b2d66"),
    "munich_champ": R.runner("an Olympic champion who falls over somebody", "#C68E62", "kai", RED, WHITE, WHITE, INK, WHITE),
    "munich_run1": R.runner("a runner in yellow", R.LIGHT, "jax", "#ffc21a", INK, INK, WHITE, WHITE),
    "munich_run2": R.runner("a runner in green", R.MID, "milo", "#12a150", WHITE, WHITE, INK, WHITE),
    "munich_run3": R.runner("a runner in purple", R.PALE, "remy", "#8b5cf6", WHITE, "#3b2a8a", WHITE, WHITE),
    "flop_jumper": R.runner("a high jumper who goes over backwards (next true story)", R.PALE, "remy", "#1e3a8a", WHITE, RED, WHITE, WHITE),
}

if __name__ == "__main__":
    P.paint_top, P.paint_leg, P.hat = R.paint_top, R.paint_leg, R.hat
    import football_cast as F
    F.CAST.clear()
    F.CAST.update(CAST)
    for name in sys.argv[1:] or CAST:
        F.build(name)
        p = os.path.join(P.SPECS, name + ".json")
        json.dump(dict(json.load(open(p)), made_by="tools/munich_cast.py"), open(p, "w"), indent=2)
