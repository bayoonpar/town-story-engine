"""Swimming strokes as poses for a person who lies in the water (used by swim_staging.py and scenes/swimtest.py).
torso.pitch 80 = lying on the tummy, -84 = on the back. Each stroke is a list of poses to cycle through."""


def _p(pitch, nod, la, ra, ll=0, rl=0, lraise=0, rraise=0, legs=6, roll=0):
    return {"torso.pitch": pitch, "head.nod": nod, "larm.swing": la, "rarm.swing": ra, "larm.raise": lraise, "rarm.raise": rraise,
            "lleg.swing": ll, "rleg.swing": rl, "legs.raise": [legs, legs], "torso.roll": roll}


FLY = [_p(74, -62, 178, 178, 14, 14, -8, -8, 3), _p(52, -58, 90, 90, -18, -18, 86, 86, 3), _p(66, -60, 20, 20, 16, 16, 30, 30, 3)]        # butterfly: both arms together
CRAWL = [_p(76, -58, 178, 20, 18, -18, 0, 10, 4, 14), _p(76, -58, 20, 178, -18, 18, 10, 0, 4, -14)]
DOGGY = [_p(58, -54, 128, 70, 34, -20, -6, -6, 8), _p(58, -54, 70, 128, -20, 34, -6, -6, 8)]
BACK = [_p(-80, 30, 178, 12, 14, -14, 0, 8, 4, 8), _p(-80, 30, 12, 178, -14, 14, 8, 0, 4, -8)]
BACK_UP = [_p(-52, 30, 178, 12, 34, 6, 0, 8, 4, 8), _p(-52, 30, 12, 178, 6, 34, 8, 0, 4, -8)]                                         # half sitting: the face stays easy to see
KICK = [_p(76, -62, 172, 172, 22, -22, -14, -14, 5), _p(76, -62, 172, 172, -22, 22, -14, -14, 5)]                                          # arms on a float
FROG = [_p(70, -60, 120, 120, 40, 40, 60, 60, 44), _p(74, -60, 176, 176, -6, -6, 0, 0, 6)]
FLOAT_STAR = {"torso.pitch": -84, "head.nod": 16, "arms.swing": [0, 0], "arms.raise": [78, 78], "legs.raise": [26, 26], "legs.swing": [0, 0]}
SINK = [{"torso.pitch": -24, "arms.swing": [150, 130], "arms.raise": [20, 34], "legs.swing": [30, -10], "legs.raise": [10, 16], "head.nod": -10},
        {"torso.pitch": -18, "arms.swing": [128, 152], "arms.raise": [34, 20], "legs.swing": [-6, 26], "legs.raise": [16, 10], "head.nod": -16}]
