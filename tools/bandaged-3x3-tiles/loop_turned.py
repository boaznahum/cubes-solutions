"""The loop with the whole cube turned round the single corner: which corners does it move? (Boaz, 31 December: "probably turn the cube")"""
import sys
from pathlib import Path
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "guides/bandaged-3x3-tiles"))
import figures as F
import model as M

HOLDS = {"orange top, white front": "UFR", "blue top, orange front": "RUF", "white top, blue front": "FRU"}      # where U, F, R of the loop lie in the hold of step 2
for say, to in HOLDS.items():
    seq = " ".join(dict(zip("UFR", to))[m[0]] + m[1:] for m in M.LAYER["loop"].split())
    st = M.play(M.SOLVED, M.from_hand(seq)) if hasattr(M, "play") else None
    if st is None:
        st = M.SOLVED
        for m in M.from_hand(seq).split():
            assert M.move(st, m) is not None, "blocked"
            st = M.move(st, m)
    goes = {b: F.where(st, b) for b in M.PAIRS}
    print(f"{say}: {seq}")
    x = next(b for b in M.PAIRS if goes[b] != b)
    way = [x]
    while goes[way[-1]] != x:
        way.append(goes[way[-1]])
    print("   ", " -> ".join(F.AT[b] for b in way), "| stay:", ", ".join(F.AT[b] for b in M.PAIRS if goes[b] == b))
