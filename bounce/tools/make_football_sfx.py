"""Makes the football sounds from nothing (no download, no licence): assets/sfx/ref_whistle_0..1.wav and crowd_sing_0.wav.

    python bounce/tools/make_football_sfx.py

ref_whistle = a short pea whistle. crowd_sing = a stadium humming "oh, oh-oh, ohh" together, no words (a song with words would fight the narrator)."""
import os
import wave

import numpy as np

SR = 48000
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "sfx")


def save(name, x, peak=0.85):
    x = np.asarray(x) / (np.max(np.abs(x)) + 1e-9) * peak
    with wave.open(os.path.join(OUT, name + ".wav"), "w") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype("<i2").tobytes())
    print(name, "%.2f s" % (len(x) / SR))


def env(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (n / SR - t) / r))


def pea_whistle(dur, rng, f0=2850.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    trill = np.sin(2 * np.pi * 34 * t + 0.6 * np.sin(2 * np.pi * 3 * t))
    ph = 2 * np.pi * np.cumsum(f0 * (1 + 0.018 * trill)) / SR
    tone = np.sin(ph) + 0.35 * np.sin(ph * 1.19) + 0.12 * np.sin(2 * ph)
    air = np.convolve(rng.normal(size=n), np.hanning(9) * np.cos(np.arange(9) * 2 * np.pi * 2900 / SR), "same") * 0.05
    return (tone * (0.72 + 0.28 * trill) + air) * env(n, 0.012, 0.05)


def sing(rng, notes, voices=26):
    total = sum(d for _, d in notes)
    n = int((total + 0.35) * SR)
    out = np.zeros(n)
    for _ in range(voices):
        octave = rng.choice((0.5, 1.0, 1.0, 2.0))
        det, late, vib, amp = 2 ** (rng.normal(0, 0.16) / 12), abs(rng.normal(0, 0.035)), rng.uniform(4.6, 6.0), rng.uniform(0.6, 1.0)
        pos = late
        for f, d in notes:
            i0, m = int(pos * SR), int((d + 0.05) * SR)
            t = np.arange(m) / SR
            base = f * octave * det
            ph = 2 * np.pi * np.cumsum(base * (1 + 0.007 * np.sin(2 * np.pi * vib * t + rng.uniform(0, 6))) * (1 - 0.05 * np.exp(-t / 0.05))) / SR
            v = np.zeros(m)
            for h in range(1, 15):                                     # the vowel "oh": two peaks near 480 and 850 Hz
                fr = base * h
                g = np.exp(-((fr - 480) / 170) ** 2) + 0.6 * np.exp(-((fr - 850) / 190) ** 2) + 0.05 * np.exp(-((fr - 2500) / 400) ** 2) + 0.02
                v += g * np.sin(h * ph + rng.uniform(0, 6))
            j = min(n, i0 + m)
            out[i0:j] += amp * (v * env(m, 0.07, 0.09))[:j - i0]
            pos += d
    echo = np.zeros(n + int(0.6 * SR))
    for (dl, g) in ((0, 1.0), (0.083, 0.4), (0.149, 0.3), (0.241, 0.22), (0.367, 0.14)):
        k = int(dl * SR)
        echo[k:k + n] += g * out
    return echo * env(len(echo), 0.05, 0.5)


if __name__ == "__main__":
    r = np.random.default_rng(9)
    save("ref_whistle_0", pea_whistle(0.34, r))
    save("ref_whistle_1", np.concatenate([pea_whistle(0.13, r), np.zeros(int(0.06 * SR)), pea_whistle(0.42, r)]))
    G3, B3, D4, E4 = 196.0, 246.9, 293.7, 329.6
    save("crowd_sing_0", sing(r, [(G3, 0.36), (B3, 0.36), (D4, 0.62), (E4, 0.36), (D4, 0.36), (B3, 0.75)]), 0.8)
