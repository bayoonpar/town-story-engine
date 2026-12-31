"""Make a voice a few sentences at a time (Kokoro hurries when it gets a whole script in one go).

    python bounce/tools/voice_lines.py bounce/clips/<name> scripts/<series>/<name>.txt [speed=1.0]
    python make_video.py voice <name> --target 46          (uses the vo_raw.wav made here; the voice is NOT raised here, only in mix.py)
A line with | in the script text is a forced break; the | itself is never spoken nor saved.
"""
import os
import re
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "audio_tools"))
import make_voice as M  # noqa: E402
import soundfile as sf  # noqa: E402
from kokoro_onnx import Kokoro  # noqa: E402

clip, script, speed = sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
sents = re.findall(r'\S[^.!?]*[.!?]+"?(?=\s|$)', open(script, encoding="utf8").read())
parts, cur = [], ""
for s in sents:                                                # about 90 letters each: two to five short sentences
    if cur and len(cur) + len(s) > 110:
        parts.append(cur)
        cur = ""
    cur = (cur + " " + s).strip()
parts.append(cur)
assert " ".join(parts).split() == open(script, encoding="utf8").read().split(), "the parts do not add up to the script"
tts = Kokoro(os.path.join(M.KOKORO_DIR, "kokoro-v1.0.onnx"), os.path.join(M.KOKORO_DIR, "voices-v1.0.bin"))
out = []
for p in parts:
    a, sr = tts.create(p, voice="am_puck", speed=speed, lang="en-us")
    out += [np.asarray(a, np.float32), np.zeros(int(sr * 0.12), np.float32)]
os.makedirs(os.path.join(clip, "audio"), exist_ok=True)
sf.write(os.path.join(clip, "audio", "vo_raw.wav"), np.concatenate(out), sr)
print(len(parts), "parts, %.1f s" % (sum(map(len, out)) / sr))
