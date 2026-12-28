"""Measures finished voices against their subtitles. Needs numpy and ffmpeg.

    python3 check_voice.py DIR

DIR holds, for each voice, NAME.m4a and NAME.srt (its own subtitles), and NAME.turns.txt if there is one
(the seconds of the turns; youtube/PART-real.turns.txt).
Prints length, loudness and peak, and what is wrong:
- mute: a subtitle without a spoken word
- into a turn: something is spoken when a turn begins
- speaks on: a voice that isn't quiet yet when the next subtitle comes (at, how long). The next sentence then begins late.
How long it is quiet between two voices can't be heard safely here; `voice_he.py --pause 0.3` knows it, from the single voices.
"""
import glob
import os
import re
import subprocess
import sys

import numpy as np

RATE = 16000
LATE = 0.1


def seconds(s):
    h, m, x = s.replace(",", ".").split(":")
    return int(h) * 3600 + int(m) * 60 + float(x)


def look(path):
    b = path[:-4]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(RATE), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    w = RATE // 100
    on = np.sqrt((a[:len(a) // w * w].reshape(-1, w) ** 2).mean(1)) > 0.006
    with open(b + ".srt", encoding="utf-8") as f:
        subs = [(seconds(s), seconds(t)) for s, t in re.findall(r"(\S+) --> (\S+)", f.read())]
    turns = []
    if os.path.exists(b + ".turns.txt"):
        with open(b + ".turns.txt") as f:
            turns = [float(x.split()[0]) for x in f if x.strip()]
    mute = [s for s, t in subs if on[int(s * 100):int(t * 100)].sum() < 30]
    into = [t for t in turns if on[int((t - .04) * 100):int((t + .1) * 100)].any()]
    late = []
    for s, _ in subs[1:]:
        i = n = round(s * 100)                          # the next voice may begin 0.01 s before its subtitle: rounding
        while n < len(on) and on[n:n + 10].any():       # to the first tenth of a second of quiet
            n += 1
        if on[max(0, i - 10):i - 3].any() and (n - i) / 100 > LATE:
            late.append((round(s, 1), (n - i) / 100))
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         check=True, capture_output=True, text=True).stderr
    print(f"{os.path.basename(b)}: {len(a) / RATE:.2f} s, {re.findall(r'I: +(\S+) LUFS', log)[-1]} LUFS, "
          f"peak {re.findall(r'Peak: +(\S+)', log)[-1]}, {len(subs)} sentences, {len(turns)} turns")
    for name, bad in (("mute", mute), ("into a turn", into), ("speaks on (at, seconds)", late)):
        if bad:
            print("   ", name + ":", *bad)
    return not (mute or into or late)


if __name__ == "__main__":
    ok = [look(p) for p in sorted(glob.glob(os.path.join(sys.argv[1], "*.m4a")))]
    print("ok" if ok and all(ok) else "WRONG")
