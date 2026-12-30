"""One or two stills per shot, laid out on contact sheets: a look at every shot in a few minutes, before a real render.

    python bounce/tools/stills.py bounce/clips/<name> [--segs 0,3,5] [--per 2] [--res 270x480] [--jobs 3]
Writes <clip>/stills/<segment>/NNNN.png and <clip>/stills/sheet_N.jpg.
"""
import argparse
import importlib.util
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.dirname(HERE)
ap = argparse.ArgumentParser()
ap.add_argument("clip")
ap.add_argument("--segs")
ap.add_argument("--per", type=int, default=2)
ap.add_argument("--res", default="270x480")
ap.add_argument("--jobs", type=int, default=3)
a = ap.parse_args()
clip = os.path.abspath(a.clip)
spec = importlib.util.spec_from_file_location("story", os.path.join(clip, "story.py"))
story = importlib.util.module_from_spec(spec)
spec.loader.exec_module(story)
beats = json.load(open(os.path.join(clip, "plan.json")))["beats"]
segs = [int(x) for x in a.segs.split(",")] if a.segs else range(len(beats))


def one(i):
    _, t0, t1, _, _ = story.SEGMENTS[i]
    f0, f1 = story.frames_of(t0, t1)
    cuts = [s["at"] for s in beats[i].get("shots", [])]
    if not cuts or any(isinstance(c, str) for c in cuts):      # "w3" or automatic shots: ask the built scene where it cuts
        cuts = sorted({round(t, 4) for t, _c in story.build(i).cuts} | {0.0})
    cuts += [(f1 - f0) / story.FPS]
    fr = []
    for c, d in zip(cuts, cuts[1:]):
        for k in range(a.per):
            u = (k + 0.7) / a.per if a.per > 1 else 0.6
            fr.append(max(1, min(f1 - f0, int((c + (d - c) * min(u, 0.92)) * story.FPS) + 1)))
    out = os.path.join(clip, "stills", str(i))
    fd = os.path.join(out, "frames")
    os.makedirs(fd, exist_ok=True)
    for f in os.listdir(fd):
        os.remove(os.path.join(fd, f))
    r = subprocess.run([sys.executable, os.path.join(B, "run.py"), os.path.join(clip, "story.py"), "--fps", str(story.FPS), "--res", a.res,
                        "--sheet-only", "--quality", "preview", "--out", out],
                       env=dict(os.environ, SEG=str(i), TSE_STILLS=",".join(str(x) for x in fr)), capture_output=True, text=True)
    print("beat", i, "ok" if "done ->" in r.stdout else "FAILED\n" + (r.stdout + r.stderr)[-1500:], flush=True)
    return [(i, f, os.path.join(fd, "%04d.png" % f)) for f in fr]


with ThreadPoolExecutor(a.jobs) as ex:
    pics = [p for r in ex.map(one, segs) for p in r if os.path.exists(p[2])]
from PIL import Image, ImageDraw  # noqa: E402
w, h = (int(x) for x in a.res.split("x"))
cols, rows = 8, 3
for n in range(0, len(pics), cols * rows):
    part = pics[n:n + cols * rows]
    sh = Image.new("RGB", (cols * (w + 4), ((len(part) - 1) // cols + 1) * (h + 4)), "black")
    for k, (i, f, p) in enumerate(part):
        im = Image.open(p).convert("RGB")
        ImageDraw.Draw(im).text((5, 4), "beat %d  f%d" % (i, f), fill="white", stroke_width=2, stroke_fill="black")
        sh.paste(im, (k % cols * (w + 4), k // cols * (h + 4)))
    sh.save(os.path.join(clip, "stills", "sheet_%d.jpg" % (n // (cols * rows))), quality=88)
print(len(pics), "stills")
