"""Make the narrator's voice higher or lower without changing its speed (so words, captions and pictures stay in time).

    python audio_tools/pitch.py in.wav out.wav 2        2 semitones higher (12 = an octave, -2 = lower)

Only for a sound file on its own. Videos get the higher voice by themselves in audio_tools/mix.py (settings.json -> "voice" -> "pitch"),
in that one place, so it can never be raised twice.
"""
import json
import os
import re
import subprocess
import sys
import wave


def loudness(path):
    """Average level in dB."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr).group(1))


def already(audio):
    """True if vo.wav in this audio folder is higher already: bounce/tools/voice_pitch.py did it (the tennis series; it writes "pitch" into
    timings.json), or it was recorded higher (the football series, 30 Dec 2026: vo_prep.py did it then and left a 48 kHz _tight.wav;
    now that file is always 24 kHz)."""
    try:
        with open(os.path.join(os.path.dirname(os.path.abspath(audio)), "timings.json"), encoding="utf8") as f:
            if json.load(f).get("pitch"):
                return True
    except (OSError, ValueError, AttributeError):
        pass
    try:
        with wave.open(os.path.join(audio, "_tight.wav")) as w:
            return w.getframerate() == 48000
    except (OSError, EOFError, wave.Error):
        return False


def shift(src, dst, semitones):
    """src and dst are wav files (they may not be the same file); writes 48 kHz mono, exactly as long as src."""
    change = "rubberband=pitch=%.5f:formant=preserved:pitchq=quality:transients=smooth" % 2 ** (float(semitones) / 12)
    out = ["-ar", "48000", "-ac", "1", dst]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", change] + out, check=True)
    gain = loudness(src) - loudness(dst)                 # the change makes it quieter: back to the level it had
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                    "%s,volume=%.2fdB,alimiter=limit=0.95:level=0:latency=1" % (change, gain)] + out, check=True)


if __name__ == "__main__":
    shift(sys.argv[1], sys.argv[2], sys.argv[3])
