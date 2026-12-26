"""The cube pictures of one video: lists them, or draws the ones asked for, with the guide's own realistic.py.

    python3 pictures.py VIDEO_DIR PART FOLDER                    # the names of all its pictures, one a line (no Blender needed)
    python3 pictures.py VIDEO_DIR PART FOLDER 0/3 < names.txt    # draws these names; 0/3, 1/3 and 2/3 together share the work

VIDEO_DIR is tools/GUIDE/video of a copy of the repository, PART a script there without its ".txt". CUBE_GPU=1 draws with the card.
"""
import os
import sys

HOME, PART, FOLDER = os.path.abspath(sys.argv[1]), sys.argv[2], os.path.abspath(sys.argv[3])
SHARE = [int(n) for n in sys.argv[4].split("/")] if len(sys.argv) > 4 else None
ASKED = [n for n in sys.stdin.read().split()] if SHARE else []

os.chdir(HOME)
sys.path[0] = HOME
import realistic as V  # noqa: E402

name_of = V.file_of
seen = {}                                  # the name of each picture of the video, in the order of the video


def file_of(folder, key):
    path = name_of(folder, key)
    seen[os.path.basename(path)[:-4]] = None
    return path


def mine(folder, keys):
    """This run's share of the asked pictures, whole turns together."""
    if set(ASKED) - set(seen):
        sys.exit(f"not a picture of {PART}: {sorted(set(ASKED) - set(seen))[0]}")
    keys = [k for k in keys if os.path.basename(name_of(folder, k))[:-4] in ASKED]
    turns = set(list(dict.fromkeys(k[:2] for k in keys))[SHARE[0]::SHARE[1]])
    return [k for k in keys if k[:2] in turns]


V.file_of = file_of
if hasattr(V, "draw_missing"):             # the 5x5
    draw_some = V.draw_missing
    V.draw_missing = lambda R, folder, keys: draw_some(R, folder, mine(folder, keys))
else:                                      # the 3x3
    draw_some = V.draw_all
    V.draw_all = lambda folder, keys, K: draw_some(folder, mine(folder, keys), K)

sys.argv = ["realistic.py", PART + ".txt", FOLDER, "--half"] + ([] if SHARE else ["--count"])
if SHARE:
    V.main()
else:
    out, sys.stdout = sys.stdout, sys.stderr          # only the names on the standard output
    V.main()
    print("\n".join(seen), file=out)
