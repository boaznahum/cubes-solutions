"""Does a stuck cube (full:1:CID) finish step 2 with the page's own algs if two of them that put
no tile up are played in a row first (the watcher's solver only tries one before a move that
puts a tile up)? EXTRA: json [[id, moves, check], ...] added in memory, as step2_try_algs.
Design tool of the step 2 session (2026-12-21)."""
import json
import multiprocessing as mp
import os
import sys

sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_stuck_fixes as S  # noqa: E402
T, m = S.T, S.m
for cid, moves, check in json.loads(os.environ.get("EXTRA", "[]")):
    T.ALLOWED.append({"step": "2", "id": cid, "moves": moves, "conditions": {
        "hold": "yellow up", "turns": ["y"], "setup": ["Dw"], "when": "", "check": check}})


def ups(s):
    return len({v for v in m.tile_places(s).values() if v})


def firsts(st):
    out = []
    for cid, seq in T.candidates(st, "2"):
        if m.legal(seq, st, m.BARS):
            a = m.run(seq, st)
            if T.yellow_ok(a) and ups(a) >= ups(st):
                out.append((cid, seq, a))
    return out


def tail(arg):
    cid, seq, a = arg
    for cid2, seq2, b in firsts(a):
        if S.finishes(b):
            return [(cid, seq), (cid2, seq2)]
    return None


if __name__ == "__main__":
    st = S.stuck_state(int(os.environ["CID"]))
    f = firsts(st)
    print(len(f), "first moves")
    with mp.Pool() as p:
        for r in p.imap_unordered(tail, f):
            if r:
                print("finishes after", r)
                p.terminate()
                break
        else:
            print("none")
