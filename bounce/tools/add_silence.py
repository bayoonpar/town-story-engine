"""Give a voice room to breathe: a short rest after every sentence, and a still moment after the last word (the twist lands, the search bar shows).

    python bounce/tools/add_silence.py bounce/clips/<name> 64 [tail=1.8]      (once, straight after `make_video.py voice`)

64 = how long the whole video should be. The rests are put where the voice is quietest between two sentences; no word is stretched.
"""
import json
import os
import sys
import wave

import numpy as np

clip, want, tail = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else 1.8
p, tp = os.path.join(clip, "audio", "vo.wav"), os.path.join(clip, "timings.json")
tm = json.load(open(tp))
if tm.get("tail"):
    sys.exit("already done (tail %.1f s): make the voice again first" % tm["tail"])
with wave.open(p) as w:
    pr, a = w.getparams(), np.frombuffer(w.readframes(w.getnframes()), np.int16)
sr, W, T = pr.framerate, tm["words"], tm["times"]
ends = [i for i in range(len(W) - 1) if W[i].rstrip('"')[-1] in ".!?"]
rest = min(0.32, max(0.0, (want - tail - tm["duration"]) / len(ends)))
out, last, shift, new = [], 0, 0.0, [list(t) for t in T]
hop = int(sr * 0.005)
for k, i in enumerate(ends):
    c0, c1 = int((T[i][1] - 0.07) * sr), int((T[i + 1][0] + 0.07) * sr)
    e = [float(np.abs(a[j:j + hop * 3].astype(float)).mean()) for j in range(c0, max(c0 + hop, c1 - hop * 3), hop)]
    cut = c0 + hop * (int(np.argmin(e)) + 1)
    out += [a[last:cut], np.zeros(int(rest * sr), np.int16)]
    last, shift = cut, shift + rest
    for j in range(i + 1, (ends[k + 1] if k + 1 < len(ends) else len(W) - 1) + 1):
        new[j] = [round(T[j][0] + shift, 3), round(T[j][1] + shift, 3)]
out += [a[last:], np.zeros(int(tail * sr), np.int16)]
a = np.concatenate(out)
with wave.open(p, "wb") as w:
    w.setparams(pr)
    w.writeframes(a.tobytes())
tm.update(times=new, duration=round(len(a) / sr, 3), tail=tail)
json.dump(tm, open(tp, "w"), indent=0)
print("%s: %d rests of %.2f s, video %.1f s" % (os.path.basename(clip), len(ends), rest, tm["duration"]))
