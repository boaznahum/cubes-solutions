"""Can a script that has only the document solve step 2 (Boaz, 2026-12-22)? The robot (class Robot) gets two things:
  1. the page of step2_human_page.py: its pictures in order, and in each the outlines that are drawn and the moves;
  2. a cube in the hand: it can see where the long tiles lie, and it can turn. A blocked turn is refused.
It has no model, remembers nothing between two pictures and does what "What to do" on the page says. The free slot, the Dw
turn and the mirror are tried in a random order, as people do.
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html CACHE.json       # every start cube, 3 robots each
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html photo            # Boaz's stuck cube of 2026-12-22, move by move
Design tool; run from anywhere."""
import html
import json
import multiprocessing as mp
import os
import random
import re
import sys
from collections import Counter


class Robot:
    def __init__(self, page, rng):
        self.rng = rng
        self.pictures = []                              # [(number, [one drawing, its mirror])]
        for num, part in re.findall(r'<h3 id="p(\d+)">(.*?)(?=<h3|</main>)', page, re.S):
            both = [{k: html.unescape(v) for k, v in re.findall(r'data-(\w+)="([^"]*)"', tag)} for tag in re.findall(r"<img[^>]*data-[^>]*>", part)]
            self.pictures.append((num, both))
        assert [n for n, _ in self.pictures] == [str(i + 1) for i in range(len(self.pictures))] and all(len(b) == 2 for _, b in self.pictures)

    def fits(self, drawn, seen):
        return (drawn["free"] not in seen and drawn["tile"] in seen and drawn.get("alsofree") not in seen
                and drawn.get("occupied", drawn["tile"]) in seen and not set(drawn["red"].split(", ")) & seen)

    def solve(self, cube, limit=60):
        """Plays the page; returns the pictures used, and how many blocked turns it met."""
        used, blocked = [], 0
        while not cube.all_up():
            if len(used) == limit:
                return "in a circle", used, blocked
            if not self.one(cube, used):
                return "no picture fits", used, blocked
            if not cube.turn(self.moves):
                return "blocked", used, blocked + 1
        return "finished", used, blocked

    def one(self, cube, used):
        """The first picture that fits, whichever way the cube is held and the bottom two layers are turned."""
        for num, both in self.pictures:
            holds = ["", "y", "y2", "y'"]
            self.rng.shuffle(holds)
            for hold in holds:
                cube.turn(hold)
                dws = ["", "Dw", "Dw2", "Dw'"]
                self.rng.shuffle(dws)
                for dw in dws:
                    cube.turn(dw)
                    for k in self.rng.sample((0, 1), 2):
                        if self.fits(both[k], cube.look()):
                            self.moves = both[k]["moves"]
                            used.append((num + ("m" if k else ""), hold, dw, self.moves))
                            return True
                    cube.turn({"Dw": "Dw'", "Dw'": "Dw"}.get(dw, dw))
                cube.turn({"y": "y'", "y'": "y"}.get(hold, hold))
        return False


if __name__ == "__main__":
    PAGE, WHAT = open(sys.argv[1], encoding="utf-8").read(), sys.argv[2]
    CUBES = [None] if WHAT == "photo" else json.load(open(WHAT))
    sys.argv = [sys.argv[0], "none"]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_reds as R  # noqa: E402  (only for the cube in the hand)
M, T = R.F.M, R.F.T
SEEN_AS = {tuple(s): R.grid(s) for s in R.SPOTS}


class Cube:
    """The real cube: look and turn, nothing else."""

    def __init__(self, st):
        self.st = st

    def look(self):
        loc = M.where(self.st)
        return {SEEN_AS[loc[p], loc[q]] for p, q in M.EDGE_TILES}

    def all_up(self):
        return {f"{f}1{c} {f}2{c}" for f in "FRBL" for c in "24"} == self.look()

    def turn(self, moves):
        if moves and not M.legal(moves, self.st, M.BARS):
            return False
        self.st = M.run(moves, self.st) if moves else self.st
        return True


def job(a):
    i, st = a
    out = []
    for r in range(3):
        c = Cube(tuple(st))
        end, used, blocked = Robot(PAGE, random.Random(f"{i}:{r}")).solve(c)
        yellow = any(T.yellow_ok(M.run(y, c.st) if y else c.st) for y, _ in R.F.HOLDS)
        out.append((end if yellow else "yellow broken", [u[0] for u in used], blocked))
    return out


if __name__ == "__main__":
    if WHAT == "photo":
        import step2_photo_cube as P
        TILES = ["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue", "R12 R22 red", "R14 R24 green", "U21 U22 blue"]
        for seed in range(3):
            c = Cube(P.build(TILES))
            end, used, _ = Robot(PAGE, random.Random(seed)).solve(c)
            print(f"robot {seed + 1}: {end};", "; ".join(f"[{h or 'as held'}] {d or 'no Dw'}, Picture {n}: {m}" for n, h, d, m in used))
    else:
        with mp.Pool() as p:
            res = [x for r in p.map(job, list(enumerate(CUBES)), chunksize=4) for x in r]
        print(len(CUBES), "cubes, 3 robots each:", dict(Counter(e for e, _, _ in res)), "| blocked turns", sum(b for _, _, b in res),
              f"| pictures a cube {sum(len(u) for _, u, _ in res) / len(res):.1f}, most {max(len(u) for _, u, _ in res)}")
        print("used:", dict(sorted(Counter(n.rstrip('m') for _, u, _ in res for n in u).items())))
