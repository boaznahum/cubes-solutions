"""What YouTube needs beside the videos: title, description (links, chapter times), tags and subtitles, in English and Hebrew.

    python3 youtube.py youtube      # writes the folder youtube/

For every part and the full video, with the names they get in Drive. The Hebrew comes from hebrew.txt and description-he.txt. As long as
there is no voice the times are guessed (make.py): run it again when the voice is there. After tools/2x2x3/video/youtube.py.
"""
import os
import sys
import tempfile

import make as K                           # first: it finds tools/ for contact
import contact
import srt_to_ytt
import youtube_description_he as HE
from full import PARTS

URL = "https://boaznahum.github.io/cubes-solutions/guides/skewb/"
APP = "https://boaznahum.github.io/cubes-solutions/apps/skewb/"
TAGS = "#skewb #cube #twistypuzzle #beginner"
VIDEO_TAGS = ("skewb, how to solve a skewb, skewb tutorial, skewb for beginners, skewb solution, sledgehammer, skewb centres, twisty puzzle, "
              "beginner method, cube tutorial")          # YouTube's Tags box, room left for the Hebrew ones
LABELS = ["0 The full video", "1 The story", "2 Step 1, the white face", "3 Step 2, the yellow corners", "4 Step 3, the yellow centre",
          "5 Step 4, the last centres"]
ABOUT = [                                  # title, the step in the guide, what the video shows
    ("the whole solution in short", "", "The story of the solution: the four steps, the goal of each, and one Skewb solved from start to "
     "end. The next videos go slowly through each step."),
    ("step 1, the white face", "step1", "How to hold the Skewb, the four moves, and how to bring in the four white corners, one after the "
     "other: from every place, and the two ways to twist a corner."),
    ("step 2, the yellow corners", "step2", "Four short moves, the sledgehammer, turn the yellow corners: when two show yellow on top, and "
     "when none does."),
    ("step 3, the yellow centre", "step3", "The star algorithm brings the yellow centre to the top: the sledgehammer, half round, and the "
     "sledgehammer again. It moves three centres and no corner."),
    ("step 4, the last centres", "step4", "The same moves, with the Skewb on its side, solve the last centres: when one matches, with or "
     "without half round, and when none matches."),
]
LINKS = [f"The written guide, with every picture: {URL}", f"Cheat sheet to print: {URL}cheat-sheet.html",
         f"The app, for your own Skewb, step by step: {APP}"]


def clock(t):
    t = int(t + 0.01)
    return f"{t // 60}:{t % 60:02}"


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def timed(part):
    """(seconds of the film, titles, sentences), each with its second."""
    length, log = K.play(os.path.join(K.HERE, part + ".txt"))
    return length, *([(t, w) for t, kind, w in log if kind == k] for k in ("title", "text"))


def srt(path, said, length, words):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        for i, (t, w) in enumerate(said):
            end = min(said[i + 1][0] if i + 1 < len(said) else length, t + 12) - 0.05
            f.write(f"{i + 1}\n{stamp(t)} --> {stamp(end)}\n" + words(w) + "\n\n")


def subtitles(out, label, said, length):
    srt(os.path.join(out, f"{label}, English subtitles.srt"), said, length, lambda w: w.replace("|", "\n"))
    with tempfile.TemporaryDirectory() as d:
        he = os.path.join(d, "he.srt")
        # the marks round each line keep it right to left, with the full stop on the left
        srt(he, said, length, lambda w: "\n".join("\u202b" + x + "\u202c" for x in K.hebrew()[w].split("|")))
        assert srt_to_ytt.convert(he, os.path.join(out, f"{label}, Hebrew subtitles.ytt")) == len(said)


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
    body = "\n".join(lines)
    table = HE.words(os.path.join(K.HERE, "description-he.txt"))
    assert len(title) <= 100 and len(body) <= 5000 and len(VIDEO_TAGS) + 2 + len(table["TAGS"]) <= 500 and not set("<>") & set(title + body), label
    english = f"TITLE\n{title}\n\nDESCRIPTION\n{body}\n\nTAGS\n{VIDEO_TAGS}\n"
    for lang, text in (("English", english), ("Hebrew", HE.hebrew(english, table))):
        with open(os.path.join(out, f"{label}, {lang} title, description, tags.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


def main(out):
    page = open(os.path.join(K.GUIDE, "index.html"), encoding="utf-8").read()
    lost = [a for _, a, _ in ABOUT if a and f'id="{a}"' not in page]
    if lost:
        sys.exit("the guide has no " + ", ".join(lost))
    os.makedirs(out, exist_ok=True)
    times = [timed(part) for part, _ in PARTS]
    starts = [sum(x[0] for x in times[:i]) for i in range(len(PARTS))]
    total = sum(x[0] for x in times)
    common = ["", *contact.DESCRIPTION]    # in every description: all guides and applications, the address (Boaz, 2026-12-28)
    entry(out, LABELS[0], "How to solve the Skewb: the full solution, step by step", [
        "The whole beginner solution of the Skewb, in four steps: first the story in short, then every step slowly, with every case.", "", *LINKS, *common, "", "Chapters", *[f"{clock(t)} {name}" for t, (_, name) in zip(starts, PARTS)], "", TAGS])
    subtitles(out, LABELS[0], [(start + t, w) for start, x in zip(starts, times) for t, w in x[2]], total)
    for i, ((title, anchor, about), (length, titles, said)) in enumerate(zip(ABOUT, times), 1):
        entry(out, LABELS[i], f"How to solve the Skewb: {title}", [
            about, "", *LINKS, *([f"This step in the guide: {URL}#{anchor}"] if anchor else []), *common, *chapters(titles, length),
            "", "The other videos in this series", *[f"Video {j}: {a[0]}" for j, a in enumerate(ABOUT, 1) if j != i], "", TAGS])
        subtitles(out, LABELS[i], said, length)
    print(f"wrote {out}: {len(LABELS)} videos, " + " + ".join(clock(x[0]) for x in times) + f" = {clock(total)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
