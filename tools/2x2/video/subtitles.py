"""The subtitles of a script, English and Hebrew, and the seconds at which its turns begin: what the Hebrew voice needs.

    python3 subtitles.py sample-step3 OUTDIR       # OUTDIR/sample-step3.en.srt, .he.srt, .turns.txt

The times come from sound/ (make.py SCRIPT --sound), the Hebrew from hebrew.txt; it stops if a sentence has none. Then:

    python3 ../../bandaged-5x5/video/voice_he.py VIDEO.mp4 OUTDIR/sample-step3.he.srt OUT.mp4 --voice Umbriel

After tools/beginner-3x3/video/youtube.py on claude/role-3x3-video (2a9d5d94).
"""
import json
import os
import sys

import make as K


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def hebrew():
    lines = [x for x in open(os.path.join(K.HERE, "hebrew.txt"), encoding="utf-8").read().splitlines() if x and x[0] != "#"]
    return dict(zip(lines[::2], lines[1::2]))


def main(part, out):
    lengths = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8"))
    length, _, log = K.play(os.path.join(K.HERE, part + ".txt"), lengths=lengths)
    said, he = [(t, w) for t, kind, w in log if kind == "text"], hebrew()
    missing = [w for _, w in said if w not in he]
    if missing:
        sys.exit("hebrew.txt has no line for:\n" + "\n".join(missing))
    os.makedirs(out, exist_ok=True)
    for lang in ("en", "he"):
        with open(os.path.join(out, f"{part}.{lang}.srt"), "w", encoding="utf-8", newline="\n") as f:
            for i, (t, w) in enumerate(said):
                end = min(said[i + 1][0] if i + 1 < len(said) else length, t + 12) - 0.05
                # the marks round each Hebrew line keep it right to left, with the full stop on the left
                lines = w.split("|") if lang == "en" else ["\u202b" + x + "\u202c" for x in he[w].split("|")]
                f.write(f"{i + 1}\n{stamp(t)} --> {stamp(end)}\n" + "\n".join(lines) + "\n\n")
    with open(os.path.join(out, part + ".turns.txt"), "w") as f:
        f.write("".join(f"{t:.2f}\n" for t, kind, _ in log if kind == "turns"))


if __name__ == "__main__":
    main(*sys.argv[1:3])
