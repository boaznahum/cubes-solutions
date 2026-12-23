"""Step 2: the agreed preview page's cases (step2_human_page.py) as the guide's own data (Boaz, 2026-12-23: "publish to main"):
prints the rows for model.STEP2_LIST (number, colour, title, [(alg id, moves, make)]; make = the picture's cube from the solved
one) and the entries for conditions.py (the free slot, the tile, the slot with the thin line, every red outline as "not tile").
    python3 tools/bandaged-5x5/step2_to_guide.py model|conditions
Paste the output over the old tables, then: algs.py, figures.py, step2_list_page.py, cheat_sheet_page.py. Run from anywhere."""
import json
import multiprocessing as mp
import os
import re
import sys

WHAT = sys.argv[1]
sys.argv = [sys.argv[0], "/nowhere"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_human_page as P  # noqa: E402
F, M, R = P.F, P.M, P.R
# older ids stay where the moves and the tile are the same (algs.py gives them a new hash); R = the free slot right of centre
IDS = {"1": "s2-standing", "2": "s2-p1-standing", "3": "s2-flat", "4": "s2-p1-flat", "5": "s2-flat-other", "6": "s2-unblock-lying",
       "7": "s2-unblock-wide", "8": "s2-yellow-over", "9": "s2-turn-standing", "10": "s2-yellow-swap", "11": "s2-turn-lying"}


def rows():
    for num, (place, sign, title, colour, see, rank) in P.PICS.items():
        for k in (0, 1):
            spots, mv = F.PLACES[place][k]
            # flat on yellow (Y): the tile itself lies at the front slot, so that slot is always free (Boaz, 2026-12-23)
            chk = [s for s in spots if s.startswith("empty") and place != "Y"]
            chk += ["tile " + P.R.grid(next(s for s in R.SPOTS if set(s) == {M.grid_sticker(c[0], int(c[1]), int(c[2]))[0]
                                                                             for c in spots[-1].split()[1:]}))]
            if sign:
                chk.append(("empty " if sign == "+" else "full ") + " ".join(P.second(num, k)))
            chk += ["not tile " + R.grid(s) for s in P.reds(num, k)]
            words = f"{title[0].lower() + title[1:]}. " + re.sub(r"<[^>]+>", "", see.replace("<br>", " "))
            yield num, k, f"{IDS[num]}-{'RL'[k]}", title, colour, mv, chk, words


def make_of(a):
    make = P.state(*a, path=True)
    assert P.fits(M.run(make), *a)
    return make


if __name__ == "__main__":
    if WHAT == "conditions":
        for num, k, cid, title, colour, mv, chk, words in rows():
            when = f"Case {num}{', mirror' * k}: {words}"
            print(f'    "{cid}": c(YU, ["y"], ["Dw"], {json.dumps(when)},\n        {json.dumps(chk)}),')
    else:
        two, all_rows = {}, list(rows())
        with mp.Pool() as p:
            makes = p.map(make_of, [r[:2] for r in all_rows], chunksize=1)
        for (num, k, cid, title, colour, mv, chk, _), make in zip(all_rows, makes):
            two.setdefault((num, colour, title), []).append((cid, mv, make))
        print("STEP2_LIST = [")
        for (num, colour, title), algs in two.items():
            print(f'    ("{num}", "{colour}", "{title}",\n     [' + ",\n      ".join(f'("{c}", "{mv}", "{mk}")' for c, mv, mk in algs) + "]),")
        print("]")
