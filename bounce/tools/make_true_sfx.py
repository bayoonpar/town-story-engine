"""Makes two sounds of our own for the hungry bed (no recordings):  python bounce/tools/make_true_sfx.py  -> assets/sfx/snore_0.wav, alarm_clock_0.wav"""
import os
import wave

import numpy as np

SR, OUT = 48000, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "assets", "sfx")


def write(name, x):
    x = x / np.max(np.abs(x)) * 0.8
    w = wave.open(os.path.join(OUT, name), "w")
    w.setparams((1, 2, SR, 0, "NONE", ""))
    w.writeframes((x * 32767).astype("<i2").tobytes())
    w.close()


def snore():
    """Breathing in with a rattle, breathing out with a soft whistle."""
    rng, n = np.random.default_rng(3), int(1.7 * SR)
    t = np.arange(n) / SR
    f = np.fft.rfftfreq(n, 1 / SR)
    noise = np.fft.rfft(rng.normal(size=n))
    low = np.fft.irfft(noise * np.exp(-((f - 260) / 210) ** 2), n)
    air = np.fft.irfft(noise * np.exp(-((f - 1500) / 700) ** 2), n)
    env = np.where(t < 0.85, np.sin(np.pi * np.clip(t / 0.85, 0, 1)) ** 0.7, 0)
    rattle = 0.5 + 0.5 * np.sign(np.sin(2 * np.pi * np.cumsum(30 - 8 * t) / SR))
    rattle = np.convolve(rattle, np.ones(240) / 240, "same")
    out = np.where(t >= 0.95, np.sin(np.pi * np.clip((t - 0.95) / 0.7, 0, 1)), 0)
    whistle = np.sin(2 * np.pi * np.cumsum(900 - 350 * np.clip((t - 0.95) / 0.7, 0, 1)) / SR)
    return low / low.std() * env * rattle + 0.12 * air / air.std() * out + 0.14 * whistle * out


def alarm():
    """Two little bells hit by a hammer, 22 times a second."""
    n = int(0.95 * SR)
    x, k = np.zeros(n + SR), 0
    d = np.arange(int(0.25 * SR)) / SR
    while k / 22 < 0.85:
        base = 1980 if k % 2 else 2230
        hit = sum(a * np.sin(2 * np.pi * base * m * d) * np.exp(-d * q) for m, a, q in ((1, 1, 16), (2.41, 0.6, 24), (3.9, 0.35, 34), (5.3, 0.2, 50)))
        i = int(k / 22 * SR)
        x[i:i + len(d)] += hit
        k += 1
    x = x[:n]
    x[-2400:] *= np.linspace(1, 0, 2400)
    return x


if __name__ == "__main__":
    write("snore_0.wav", snore())
    write("alarm_clock_0.wav", alarm())
