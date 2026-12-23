"""The Hebrew subtitles, title and description of each video, made from the English files that youtube.py wrote.

    python3 youtube_he.py YTDIR OUTDIR      # writes "0 The full video, Hebrew.srt" and ".txt", ... for every .srt in YTDIR

The words are in subtitles-he.txt (English line, Hebrew line; "|" is a new line) and youtube-he.txt. It stops when a
subtitle has no Hebrew, or when the moves or numbers of the two languages differ. Moves stay in English letters. Invisible
direction marks keep them, and the full stops, in the right place in the Hebrew text.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RTL, LTR, END = "\u202b", "\u202a", "\u202c"      # they work in a player that lays every line out left to right too
GUIDE = "https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/"


def blocks(name):
    return [b.split("\n") for b in open(os.path.join(HERE, name), encoding="utf-8").read().strip().split("\n\n")]


def signs(s):
    """The moves and the numbers in a line."""
    return (sorted(re.findall(r"(?<![A-Za-z'])(?:[UDFLRB]w|[UDFBLRMESXTywurlfd])(?:[2'])?(?![A-Za-z])", s)),
            sorted(re.findall(r"(?<![A-Za-z])\d+(?:x\d|[abc])?", s)))


def marked(line):
    """Moves run left to right as one piece, everything else right to left."""
    return RTL + re.sub(r"(?<![0-9A-Za-z])[A-Za-z][\w']*(?: [A-Za-z][\w']*)*", lambda m: LTR + m[0] + END, line) + END


if __name__ == "__main__":
    YT, OUT = sys.argv[1:3]
    os.makedirs(OUT, exist_ok=True)
    HEBREW = dict(blocks("subtitles-he.txt"))
    for a, b in HEBREW.items():
        assert signs(a) == signs(b) and a.count("|") == b.count("|"), (a, b)
    WORDS = {b[0]: b[1:] for b in blocks("youtube-he.txt")}
    for f in sorted(glob.glob(os.path.join(YT, "*.srt"))):
        label, out = os.path.basename(f)[:-4], []
        for b in open(f, encoding="utf-8").read().strip().split("\n\n"):
            number, time, *text = b.split("\n")
            out.append("\n".join([number, time, *map(marked, HEBREW["|".join(text)].split("|"))]))
        with open(os.path.join(OUT, label + ", Hebrew.srt"), "w", encoding="utf-8") as g:
            g.write("\n\n".join(out) + "\n")
        title, about = WORDS[label]
        lines = [about, "", f"המדריך הכתוב (באנגלית), עם כל התמונות: {GUIDE}", f"דף מהלכים להדפסה: {GUIDE}cheat-sheet.html"]
        if label[0] == "0":                # the chapters, at the times of the English description
            times = re.findall(r"^(\d+:\d\d) (.+)$", open(f[:-4] + ".txt", encoding="utf-8").read().split("Chapters\n")[1].split("\n\n")[0], re.M)
            names = ["הסיפור"] + [WORDS[k][0].split(": ", 1)[1] for k in sorted(WORDS) if k[0] > "1"]
            assert len(times) == len(names) == 9
            lines += ["", "פרקים", *[f"{t} {n}" for (t, _), n in zip(times, names)]]
        lines += ["", "#cube #bandagedcube #5x5cube"]
        assert len(title) <= 100
        tags = open(f[:-4] + ".txt", encoding="utf-8").read().split("\nTAGS\n")[1].split("\n")[0]
        with open(os.path.join(OUT, label + ", Hebrew.txt"), "w", encoding="utf-8") as g:
            g.write(f"TITLE\n{title}\n\nDESCRIPTION\n" + "\n".join(lines) + f"\n\n\nTAGS\n{tags}\n")
        print(label, len(out), "subtitles")
