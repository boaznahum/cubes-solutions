"""Hebrew clips of a wanted length: takes at different speeds until one is near, as voice_clips.py does for English.

    python3 voice_he_near.py LIST.txt OUTDIR      # LIST: FILE.m4a|words|seconds of speech; in WSL, with PYTHONPATH, FFMPEG and GOOGLE_TTS_KEY_FILE as for voice_he.py

Umbriel, AAC mono 48 kbit/s, 0.1 s of silence at the ends. Up to 12 takes, speeds 1 to 0.75 (the voice's pace changes from take to take, so the speed
alone doesn't give the length); stops within 5 %, else the nearest. A clipped take is not used. A file that is there already is kept.
"""
import os
import struct
import subprocess
import sys
import tempfile

import voice_clips
import voice_he

voice_he.CACHE = tempfile.mkdtemp()                 # always new takes; the videos' own sounds stay as they are
LIST, OUT = sys.argv[1:3]
os.makedirs(OUT, exist_ok=True)
for line in open(LIST, encoding="utf-8"):
    if not line.strip():
        continue
    name, words, aim = line.strip().split("|")
    out, aim, best = os.path.join(OUT, name), float(aim), None
    if os.path.exists(out):
        print("kept", name)
        continue
    for i in range(12):
        speed = round(1 - 0.25 * i / 11, 2)
        rate, s = voice_clips.trimmed(voice_he.speak(words, "Umbriel", speed)[0])
        secs, peak = len(s) / rate - 2 * voice_clips.EDGE, max(map(abs, s))
        print(f"   {name} speed {speed:.2f}: {secs:.2f} s, peak {peak}", flush=True)
        if 4000 < peak < 32000 and (best is None or abs(secs - aim) < abs(best[0] - aim)):
            best = secs, speed, peak, rate, s
        if best and abs(best[0] / aim - 1) < 0.05:
            break
    if not best:
        sys.exit(f"{name}: every take is clipped or too quiet")
    secs, speed, peak, rate, s = best
    subprocess.run([voice_he.FFMPEG, "-y", "-v", "error", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", "48k", "-movflags", "+faststart",
                    "-f", "ipod", out + ".part"], input=struct.pack(f"<{len(s)}h", *s), check=True)
    os.replace(out + ".part", out)
    print(f"{name} {secs:.2f} s, aim {aim}, {100 * (secs / aim - 1):+.0f} %, speed {speed}, peak {peak}  {words}", flush=True)
