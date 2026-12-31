"""Swimming poses and people: SET=swim_pool python bounce/run.py bounce/scenes/swimtest.py --fps 24 --sheet-only --out <tmp>  (one still per look)."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera"), os.path.join(B, "tools")]
import anim, shots as C, act as A  # noqa
from swim_poses import FLY, CRAWL, BACK, DOGGY, FLOAT_STAR  # noqa


def build():
    S = anim.Scene("swimtest", duration=8 / 24, set_name=os.environ.get("SET", "swim_pool"))
    S.props.append(dict(kind="lib", prop="pool_water", name="w", pos=(0, 0, -0.3), size=(28, 30, 0.1), path=[(0, 0, 0, 0, -0.3), (1, 0, 0, 0, -0.3)]))
    who = [("kai_swim", FLY[0]), ("kai_swim", FLY[1]), ("jax_swim", CRAWL[0]), ("milo_swim", DOGGY[0]), ("milo_swim", BACK[0]), ("milo_bare", FLOAT_STAR)]
    for i, (av, p) in enumerate(who):
        x = -10 + 4 * i
        a = S.actor("s%d" % i, avatar=av, x=x, y=-8, yaw=0)
        a.no_pit = True
        a.ch["root.z"].key(0, -1.6 if p is not FLOAT_STAR else -0.9)
        A.pose(a, -1, p, face="grin")
    for i, av in enumerate(("lifeguard", "guard_real", "gran_swim", "kai_baby", "jax_swim", "milo_swim")):
        S.actor("d%d" % i, avatar=av, x=-10 + 4 * i, y=0, yaw=0)
    S.duration = 8 / 24
    for i, k in enumerate(("s0", "s1", "s2", "s3", "s4", "s5")):
        a = next(q for q in S.actors if q.name == k)
        C.shot(S, i / 24, a, size="medium", height="high" if i > 3 else "chest", az=20, move="hold", world_az=True)
    C.shot(S, 6 / 24, [q for q in S.actors if q.name in ("d0", "d1", "d2")], size="medium", height="chest", az=0, move="hold")
    C.shot(S, 7 / 24, [q for q in S.actors if q.name in ("d3", "d4", "d5")], size="medium", height="chest", az=0, move="hold")
    return S
