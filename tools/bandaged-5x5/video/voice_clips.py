"""One sound file for each line of a list, for an app: FILE.m4a <tab> sentence as shown <tab> sentence as spoken.

    python3 voice_clips.py LIST.txt OUTDIR [VOICE]      # Umbriel; in WSL, with FFMPEG and GOOGLE_TTS_KEY_FILE (voice.py)

AAC, mono, 48 kbit/s; the silence at the ends is cut to 0.1 s. Prints each clip's length and loudness, the unusual ones marked: listen to those
(a peak above 32000 is clipped by Google: make that clip again).
A file that is there already is kept, because the voice says a sentence a little differently each time; delete it to make it again.
A 4th column is the length to aim for, in seconds of speech. CLIP_SPEED=0.9 speaks slower. A clip is never taken from the sounds kept for the videos, and those stay as they are.
"""
import os
import re
import struct
import subprocess
import sys
import tempfile
import wave

import voice

LIST, OUT, WHO = (sys.argv[1:] + ["Umbriel"])[:3]
SPEED = float(os.environ.get("CLIP_SPEED", "1"))      # 0.9: calmer
EDGE, QUIET = 0.1, 330              # seconds left at each end; below this (1 % of full loudness) it is silence


def trimmed(path):
    with wave.open(path) as f:
        rate, data = f.getframerate(), f.readframes(f.getnframes())
    s = struct.unpack(f"<{len(data) // 2}h", data)
    loud = [i for i, v in enumerate(s) if abs(v) > QUIET]
    if not loud:
        sys.exit(f"{path}: silent")
    n = round(EDGE * rate)
    part = s[max(0, loud[0] - n):loud[-1] + n]
    part = [0] * max(0, n - loud[0]) + list(part) + [0] * max(0, loud[-1] + n - len(s))
    return rate, part


def new_take(words, speed):
    """Always a new take, never from or into voice.py's cache: the videos need their sounds there unchanged."""
    for a, b in voice.SAY:
        words = re.sub(a, b, words)
    path = os.path.join(tempfile.gettempdir(), f"take-{os.getpid()}.wav")
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(voice.RATE)
        f.writeframes(voice.google(words, WHO, speed))
    return path


def near(words, aim):
    """The take whose speech is nearest to aim seconds. Slower step by step, so that it is as little slowed down as possible."""
    best = None
    for i in range(12):
        rate, s = trimmed(new_take(words, round(SPEED - 0.03 * i, 2)))
        off = abs((len(s) / rate - 2 * EDGE) / aim - 1)
        if best is None or off < best[0]:
            best = off, rate, s, round(SPEED - 0.03 * i, 2)
        if off < 0.05:
            break
    if best[0] > 0.1:
        print(f"no take within 10 % of {aim} s: {words}")
    print(f"speed {best[3]}, {i + 1} takes, aim {aim} s:", end=" ")
    return best[1:3]


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    lines = [ln.rstrip("\r\n").split("\t") for ln in open(LIST, encoding="utf-8") if ln.strip()]
    assert all(len(x) in (3, 4) and re.fullmatch(r"[\w-]+\.m4a", x[0]) for x in lines) and len({x[0] for x in lines}) == len(lines)
    for name, _, words, *aim in lines:
        out = os.path.join(OUT, name)
        if os.path.exists(out):
            print("kept", name, words)
            continue
        rate, s = near(words, float(aim[0])) if aim else trimmed(new_take(words, SPEED))
        subprocess.run([os.environ.get("FFMPEG", "ffmpeg"), "-y", "-v", "error", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "-", "-c:a", "aac",
                        "-b:a", "48k", "-movflags", "+faststart", "-f", "ipod", out + ".part"], input=struct.pack(f"<{len(s)}h", *s), check=True)
        os.replace(out + ".part", out)
        secs = len(s) / rate - 2 * EDGE
        syll = sum(max(1, len(re.findall(r"[aeiouy]+", w.lower()))) if len(w) > 1 else (3 if w == "W" else 1) for w in re.findall(r"\w+", words))
        odd = "  <-- unusual" if not 0.09 < secs / syll < 0.45 or not 5000 < max(map(abs, s)) < 32000 else ""
        print(f"{name} {secs:5.2f} s, {secs / syll:.2f} a syllable, peak {max(map(abs, s)):5d}  {words}{odd}", flush=True)
