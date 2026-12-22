"""The document for YouTube: the title and the description, with links and chapter times, of every video and of the full one.

    python3 youtube.py "OUTDIR/Titles and descriptions.txt"

Times come from the scripts and the stored voice (sound/), so nothing is said or drawn; it takes a few seconds. After
tools/bandaged-5x5/video/youtube.py.
"""
import json
import os
import sys

import make as K
from full import PARTS

URL = "https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/"
TAGS = "#cube #3x3cube #beginner"
ABOUT = [                                  # title, the step in the guide, what the video shows
    ("the whole solution in short", "", "The story of the solution: the six steps, the goal of each, and one cube solved from "
     "start to end. The next videos go slowly through each step."),
    ("step 1, the white cross", "cross", "How we write the turns, and how to bring the four white edges to the top. "
     "Where the edge can be, and the moves for each place."),
    ("step 2, the white corners", "corners", "How to put in the four white corners, so that the white layer is done. "
     "White in front, on the right, facing down, or the corner on top but wrong."),
    ("step 3, the middle layer", "middle", "The cube is turned over: yellow on top, until the end. How to put in the four edges "
     "of the middle layer, to the left and to the right, and what to do when an edge is stuck."),
    ("step 4, the yellow cross", "yellow-cross", "How to make the yellow cross from a line, an L or a dot, and how to match the "
     "side colours of its four edges."),
    ("step 5, the yellow corners in place", "corner-places", "How to bring each yellow corner to its own place, and what to do "
     "when no corner is in its place."),
    ("step 6, turn the yellow corners", "twist", "The last step: turn the yellow corners until the cube is solved. One rule, "
     "and one short sequence."),
]
GUIDE = [f"The written guide, with every picture: {URL}", f"Cheat sheet to print: {URL}cheat-sheet.html"]


def clock(t):
    return f"{int(t) // 60}:{int(t) % 60:02}"


def timed(part):
    lengths = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8"))
    seconds, _, log = K.play(os.path.join(K.HERE, part + ".txt"), lengths=lengths)
    return seconds, [(t, words) for t, kind, words in log if kind == "title"]


def chapters(titles, length):
    """YouTube wants the first at 0:00, at least 3, and each 10 seconds or longer."""
    out = []
    for t, words in titles:
        if not out:
            out.append((0, words))
        elif words != out[-1][1] and t - out[-1][0] >= 10 and length - t >= 10:
            out.append((t, words))
    return ["", "Chapters", *[f"{clock(t)} {words}" for t, words in out]] if len(out) >= 3 else []


def entry(name, title, lines):
    body = "\n".join(lines)
    assert len(title) <= 100 and len(body) <= 5000 and not set("<>") & set(title + body), name      # YouTube's limits
    return f"{'=' * 70}\n{name}\n{'=' * 70}\n\nTITLE\n{title}\n\nDESCRIPTION\n{body}\n"


def main(out):
    times = [timed(part) for part, _ in PARTS]
    starts = [sum(s for s, _ in times[:i]) for i in range(len(PARTS))]
    total = sum(s for s, _ in times)
    text = [entry(f"THE FULL VIDEO ({clock(total)}), full-real.mp4", "How to solve the 3x3 cube: the full solution, step by step", [
        "The whole beginner solution of the 3x3 cube, layer by layer: first the story in short, then every step slowly, "
        "with every case.", "", *GUIDE, "", "Chapters", *[f"{clock(t)} {name}" for t, (_, name) in zip(starts, PARTS)], "", TAGS])]
    for i, ((part, _), (title, anchor, about), (length, titles)) in enumerate(zip(PARTS, ABOUT, times), 1):
        lines = [about, "", *GUIDE, *([f"This step in the guide: {URL}#{anchor}"] if anchor else []), *chapters(titles, length),
                 "", "The other videos in this series",
                 *[f"Video {j}: {a[0]}" for j, a in enumerate(ABOUT, 1) if j != i], "", TAGS]
        text.append(entry(f"VIDEO {i} ({clock(length)}), {part}-real.mp4", f"How to solve the 3x3 cube: {title}", lines))
    with open(out, "w", encoding="utf-8", newline="\r\n") as f:
        f.write("\n\n".join(text))
    print(f"wrote {out}: {len(text)} videos, {clock(total)} in all")


if __name__ == "__main__":
    main(sys.argv[1])
