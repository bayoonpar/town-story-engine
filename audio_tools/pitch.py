"""Make the narrator's voice higher or lower without changing its speed (so words, captions and pictures stay in time).

    python audio_tools/pitch.py in.wav out.wav 2        2 semitones higher (12 = an octave, -2 = lower)

New videos get it by themselves: settings.json -> "voice" -> "pitch" (bounce/tools/vo_prep.py uses it).
"""
import subprocess
import sys


def shift(src, dst, semitones):
    """src and dst are wav files (they may not be the same file); writes 48 kHz mono, exactly as long as src."""
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                    "rubberband=pitch=%.5f:formant=preserved:pitchq=quality:transients=smooth" % 2 ** (float(semitones) / 12),
                    "-ar", "48000", "-ac", "1", dst], check=True)


if __name__ == "__main__":
    shift(sys.argv[1], sys.argv[2], sys.argv[3])
