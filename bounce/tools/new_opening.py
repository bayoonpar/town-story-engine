"""Give a finished video a new first line, without touching anything after it.

    python bounce/tools/new_opening.py <clip_dir> <how many old words to replace> "The new first words."

The narrator says the new words, and they are joined in front of the old narration (the join moves the rest by a whole number of
pictures, so every later scene keeps its drawn pictures). Writes audio/vo.wav, timings.json and script.txt; the old ones are kept as
audio/vo_before.wav, timings_before.json. Run it again as often as you like: it always starts from the kept ones.
Then: change the first beats in make_plan.py, run it, `check`, and
    python bounce/tools/story_render.py <clip_dir> --res 1080x1920 --samples 24 --quality final --segs 0,1,2 --only-draw
    python make_video.py post <name>
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import wave

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
clip, old_n, text = sys.argv[1], int(sys.argv[2]), " ".join(sys.argv[3].split())
SR, FPS = 48000, 24
A = os.path.join(clip, "audio")
vo, keep = os.path.join(A, "vo.wav"), os.path.join(A, "vo_before.wav")
tj, tkeep = os.path.join(clip, "timings.json"), os.path.join(clip, "timings_before.json")
if not os.path.exists(keep):
    shutil.copy(vo, keep)
    shutil.copy(tj, tkeep)


def read(p):
    f = wave.open(p)
    assert f.getframerate() == SR and f.getnchannels() == 1
    return np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768


tmp = tempfile.mkdtemp()
os.makedirs(os.path.join(tmp, "audio"))
sp = os.path.join(tmp, "script.txt")
open(sp, "w").write(text)
subprocess.run([sys.executable, os.path.join(ROOT, "audio_tools", "make_voice.py"), tmp], check=True, stdout=subprocess.DEVNULL)
prep = lambda sec: subprocess.run([sys.executable, os.path.join(ROOT, "bounce", "tools", "vo_prep.py"), tmp, sp, "%.3f" % sec], check=True, capture_output=True)
prep(999)                                                 # natural speed first, then the pace of the other openings
prep(json.load(open(os.path.join(tmp, "timings.json")))["duration"] / 1.05)
new, nt = read(os.path.join(tmp, "audio", "vo.wav")), json.load(open(os.path.join(tmp, "timings.json")))
old, ot = read(keep), json.load(open(tkeep))
shutil.rmtree(tmp)

t = ot["times"][old_n][0]                                 # the quietest moment just before the first word that stays
win = int(0.02 * SR)
at = lambda s: float(np.sqrt(np.mean(old[int(s * SR):int(s * SR) + win] ** 2)))
cut = min((t - 0.2 + 0.005 * k for k in range(41)), key=lambda s: at(s) + 0.002 * abs(s - t))
loud = lambda x: np.sqrt(np.mean(x[np.abs(x) > 0.01] ** 2))
new = new * loud(old) / loud(new)
last = nt["times"][-1][1]
end = int(min(len(new), (last + 0.25) * SR))
q = np.flatnonzero(np.abs(new[:end]) > 0.006)[-1] / SR     # where the voice really stops
shift = np.ceil((q + 0.09 + (0 if at(cut) < 0.01 else 0.03) - cut) * FPS) / FPS      # a whole number of pictures
n = int(round((cut + shift) * SR))
head = np.zeros(n, np.float32)
m = min(n, int((q + 0.05) * SR), len(new))
head[:m] = new[:m]
f = int(0.012 * SR)
head[m - f:m] *= np.linspace(1, 0, f)
tail = old[int(round(cut * SR)):].copy()
f = int(0.006 * SR)
tail[:f] *= np.linspace(0, 1, f)
out = np.concatenate([head, tail])
w = wave.open(vo, "w")
w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
words = nt["words"] + ot["words"][old_n:]
times = nt["times"] + [[round(a + shift, 5), round(b + shift, 5)] for a, b in ot["times"][old_n:]]
json.dump(dict(words=words, times=times, duration=round(ot["duration"] + shift, 5)), open(tj, "w"), indent=0)
open(os.path.join(clip, "script.txt"), "w").write(" ".join(words))
print("%s: cut %.3f (level %.4f), rest moves %+d pictures, %.2f s, opening: %s" % (
    os.path.basename(clip.rstrip("/")), cut, at(cut), round(shift * FPS), len(out) / SR,
    " ".join("%s@%.2f" % (a, b[0]) for a, b in zip(words[:old_n + 6], times))))
