"""the town pool at night, lamps on (prop pool_water_night at z -0.3) (render/swim_kit.py)."""
import swim_kit


def build(rng, lk):
    swim_kit.pool(rng, night=True)
