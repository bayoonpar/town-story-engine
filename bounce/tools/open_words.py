"""Put the big words "In this town" on the first moment of a video that is already finished (older ones, made before the words were added by themselves).

    python bounce/tools/open_words.py <in.mp4> <out.mp4> --until 0.6 [--audio final_audio.wav]

Same look and place as in new videos (post.py, style "opening"). The sound is copied, or swapped for --audio.
"""
import argparse
import os
import subprocess
import sys
import tempfile

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import post

ap = argparse.ArgumentParser()
ap.add_argument("src")
ap.add_argument("out")
ap.add_argument("--until", type=float, required=True, help="second when the narrator has finished saying it")
ap.add_argument("--audio")
ap.add_argument("--crf", type=int, default=18)
a = ap.parse_args()
if os.path.abspath(a.out) == os.path.abspath(a.src):
    raise SystemExit("write to a new file, not over the original")
im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
items, _ = post._layout(im, "In this town", "opening")
post._render(im, items, post.STYLES["opening"]["color"])
with tempfile.TemporaryDirectory() as tmp:
    png = os.path.join(tmp, "o.png")
    im.save(png)
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", a.src, "-i", png] + (["-i", a.audio] if a.audio else [])
    snd = ["-map", "2:a", "-c:a", "aac", "-b:a", "192k"] if a.audio else ["-map", "0:a", "-c:a", "copy"]
    subprocess.run(cmd + ["-filter_complex", "[0:v][1:v]overlay=0:0:enable='lt(t,%.3f)',format=yuv420p[v]" % a.until, "-map", "[v]"] + snd +
                   ["-c:v", "libx264", "-crf", str(a.crf), "-preset", "medium", "-movflags", "+faststart", a.out], check=True)
print("ok", a.out, len(items), "line(s)")
