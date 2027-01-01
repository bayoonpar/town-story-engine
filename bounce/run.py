"""Bounce engine runner: scene script -> baked JSON -> Blender frames -> captions -> MP4 + contact sheet.

    python bounce/run.py bounce/scenes/demo.py                    # 24 fps, 540x960 preview
    python bounce/run.py bounce/scenes/demo.py --fps 24 --res 1080x1920 --samples 32 --out bounce/out/demo_final
    python bounce/run.py bounce/scenes/walk.py --sheet-only        # bake + render, sheet of every frame, no mp4
    python bounce/run.py bounce/scenes/walk.py --curves            # also plot the channel curves (no Blender)

A scene script defines build() -> anim.Scene (see scenes/demo.py).
Outputs in --out (default bounce/out/<scene name>): bake.json, frames/0001.png..., sheet_NN.jpg, out.mp4,
curves.png.
"""
import argparse
import glob
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys


def _settings():
    """The project's settings.py (finds Blender on Windows, Mac and Linux)."""
    import importlib.util
    p = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "settings.py"))
    spec = importlib.util.spec_from_file_location("settings", p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(HERE, "core"))
sys.path.insert(0, os.path.join(HERE, "moves"))
sys.path.insert(0, os.path.join(HERE, "tools"))
import anim  # noqa: E402



def blender_exe():
    return _settings().blender_exe()


def load_scene(path):
    spec = importlib.util.spec_from_file_location("scene_mod", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.build()


def scene_key(bake, args, draw):
    """Changes when anything that shows in the pictures changes: the scene, the size, or the drawing code."""
    h = hashlib.sha1(("%s %s %s %s %s %s %s" % (args.res, args.samples, args.quality, args.look, args.blur, args.dof, draw)).encode())
    code = sorted(glob.glob(os.path.join(HERE, "render", "**", "*.py"), recursive=True))
    code += sorted(glob.glob(os.path.join(HERE, "parts", "*.json")))
    for p in [bake] + code + [os.path.join(HERE, "core", "propinfo.py"), os.path.join(HERE, "tools", "post.py")]:
        with open(p, "rb") as f:
            h.update(f.read())
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--res", default="540x960")
    ap.add_argument("--samples", type=int, default=12)
    ap.add_argument("--blur", type=float, default=0.0)  # reference: no motion blur
    ap.add_argument("--dof", type=float, default=0)
    ap.add_argument("--out", default=None)
    ap.add_argument("--frames", default=None, help="a-b (1-based) render only these")
    ap.add_argument("--curves", action="store_true", help="plot channel curves only, no render")
    ap.add_argument("--sheet-only", action="store_true")
    ap.add_argument("--quality", default=None, help="preview | final (renderer default: auto by resolution)")
    ap.add_argument("--draw", type=float, default=None,
                    help="draw at this part of the size, then enlarge (default 0.75 for a final without a graphics card, else 1)")
    ap.add_argument("--look", default=None, help="look preset override: day | night | interior")
    args = ap.parse_args()

    sc = load_scene(args.scene)
    out = args.out or os.path.join(HERE, "out", sc.name)
    os.makedirs(out, exist_ok=True)
    data = sc.bake(args.fps)
    bake = os.path.join(out, "bake.json")
    anim.save(data, bake)
    if args.curves or args.quality != "final":
        import plot_curves
        plot_curves.plot(sc, os.path.join(out, "curves.png"), fps=30)
    print("baked", len(data["frames"]), "frames ->", bake)
    if args.curves:
        return

    fdir, keyf = os.path.join(out, "frames"), os.path.join(out, "key.txt")
    env = dict(os.environ)
    if "TSE_ENGINE" not in env and sys.platform.startswith("linux") and not glob.glob("/dev/dri/render*") \
            and not os.path.exists("/dev/nvidia0"):
        env["TSE_ENGINE"] = "cycles"            # no graphics card: see cpu_mode() in render/blender_render.py
    W, H = (int(v) for v in args.res.split("x"))
    draw = args.draw or float(env.get("TSE_DRAW", 0.75 if env.get("TSE_ENGINE") == "cycles" and args.quality == "final" else 1))
    dw, dh = (int(round(v * draw / 2)) * 2 for v in (W, H))
    key = scene_key(bake, args, draw)
    whole = args.sheet_only and args.quality == "final" and not args.frames and not env.get("TSE_STILLS")
    if whole and not env.get("TSE_REDO") and os.path.exists(keyf) and open(keyf).read() == key \
            and len(glob.glob(os.path.join(fdir, "*.png"))) == len(data["frames"]):
        print("done -> (nothing changed: kept the finished pictures)", out)
        return
    if os.path.exists(keyf):
        os.remove(keyf)
    if os.path.isdir(fdir) and not args.frames:
        for f in glob.glob(os.path.join(fdir, "*.png")):
            os.remove(f)
    cmd = [blender_exe(), "-b", "--python", os.path.join(HERE, "render", "blender_render.py"), "--", bake, fdir,
           "--res", "%dx%d" % (dw, dh), "--samples", str(args.samples), "--blur", str(args.blur), "--dof", str(args.dof)]
    if args.frames:
        cmd += ["--frames", args.frames]
    if args.quality:
        cmd += ["--quality", args.quality]
    if args.look:
        cmd += ["--look", args.look]
    r = subprocess.run(cmd, capture_output=True, text=True, env=env)
    if "RENDERED" not in r.stdout:
        print(r.stdout[-4000:])
        print(r.stderr[-4000:])
        sys.exit("render failed")
    import post
    if (dw, dh) != (W, H):
        post.enlarge(fdir, W, H)
    post.captions(fdir, data)
    if args.quality != "final" or not args.sheet_only:       # finals are looked at on the clip's own sheets
        post.sheet(fdir, out, data["fps"])
    if whole:
        with open(keyf, "w") as f:
            f.write(key)
    if not args.sheet_only:
        post.encode(fdir, os.path.join(out, "out.mp4"), data["fps"])
    print("done ->", out)


if __name__ == "__main__":
    main()
