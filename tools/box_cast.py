"""Characters of the boxing series "Out Cold": boxing gloves, the shoelace that never stays tied, the champion's belt, and the shadows.

    python tools/box_cast.py                 (re)build all of them

  milo_lace   Milo with the yellow shoelace trailing from his right foot      milo_box    the same with red boxing gloves
  jax_box     Jax with golden gloves and the champion's belt                  *_shadow    somebody's living shadow: nearly black, only the eyes shine
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gold_cast as GC  # noqa: E402
import painted_cast as P  # noqa: E402

RED, GOLD, LACE = "#ff1f2e", "#ffc21a", "#ffe600"


def part(name, mesh, color, where):
    return dict(P._acc(name, mesh, color), part=where)


def puff(c, r, e=0.55, n=20, m=11):
    """A rounded box (superellipsoid) with half sizes r round c."""
    p = lambda v: math.copysign(abs(v) ** e, v)  # noqa: E731
    return P._shell([[(c[0] + r[0] * p(math.cos(q)) * p(math.cos(a)), c[1] + r[1] * p(math.sin(q)), c[2] + r[2] * p(math.cos(q)) * p(math.sin(a)))
                      for a in (2 * math.pi * j / n for j in range(n))] for q in np.linspace(-math.pi / 2, math.pi / 2, m)])


def tube(pts, r=0.075, n=8):
    """A lace: a round string through the points (it lies in the x-z plane, y up)."""
    pts = np.array(pts, float)
    rows = []
    for i, p in enumerate(pts):
        d = pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]
        d /= np.linalg.norm(d) + 1e-9
        u = np.cross(d, [0.13, 1, 0.07])
        u /= np.linalg.norm(u) + 1e-9
        v = np.cross(u, d)
        rows.append([tuple(p + r * (math.cos(a) * u + math.sin(a) * v)) for a in (2 * math.pi * j / n for j in range(n))])
    return P._shell(rows)


def gloves(color, cuff="#ffffff"):
    out = []
    for w, s in (("Left Arm", 1), ("Right Arm", -1)):
        out += [part("glove", puff((0, -0.98, -0.04), (0.74, 0.60, 0.74)), color, w),
                part("glove thumb", puff((s * 0.55, -0.80, -0.42), (0.26, 0.36, 0.26), 0.8), color, w),
                part("glove cuff", puff((0, -0.36, 0), (0.62, 0.17, 0.62), 0.4), cuff, w)]
    return out


def smooth(pts, k=6):
    """Catmull-Rom through the points."""
    q = [np.array(p, float) for p in pts]
    q = [2 * q[0] - q[1]] + q + [2 * q[-1] - q[-2]]
    out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for i in range(k):
            u = i / k
            out.append(0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - 3 * c + d - a) * u ** 3))
    return out + [q[-2]]


def laces():
    y = -0.91
    a = [(-0.12, -0.42, -0.56), (-0.2, -0.62, -0.72), (-0.35, y, -0.95), (-0.7, y, -1.3), (-0.55, y, -1.75), (-1.0, y, -2.05), (-1.5, y, -1.9)]
    b = [(0.12, -0.42, -0.56), (0.2, -0.62, -0.74), (0.3, y, -1.05), (0.75, y, -1.25), (0.7, y, -1.8), (0.25, y, -2.2), (0.6, y, -2.6)]
    out = [part("lace", tube(smooth(q), 0.07), LACE, "Right Leg") for q in (a, b)]
    for i in range(3):
        out.append(part("lace row", P._blocks([((0.62, 0.08, 0.1), (0, -0.30 - 0.17 * i, -0.52), 14 if i % 2 else -14)]), LACE, "Right Leg"))
    return out


def belt():
    return [part("belt", P._blocks([((2.14, 0.34, 1.14), (0, -0.80, 0), 0)]), "#7a1020", "Torso"),
            part("belt plate", puff((0, -0.76, -0.60), (0.62, 0.42, 0.10), 0.7), GOLD, "Torso"),
            part("belt gem", puff((0, -0.76, -0.71), (0.2, 0.2, 0.06), 0.9), RED, "Torso")] + [
            part("belt side", puff((s * 0.8, -0.79, -0.58), (0.17, 0.24, 0.06), 0.7), GOLD, "Torso") for s in (-1, 1)]


def save(b, d, name, role, src):
    json.dump(d, open(os.path.join(b, "avatar.json"), "w"))
    s = json.load(open(os.path.join(P.SPECS, src + ".json"), encoding="utf8"))
    json.dump(dict(s, name=name, role=role, painted=True, made_by="tools/box_cast.py"), open(os.path.join(P.SPECS, name + ".json"), "w"), indent=2)
    print("built", name)


def fringe(d):
    """Cuts Milo's curls away in front of his eyes: his face must always be visible."""
    for a in d["accessories"]:
        V = np.array(a["verts"])
        c = V[np.array(a["faces"])].mean(1)
        cut = (c[:, 2] < -0.30) & (np.abs(c[:, 0]) < 0.66) & (c[:, 1] < 0.44)
        a["faces"] = [f for f, q in zip(a["faces"], cut) if not q]


def dress(src, name, role, extra):
    b, d = GC.copy(src, name)
    if src == "milo":
        fringe(d)
    d["accessories"] = [a for a in d["accessories"]] + extra
    save(b, d, name, role, src)


def dark(path):
    im = np.asarray(Image.open(path).convert("RGBA")).astype(float) / 255
    lum = (im[..., :3] @ np.array([0.3, 0.59, 0.11]))[..., None]
    im[..., :3] = np.array(P.rgb("#17112b")) * (1 - lum) + np.array(P.rgb("#32275a")) * lum
    Image.fromarray((im * 255).round().astype("uint8")).save(path)


def shadow(src, keep=("belt",), name=None):
    name = name or src.replace("_box", "") + "_shadow"
    b, d = GC.copy(src, name)
    dark(os.path.join(b, "body.png"))
    stay = lambda a: any(k in a["name"] for k in keep)  # noqa: E731
    for f in {a["texture"] for a in d["accessories"] if a["texture"] and not stay(a)}:
        dark(os.path.join(b, f))
    for a in d["accessories"]:
        if not stay(a):
            a["tint"] = [1.0, 1.0, 1.0] if a["texture"] else [float(v) for v in P.rgb("#463a75" if "glove" in a["name"] else "#6b5aa8" if "lace" in a["name"] else "#241b42")]
    d["parts"]["Head"]["color"] = [float(v) for v in P.rgb("#2a2049")]
    save(b, d, name, "%s's living shadow (boxing series)" % src.split("_")[0], src)


if __name__ == "__main__":
    dress("milo", "milo_lace", "narrator of the boxing series: his shoelace never stays tied", laces())
    dress("milo", "milo_box", "Milo with boxing gloves", laces() + gloves(RED))
    dress("jax", "jax_box", "Jax, the champion who never falls", gloves(GOLD, "#111827") + belt())
    shadow("milo_box")
    shadow("jax_box")
    shadow("mayor", keep=("MeshPart",))                                       # the shadow wears the real hat
    for n in ("mom", "grandma", "teacher", "fogg", "mia", "kai", "lunchlady"):
        shadow(n)
    b, d = GC.copy("mayor", "mayor_nohat")
    d["accessories"] = []
    save(b, d, "mayor_nohat", "the Mayor without his hat", "mayor")
