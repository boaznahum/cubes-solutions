"""Look at frames of a realistic video before all its cubes are drawn: draws only the cubes these frames need.

    python3 realistic_look.py part1-story.txt CUBES_DIR OUT.png 10 60 95     # the frames at these seconds (without
                                                                             # the voice), four or fewer on a sheet
"""
import os
import sys

SCRIPT, DIR, OUT, *SECONDS = sys.argv[1:]
sys.argv = ["make.py", SCRIPT, "--real", DIR]
import make as K  # noqa: E402
import realistic as Q  # noqa: E402
from PIL import Image  # noqa: E402

K.VOICE_OFF = True
frames = []
K.play(lambda p, n: frames.extend([p] * n))
want = [frames[int(float(s) * K.FPS)] for s in SECONDS]
missing = [k for k in {k: 0 for p in want for k in Q.cubes(p, K)} if not os.path.exists(Q.file_of(DIR, k))]
if missing:
    sys.argv = ["real3d.py", os.devnull, "solved", "-", "0", str(Q.SIZE), str(Q.SAMPLES)]
    import real3d as R
    Q.draw_missing(R, DIR, missing)
sheet = Image.new("RGB", (1920, 1080))
for i, p in enumerate(want[:4]):
    sheet.paste(Image.frombytes("RGB", (K.OW, K.OH), p()).resize((960, 540), Image.LANCZOS), (i % 2 * 960, i // 2 * 540))
sheet.save(OUT)
