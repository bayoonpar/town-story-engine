"""Sounds of the swimming series, made with numpy (no downloads): python bounce/tools/make_swim_sfx.py -> assets/sfx/<name>_0.wav
bubbles, water_rush (a tap as big as a house), glass_tink, peep (a whistle in a sleeping mouth), plug_pop, squeak (armbands)."""
import os
import wave

import numpy as np

SR, OUT = 48000, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "assets", "sfx")
rng = np.random.default_rng(5)


def t_(d):
    return np.arange(int(SR * d)) / SR


def tone(f, d, ph=0.0):
    return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, t_(d).shape)) / SR + ph)


def low(x, n):
    return np.convolve(x, np.ones(n) / n, "same")


def save(name, x, peak=0.7):
    x = x / (np.abs(x).max() + 1e-9) * peak
    n = int(SR * 0.006)
    x[:n] *= np.linspace(0, 1, n)
    x[-n * 4:] *= np.linspace(1, 0, n * 4)
    with wave.open(os.path.join(OUT, name + "_0.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def bubbles(d=1.1):
    x = np.zeros(int(SR * d))
    for i in range(13):
        a, L = rng.uniform(0, d - 0.16), rng.uniform(0.05, 0.12)
        t = t_(L)
        q = tone(rng.uniform(260, 620) * (1 + 2.2 * t / L), L) * np.sin(np.pi * t / L) ** 1.5
        k = int(a * SR)
        x[k:k + len(q)] += q * rng.uniform(0.4, 1)
    return x


def rush(d=2.2):
    t = t_(d)
    n = rng.standard_normal(len(t))
    return (low(n, 10) * 1.2 + low(n, 60) * 3) * (0.75 + 0.25 * np.sin(2 * np.pi * 7 * t + 2 * np.sin(5 * t))) * np.minimum(1, t / 0.12)


def tink(d=0.5):
    t = t_(d)
    return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * k) * g for f, k, g in ((2350, 12, 1), (3920, 18, 0.6), (6100, 30, 0.35)))


def peep(d=0.34):
    t = t_(d)
    return tone(2350 + 60 * np.sin(2 * np.pi * 28 * t), d) * np.sin(np.pi * t / d) ** 0.8 + 0.15 * low(rng.standard_normal(len(t)), 4)


def plug(d=0.4):
    t = t_(d)
    return tone(160 + 700 * np.minimum(1, t / 0.07), d) * np.exp(-t * 16) + 0.3 * low(rng.standard_normal(len(t)), 12) * np.exp(-t * 40)


def squeak(d=0.3):
    t = t_(d)
    return tone(900 + 500 * np.sin(np.pi * t / d), d) * np.sin(np.pi * t / d) + 0.4 * tone(1800 + 900 * np.sin(np.pi * t / d), d) * np.sin(np.pi * t / d)


if __name__ == "__main__":
    for nm, x in (("bubbles", bubbles()), ("water_rush", rush()), ("glass_tink", tink()), ("peep", peep()), ("plug_pop", plug()), ("squeak", squeak())):
        save(nm, x)
        print(nm, "%.2f s" % (len(x) / SR))
