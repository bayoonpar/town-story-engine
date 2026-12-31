"""Makes the boxing sounds from nothing (no download, no licence): bell_ring, ice_knock, roar, gulp in assets/sfx.

    python bounce/tools/make_boxing_sfx.py
"""
import numpy as np

from make_football_sfx import SR, env, save


def bell(f=523.0, dur=2.4):
    t = np.arange(int(dur * SR)) / SR
    out = np.zeros(len(t))
    for r, a, d in ((0.5, 0.45, 2.0), (1.0, 1.0, 1.5), (1.19, 0.6, 1.1), (1.5, 0.45, 0.9), (2.0, 0.6, 0.7), (2.74, 0.35, 0.4), (3.76, 0.25, 0.22), (5.4, 0.18, 0.1)):
        out += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t / d * 2.2)
    out += 0.5 * np.random.default_rng(1).normal(size=len(t)) * np.exp(-t / 0.004)
    return out * env(len(t), 0.001, 0.3)


def ice_knock(rng):
    t = np.arange(int(0.3 * SR)) / SR
    x = np.sin(2 * np.pi * 410 * t) * np.exp(-t / 0.03) + 0.6 * np.sin(2 * np.pi * 1730 * t) * np.exp(-t / 0.05) + 0.3 * np.sin(2 * np.pi * 2960 * t) * np.exp(-t / 0.07)
    return x + 0.5 * rng.normal(size=len(t)) * np.exp(-t / 0.003)


def roar(rng, dur=1.1):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 92 - 26 * t / dur + 5 * np.sin(2 * np.pi * 5 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.zeros(n)
    for h in range(1, 26):
        fr = 80 * h
        x += (np.exp(-((fr - 420) / 260) ** 2) + 0.4 * np.exp(-((fr - 1100) / 380) ** 2) + 0.05) * np.sin(h * ph + rng.uniform(0, 6))
    rough = np.convolve(rng.normal(size=n), np.ones(900) / 900, "same")
    return x * (1 + 6 * rough) * env(n, 0.08, 0.45)


def gulp():
    t = np.arange(int(0.34 * SR)) / SR
    f = np.where(t < 0.14, 330 - 1300 * t, 150 + 1500 * (t - 0.14))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 0.015, 0.1) * (1 - 0.8 * np.exp(-((t - 0.15) / 0.018) ** 2))


if __name__ == "__main__":
    r = np.random.default_rng(7)
    save("bell_ring_0", bell())
    save("ice_knock_0", ice_knock(r))
    save("roar_0", roar(r))
    save("gulp_0", gulp())
