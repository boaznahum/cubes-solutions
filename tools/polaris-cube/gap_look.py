"""Pictures to see what shows through the gaps while a corner twists and turns, and a count of the holes.

    python3 gap_look.py OUT_DIR [--px 900] [--samples 8] [--part 1/2]     # --part: to share the work between programs

Draws rest, twist 30 (three sides), twist 45, turn 30, 45 and 60. A hole = background seen inside the puzzle's outline:
pixels that are see-through but not joined to the outside. Prints their number for each picture and paints them red.
"""
import os
import sys

import numpy as np
from PIL import Image
from scipy.ndimage import label

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import real3d as P  # noqa: E402

SHOTS = [("rest", 0, 0, 20, 22), ("twist-30", 30, 0, 20, 22), ("twist-30-left", 30, 0, -28, 24),
         ("twist-30-below", 30, 0, 20, -30), ("twist-24", 24, 0, 20, 22), ("twist-45", 45, 0, 20, 22),
         ("rest-60", 60, 0, 20, 22), ("turn-30", 60, 30, 20, 22), ("turn-45", 60, 45, 20, 22),
         ("turn-60", 60, 60, 20, 22), ("turn-60-left", 60, 60, -28, 24)]


def holes(im, least=0.35):
    """The see-through pixels inside the outline: alpha under 1 - `least`, not joined to the outside."""
    clear = np.array(im)[..., 3] < 255 * (1 - least)
    parts, _ = label(clear)
    rim = np.unique(np.r_[parts[0], parts[-1], parts[:, 0], parts[:, -1]])
    return clear & ~np.isin(parts, rim)


def main():
    out, opt = sys.argv[1], dict(zip(sys.argv[2::2], sys.argv[3::2]))
    os.makedirs(out, exist_ok=True)
    P.build()
    print("built", flush=True)
    k, n = map(int, opt.get("--part", "1/1").split("/"))
    for name, twist, turn, yaw, pitch in SHOTS[k - 1::n]:
        P.pose(twist, ("URF", turn) if turn else None)
        path = os.path.join(out, name + ".png")
        P.render(path, yaw=yaw, pitch=pitch, px=int(opt.get("--px", 900)), samples=int(opt.get("--samples", 8)))
        im = Image.open(path).convert("RGBA")
        h = holes(im)
        ys, xs = np.nonzero(h)
        print(f"{name}: {h.sum()} hole pixels", (int(xs.mean()), int(ys.mean())) if len(xs) else "", flush=True)
        back = Image.new("RGBA", im.size, (255, 0, 160, 255))
        back.alpha_composite(im)
        back.convert("RGB").save(os.path.join(out, name + "-pink.png"))


if __name__ == "__main__":
    main()
