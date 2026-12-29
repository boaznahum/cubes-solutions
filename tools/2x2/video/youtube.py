"""What YouTube needs beside the videos: title, description (links, chapter times), tags and subtitles, English only so far.

    python3 youtube.py youtube      # writes the folder youtube/

For every part and the full video "1 The story, English title, description, tags.txt" and "1 The story, English subtitles.srt", with
the names they get in Drive. The times come from the scripts and the stored voice (sound/), counted in frames, as the films are; nothing
is said or drawn. After tools/beginner-3x3/video/youtube.py. The Hebrew comes when hebrew.txt is final.
"""
import json
import os
import sys

import make as K                           # first: it finds tools/ for contact
import contact
from full import PARTS
from subtitles import stamp

URL = "https://boaznahum.github.io/cubes-solutions/guides/2x2/"
APP = "https://boaznahum.github.io/cubes-solutions/apps/2x2/"
TAGS = "#cube #2x2cube #beginner"
VIDEO_TAGS = ("2x2 cube, how to solve a 2x2 cube, how to solve a cube, cube solving, beginner method, layer by layer, cube tutorial, "
              "2x2 parity, cube for beginners, puzzle tutorial")          # YouTube's Tags box, room left for the Hebrew ones
LABELS = ["0 The full video", "1 The story", "2 Step 1, the first layer", "3 Step 2, yellow corners to their places",
          "4 Step 3, orient the yellow corners"]
ABOUT = [                                  # title, the step in the guide, what the video shows
    ("the whole solution in short", "", "The story of the solution: the three steps, the goal of each, and one cube solved from "
     "start to end. The next videos go slowly through each step."),
    ("step 1, the first layer", "white", "How to put the four white corners together, so that the first layer, the white one, is done. "
     "White in front, on the right, facing down, or the corner on top but wrong."),
    ("step 2, yellow corners to their places", "places", "The cube is turned over: yellow on top, until the end. How to see if a corner "
     "is in its place, how to move the other three, and what to do when two corners are swapped (parity). One sequence is enough."),
    ("step 3, orient the yellow corners", "orient", "The last step: turn the yellow corners until the cube is solved. One rule, "
     "and one short sequence."),
]
LINKS = [f"The written guide, with every picture: {URL}", f"Cheat sheet to print: {URL}cheat-sheet.html",
         f"The app, for your own cube, step by step: {APP}"]
COMMON = ["", *contact.DESCRIPTION]          # in every description: all guides and applications, the address (Boaz, 2026-12-28)


def clock(t):
    t = int(t + 0.01)
    return f"{t // 60}:{t % 60:02}"


def timed(part):
    """(seconds of the film, titles, sentences), each with its second"""
    lengths, frames = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8")), []
    log = K.play(os.path.join(K.HERE, part + ".txt"), lambda pic, n: frames.append(n), half=True, lengths=lengths)[2]
    return sum(frames) / K.FPS, *([(t, w) for t, kind, w in log if kind == k] for k in ("title", "text"))


def subtitles(out, label, said, length):
    with open(os.path.join(out, f"{label}, English subtitles.srt"), "w", encoding="utf-8", newline="\n") as f:
        for i, (t, w) in enumerate(said):
            end = min(said[i + 1][0] if i + 1 < len(said) else length, t + 12) - 0.05
            f.write(f"{i + 1}\n{stamp(t)} --> {stamp(end)}\n" + w.replace("|", "\n") + "\n\n")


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
    assert len(title) <= 100 and len(body) <= 5000 and len(VIDEO_TAGS) <= 400 and not set("<>") & set(title + body), label
    with open(os.path.join(out, f"{label}, English title, description, tags.txt"), "w", encoding="utf-8", newline="\r\n") as f:
        f.write(f"TITLE\n{title}\n\nDESCRIPTION\n{body}\n\nTAGS\n{VIDEO_TAGS}\n")


def main(out):
    page = open(os.path.join(K.HERE, "..", "..", "..", "guides", "2x2", "index.html"), encoding="utf-8").read()
    lost = [a for _, a, _ in ABOUT if a and f'id="{a}"' not in page]
    if lost:
        sys.exit("the guide has no " + ", ".join(lost))
    os.makedirs(out, exist_ok=True)
    times = [timed(part) for part, _ in PARTS]
    starts = [sum(x[0] for x in times[:i]) for i in range(len(PARTS))]
    total = sum(x[0] for x in times)
    entry(out, LABELS[0], "How to solve the 2x2 cube: the full solution, step by step", [
        "The whole beginner solution of the 2x2 cube, in three steps: first the story in short, then every step slowly, "
        "with every case.", "", *LINKS, *COMMON, "", "Chapters", *[f"{clock(t)} {name}" for t, (_, name) in zip(starts, PARTS)], "", TAGS])
    subtitles(out, LABELS[0], [(start + t, w) for start, x in zip(starts, times) for t, w in x[2]], total)
    for i, ((title, anchor, about), (length, titles, said)) in enumerate(zip(ABOUT, times), 1):
        entry(out, LABELS[i], f"How to solve the 2x2 cube: {title}", [
            about, "", *LINKS, *([f"This step in the guide: {URL}#{anchor}"] if anchor else []), *COMMON, *chapters(titles, length),
            "", "The other videos in this series", *[f"Video {j}: {a[0]}" for j, a in enumerate(ABOUT, 1) if j != i], "", TAGS])
        subtitles(out, LABELS[i], said, length)
    print(f"wrote {out}: {len(LABELS)} videos, " + " + ".join(clock(x[0]) for x in times) + f" = {clock(total)}")


if __name__ == "__main__":
    main(sys.argv[1])
