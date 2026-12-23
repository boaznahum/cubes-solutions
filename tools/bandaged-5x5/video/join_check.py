"""Is the joined video exactly its nine parts, one after another? Decodes both and compares every frame.

    python3 join_check.py "OUTDIR/0 The full video.mp4" [--real]      # about 5 minutes for the realistic one

(The stored data of the keyframes may differ: joining puts the video's settings into them. The pictures may not.)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
END = "-real.mp4" if "--real" in sys.argv else ".mp4"
PARTS = [os.path.join(HERE, f) for f in sorted(os.listdir(HERE)) if f[:4] == "part" and f.endswith(END) and
         (END != ".mp4" or not f.endswith("-real.mp4"))]


def frames(files):
    for f in files:
        run = subprocess.Popen(["ffmpeg", "-v", "error", "-i", f, "-map", "0:v", "-f", "framemd5", "-"], stdout=subprocess.PIPE, text=True)
        for line in run.stdout:
            if line[0] != "#":
                yield line.rsplit(",", 1)[1].strip()
        if run.wait():
            sys.exit(f"{f}: damaged")


PARTS.remove(os.path.join(HERE, "part3-step2" + END))     # the full video has part3-step2-short
assert len(PARTS) == 9, PARTS
total = wrong = 0
one, two = frames([sys.argv[1]]), frames(PARTS)
for a in one:
    total += 1
    wrong += a != next(two, None)
wrong += sum(1 for _ in two)
print(f"{total} frames, {wrong} different")
