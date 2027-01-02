"""The realistic cube beside the drawn one: some pictures of a film, as they will be in it, one under the other.

    python3 compare.py part4-step21.txt CUBES_DIR OUT.png 30 50 75      # the pictures at these seconds; draws the cubes that are missing

Needs bpy, pillow, numpy, and sound/. To see that both have the same tiles, outlines and shadow faces in the same places.
"""
import json
import os
import sys
import time

from PIL import Image

import make as K
import realistic as Q


def main():
    script, folder, out, *seconds = sys.argv[1:]
    os.makedirs(folder, exist_ok=True)
    pics, at = [], [0]
    want = [round(float(x) * K.FPS) for x in seconds]

    def look(pic, n):
        pics.extend(pic for w in want if at[0] <= w < at[0] + n)
        at[0] += n
    part = os.path.splitext(os.path.basename(script))[0]
    K.play(script, look, lengths=json.load(open(os.path.join(K.HERE, "sound", part + ".json"), encoding="utf-8")))
    need = [k for k in dict.fromkeys(k for p in pics for k in Q.cubes(p, K)) if not os.path.exists(Q.file_of(folder, k))]
    stage = Q.Stage(K) if need else None
    for k in need:
        start = time.time()
        stage.draw(k, Q.file_of(folder, k))
        print(f"{time.time() - start:.1f} s", flush=True)
    sheet = Image.new("RGB", (960 * len(pics), 1080))
    for row, K.Real.folder in enumerate((None, folder)):
        K._drawn.clear()                                      # or a soft change would show the drawn cube again
        for i, p in enumerate(pics):
            sheet.paste(Image.frombytes("RGB", (K.OW, K.OH), p()).resize((960, 540)), (960 * i, 540 * row))
    sheet.save(out)


if __name__ == "__main__":
    main()
