"""Adds a short silent tail to the narration so the last picture can breathe: add_tail.py <clip> <seconds>"""
import json, os, sys, wave
clip, sec = sys.argv[1], float(sys.argv[2])
p, tj = os.path.join(clip, "audio", "vo.wav"), os.path.join(clip, "timings.json")
w = wave.open(p); par, data = w.getparams(), w.readframes(w.getnframes()); w.close()
n = int(sec * par.framerate)
w = wave.open(p, "w"); w.setparams(par); w.writeframes(data + b"\0" * (n * par.sampwidth * par.nchannels)); w.close()
t = json.load(open(tj)); t["duration"] = round(t["duration"] + sec, 3); json.dump(t, open(tj, "w"), indent=0)
print("duration", t["duration"])
