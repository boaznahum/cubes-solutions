"""Does any video turn Picture 7 (step 2) on a cube where it only swaps four long tiles round (the guide's "not when",
2026-12-22)? Follows every turn of every script.

    python3 picture7_check.py
"""
import glob
import os
import sys

sys.argv = ["make.py", os.devnull]
import make as K  # noqa: E402

M = K.M
K.VOICE_OFF = True
SWAPS = {"left": "U42 U52, B44 B45, R44 R45", "right": "U44 U54, B41 B42, L41 L42"}     # the three more tiles


def cell(f):
    s = M.grid_sticker(f[0], int(f[1]), int(f[2]))
    return s[0] if isinstance(s, tuple) else M.STICKERS[s][0]


def there(state):
    """For each side, how many of the three tiles lie there."""
    loc = M.where(state)
    now = {frozenset((loc[p], loc[q])) for p, q in M.EDGE_TILES}
    return {s: sum(frozenset(map(cell, pair.split())) in now for pair in t.split(", ")) for s, t in SWAPS.items()}


turn, total = M.apply, 0
for path in sorted(glob.glob(os.path.join(K.HERE, "*.txt"))):
    f = os.path.basename(path)
    if "links" in f or not f.startswith(("part", "my-cube-", "tapped-")):
        continue
    log = []

    def noted(state, mv):
        log.append((mv, state))
        return turn(state, mv)
    K.SCRIPT, M.apply = path, noted
    K.play(None)
    M.apply = turn
    lines = {}
    for i in range(len(log) - 2):
        seq = " ".join(x[0] for x in log[i:i + 3])
        if seq in ("Fw' d Fw", "Fw d' Fw'"):
            n = there(log[i][1])
            lines[log[i][1], seq] = (f"{f}: {seq}, of the three tiles: {n}", "<-- only swaps" if 3 in n.values() else "")
    for line in lines.values():
        total += bool(line[1])
        print(*line)
print("in the bad case:", total)
