"""Make a video open with the rule ("In this town, ...") when the voice was recorded with the shock line first. No word is re-made: the two
pieces of the recording change places, so everything after them keeps its exact time.

    python bounce/tools/rule_first.py bounce/clips/<name>      (once, after `make_video.py voice` and add_silence.py)

Also writes captions.json, so "in this town" stands on the screen as one caption from the very first picture.
"""
import json
import os
import sys
import wave

import numpy as np

clip = sys.argv[1]
p, tp = os.path.join(clip, "audio", "vo.wav"), os.path.join(clip, "timings.json")
tm = json.load(open(tp))
W, T = tm["words"], tm["times"]
low = [w.strip('".,!?').lower() for w in W]
a0 = next(i for i in range(len(W)) if low[i:i + 3] == ["in", "this", "town"])
if a0 == 0:
    sys.exit("already opens with the rule")
n = int(sys.argv[2])                    # how many words the rule has
a1 = a0 + n
assert W[a0 - 1].rstrip('"')[-1] in ".!?" and W[a1 - 1].rstrip('"')[-1] in ".!?", (W[a0 - 1], W[a1 - 1])
with wave.open(p) as w:
    pr, a = w.getparams(), np.frombuffer(w.readframes(w.getnframes()), np.int16)
sr = pr.framerate


def quiet(i):
    """The quietest 15 ms in the gap before word i."""
    c0, c1, hop = int((T[i - 1][1] - 0.03) * sr), int((T[i][0] + 0.03) * sr), int(sr * 0.0025)
    e = [(float(np.abs(a[j:j + hop * 6].astype(float)).mean()), -j) for j in range(c0, max(c0 + 1, c1 - hop * 6), hop)]
    return -min(e)[1] + hop * 3


c0, c1 = quiet(a0), quiet(a1)
c0 = max(c0, int((T[a0][0] - 0.06) * sr))           # the video opens on the voice, not on a rest
rule, hook = a[c0:c1].copy(), a[:c0].copy()
f = int(sr * 0.004)
for x in (rule, hook):
    x[:f] = (x[:f] * np.linspace(0, 1, f)).astype(np.int16)
    x[-f:] = (x[-f:] * np.linspace(1, 0, f)).astype(np.int16)
b = np.concatenate([rule, hook, a[c1:]])
assert len(b) == len(a)
d0, d1 = c0 / sr, (c1 - c0) / sr
tm["words"] = W[a0:a1] + W[:a0] + W[a1:]
tm["times"] = [[round(max(0, s - d0), 3), round(e - d0, 3)] for s, e in T[a0:a1]] + [[round(s + d1, 3), round(e + d1, 3)] for s, e in T[:a0]] + T[a1:]
with wave.open(p, "wb") as w:
    w.setparams(pr)
    w.writeframes(b.tobytes())
json.dump(tm, open(tp, "w"), indent=0)
open(os.path.join(clip, "script.txt"), "w").write(" ".join(tm["words"]))
json.dump(dict(words=["In this town"] + tm["words"][3:], times=[[0, tm["times"][2][1]]] + tm["times"][3:]), open(os.path.join(clip, "captions.json"), "w"), indent=0)
print("%s opens: %s | gaps %.2f %.2f" % (os.path.basename(clip), " ".join(tm["words"][:n + a0 + 1]), tm["times"][n][0] - tm["times"][n - 1][1], tm["times"][a1][0] - tm["times"][a1 - 1][1]))
