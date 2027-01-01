"""Which subtitles are too wide: a second line over 870 reaches the address in the corner, any line over 1200 the edge. Exit 1 if one is.

    python3 subtitle_width.py        # all part*.txt here, a second
"""
import glob
import os
import sys

import make as K

bad = 0
for path in sorted(glob.glob(os.path.join(K.HERE, "part*.txt"))):
    for no, line in enumerate(open(path, encoding="utf-8"), 1):
        if line.startswith("text "):
            for i, row in enumerate(line[5:].rstrip("\n").split("|")):
                wide = K.font(29).getlength(row) / K.SS
                if wide > (870 if i else 1200):
                    bad += 1
                    print(f"{os.path.basename(path)} line {no}: {wide:.0f} wide: {row}")
print("ok  no subtitle is too wide" if not bad else f"{bad} too wide")
sys.exit(bool(bad))
