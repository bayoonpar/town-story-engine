"""Make the voice higher (or lower) without changing its speed: every word keeps its time, so no picture is drawn again.

    python bounce/tools/voice_pitch.py bounce/clips/<name> 3        (3 = semitones up; always counted from the voice as it was recorded)

The tennis series has 3. Other videos do not need this: audio_tools/mix.py makes every voice 2 higher by itself (settings.json "pitch"), and
leaves a voice alone when this tool was used on it, so the number here is the total.
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

clip, semi = sys.argv[1], float(sys.argv[2])
A = os.path.join(clip, "audio")
vo, flat, tj = os.path.join(A, "vo.wav"), os.path.join(A, "vo_flat.wav"), os.path.join(clip, "timings.json")


def read(p):
    with wave.open(p) as w:
        return w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)


def height(sr, a):
    """The usual pitch of the voice in Hz."""
    out, n = [], int(sr * 0.04)
    for i in range(0, len(a) - 2 * n, n * 3):
        x = a[i:i + 2 * n] - a[i:i + 2 * n].mean()
        if np.abs(x).mean() < 900:
            continue
        c = np.fft.irfft(np.abs(np.fft.rfft(x, 4 * n)) ** 2)[:n]
        lo, hi = int(sr / 380), int(sr / 70)
        k = lo + int(np.argmax(c[lo:hi]))
        if c[k] > 0.5 * c[0]:
            out.append(sr / k)
    return float(np.median(out))


tm = json.load(open(tj))
if not (tm.get("pitch") and os.path.exists(flat)):
    os.replace(vo, flat)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", flat, "-af", "rubberband=pitch=%.5f:formant=shifted:pitchq=quality" % 2 ** (semi / 12), "-ar", "48000", "-ac", "1", os.path.join(A, "_p.wav")], check=True)
sr, a = read(flat)
s2, b = read(os.path.join(A, "_p.wav"))
hop = sr // 200
env = [np.abs(x[:len(x) // hop * hop]).reshape(-1, hop).mean(1) for x in (a, b)]
m = min(map(len, env))
lag = max(range(-40, 41), key=lambda d: float(np.dot(env[0][50:m - 50], env[1][50 + d:m - 50 + d]))) * hop      # the tool may start a hair late: take that off
b = b[lag:] if lag > 0 else np.concatenate([np.zeros(-lag), b])
b = np.pad(b, (0, max(0, len(a) - len(b))))[:len(a)]
b *= min(np.sqrt((a ** 2).mean() / (b ** 2).mean()), 31000 / np.abs(b).max())                                   # same loudness as before
with wave.open(vo, "wb") as w:
    w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr)
    w.writeframes(b.astype(np.int16).tobytes())
os.remove(os.path.join(A, "_p.wav"))
tm["pitch"] = semi
json.dump(tm, open(tj, "w"), indent=0)
print("%s: voice %.0f Hz -> %.0f Hz, start moved by %.0f ms and put back, length %.2f s (unchanged)" % (os.path.basename(clip), height(sr, a), height(sr, b), lag / sr * 1000, len(b) / sr))
