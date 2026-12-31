"""the tennis court on the very first day: a meadow, no stand (render/tennis_kit.py)."""
import tennis_kit


def build(rng, lk):
    tennis_kit.court(rng, stand=False)
