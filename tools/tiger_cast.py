"""People of the true story of Tiger Woods (examples/tiger1 to tiger4). Made-up blocky faces and plain clothes: nobody is a portrait of the
real person, and there are no logos or badges.

    python tools/tiger_cast.py                 (re)build all of them

  tw_kid      two years old: big red cap (play him at size 0.5)
  tw_red      the last day: red shirt, black trousers, black cap        tw_blue   other days: blue shirt, black cap
  tw_coat     red shirt under a plain green jacket, no cap              tw_home   everyday clothes: grey shirt, no cap
  bob_may     golfer, orange shirt      rocco_m   golfer, blue and white stripes, white cap      moli_f   golfer, yellow shirt, white cap
  tv_comic    the famous comedian in a TV studio of 1978 (brown suit, orange tie, silver hair)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ouimet_cast  # noqa: E402,F401  (its blazer has no crest on the chest)
import painted_cast as P  # noqa: E402

SKIN, BLACK, RED, WHITE = "#B9855A", "#23262e", "#e01f2d", "#ffffff"


_hat = P.hat


def hat(h):
    """The usual cap, worn a little higher with a shorter brim: the eyes stay in the light."""
    out = _hat(h)
    for a in out if h["kind"] == "cap" else []:
        a["verts"] = [[x, y + 0.14, z * (0.9 if "brim" in a["name"] and z < -0.7 else 1.0)] for x, y, z in a["verts"]]
    return out


P.hat = hat


def golfer(role, shirt, trim, slacks=BLACK, cap=BLACK, skin=SKIN, hair="kai", brim=None, kind="polo", height=1.0, shoes=WHITE, **kw):
    return dict(role=role, height=height, skin=skin, hair=hair, hat=dict(kind="cap", color=cap, brim=brim or cap) if cap else None,
                top=dict(kind=kind, color=shirt, trim=trim), bottom=dict(kind="slacks", color=slacks, shoes=shoes, socks=slacks), **kw)


CAST = {
    "tw_kid": dict(role="Tiger Woods at two (big red cap)", height=1.0, skin=SKIN, hair="kai", hat=dict(kind="cap", color=RED, brim=RED),
                   top=dict(kind="polo", color="#ffffff", trim=RED), bottom=dict(kind="shorts", color="#e3c48d", shoes=WHITE, socks=WHITE)),
    "tw_red": golfer("Tiger Woods on the last day (red shirt, black cap)", RED, "#8e0f1b"),
    "tw_blue": golfer("Tiger Woods on the other days (blue shirt, black cap)", "#3b82f6", "#1e40af"),
    "tw_coat": dict(role="Tiger Woods in a plain green jacket", height=1.0, skin=SKIN, hair="kai", hat=None,
                    top=dict(kind="blazer", color="#12804a", trim="#0b5c34", shirt=RED), bottom=dict(kind="slacks", color=BLACK, shoes=WHITE, socks=BLACK)),
    "tw_home": golfer("Tiger Woods in everyday clothes", "#9aa6b8", "#64748b", "#334155", cap=None),
    "bob_may": golfer("Bob May, golfer (orange shirt)", "#ff9a3c", WHITE, "#475569", WHITE, "#F0C6A0", "jax", hair_tint="#8a6a4a"),
    "rocco_m": golfer("Rocco Mediate, golfer (blue stripes)", "#2563eb", WHITE, "#e8dcc2", WHITE, "#EAB892", "principal:BuzzCut", kind="stripes"),
    "moli_f": golfer("Francesco Molinari, golfer (yellow shirt)", "#ffd23f", WHITE, "#1e3a8a", WHITE, "#EAB892", "principal:BuzzCut"),
    "tv_comic": dict(role="a famous comedian on a TV show of 1978", height=1.08, skin="#F0C6A0", hair="principal:BuzzCut", hair_tint="#b9bec9", hat=None,
                     top=dict(kind="blazer", color="#8a4f24", trim="#5f3416", shirt="#fff3d6", tie="#ff8a1f"), bottom=dict(kind="slacks", color="#6e3e1b", shoes="#2b1a10", socks="#2b1a10")),
}


def build(name):
    P.CAST[name] = CAST[name]
    P.build(name)
    p = os.path.join(P.SPECS, name + ".json")
    d = dict(json.load(open(p)), made_by="tools/tiger_cast.py")
    json.dump(d, open(p, "w"), indent=2)


if __name__ == "__main__":
    for n in sys.argv[1:] or CAST:
        build(n)
