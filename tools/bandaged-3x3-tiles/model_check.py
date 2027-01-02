#!/usr/bin/env python3
"""Two models of the bandaged 3x3, written apart from each other, must say the same: the guide's model.py and the QA's explore.py.

    python3 tools/bandaged-3x3-tiles/model_check.py          some seconds

Every shape, every turn of every side: possible in both or refused in both, and the blocks lie at the same places after it.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import explore as E  # noqa: E402

_spec = importlib.util.spec_from_file_location("model", os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles", "model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

down = lambda p: tuple(c - 1 for c in p)                    # explore.py counts places from 0 to 2, model.py from -1 to 1


def same(st, e):
    """Do both say the same of each block? e: a state of explore.py, block by block in the order of E.BL."""
    at = M.places(st)
    for i, (home, now) in enumerate(zip(E.BL, e)):
        if i == E.SINGLE:
            p, white = now
            if at[down(home[0])] != down(p) or M.col(st, down(p), white) != "white":
                return False
        elif [at[down(p)] for p in home] != [down(p) for p in now]:
            return False
    return True


assert {frozenset(map(down, b)) for b in E.BL} == {frozenset(b) for b in M.BLOCKS.values()}, "other blocks"
seen, todo, turns, refused = {M.shape(M.SOLVED)}, [(dict(M.SOLVED), E.start())], 0, 0
assert same(*todo[0])
for st, e in todo:
    for f in "UDFBRL":
        e2 = E.turn(e, f)
        assert M.possible(f, st) == (e2 is not None), (f, "possible in one model only")
        if e2 is None:
            refused += 1
            continue
        st2 = M.move(st, f)
        assert same(st2, e2), (f, "the blocks lie elsewhere")
        turns += 1
        if M.shape(st2) not in seen:
            seen.add(M.shape(st2))
            todo.append((st2, e2))
print(f"ok  both models agree in {len(seen)} shapes: {turns} turns, {refused} refused")
