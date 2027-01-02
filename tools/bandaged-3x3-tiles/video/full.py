"""Joins the eight finished parts into the full video: the 3x3's full.py, with the parts of the Bicube. The pictures are copied as they are.

    python3 full.py --from FOLDER   # FOLDER/part1-story.mp4 ... part8-step3.mp4 -> FOLDER/full.mp4
    python3 full.py --real --from FOLDER   # part1-story-real.mp4 ... -> full-real.mp4

It stops if a part is missing, if they are not alike, or if the lengths don't add up. Each part is a chapter. FFMPEG and FFPROBE =
other programs.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PARTS = [("part1-story", "The whole solution in short"), ("part2-step1", "Step 1: the shape"),
         ("part3-loop", "The new hold, and the loop"), ("part4-step21", "Step 2.1: the yellow-green-red corner"),
         ("part5-step22", "Step 2.2: the white-blue-red corner"), ("part6-step23", "Step 2.3: the yellow-blue-red corner"),
         ("part7-step24", "Step 2.4: the white-green-red corner"), ("part8-step3", "Step 3: the top layer")]


def main():
    spec = importlib.util.spec_from_file_location("full_3x3", os.path.join(HERE, "..", "..", "beginner-3x3", "video", "full.py"))
    join = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(join)
    join.PARTS = PARTS
    join.HERE = os.path.abspath(sys.argv[sys.argv.index("--from") + 1]) if "--from" in sys.argv else HERE
    join.main("-real.mp4" if "--real" in sys.argv else ".mp4")


if __name__ == "__main__":
    main()
