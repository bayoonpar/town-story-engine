"""Shorten long pauses in a fresh recording (audio/vo_raw.wav), before `make_video.py voice` times the words.

    python bounce/tools/tight_pauses.py bounce/clips/<name> [longest pause in seconds = 0.26]

vo_prep.py does this too, but it counts a soft breath as talking, so half-second pauses between sentences stay. This one measures
against the loudness of speech (30 dB under it). Only stretches longer than the limit are cut, in their middle, so no word is touched.
The voice is not raised here (audio_tools/mix.py does that, once).
"""
import os
import sys

import numpy as np
import soundfile as sf


def tighten(a, sr, longest=0.26, under=30.0):
    hop = int(sr * 0.01)
    n = len(a) // hop
    db = 20 * np.log10(np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    quiet = np.append(db < np.percentile(db, 95) - under, False)
    out, pos, start, cut = [], 0, None, 0
    fade = int(sr * 0.006)
    for i, q in enumerate(quiet):
        if q and start is None:
            start = i
        elif not q and start is not None:
            s, e, start = start * hop, i * hop, None
            if (e - s) / sr > longest + 0.03:
                keep = int(longest * sr / 2)
                x, y = a[pos:s + keep].copy(), e - keep
                x[-fade:] *= np.linspace(1, 0, fade)
                out.append(x)
                pos, cut = y, cut + 1
    out.append(a[pos:])
    return np.concatenate(out), cut


if __name__ == "__main__":
    path = os.path.join(sys.argv[1], "audio", "vo_raw.wav")
    a, sr = sf.read(path, dtype="float32")
    b, cut = tighten(a, sr, float(sys.argv[2]) if len(sys.argv) > 2 else 0.26)
    sf.write(path, b, sr)
    print("%d pauses shortened: %.1f s -> %.1f s" % (cut, len(a) / sr, len(b) / sr))
