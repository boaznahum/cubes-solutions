"""The Hebrew subtitles, title, description and tags of each video, made from the English files that youtube.py wrote.

    python3 youtube_he.py YTDIR OUTDIR      # writes "0 The full video, Hebrew.ytt", ".srt" and ".txt", ... for every .srt in YTDIR

The .ytt is the one for YouTube: its lines are aligned to the right (tools/srt_to_ytt.py). An .srt shows them on the left.

The words are in subtitles-he.txt (English line, Hebrew line; "|" is a new line), youtube-he.txt (titles, opening lines) and
description-he.txt (the other lines, and the tags). It stops when a line has no Hebrew, or when the moves or numbers of the
two languages differ. Moves stay in English letters. Invisible direction marks keep them, and the full stops, in the right place in the Hebrew text.
"""
import glob
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
from srt_to_ytt import convert
from youtube_description_he import hebrew, words
RTL, LTR, END = "\u202b", "\u202a", "\u202c"      # they work in a player that lays every line out left to right too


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
        convert(os.path.join(OUT, label + ", Hebrew.srt"), os.path.join(OUT, label + ", Hebrew.ytt"))      # aligned right
        english = open(f[:-4] + ".txt", encoding="utf-8").read()
        title, about = re.match(r"TITLE\n(.+)\n\nDESCRIPTION\n(.+)\n", english).groups()
        text = hebrew(english, {**words(os.path.join(HERE, "description-he.txt")), **dict(zip((title, about), WORDS[label]))})
        with open(os.path.join(OUT, label + ", Hebrew.txt"), "w", encoding="utf-8") as g:
            g.write(text)
        print(label, len(out), "subtitles")
