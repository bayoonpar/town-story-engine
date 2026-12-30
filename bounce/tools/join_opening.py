"""Put an opening (its own small clip) in front of a story, so two openings can be tested on one video.

    python bounce/tools/join_opening.py <opening_dir> <story_dir> <out_dir>

Both clips must be finished at the same size (make_video.py preview or final). Pictures, voice and sounds are joined, and
one music bed is mixed under the whole thing. Writes <out_dir>/out.mp4; the two clips are untouched.
"""
import glob
import json
import os
import shutil
import subprocess
import sys
import wave

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE]
import post  # noqa: E402

FPS, RATE = 24, 48000
opening, story, out = (os.path.abspath(p) for p in sys.argv[1:4])
A, fdir = os.path.join(out, "audio"), os.path.join(out, "frames")
shutil.rmtree(fdir, ignore_errors=True)
os.makedirs(A, exist_ok=True)
os.makedirs(fdir)

vo, sfx, amb, count = b"", [], [], 0
for clip in (opening, story):
    t0 = count / FPS
    pics = sorted(glob.glob(os.path.join(clip, "frames", "*.png")))
    if not pics:
        sys.exit("no pictures in %s: run make_video.py preview or final on it first" % clip)
    for i, p in enumerate(pics):
        os.link(p, os.path.join(fdir, "%04d.png" % (count + i + 1)))
    count += len(pics)
    w = wave.open(os.path.join(clip, "audio", "vo.wav"))
    assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, RATE), clip
    want = int(round(len(pics) / FPS * RATE)) * 2
    vo += w.readframes(w.getnframes())[:want].ljust(want, b"\0")
    w.close()
    for name, into in (("sfx.json", sfx), ("amb.json", amb)):
        with open(os.path.join(clip, name), encoding="utf8") as f:
            into += [[round(e[0] + t0, 3)] + e[1:] for e in json.load(f)] if name == "sfx.json" else []
for name, d in (("sfx.json", sfx), ("amb.json", amb)):
    with open(os.path.join(out, name), "w") as f:
        json.dump(d, f)
w = wave.open(os.path.join(A, "vo.wav"), "w")
w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
w.writeframes(vo)
w.close()
subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % (count / FPS)], cwd=out, check=True,
               env=dict(os.environ, MUSIC_DB="21"))
silent = os.path.join(out, "silent.mp4")
post.encode(fdir, silent, FPS)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(A, "final_audio.wav"), "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(out, "out.mp4")], check=True)
print("done -> %s (%.1f s)" % (os.path.join(out, "out.mp4"), count / FPS))
