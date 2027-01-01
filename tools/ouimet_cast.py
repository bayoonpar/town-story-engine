"""People of the true sports stories (golf, 1913). Made-up blocky faces in old-time golf clothes: nobody is a portrait of the real person.

    python tools/ouimet_cast.py                (re)build all of them

harry, ted     the two champions (play them as giants: size 3.4)
francis        the young amateur            eddie   the ten-year-old caddie (play him at size 0.5)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import football_cast  # noqa: E402,F401  (its hat painter also knows the bowler)
import painted_cast as P  # noqa: E402

CAST = {
    "harry": dict(role="Harry, a champion golfer of 1913 (giant)", height=1.0, skin="#F5CDB0", hair="principal", hat=dict(kind="flat", color="#a9743f", brim="#7d5228"),
                  top=dict(kind="blazer", color="#b9834c", trim="#8a5a30", shirt="#ffffff", tie="#c4122f"), bottom=dict(kind="slacks", color="#8a5a30", shoes="#3a2416", socks="#3a2416")),
    "ted": dict(role="Ted, a champion golfer of 1913 (giant, bowler hat)", height=1.0, skin="#EAB892", hair="fogg:mustache", hat=dict(kind="bowler", color="#2a3350", brim="#ffc21a"),
                top=dict(kind="blazer", color="#33477c", trim="#22315c", shirt="#ffffff", tie="#ffd23f"), bottom=dict(kind="slacks", color="#2a3350", shoes="#15171f", socks="#15171f")),
    "francis": dict(role="Francis, the young amateur of 1913", height=1.0, skin="#F5CDB0", hair="jax", fringe=0.36, hair_tint="#5a3520", hat=None,
                    top=dict(kind="argyle", color="#1f9d55", trim="#ffe14d", shirt="#ffffff"), bottom=dict(kind="slacks", color="#efe2c6", shoes="#7a4a2c", socks="#7a4a2c")),
    "eddie": dict(role="Eddie, the ten-year-old caddie of 1913 (big red cap)", height=1.0, skin="#F5CDB0", hair="jax", fringe=0.34, hair_tint="#c9702f",
                  hat=dict(kind="flat", color="#ef2f3c", brim="#b3121f"), top=dict(kind="polo", color="#ffffff", trim="#2f7df6", cut=-0.32),
                  bottom=dict(kind="shorts", color="#2f7df6", shoes="#5b3419", socks="#ffffff", cut=-0.34)),
}


_top = P.paint_top


def paint_top(part, x, y, z, n, S):
    """The usual clothes, but a plain blazer: no crest on the chest (these videos show no badges)."""
    out = _top(part, x, y, z, n, S)
    if part != "arm" and S["top"]["kind"] == "blazer" and n[2] < -0.5:
        out[(abs(x - 0.6) < 0.16) & (abs(y - 0.42) < 0.19)] = P.rgb(S["top"]["color"])
    return out


P.paint_top = paint_top


def build(name):
    P.CAST[name] = CAST[name]
    P.build(name)
    p = os.path.join(P.SPECS, name + ".json")
    d = json.load(open(p))
    d["made_by"] = "tools/ouimet_cast.py"
    json.dump(d, open(p, "w"), indent=2)


if __name__ == "__main__":
    for n in sys.argv[1:] or CAST:
        build(n)
