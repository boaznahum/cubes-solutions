"""A video's YouTube title, description and tags in Hebrew, made line by line from the English title-and-description file.

    python3 tools/youtube_description_he.py ENGLISH.txt WORDS.txt HEBREW.txt

ENGLISH.txt may hold one video (bandaged 5x5, written by youtube.py) or several (beginner 3x3). WORDS.txt has blocks of two
lines, English and then Hebrew, and one block "TAGS" with the Hebrew tags. Links, times and hashtags are taken from the
English file as they are. It stops when a line has no Hebrew, when the moves or numbers differ, or when YouTube's limits are
passed. Invisible direction marks keep the moves in the right order inside the Hebrew text.
"""
import os
import re
import sys

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
import contact  # noqa: E402

LRM = "\u200e"
MOVE = r"(?:[UDFLRB]w|[UDFBLRMESTXywurlfd])(?:[2']|(?![A-Za-z0-9]))"
RUN = re.compile(rf"(?<![A-Za-z0-9]){MOVE}(?: {MOVE})*")
KEEP = re.compile(r"$|=+$|#\w+( #\w+)*$|TITLE$|DESCRIPTION$")


def signs(s):
    return sorted(m for r in RUN.findall(s) for m in r.split()), sorted(re.findall(r"\d+", RUN.sub("", s)))


def words(path):
    pairs = [b.split("\n") for b in open(path, encoding="utf-8").read().strip().split("\n\n") if not b.startswith("# ")]
    out = {}
    for b in pairs:
        assert len(b) == 2 and b[0] not in out, b
        assert b[0] == "TAGS" or signs(b[0]) == signs(b[1]), (b, signs(b[0]), signs(b[1]))
        out[b[0]] = b[1]
    return out


def line_he(line, w):
    if KEEP.match(line):
        return line
    if line == contact.LINE:
        return contact.LINE_HE
    if line == contact.ALL:
        return contact.ALL_HE
    if m := re.match(r"(.+): (https://\S+)$", line):
        return f"{line_he(m[1], w)}: {m[2]}"
    if m := re.match(r"(\d+:\d\d) (.+)$", line):
        return f"{m[1]} {line_he(m[2], w)}"
    if m := re.match(r"Video (\d): (.+)$", line):
        return f"סרטון {m[1]}: {line_he(m[2], w)}"
    if m := re.match(r"(THE FULL VIDEO|VIDEO \d) \((.+)\), (\S+\.mp4)$", line):
        return line                             # the file's own headings stay in English, like the file names
    he = w.get(line) or w.get(re.sub(r"^([Ss]tep \w+): ", r"\1, ", line))
    assert he, f"no Hebrew for: {line}"
    return RUN.sub(lambda m: LRM + m[0] + LRM, he)


def hebrew(text, w):
    """The English file's text, without its tags and script, in Hebrew, with the Hebrew tags."""
    text = re.split(r"\nTAGS\n", text)[0].rstrip()
    assert len(w["TAGS"]) <= 500
    videos = []
    for part in re.split(r"\n(?==+\n(?:THE FULL )?VIDEO)", text):
        out = "\n".join(line_he(x, w) for x in part.rstrip().split("\n"))
        title, about = out.split("TITLE\n")[1].split("\n\nDESCRIPTION\n")
        assert len(title) <= 100 and len(about) <= 5000 and not re.search("[<>]", out), title
        assert re.findall(r"https://\S+|^\d+:\d\d", out, re.M) == re.findall(r"https://\S+|^\d+:\d\d", part, re.M)
        videos.append(f"{out}\n\nTAGS\n{w['TAGS']}")
    return "\n\n\n".join(videos) + "\n"


if __name__ == "__main__":
    english, table, target = sys.argv[1:4]
    result = hebrew(open(english, encoding="utf-8").read(), words(table))
    open(target, "w", encoding="utf-8").write(result)
    print(target, len(result), "characters")
