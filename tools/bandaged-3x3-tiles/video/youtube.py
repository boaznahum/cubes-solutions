"""What YouTube needs beside the videos, in both languages: title, description (links, chapter times), tags and subtitles.

    python3 youtube.py            # writes the folder youtube/: nine videos, the full one and the eight parts

For each video, with the names they get in Drive: "1 The story, English title, description, tags.txt", "..., English subtitles.srt",
"..., Hebrew title, description, tags.txt" (the lines of description-he.txt) and "..., Hebrew subtitles.ytt" (hebrew.txt). The times
come from the scripts and the stored voice (sound/), counted in frames, as the films are; nothing is said or drawn. As in
tools/2x2/video/youtube.py.
"""
import json
import os
import sys

import make as K                           # first: it finds tools/ for contact
import contact
import subtitles_he
import youtube_description_he as HE
from full import PARTS
from subtitles import stamp

OUT = os.path.join(K.HERE, "youtube")
SITE = "https://boaznahum.github.io/cubes-solutions/"
URL, APP = SITE + "guides/bandaged-3x3-tiles/", SITE + "apps/bandaged-3x3-tiles/"
TAGS = "#cube #bandagedcube #bicube"
VIDEO_TAGS = ("bicube, bandaged cube, meffert's bandaged cube, bandaged 3x3, how to solve a bicube, how to solve a bandaged cube, "
              "bandaged 3x3 solution, 2x1 tiles, cube solving, cube tutorial, twisty puzzle")      # room left for the Hebrew ones
LABELS = ["0 The full video", "1 The story", "2 Step 1, the shape", "3 The new hold and the loop", "4 Step 2.1, yellow-green-red corner",
          "5 Step 2.2, white-blue-red corner", "6 Step 2.3, yellow-blue-red corner", "7 Step 2.4, white-green-red corner",
          "8 Step 3, the top layer"]
ABOUT = [                                  # title, the place in the guide, what the video shows
    ("the whole solution in short", "story", "The story of the solution: the shape, the bottom layer, the top layer, and one cube solved "
     "from start to end. The next videos go slowly through each step."),
    ("step 1, the shape", "shape", "Most faces of this cube are blocked, most of the time. Step 1 brings the three centres and the single "
     "corner to their places, one after the other. Also what to do when a face can't get free."),
    ("the new hold, and the loop", "the-loop", "For the rest of the solution: how to hold the cube, how we say where a corner lies, and "
     "the loop, the one sequence that does most of the work."),
    ("step 2.1, the yellow-green-red corner", "part-1", "The first corner of the bottom layer: the loop brings it to its launch position, "
     "and from there one move takes it home."),
    ("step 2.2, the white-blue-red corner", "part-2", "The second corner of the bottom layer: how many loops it needs, its launch "
     "position, and the move that takes it home."),
    ("step 2.3, the yellow-blue-red corner", "part-3", "The third corner of the bottom layer, the easiest one: the loop itself brings it "
     "home."),
    ("step 2.4, the white-green-red corner", "part-4", "The last corner of the bottom layer: now with another loop, the top loop, which "
     "moves only the three corners on top."),
    ("step 3, the top layer", "top", "The last three corners come home together, with the top loop, and the cube is solved."),
]
LINKS = [f"The written guide, with every picture: {URL}", f"Cheat sheet to print: {URL}cheat-sheet.html",
         f"The app, for your own cube, step by step: {APP}"]
COMMON = ["", *contact.DESCRIPTION]          # in every description: all guides and applications, the address (#216, #264)


def clock(t):
    t = int(t + 0.01)
    return f"{t // 60}:{t % 60:02}"


def timed(part):
    """(seconds of the film, titles, sentences), each with its second"""
    lengths, frames = json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8")), []
    log = K.play(os.path.join(K.HERE, part + ".txt"), lambda pic, n: frames.append(n), lengths=lengths)[2]
    return sum(frames) / K.FPS, *([(t, w) for t, kind, w in log if kind in k] for k in (("title",), ("text", "clear")))


def subtitles(label, said, length):
    with open(os.path.join(OUT, f"{label}, English subtitles.srt"), "w", encoding="utf-8", newline="\n") as f:
        cues = [(t, min(b, t + 14) - 0.05, w) for (t, w), (b, _) in zip(said, [*said[1:], (length, "")]) if w]      # no words: cleared
        for i, (t, end, w) in enumerate(cues, 1):
            f.write(f"{i}\n{stamp(t)} --> {stamp(end)}\n" + w.replace("|", "\n") + "\n\n")


def chapters(titles, length):
    """YouTube wants the first at 0:00, at least 3, and each 10 seconds or longer."""
    out = []
    for t, words in titles:
        if not out:
            out.append((0, words))
        elif words != out[-1][1] and t - out[-1][0] >= 10 and length - t >= 10:
            out.append((t, words))
    return ["", "Chapters", *[f"{clock(t)} {words}" for t, words in out]] if len(out) >= 3 else []


def entry(label, title, lines, he):
    body = "\n".join(lines)
    assert len(title) <= 100 and len(body) <= 5000 and len(VIDEO_TAGS) + 2 + len(he["TAGS"]) <= 500 and not set("<>") & set(title + body), label
    text = f"TITLE\n{title}\n\nDESCRIPTION\n{body}\n\nTAGS\n{VIDEO_TAGS}\n"
    for lang, words in (("English", text), ("Hebrew", HE.hebrew(text, he))):
        with open(os.path.join(OUT, f"{label}, {lang} title, description, tags.txt"), "w", encoding="utf-8", newline="\r\n") as f:
            f.write(words)


def main():
    page = open(os.path.join(K.HERE, "..", "..", "..", "guides", "bandaged-3x3-tiles", "index.html"), encoding="utf-8").read()
    lost = [a for _, a, _ in ABOUT if f'id="{a}"' not in page]
    if lost:
        sys.exit("the guide has no " + ", ".join(lost))
    os.makedirs(OUT, exist_ok=True)
    he, times = HE.words(os.path.join(K.HERE, "description-he.txt")), [timed(part) for part, _ in PARTS]
    starts = [sum(x[0] for x in times[:i]) for i in range(len(PARTS))]
    total = sum(x[0] for x in times)
    entry(LABELS[0], "How to solve the Bicube (bandaged 3x3): the full solution", [
        "The whole solution of the Bicube, also called Meffert's Bandaged Cube: a 3x3 with long tiles that block most turns. First the "
        "story in short, then every step slowly.", "", *LINKS, *COMMON, "", "Chapters",
        *[f"{clock(t)} {name}" for t, (_, name) in zip(starts, PARTS)], "", TAGS], he)
    subtitles(LABELS[0], [(start + t, w) for start, x in zip(starts, times) for t, w in x[2]], total)
    for i, ((title, anchor, about), (length, titles, said)) in enumerate(zip(ABOUT, times), 1):
        entry(LABELS[i], f"How to solve the Bicube: {title}", [
            about, "", *LINKS, f"This step in the guide: {URL}#{anchor}", *COMMON, *chapters(titles, length),
            "", "The other videos in this series", *[f"Video {j}: {a[0]}" for j, a in enumerate(ABOUT, 1) if j != i], "", TAGS], he)
        subtitles(LABELS[i], said, length)
    subtitles_he.main()
    print(f"wrote {OUT}: {len(LABELS)} videos, " + " + ".join(clock(x[0]) for x in times) + f" = {clock(total)}")


if __name__ == "__main__":
    main()
