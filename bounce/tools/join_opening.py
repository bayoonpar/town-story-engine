"""Put an opening (its own small clip) in front of a story, so two openings can be tested on one video.

    python bounce/tools/join_opening.py <opening_dir> <story_dir> <out_dir> [--skip 2]

--skip N leaves out beat N of the story (0 = the first), for a line that the new opening says instead.

Both clips must be finished at the same size (make_video.py preview or final). Pictures, voice and sounds are joined, and
one music bed is mixed under the whole thing. Writes <out_dir>/out.mp4; the two clips are untouched.
"""
import argparse
import glob
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import wave

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [HERE]
import post  # noqa: E402

FPS, RATE = 24, 48000
ap = argparse.ArgumentParser()
ap.add_argument("dirs", nargs=3)
ap.add_argument("--skip", type=int, default=None)
args = ap.parse_args()
opening, story, out = (os.path.abspath(p) for p in args.dirs)
A, fdir = os.path.join(out, "audio"), os.path.join(out, "frames")
shutil.rmtree(fdir, ignore_errors=True)
os.makedirs(A, exist_ok=True)
os.makedirs(fdir)



def parts(clip, n):
    """The (first, end) picture numbers to keep of a clip with n pictures."""
    if clip != story or args.skip is None:
        return [(0, n)]
    spec = importlib.util.spec_from_file_location("story", os.path.join(clip, "story.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    f0, f1 = m.frames_of(*m.SEGMENTS[args.skip][1:3])
    return [(a, b) for a, b in ((0, f0), (f1, n)) if b > a]


def quiet(v, a):
    """The quietest spot around sample a, so a cut never lands in the middle of a word."""
    if a <= 0:
        return 0
    n = RATE // 100
    return min(range(max(0, a - 6 * n), a + 21 * n, n // 2), key=lambda x: float(np.abs(v[x:x + n]).max()) + 0.02 * abs(x - a))


vo, sfx, amb, count, hop = [], [], [], 0, RATE // FPS
for clip in (opening, story):
    pics = sorted(glob.glob(os.path.join(clip, "frames", "*.png")))
    if not pics:
        sys.exit("no pictures in %s: run make_video.py preview or final on it first" % clip)
    w = wave.open(os.path.join(clip, "audio", "vo.wav"))
    assert (w.getnchannels(), w.getsampwidth(), w.getframerate()) == (1, 2, RATE), clip
    voice = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    voice = np.pad(voice, (0, len(pics) * hop + RATE))
    w.close()
    with open(os.path.join(clip, "sfx.json"), encoding="utf8") as f:
        sounds = json.load(f)
    for (a, b) in parts(clip, len(pics)):
        for i in range(a, b):
            os.link(pics[i], os.path.join(fdir, "%04d.png" % (count + i - a + 1)))
        sfx += [[round(e[0] + (count - a) / FPS, 3)] + e[1:] for e in sounds if a / FPS <= e[0] < b / FPS]
        bit, q = voice[a * hop:b * hop].copy(), quiet(voice, a * hop)
        if q > a * hop:                                  # the end of a word that is left out: silent
            bit[:q - a * hop] = 0
        elif q < a * hop:                                # the word begins a little early: lay it over the breath before
            early = voice[q:a * hop]
            vo[-1][-len(early):] += early
        e = quiet(voice, b * hop) if b < len(pics) else b * hop
        if e < b * hop:
            bit[e - a * hop:] = 0
        vo.append(bit)
        count += b - a
for name, d in (("sfx.json", sfx), ("amb.json", amb)):
    with open(os.path.join(out, name), "w") as f:
        json.dump(d, f)
w = wave.open(os.path.join(A, "vo.wav"), "w")
w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
w.writeframes(np.clip(np.concatenate(vo), -32767, 32767).astype(np.int16).tobytes())
w.close()
# mix.py makes the voice higher; not if both clips were recorded higher already (football, 30 Dec 2026)
sys.path.insert(0, os.path.join(ROOT, "audio_tools"))
import pitch  # noqa: E402

high = [pitch.already(os.path.join(c, "audio")) for c in (opening, story)]
if any(high) and not all(high):
    sys.exit("one of the two voices is already higher and the other is not: record the older one again (make_video.py voice)")
subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "mix.py"), "%.3f" % (count / FPS)], cwd=out, check=True,
               env=dict(os.environ, MUSIC_DB="21", **({"VOICE_PITCH": "0"} if all(high) else {})))
silent = os.path.join(out, "silent.mp4")
post.encode(fdir, silent, FPS)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", os.path.join(A, "final_audio.wav"), "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-shortest", os.path.join(out, "out.mp4")], check=True)
print("done -> %s (%.1f s)" % (os.path.join(out, "out.mp4"), count / FPS))
