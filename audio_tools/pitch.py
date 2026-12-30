"""Make the narrator's voice higher or lower without changing its speed (so words, captions and pictures stay in time).

    python audio_tools/pitch.py in.wav out.wav 2        2 semitones higher (12 = an octave, -2 = lower)

New videos get it by themselves: settings.json -> "voice" -> "pitch" (bounce/tools/vo_prep.py uses it).
"""
import re
import subprocess
import sys


def loudness(path):
    """Average level in dB."""
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.search(r"mean_volume: (-?[\d.]+) dB", r.stderr).group(1))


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
