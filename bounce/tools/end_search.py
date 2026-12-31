"""Put a "search for us" bar on the ending screen of a finished video.

    python bounce/tools/end_search.py <in.mp4> <out.mp4> --last 1.2 [--text "in this town sport"] [--y 0.2] [--still look.jpg]

The bar (white, with a magnifying glass) pops in for the last <last> seconds. The sound is copied untouched. --still only saves one picture to look at.
"""
import argparse
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out", nargs="?")
ap.add_argument("--text", default="in this town sport")
ap.add_argument("--label", default="SEARCH", help="small word above the bar, or an empty string")
ap.add_argument("--last", type=float, required=True, help="seconds before the end when the badge appears")
ap.add_argument("--y", type=float, default=0.2, help="middle of the badge, 0 = top, 1 = bottom")
ap.add_argument("--crf", type=int, default=17, help="picture quality: 17 = as drawn, 18 = nearly the same and a smaller file (GitHub takes 100 MB at most)")
ap.add_argument("--still")
a = ap.parse_args()
if not a.out and not a.still:
    ap.error("give an output file or --still")


def probe(what, stream=True):
    r = subprocess.run(["ffprobe", "-v", "error"] + (["-select_streams", "v:0"] if stream else []) +
                       ["-show_entries", what, "-of", "csv=p=0"] + [a.src], check=True, capture_output=True, text=True)
    return r.stdout.strip().split(",")


W, H = (int(v) for v in probe("stream=width,height")[:2])
dur = float(probe("format=duration", False)[0])
size = int(W * 0.066)                                     # shrink a long name until it fits
while True:
    font = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "Montserrat-800.ttf"), size)
    l, t, r, b = font.getbbox(a.text)
    if r - l <= W * 0.66 or size < 12:
        break
    size -= 1
K = 3                                                     # drawn three times as big, then shrunk: smooth edges
px, py, line = int(size * 0.6), int(size * 0.5), max(2, int(size * 0.12))
glass = int(size * 0.95)
bw, bh = r - l + 2 * px + glass + px // 2, b - t + 2 * py
lab = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "Montserrat-900.ttf"), int(size * 0.72))
top = int(size * 1.05) if a.label else 0
w, h = bw, bh + top
im = Image.new("RGBA", (w * K, h * K))
d = ImageDraw.Draw(im)
d.rounded_rectangle((0, top * K, w * K - 1, h * K - 1), bh * K / 2, fill="#14161c")
d.rounded_rectangle((line * K, (top + line) * K, (w - line) * K - 1, (h - line) * K - 1), (bh / 2 - line) * K, fill="white")
gx, gy, gr, gw = px * K + glass * K * 0.36, (top + bh / 2) * K - glass * K * 0.08, glass * K * 0.32, int(glass * K * 0.13)
d.ellipse((gx - gr, gy - gr, gx + gr, gy + gr), outline="#2563eb", width=gw)
d.line((gx + gr * 0.7, gy + gr * 0.7, gx + gr * 1.65, gy + gr * 1.65), fill="#2563eb", width=int(gw * 1.3))
im = im.resize((w, h), Image.LANCZOS)
d = ImageDraw.Draw(im)
d.text((px + glass + px // 2 - l, top + py - t), a.text, font=font, fill="#14161c")
if a.label:
    d.text((w / 2, 0), a.label, font=lab, anchor="ma", fill="white", stroke_width=max(2, int(size * 0.1)), stroke_fill="#14161c")

with tempfile.TemporaryDirectory() as tmp:
    png = os.path.join(tmp, "badge.png")
    im.save(png)
    t0 = max(0.0, dur - a.last)
    # slides down into place in 0.15 s
    y = "%d-%d*(1-min(1,max(0,(t-%.3f)/0.15)))" % (H * a.y - h / 2, H * 0.03, t0)
    flt = "[0:v][1:v]overlay=x=%d:y='%s':enable='gte(t,%.3f)',format=yuv420p[v]" % ((W - w) // 2, y, t0)
    base = ["ffmpeg", "-v", "error", "-y", "-i", a.src, "-i", png, "-filter_complex", flt, "-map", "[v]"]
    if a.still:
        subprocess.run(base + ["-ss", "%.3f" % (dur - 0.3), "-frames:v", "1", "-q:v", "2", a.still], check=True)
    if a.out:
        if os.path.abspath(a.out) == os.path.abspath(a.src):
            raise SystemExit("write to a new file, not over the original")
        subprocess.run(base + ["-map", "0:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", str(a.crf), "-preset", "medium",
                               "-movflags", "+faststart", a.out], check=True)
print("ok", a.out or a.still, "%dx%d bar from %.2f s" % (w, h, t0))
