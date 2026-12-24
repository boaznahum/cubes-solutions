"""Quick look (not a big test: those are the watcher's): does the step 2 list still finish if Picture 2 (flat on yellow,
the front place full) comes after the pictures that put a tile up (1, 3-6)? Boaz, 2026-12-22: why look at a side with
no empty place? Same cubes, same random choices, both orders; stops at the time limit and says how many it did.
    python3 tools/bandaged-5x5/step2_order_smoke.py [seconds]
Design tool; run from anywhere."""
import multiprocessing as mp
import os
import random
import sys
import time
from collections import Counter

LIMIT = float(sys.argv[1]) if len(sys.argv) > 1 else 50
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_list_search as S  # noqa: E402

NOW = S.page_order()
Y = [c for c in NOW if c.startswith("s2-yellow")]
REST = [c for c in NOW if c not in Y]
K = REST.index("s2-unblock-stand-L")
LATE = REST[:K] + Y + REST[K:]


def one(i):
    st = S.start(777, i)
    return [S.run(order, st, random.Random(i)) for order in (NOW, LATE)]


if __name__ == "__main__":
    t0, res = time.time(), []
    with mp.Pool() as p:
        for r in p.imap_unordered(one, range(10000)):
            res.append(r)
            if time.time() - t0 > LIMIT:
                p.terminate()
                break
    print(len(res), "cubes")
    for j, n in enumerate(("order now", "Picture 2 after Picture 6")):
        print(f"{n}: {dict(Counter(r[j][0] for r in res))}, {sum(r[j][1] for r in res) / len(res):.1f} pictures a cube, "
              f"Picture 2 played {sum(c in Y for r in res for c in r[j][2])} times")
