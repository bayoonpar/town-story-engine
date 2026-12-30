"""Put the channel's handle on the ending screen of a finished video.

    python bounce/tools/end_handle.py <in.mp4> <out.mp4> --text "@my.page" --last 1.2 [--y 0.2] [--still look.jpg]

The badge pops in for the last <last> seconds. The sound is copied untouched. --still only saves one picture to look at.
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
ap.add_argument("--text", required=True)
ap.add_argument("--last", type=float, required=True, help="seconds before the end when the badge appears")
ap.add_argument("--y", type=float, default=0.2, help="middle of the badge, 0 = top, 1 = bottom")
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
size = int(W * 0.075)                                     # shrink a long name until it fits
while True:
    font = ImageFont.truetype(os.path.join(ROOT, "assets", "fonts", "Montserrat-900.ttf"), size)
    l, t, r, b = font.getbbox(a.text)
    if r - l <= W * 0.78 or size < 12:
        break
    size -= 1
px, py, line = int(size * 0.55), int(size * 0.42), max(2, int(size * 0.11))
w, h = r - l + 2 * px, b - t + 2 * py
im = Image.new("RGBA", (w * 2, h * 2))                    # drawn twice as big, then halved: smooth edges
ImageDraw.Draw(im).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), h * 0.6, fill="#facc15")
ImageDraw.Draw(im).rounded_rectangle((line * 2, line * 2, (w - line) * 2 - 1, (h - line) * 2 - 1), h * 0.6 - line * 2, fill="#14161c")
im = im.resize((w, h), Image.LANCZOS)
ImageDraw.Draw(im).text((px - l, py - t), a.text, font=font, fill="white")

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
        subprocess.run(base + ["-map", "0:a?", "-c:a", "copy", "-c:v", "libx264", "-crf", "17", "-preset", "medium",
                               "-movflags", "+faststart", a.out], check=True)
print("ok", a.out or a.still, "%dx%d badge from %.2f s" % (w, h, t0))
