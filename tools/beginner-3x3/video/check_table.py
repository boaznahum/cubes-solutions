"""Does the shadow under the cube come and go softly? Its darkness in every frame of the scripts; seconds, draws nothing.

    python3 check_table.py part*-v2.txt      # names each place where it jumps by more than a third from one frame to the next

Where the scene itself changes at once ("show"), a jump is allowed. A flash of one frame is what it is for (2026-12-27).
"""
import json
import sys

import make as K
import realistic

bad = 0
for script in sys.argv[1:]:
    rows, at = [], [0]

    def look(pic, n):
        if pic.func is K.render:
            sc = pic.args[0]
            rows.append((at[0], realistic.on_table(sc["faces"], sc["far"]), sc["state"]))
        else:
            rows.append(None)              # a soft change between two pictures
        at[0] += n
    _, times = K.saved_sound(script)
    K.play(script, look, half=True, lengths=json.load(open(times, encoding="utf-8")))
    jumps = [a[0] / K.FPS for b, a in zip(rows, rows[1:]) if a and b and abs(a[1] - b[1]) > 0.34 and a[2] == b[2]]
    print(script, "WRONG, it jumps at " + ", ".join(f"{t:.2f} s" for t in jumps) if jumps else "ok")
    bad += bool(jumps)
sys.exit(bool(bad))
