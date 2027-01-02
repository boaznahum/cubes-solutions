"""The full video: the five parts joined, each part a chapter. Nothing is drawn again.

    python3 full.py --check        # every part's moves, and that each begins with the Skewb that the one before left
    python3 full.py FOLDER         # FOLDER/part1-story.mp4 ... part5-step4.mp4 -> FOLDER/full.mp4

It stops if a part is missing, or if the lengths don't add up.
"""
import os
import re
import subprocess
import sys
import tempfile

import make as K

PARTS = [("part1-story", "The story"), ("part2-step1", "Step 1: the white face"), ("part3-step2", "Step 2: the yellow corners"),
         ("part4-step3", "Step 3: the yellow centre"), ("part5-step4", "Step 4: the last centres")]
ENDS = {"part1-story": "solve_step4", "part2-step1": "solve_step1", "part3-step2": "solve_step2", "part4-step3": "solve_step3",
        "part5-step4": "solve_step4"}
BEGINS = {"part3-step2": "solve_step1", "part4-step3": "solve_step2", "part5-step4": "solve_step3"}       # the first Skewb of a part


def check():
    total = 0
    for part, _ in PARTS:
        cubes = []
        total += K.play(os.path.join(K.HERE, part + ".txt"), lambda pic, n: cubes.append(K.last_of(pic).args[0]["state"]))[0]
        if cubes[-1] != K.start(ENDS[part]) or cubes[0] != K.start(BEGINS.get(part, "solved")):
            sys.exit(f"{part}: it doesn't begin or end with the Skewb of solve.txt")
    print(f"ok  one solve through all parts, {int(total) // 60}:{int(total) % 60:02d}")


def seconds(path):
    """By ffmpeg itself: not every computer has ffprobe."""
    said = subprocess.run(["ffmpeg", "-i", path], stderr=subprocess.PIPE, text=True, errors="replace").stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", said).groups()
    return int(h) * 3600 + int(m) * 60 + float(s)


def main(folder):
    films = [os.path.join(os.path.abspath(folder), part + ".mp4") for part, _ in PARTS]
    out = os.path.join(folder, "full.mp4")
    with tempfile.TemporaryDirectory() as d:
        names = os.path.join(d, "parts.txt")
        with open(names, "w", encoding="utf-8") as f:
            f.write("".join(f"file '{p}'\n" for p in films))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", names, "-c", "copy", "-movflags",
                        "+faststart", out], check=True)
    whole = sum(map(seconds, films))
    if abs(seconds(out) - whole) > 0.5:
        sys.exit(f"the full video lasts {seconds(out):.1f} s, its parts {whole:.1f} s")
    print(f"wrote {out}, {whole:.1f} s")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check() if sys.argv[1] == "--check" else main(sys.argv[1])
