"""Joins the four finished parts into the full video: the 3x3's full.py, with the parts of the 2x2. The pictures are copied as they are.

    python3 full.py                 # part1-story-real.mp4 ... part4-step3-real.mp4, beside this file -> full-real.mp4
    python3 full.py --from FOLDER   # the parts lie in FOLDER, with the same names, and full-real.mp4 is written there

It stops if a part is missing, if they are not alike, or if the lengths don't add up. Each part is a chapter. FFMPEG and FFPROBE =
other programs.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = [("part1-story", "The whole method in short"), ("part2-step1", "Step 1: the first layer"),
         ("part3-step2", "Step 2: yellow corners to their places"), ("part4-step3", "Step 3: orient the yellow corners")]


def main():
    spec = importlib.util.spec_from_file_location("full_3x3", os.path.join(HERE, "..", "..", "beginner-3x3", "video", "full.py"))
    join = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(join)
    join.PARTS = PARTS
    join.HERE = os.path.abspath(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else HERE
    join.main("-real.mp4")


if __name__ == "__main__":
    main()
