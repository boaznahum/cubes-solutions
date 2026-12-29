"""The Hebrew voice of the full video: the seven parts of sound/ one after the other, each exactly as long as its film.

    python3 voice_he_full.py OUTDIR       # OUTDIR/"0 The full video, Hebrew voice.m4a" and the seven parts, with their names for Drive

First he_all.sh, and its PART.m4a copied to sound/PART.he.m4a. It stops if a voice is missing or its length isn't that of its film.
"""
import os
import shutil
import subprocess
import sys

OUT = sys.argv[1]
sys.argv = sys.argv[:1]
import youtube as Y  # noqa: E402  (it reads sys.argv)

FFMPEG, RATE = os.environ.get("FFMPEG", "ffmpeg"), 48000


def pcm(path):
    return subprocess.run([FFMPEG, "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"], capture_output=True, check=True).stdout


def main(out):
    os.makedirs(out, exist_ok=True)
    sound, total = b"", 0.0
    for (part, _), label in zip(Y.PARTS, Y.LABELS[1:]):
        voice, length = os.path.join(Y.K.HERE, "sound", part + ".he.m4a"), Y.timed(part)[0]
        data = pcm(voice)
        assert abs(len(data) / 2 / RATE - length) < 0.15, (part, len(data) / 2 / RATE, length)
        total += length
        want = 2 * round(total * RATE)                       # from the beginning, so that nothing adds up
        sound = (sound + data)[:want].ljust(want, b"\0")
        shutil.copy(voice, os.path.join(out, label + ", Hebrew voice.m4a"))
    full = os.path.join(out, Y.LABELS[0] + ", Hebrew voice.m4a")
    subprocess.run([FFMPEG, "-y", "-v", "error", "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-i", "-", "-c:a", "aac", "-b:a", "128k",
                    "-metadata:s:a:0", "language=heb", full], input=sound, check=True)
    print(f"{full}: {Y.clock(total)}")


if __name__ == "__main__":
    main(OUT)
