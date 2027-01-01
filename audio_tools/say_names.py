"""Make the Kokoro narration with names said the right way.

    python audio_tools/say_names.py <clip_dir> ABEB=sound ...      then: python make_video.py voice <name> --target <sec>

Kokoro turns spelling into sounds first, and it guesses wrong for some names. This makes the sounds, swaps the wrong
ones (left) for the right ones (right), and writes <clip>/audio/vo_raw.wav. `voice` then uses that recording.
Run it with no swaps to print the sounds only.
"""
import os
import sys

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_voice  # noqa: E402


def main():
    clip, swaps = sys.argv[1], [s.split("=", 1) for s in sys.argv[2:]]
    make_voice.kokoro_download()
    d = make_voice.KOKORO_DIR
    tts = Kokoro(os.path.join(d, "kokoro-v1.0.onnx"), os.path.join(d, "voices-v1.0.bin"))
    sounds = tts.tokenizer.phonemize(open(os.path.join(clip, "script.txt"), encoding="utf8").read().strip(), "en-us")
    for wrong, right in swaps:
        n = sounds.count(wrong)
        if not n:
            sys.exit("the sound %r is not in this script" % wrong)
        print("%s -> %s: %d times" % (wrong, right, n))
        sounds = sounds.replace(wrong, right)
    print(sounds)
    if not swaps:
        return
    cfg = make_voice.settings.load()["voice"]
    samples, sr = tts.create(sounds, voice=cfg.get("kokoro_voice") or "am_puck", speed=float(cfg.get("speed", 1.0)), is_phonemes=True)
    out = os.path.join(clip, "audio", "vo_raw.wav")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sf.write(out, np.asarray(samples, dtype=np.float32), sr)
    print("voice ->", out)


if __name__ == "__main__":
    main()
