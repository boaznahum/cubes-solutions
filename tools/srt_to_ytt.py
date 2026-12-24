"""Hebrew subtitles that YouTube shows aligned to the right: an .srt made into YouTube's own .ytt format.

    python3 tools/srt_to_ytt.py IN.srt OUT.ytt

Upload the .ytt to YouTube in place of the .srt (tried on YouTube by Boaz, 2026-12-23: it works).
An .srt has only text and times, so YouTube chooses the side itself, and it chose left. A .ytt says it: ju="1" is "lines
aligned to the right", in a box at the bottom middle, as usual. The words and times stay the same. (Format: ytt.ytt in github.com/arcusmaximus/YTSubConverter.)
"""
import re
import sys
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

HEAD = ('<?xml version="1.0" encoding="utf-8"?>\n<timedtext format="3">\n<head>\n<ws id="1" ju="1" />\n'
        '<wp id="1" ap="7" ah="50" av="100" />\n</head>\n<body>\n')


def ms(t):
    h, m, s, x = map(int, re.split("[:,]", t))
    return ((h * 60 + m) * 60 + s) * 1000 + x


def cues(path):
    for b in open(path, encoding="utf-8-sig").read().strip().split("\n\n"):
        _, time, *text = b.split("\n")
        yield *map(ms, time.split(" --> ")), "\n".join(text)


def convert(source, target):
    want = [(max(a, 1), b, x) for a, b, x in cues(source)]        # a subtitle at exactly 0 is ignored on Android
    with open(target, "w", encoding="utf-8") as f:
        f.write(HEAD + "".join(f'<p t="{a}" d="{b - a}" wp="1" ws="1">{escape(x)}</p>\n' for a, b, x in want) + "</body>\n</timedtext>\n")
    got = [(int(p.get("t")), int(p.get("t")) + int(p.get("d")), p.text) for p in ET.parse(target).iter("p")]
    assert got == want, "the .ytt doesn't say the same as the .srt"
    return len(got)


if __name__ == "__main__":
    print(sys.argv[2], convert(*sys.argv[1:3]), "subtitles")
