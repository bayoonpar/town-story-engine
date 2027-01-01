"""Staging helpers for the true story of Abebe Bikila (examples/true3). Everything of true_stage2 is here too. Screen left = +x, the camera is at +y.
Sets and props: bounce/parts/rome.md; people: tools/rome_cast.py."""
import math

import true_stage2 as T2
from true_stage2 import *  # noqa: F401,F403
from true_stage2 import B as B_, H, SS, go, pose, put

STONE_ROAD, ARCH, STREET, PALACE, TRACK, WARD = "rome_road", "rome_arch", "rome_street", "emperor_palace", "tokyo_track", "doctor_office"
NIGHT, DUSK = "poolnight", "dusk"
H.CAST.update(guard2b="palace_guard", abebe="abebe", red="abebe_red", abebe64="abebe_64", guard="abebe_guard", ill="abebe_ill", guard2="palace_guard", rival="rome_rival", run1="rome_run1", run2="rome_run2",
              sol1="torch_soldier", sol2="torch_soldier", sol3="torch_soldier", sol4="torch_soldier", blond="fall_runner", doc="doc_coat", mia="mia", ben="ben")
PEOPLE = dict(guard2b=0.95, abebe=0.95, red=0.95, abebe64=0.95, guard=0.95, ill=0.95, guard2=0.95, rival=0.95, run1=0.95, run2=0.95, sol1=1.0, sol2=1.0, sol3=1.0, sol4=1.0, blond=0.95, doc=1.05, mia=0.85, ben=0.85)
H.SIZE.update(PEOPLE)
SS.SIZE.update(PEOPLE)
SALUTE = {"rarm.swing": 142, "rarm.raise": 40, "larm.swing": 0, "larm.raise": 4, "torso.pitch": -3}
LINE_UP = {"torso.pitch": 16, "lleg.swing": 26, "rleg.swing": -20, "larm.swing": -24, "rarm.swing": 40, "head.nod": -12}
WIN = {"arms.swing": [172, 172], "arms.raise": [-22, -22], "torso.pitch": -5}


def B(text, set_, look="day", **kw):
    if set_ == TRACK and look == "day":
        look = CLEAR                                              # no mist over the stadium
    b = B_(text, set_, look, **kw)
    if set_ == TRACK:
        b.prop("tokyo_sign", (0, -103.5, 24.0), name="sign_tokyo", scale=0.9)
    return b


def run(b, who, a, to, t0=0.0, t1=None, face="grin", step=0.17, lift=46, loud=0.45, yaw=0):
    """Runs toward us; whoever has bare feet makes soft steps, no dust on stone."""
    return go(b, who, a, to, t0, t1, step, lift, face, False, loud, yaw)


def torch(b, who, x, y, yaw=0, face="happy", t0=0.0):
    """A soldier who holds up a burning torch."""
    put(b, who, x, y, yaw, face)
    b.do(who, "hold", 0, item="rome_torch", arm="down")
    pose(b, who, t0, {"rarm.swing": 96, "rarm.raise": 4, "larm.swing": 0, "larm.raise": 5}, face)
    return b


def fire(b, every=0.9, g=0.25):
    t = 0.0
    while t < b.end:
        b.sfx("cloth", t, g)
        t += every
    return b
