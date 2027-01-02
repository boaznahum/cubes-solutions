"""What YouTube needs beside each video: one text file (title, description with links and chapters, tags, script), and subtitles.

    python3 youtube.py OUTDIR [part8-step6b ...]     # all nine parts, or these
    python3 youtube.py OUTDIR step2-advanced-1       # a video beside the nine (EXTRA)
    python3 youtube.py OUTDIR full                   # all nine joined: the video, its text and its subtitles
    python3 youtube.py OUTDIR full --real            # the same with the realistic videos (PART-real.mp4)
    python3 youtube.py OUTDIR full --real --old-sound     # on a computer without the voice (FFMPEG=... if it isn't on the PATH)
    python3 youtube.py OUTDIR full --old-sound --text     # only the full video's text and subtitles, without the mp4 files

Writes "8 Step 6b, the white edges.txt" and ".srt" (upload it under Subtitles, "With timing"). Times come from the
scripts and the stored voice lines, so nothing is said or drawn again. "full" needs all nine mp4 files; the joined
video is too big for GitHub (100 MB), so it is kept in Drive only.
"""
import multiprocessing
import os
import re
import shutil
import subprocess
import sys

FFMPEG = os.environ.get("FFMPEG", "ffmpeg")
OLD = "--old-sound" in sys.argv          # a computer without the voice: the lengths from voice_lengths.json
TEXT = "--text" in sys.argv              # the lengths of the parts from their scripts, nothing is joined
REAL = "-real" if "--real" in sys.argv else ""
OUT, ONLY = sys.argv[1], [a for a in sys.argv[2:] if a not in ("--real", "--old-sound", "--text")]
sys.argv = ["make.py", os.devnull, "--check"]
import make as K  # noqa: E402
import contact  # noqa: E402  (make.py knows the way to tools/)

K.OLD_SOUND = OLD

URL = "https://boaznahum.github.io/cubes-solutions/guides/bandaged-5x5/"
PARTS = [
    ("part1-story", "1 The story", "the story of the solution, in 3 minutes", "",
     "Video 1 of 9: the story, a quick look at the main steps, 3 minutes. Each step, its goal, and how the cube gets "
     "there. The next 8 videos go slowly through each step."),
    ("part2-step1", "2 Step 1, the yellow layer", "step 1, the yellow layer", "step1",
     "How to see a big 3x3 in the 5x5, why we turn two layers together, and how to build the yellow layer."),
    ("part3-step2", "3 Step 2, the long tiles up", "step 2, the long tiles up", "step2",
     "Step 2 of the bandaged 5x5 cube: bring the 8 long tiles up, next to yellow. One recipe that is the same for every "
     "position, 11 cases to look up, and three whole solves of this step, on real scrambled cubes."),
    ("part4-step3", "4 Step 3, the long tiles home", "step 3, the long tiles home", "step3",
     "How to bring each long tile to the face of its own colour, with a few swaps."),
    ("part5-step4", "5 Step 4, the yellow centres", "step 4, the yellow centres", "step4",
     "How to make the 8 small pieces inside the yellow face yellow. Four cases to remember."),
    ("part6-step5", "6 Step 5, finish the 3x3", "step 5, finish the big 3x3", "step5",
     "The cube is turned over. The rest of the big 3x3 is solved like a normal 3x3, with two-layer turns."),
    ("part7-step6a", "7 Step 6a, the side edges", "step 6a, the side edges", "step6a",
     "The first of the three last parts: the upper halves of the four side edges. Two cases, mirror images."),
    ("part8-step6b", "8 Step 6b, the white edges", "step 6b, the white edges and parity", "step6b",
     "The halves of the four white edges, and what to do when two halves are left swapped (parity)."),
    ("part9-step6c", "9 Step 6c, the last centres", "step 6c, the last centres", "step6c",
     "The last small centres, one side face at a time, until the cube is solved."),
]
# Beside the nine: made by name only, not in the full video.
EXTRA = [("step2-advanced-1", "Step 2 cases, advanced 1", "step 2 cases, advanced 1", "step2",
          "The cases of step 2 that come up less often: blue (case 9) and grey (cases 10 and 11). Six real cubes, from easy "
          "to hard, with the search for the cases and the reasons why a case doesn't fit. For you if you know step 2.")]
MORE = {"step5": [("The 3x3 beginner guide (its steps 3 to 6)", "https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/")]}


def clock(t, srt=False):
    ms = round(t * 1000)
    if srt:
        return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"
    return f"{int(t) // 60}:{int(t) % 60:02}"


def write(label, title, body, said, script, length):
    assert len(title) <= 100 and len(body) <= 5000 and not set("<>") & set(title + body), label  # YouTube's limits
    base = os.path.join(OUT, label)
    with open(base + ".txt", "w", encoding="utf-8") as f:
        f.write(f"TITLE\n{title}\n\nDESCRIPTION\n{body}\n\n\nTAGS\n{VIDEO_TAGS}\n\n\nSCRIPT\n{script}")
    with open(base + ".srt", "w", encoding="utf-8") as f:
        for i, (t, w) in enumerate(said):
            end = min(said[i + 1][0] if i + 1 < len(said) else length, t + 12) - 0.05
            f.write(f"{i + 1}\n{clock(t, True)} --> {clock(end, True)}\n" + w.replace("|", "\n") + "\n\n")


def step2_words():
    """The recipe, the cases and the notation, for the description of the step 2 video."""
    import step2_cases
    cases = [(step2_cases.CASES[f"{n}-R"], step2_cases.CASES[f"{n}-L"]) for n in range(1, 12)]
    links = open(os.path.join(K.HERE, "part3-step2-links.txt"), encoding="utf-8").read().split("\n\n")[-1]
    return ["", "The recipe, the same for every case", "1. Colour: green, then blue, then grey.",
            "2. Side: hold one side in front, yellow on top. y turns to the next side.", "3. Dw: four positions of the bottom two layers.",
            "4. Source: every long tile that is down and shows in front. Does its case fit?",
            "Three checks: Cyan: free? Purple: free? Red: all empty?", "It fits: do the moves, and start again with green.",
            "", "The cases: moves / mirror moves",
            *[f"{a['num']} ({a['colour']}) {a['title']}: {a['moves']} / {b['moves']}" for a, b in cases],
            "", "Every case in the guide", *links.strip().split("\n"),
            "", "Notation", "Capital letter with w: two layers together. Rw is the two right layers, Dw the two bottom layers.",
            "Small letter: only the second layer. r is the second layer from the right.",
            "y: the whole cube turns like U, the right face comes to the front. ' is the other way, 2 is twice."]


def timed(part):
    """(length, [(second, title / text / do, words)]) of one part."""
    K.SCRIPT = os.path.join(K.HERE, part[0] + ".txt")
    return K.play(None), list(K.LOG)


def script(log, start=0):
    return "".join({"title": f"\n{clock(start + t)}  {w.upper()}\n", "text": w.replace("|", " ") + "\n",
                    "do": f"    Moves: {w}\n"}[cmd] for t, cmd, w in log)


FULL = [((p[0] + "-short") if p[0] == "part3-step2" else "full-" + p[0],) + p[1:] for p in PARTS]
# step2_short.py: step 2 without its opening and "More cubes"; full_parts.py: the others with the voice Umbriel
GUIDE = [f"The written guide, with every picture: {URL}", f"Cheat sheet to print: {URL}cheat-sheet.html",
         "The app, for your own cube, step by step: https://boaznahum.github.io/cubes-solutions/apps/bandaged-5x5-step2/"]
TAGS = "#cube #bandagedcube #5x5cube"
VIDEO_TAGS = "bandaged cube, bandaged 5x5, 5x5 cube, cube solving, puzzle tutorial, how to solve, twisty puzzle"     # YouTube's Tags box


def one(part):
    name, label, title, anchor, about = part
    length, log = timed(part)
    chapters = []                          # YouTube wants the first at 0:00, at least 3, each 10 seconds or more
    for t, cmd, words in log:
        if cmd == "title" and (not chapters or words != chapters[-1][1]):
            if chapters and t - chapters[-1][0] < 10:
                if words[:4] == "Case":    # a case must have its chapter: it takes the place of the short one before it
                    chapters[-1] = (chapters[-1][0], words)
                continue
            chapters.append((t if chapters else 0, words))
    if len(chapters) > 1 and length - chapters[-1][0] < 10:
        chapters.pop()
    lines = [about, "", *GUIDE]
    if anchor:
        lines.insert(3, f"This step in the guide: {URL}#{anchor}")
    lines += [f"{a}: {b}" for a, b in MORE.get(anchor, [])]
    lines += ["", *contact.DESCRIPTION]     # in every description (Boaz, 2026-12-28)
    if anchor == "step2":
        lines += step2_words()
    if len(chapters) >= 3:
        lines += ["", "Chapters of this video", *[f"{clock(t)} {w}" for t, w in chapters]]
    lines += ["", "The other videos in this series"]    # "Video 2: ...", so it can't be read as chapters
    lines += ["Video " + p[1].replace(" ", ": ", 1) for p in PARTS if p[0] != name] + ["", TAGS]
    said = [(t, w) for t, cmd, w in log if cmd == "text"]
    write(label, f"Bandaged 5x5 cube: {title}", "\n".join(lines), said, script(log), length)
    return f"{label}: {clock(length)}, {len(chapters)} chapters, {len(said)} subtitles"


def seconds(film):
    """How long a video is. Without ffprobe: from ffmpeg, to 1/100 s."""
    if shutil.which("ffprobe"):
        return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", film]))
    words = subprocess.run([FFMPEG, "-i", film], stderr=subprocess.PIPE, encoding="utf-8").stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", words).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def full(logs):
    """All the parts in one video, one chapter per part."""
    label, start, chapters, said, text = "0 The full video", 0.0, [], [], ""
    films = [os.path.join(K.HERE, p[0] + REAL + ".mp4") for p in FULL]
    for part, film, (length, log) in zip(FULL, films, logs):
        real = length if TEXT else seconds(film)
        assert abs(real - length) < 1.5, f"{part[0]}: the video is {real:.1f} s, its script {length:.1f} s"
        chapters.append((start, part[1].split(" ", 1)[1]))
        said += [(start + t, w) for t, cmd, w in log if cmd == "text"]
        text += f"\n\n===== {part[1]} =====\n" + script(log, start)
        start += real
    lines = ["The whole solution of the bandaged 5x5 cube: first the story in 3 minutes, then every step slowly.", "",
             *GUIDE, *[f"{p[1].split(' ', 1)[1]}: {URL}#{p[3]}" for p in PARTS if p[3]],
             *[f"{a}: {b}" for m in MORE.values() for a, b in m],
             "", *contact.DESCRIPTION, "", "Chapters", *[f"{clock(t)} {w}" for t, w in chapters], "", TAGS]
    write(label, "Bandaged 5x5 cube: the full solution, step by step", "\n".join(lines), said, text, start)
    if TEXT:
        return f"{label}: {clock(start)}, {len(said)} subtitles, no video joined"
    films_txt = os.path.join(OUT, "films.lst")
    with open(films_txt, "w", encoding="utf-8") as f:
        f.writelines(f"file '{x}'\n" for x in films)
    out = os.path.join(OUT, label + ".mp4")
    subprocess.check_call([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", films_txt, "-c", "copy",
                           "-movflags", "+faststart", out])
    os.remove(films_txt)
    return f"{label}: {clock(start)}, {len(said)} subtitles, {os.path.getsize(out) / 1e6:.0f} MB"


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    with multiprocessing.get_context("fork").Pool(4) as pool:
        if ONLY == ["full"]:
            print(full(pool.map(timed, FULL, chunksize=1)))
        else:
            for ln in pool.imap(one, [p for p in PARTS + EXTRA if p[0] in (ONLY or [q[0] for q in PARTS])], chunksize=1):
                print(ln)
