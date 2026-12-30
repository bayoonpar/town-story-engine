"""Makes the tennis sounds from nothing (no download, no licence): racket_hit, ball_bounce, crowd_cheer, crowd_gasp, bark in assets/sfx.

    python bounce/tools/make_tennis_sfx.py
"""
import numpy as np

from make_football_sfx import SR, env, save


def lowpass(x, hz):
    a = np.exp(-2 * np.pi * hz / SR)
    n = int(6 / (1 - a)) + 1
    k = (1 - a) * a ** np.arange(min(n, 6000))
    return np.convolve(x, k)[:len(x)]


def hit(rng, f):
    n = int(0.22 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * f * t * (1 - 0.35 * t)) * np.exp(-t / 0.028) + 0.55 * np.sin(2 * np.pi * f * 2.42 * t) * np.exp(-t / 0.014)
    snap = rng.normal(size=n) * np.exp(-t / 0.004) * 0.7
    ring = 0.12 * np.sin(2 * np.pi * 1180 * t) * np.exp(-t / 0.05)
    return body + snap + ring


def bounce(f):
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f * t + 26 * (1 - np.exp(-t / 0.02)) * 0.02)) * np.exp(-t / 0.035)


def claps(rng, dur, rate):
    n = int(dur * SR)
    out = np.zeros(n + SR)
    for _ in range(int(rate * dur)):
        i, m = int(rng.uniform(0, 1) ** 0.8 * n), int(0.03 * SR)
        g = rng.normal(size=m) * np.exp(-np.arange(m) / (rng.uniform(0.003, 0.007) * SR)) * rng.uniform(0.3, 1)
        out[i:i + m] += g
    return lowpass(out[:n], 3800)


def voices(rng, dur, f0, f1, n_v=40, formants=((640, 170), (1080, 200))):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for _ in range(n_v):
        b = rng.choice((0.55, 1.0, 1.0, 1.5)) * 2 ** (rng.normal(0, 1.6) / 12)
        ph = 2 * np.pi * np.cumsum(b * (f0 + (f1 - f0) * t / dur) * (1 + 0.012 * np.sin(2 * np.pi * rng.uniform(4, 7) * t + rng.uniform(0, 6)))) / SR
        late = rng.uniform(0, 0.1)
        fr0 = b * (f0 + f1) / 2
        for h in range(1, 14):
            g = sum(a * np.exp(-((fr0 * h - c) / w) ** 2) for a, (c, w) in zip((1, 0.7), formants)) + 0.02
            out += g * np.sin(h * ph + rng.uniform(0, 6)) * np.clip((t - late) / 0.06, 0, 1)
    return out / n_v


if __name__ == "__main__":
    r = np.random.default_rng(4)
    save("racket_hit_0", hit(r, 330))
    save("racket_hit_1", hit(r, 365))
    save("ball_bounce_0", bounce(150), 0.7)
    save("ball_bounce_1", bounce(172), 0.7)
    c = claps(r, 2.4, 420)
    v = voices(r, 2.4, 300, 270)
    n = len(c)
    save("crowd_cheer_0", (c / np.abs(c).max() * 0.8 + v / np.abs(v).max() * 0.9) * env(n, 0.08, 0.9))
    g = voices(r, 0.9, 250, 330, 40, ((520, 150), (900, 180)))
    air = lowpass(r.normal(size=len(g)), 2500)
    save("crowd_gasp_0", (g / np.abs(g).max() + 0.5 * air / np.abs(air).max()) * env(len(g), 0.05, 0.5), 0.75)
    m = int(0.24 * SR)
    t = np.arange(m) / SR
    ph = 2 * np.pi * np.cumsum(240 + 260 * np.exp(-((t - 0.05) / 0.045) ** 2)) / SR
    w = sum(np.sin(k * ph) / k ** 0.8 for k in range(1, 10)) + 0.6 * r.normal(size=m)
    w = lowpass(w, 1900) * env(m, 0.01, 0.12)
    save("bark_0", np.concatenate([w, np.zeros(int(0.12 * SR)), w * 0.9]))
