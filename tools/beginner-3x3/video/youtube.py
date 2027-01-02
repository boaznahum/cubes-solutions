"""What YouTube needs beside the videos: titles, descriptions (links, chapter times) and subtitles in English and Hebrew.

    python3 youtube.py OUTDIR
    python3 youtube.py --hebrew     # only: the sentences of all part*.txt, the new ones too, that have no Hebrew yet

Writes for every video and the full one its text files, with the names they have in Drive ("1 The story, English title,
description, tags.txt" and the Hebrew one, made by tools/youtube_description_he.py from description-he.txt), and PART.en.srt, PART.he.srt and PART.turns.txt (for voice_he.py --turns; YouTube: Subtitles,
Add language, Upload file, With timing). The Hebrew is in hebrew.txt; it stops if a sentence is missing there.

Times come from the scripts and the stored voice (sound/), so nothing is said or drawn; it takes a few seconds. After
tools/bandaged-5x5/video/youtube.py.
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import contact  # noqa: E402
import youtube_description_he as he_text  # noqa: E402
import make as K
from full import PARTS

URL = "https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/"
APP = "https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/"
TAGS = "#cube #3x3cube #beginner"
VIDEO_TAGS = ("3x3 cube, how to solve a cube, cube solving, beginner method, layer by layer, cube tutorial, white cross, yellow cross, "
              "cube for beginners, puzzle tutorial")     # YouTube's Tags box: with the Hebrew ones at most 500 characters
LABELS = ["0 The full video", "1 The story", "2 Step 1, the white cross", "3 Step 2, the white corners", "4 Step 3, the second layer",
          "5 Step 4, the yellow cross", "6 Step 5, the yellow corners in place", "7 Step 6, turn the yellow corners"]     # as in Drive
ABOUT = [                                  # title, the step in the guide, what the video shows
    ("the whole solution in short", "", "The story of the solution: the six steps, the goal of each, and one cube solved from "
     "start to end. The next videos go slowly through each step."),
    ("step 1, the white cross", "cross", "How we write the turns, and how to bring the four white edges to the top. "
     "Where the edge can be, and the moves for each place."),
    ("step 2, the white corners", "corners", "How to put in the four white corners, so that the first layer, the white one, is done. "
     "White in front, on the right, facing down, or the corner on top but wrong."),
    ("step 3, the second layer", "middle", "The cube is turned over: yellow on top, until the end. How to put in the four edges "
     "of the second layer, to the left and to the right, and what to do when an edge is stuck."),
    ("step 4, the yellow cross", "yellow-cross", "How to make the yellow cross from a line, an L or a dot, and how to match the "
     "side colours of its four edges."),
    ("step 5, the yellow corners in place", "corner-places", "How to bring each yellow corner to its own place, and what to do "
     "when no corner is in its place."),
    ("step 6, turn the yellow corners", "twist", "The last step: turn the yellow corners until the cube is solved. One rule, "
     "and one short sequence."),
]
GUIDE = [f"The written guide, with every picture: {URL}", f"Cheat sheet to print: {URL}cheat-sheet.html",
         f"The app, for your own cube, step by step: {APP}"]
COMMON = ["", *contact.DESCRIPTION]          # in every description, before the chapters: all guides and applications, the address (Boaz, 2026-12-28)


def clock(t):
    t = int(t + 0.01)                                         # 533.9999 is 8:54
    return f"{t // 60}:{t % 60:02}"


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def timed(part):
    lengths = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8"))
    seconds, _, log = K.play(os.path.join(K.HERE, part + ".txt"), lengths=lengths)
    return seconds, [(t, words) for t, kind, words in log if kind == "title"], [(t, w) for t, kind, w in log if kind == "text"]


def turns(part):
    """The seconds at which the written turns of a part begin, for voice_he.py --turns."""
    lengths = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8"))
    return [t for t, kind, _ in K.play(os.path.join(K.HERE, part + ".txt"), lengths=lengths)[2] if kind == "turns"]


def turns_file(out, name, when):
    with open(os.path.join(out, name + ".turns.txt"), "w") as f:
        f.write("".join(f"{t:.2f}\n" for t in when))


def hebrew():
    lines = [x for x in open(os.path.join(K.HERE, "hebrew.txt"), encoding="utf-8").read().splitlines() if x and x[0] != "#"]
    return dict(zip(lines[::2], lines[1::2]))


def subtitles(out, name, said, length):
    """said = [(second, English)]. The marks round each Hebrew line keep it right to left, with the full stop on the left."""
    he = hebrew()
    missing = [w for _, w in said if w not in he]
    if missing:
        sys.exit("hebrew.txt has no line for: " + "\n".join(missing))
    for lang in ("en", "he"):
        with open(os.path.join(out, f"{name}.{lang}.srt"), "w", encoding="utf-8", newline="\n") as f:
            for i, (t, w) in enumerate(said):
                end = min(said[i + 1][0] if i + 1 < len(said) else length, t + 12) - 0.05
                lines = w.split("|") if lang == "en" else ["\u202b" + x + "\u202c" for x in he[w].split("|")]
                f.write(f"{i + 1}\n{stamp(t)} --> {stamp(end)}\n" + "\n".join(lines) + "\n\n")


def chapters(titles, length):
    """YouTube wants the first at 0:00, at least 3, and each 10 seconds or longer."""
    out = []
    for t, words in titles:
        if not out:
            out.append((0, words))
        elif words != out[-1][1] and t - out[-1][0] >= 10 and length - t >= 10:
            out.append((t, words))
    return ["", "Chapters", *[f"{clock(t)} {words}" for t, words in out]] if len(out) >= 3 else []


def entry(out, label, title, lines):
    """The English and the Hebrew text file of one video."""
    body, words = "\n".join(lines), he_text.words(os.path.join(K.HERE, "description-he.txt"))
    assert len(title) <= 100 and len(body) <= 5000 and not set("<>") & set(title + body), label      # YouTube's limits
    assert len(f"{VIDEO_TAGS}, {words['TAGS']}") <= 500, "too many tags"
    english = f"TITLE\n{title}\n\nDESCRIPTION\n{body}\n\nTAGS\n{VIDEO_TAGS}\n"
    for lang, text in (("English", english), ("Hebrew", he_text.hebrew(english, words))):
        with open(os.path.join(out, f"{label}, {lang} title, description, tags.txt"), "w", encoding="utf-8", newline="\r\n") as f:
            f.write(text)


def main(out):
    os.makedirs(out, exist_ok=True)
    times = [timed(part) for part, _ in PARTS]
    starts = [sum(x[0] for x in times[:i]) for i in range(len(PARTS))]
    total = sum(x[0] for x in times)
    entry(out, LABELS[0], "How to solve the 3x3 cube: the full solution, step by step", [
        "The whole beginner solution of the 3x3 cube, layer by layer: first the story in short, then every step slowly, "
        "with every case.", "", *GUIDE, *COMMON, "", "Chapters", *[f"{clock(t)} {name}" for t, (_, name) in zip(starts, PARTS)], "", TAGS])
    for i, ((part, _), (title, anchor, about), (length, titles, said)) in enumerate(zip(PARTS, ABOUT, times), 1):
        subtitles(out, part + "-real", said, length)
        turns_file(out, part + "-real", turns(part))
        lines = [about, "", *GUIDE, *([f"This step in the guide: {URL}#{anchor}"] if anchor else []), *COMMON, *chapters(titles, length),
                 "", "The other videos in this series",
                 *[f"Video {j}: {a[0]}" for j, a in enumerate(ABOUT, 1) if j != i], "", TAGS]
        entry(out, LABELS[i], f"How to solve the 3x3 cube: {title}", lines)
    turns_file(out, "full-real", [start + t for start, (part, _) in zip(starts, PARTS) for t in turns(part)])
    subtitles(out, "full-real", [(start + t, w) for start, x in zip(starts, times) for t, w in x[2]], total)
    print(f"wrote {out}: titles, descriptions and subtitles of {len(LABELS)} videos, {clock(total)} in all")


def without_hebrew():
    he, scripts = hebrew(), sorted(f for f in os.listdir(K.HERE) if f.startswith("part") and f.endswith(".txt"))
    said = [ln[5:].strip() for f in scripts for ln in open(os.path.join(K.HERE, f), encoding="utf-8") if ln.startswith("text ")]
    missing = [w for w in dict.fromkeys(said) if w not in he]
    print("\n".join(missing) or f"every sentence of {len(scripts)} scripts has its Hebrew")
    sys.exit(bool(missing))


if __name__ == "__main__":
    if sys.argv[1] == "--hebrew":
        without_hebrew()
    main(sys.argv[1])
