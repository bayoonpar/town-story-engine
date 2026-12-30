"""Put a new opening on a finished video, to test which one keeps people watching. Nothing is drawn again: the
opening is made of shots that are already in the video (its most surprising moments), with a new line of narration.

    python bounce/tools/cold_open.py <clip_dir> <name> --text "This monster just took my dad. And I'm a bird."
           --shots 8:32@0,15:1@6 [--sfx thud@0,bird@6]

--shots  <segment>:<first picture>@<word number>   cut to that picture when that word starts (words count from 0).
--sfx    <sound>@<word number>                     (names: bounce/tools/foley.py, audio_tools/mix.py, assets/sfx)

Needs the full-quality video first (make_video.py final). Writes <clip_dir>_<name>/out.mp4; the original is untouched.
Keep the text to about 2.5 seconds (11 words): the rule of the story has to come straight after it.
"""
import argparse
import glob
import json
import os
import shutil
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE, os.path.join(ROOT, "audio_tools"), ROOT]
import grade  # noqa: E402
import post  # noqa: E402

FPS, GAP = 24, 0.10
ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument("clip")
ap.add_argument("name")
ap.add_argument("--text", required=True)
ap.add_argument("--shots", required=True)
ap.add_argument("--sfx", default="")
ap.add_argument("--pace", type=float, default=4.4, help="words per second")
ap.add_argument("--intro-only", action="store_true", help="only make the opening (fast, to look at)")
a = ap.parse_args()

src = os.path.abspath(a.clip.rstrip("/\\"))
out = src + "_" + a.name
A, fdir = os.path.join(out, "audio"), os.path.join(out, "frames")
shutil.rmtree(fdir, ignore_errors=True)
os.makedirs(A, exist_ok=True)
os.makedirs(fdir)

# ---- 1. the new line, in the same voice
for f in glob.glob(os.path.join(A, "vo_raw.*")):
    os.remove(f)
script = os.path.join(out, "script.txt")
with open(script, "w", encoding="utf8") as f:
    f.write(a.text)
subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "make_voice.py"), out], check=True)
n = len(a.text.split())
subprocess.run([sys.executable, os.path.join(HERE, "vo_prep.py"), out, script, "%.2f" % (n / a.pace)], check=True)
with open(os.path.join(out, "timings.json"), encoding="utf8") as f:
    new = json.load(f)
nf = int(round((new["times"][-1][1] + GAP) * FPS))
shift = nf / FPS


def read(p):
    w = wave.open(p)
    assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, 48000), p
    b = w.readframes(w.getnframes())
    w.close()
    return b


vo = read(os.path.join(A, "vo.wav"))
want = int(round(shift * 48000)) * 2
vo = vo[:want].ljust(want, b"\0")

# ---- 2. the opening's pictures
start = [t[0] for t in new["times"]]
shots = []
for s in a.shots.split(","):
    pic, k = s.split("@")
    seg, first = pic.split(":")
    shots.append((int(seg), int(first), 0 if int(k) == 0 else int(round(start[int(k)] * FPS))))
pairs = []
for j, (seg, first, f0) in enumerate(shots):
    f1 = shots[j + 1][2] if j + 1 < len(shots) else nf
    pics = sorted(glob.glob(os.path.join(src, "segs", str(seg), "frames", "*.png")))[first - 1:]
    if len(pics) < f1 - f0:
        sys.exit("shot %d:%d has only %d pictures left, it needs %d" % (seg, first, len(pics), f1 - f0))
    pairs += [(p, os.path.join(fdir, "%04d.png" % (f0 + k + 1))) for k, p in enumerate(pics[: f1 - f0])]
grade.grade_files(pairs, "vivid")
caps = [[start[k], start[k + 1] if k + 1 < n else shift, w.strip('".,!?;:').lower(), "word"]
        for k, w in enumerate(new["words"])]
post.captions(fdir, dict(fps=FPS, captions=caps, effects=[]))
print("opening: %.2f s, %d pictures" % (shift, nf))

# ---- 3. join it to the finished video (its pictures already have their captions)
sfx = [[round(0.02 if int(k) == 0 else start[int(k)], 3), s, 0.8, None]
       for s, k in (e.split("@") for e in a.sfx.split(",") if e)]
total = shift
if not a.intro_only:
    with open(os.path.join(src, "timings.json"), encoding="utf8") as f:
        old = json.load(f)
    with open(os.path.join(src, "sfx.json"), encoding="utf8") as f:
        sfx += [[round(e[0] + shift, 3)] + e[1:] for e in json.load(f)]
    for p in sorted(glob.glob(os.path.join(src, "frames", "*.png"))):
        os.link(p, os.path.join(fdir, "%04d.png" % (nf + int(os.path.basename(p)[:-4]))))
    vo += read(os.path.join(src, "audio", "vo.wav"))
    total += old["duration"]
with open(os.path.join(out, "sfx.json"), "w") as f:
    json.dump(sfx, f)
with open(os.path.join(out, "amb.json"), "w") as f:
    json.dump([], f)
w = wave.open(os.path.join(A, "vo.wav"), "w")
w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
w.writeframes(vo)
w.close()
subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % total], cwd=out, check=True,
               env=dict(os.environ, MUSIC_DB="21"))
silent = os.path.join(out, "silent.mp4")
post.encode(fdir, silent, FPS)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(A, "final_audio.wav"), "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(out, "out.mp4")], check=True)
print("done ->", os.path.join(out, "out.mp4"))
