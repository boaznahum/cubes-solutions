"""Can a script that has only the document solve step 2 (Boaz, 2026-12-22)? The robot (class Robot) gets two things:
  1. the page of step2_human_page.py: its pictures in order, and in each the outlines that are drawn and the moves;
  2. a cube in the hand: it can see where the long tiles lie, and it can turn. A blocked turn is refused.
It has no model and does what "The recipe" on the page says, loop by loop (Boaz's four loops): colour, side in front, Dw, source
in front, its cases from the top of the page (since 2026-12-24 the page's order is the order to try); a case that fits is played and
it starts again with green. Sources in front are tried in a random order, as people do. Of the 3 robots, two take the cases in a
random order too: it must finish even for a reader who doesn't keep to the page's order.
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html CACHE.json       # every start cube, 3 robots each
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html tools/bandaged-5x5/step2_stuck_cubes.json    # the 4 real cubes on which
                                     # the page of 2026-12-22 had no case (found by step2_way_out.py); must always finish
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html photo            # Boaz's stuck cube of 2026-12-22, move by move
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html new SEED N OUT.txt     # the watcher's run: Boaz's stuck cube, then N
                                     # fresh cubes, scrambled at random, step 1 done by the beginner guide; one robot each
OUT.txt has one line for every cube, none left out: the cube, how many tiles were down, how it ended, every case played.
What counts as failed: a blocked turn, no case that fits, more than 60 cases (a circle), yellow broken. Run from anywhere. (Until the evening of 2026-12-22 the page was one list, "the first picture that fits", with a
recipe that went through the free slots; that robot is in the git history of this file.)"""
import html
import json
import multiprocessing as mp
import os
import random
import re
import sys
from collections import Counter


class Robot:
    def __init__(self, page, rng, any_order=False):
        self.rng, self.colours, self.any_order = rng, [], any_order
        self.cases = []                                 # [(number, colour, one drawing)]
        for num, colour, part in re.findall(r'<h[34] id="(?:step2-)?p(\d+)" data-colour="(\w+)">(.*?)</section>', page, re.S):
            both = [{k: html.unescape(v) for k, v in re.findall(r'data-(\w+)="([^"]*)"', tag)} for tag in re.findall(r"<img[^>]*data-[^>]*>", part)]
            assert len(both) == 2
            self.cases += [(num, colour, both[0]), (num + "m", colour, both[1])]
            self.colours += [colour] if colour not in self.colours else []

    def fits(self, drawn, seen):
        return (drawn.get("free") not in seen and drawn["tile"] in seen and drawn.get("alsofree") not in seen
                and drawn.get("occupied", drawn["tile"]) in seen and not set(drawn["red"].split(", ")) & seen)

    def solve(self, cube, limit=60):
        """Plays the page; returns how it ended, the cases used, and how many blocked turns it met."""
        used = []
        while not cube.all_up():
            if len(used) == limit:
                return "in a circle", used, 0
            hit = self.search(cube)
            if not hit:                                 # the page has nothing more to say
                return "no case fits", used, 0
            used.append(hit)
            if not cube.turn(hit[3]):
                return "blocked", used, 1
        return "finished", used, 0

    def search(self, cube):
        """The four loops. The cube stays as it is turned; the next search starts from there."""
        for colour in self.colours:
            for side in range(4):
                for dw in range(4):
                    seen = cube.look()
                    sources = sorted({d["tile"] for _, c, d in self.cases if c == colour} & seen)
                    self.rng.shuffle(sources)
                    for source in sources:
                        cases = [x for x in self.cases if x[1] == colour and x[2]["tile"] == source]
                        if self.any_order:
                            self.rng.shuffle(cases)
                        for num, _, drawn in cases:
                            if self.fits(drawn, seen):
                                return num, colour, f"{side} y, {dw} Dw", drawn["moves"]
                    assert cube.turn("Dw"), "a Dw while looking was blocked"
                assert cube.turn("y")
        return None


if __name__ == "__main__":
    PAGE, WHAT = open(sys.argv[1], encoding="utf-8").read(), sys.argv[2]
    NEW = sys.argv[3:]
    CUBES = [None] if WHAT in ("photo", "new") else json.load(open(WHAT))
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


MINE = ["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue", "R12 R22 red", "R14 R24 green", "U21 U22 blue"]


def fresh(a):
    """One cube of the watcher's run: (line for the file, ended how, cases, tiles down)."""
    seed, i = a
    if i == 0:
        import step2_photo_cube as P
        name, st = "Boaz's stuck cube of 2026-12-22", P.build(MINE)
    else:
        run = T.Run(T.make("full", seed, i))
        T.step1(run)
        name, st = f"cube {seed}:{i}", run.st
    c, bot = Cube(st), Robot(PAGE, random.Random(f"{seed}:{i}"))
    down = 8 - len({f"{f}1{x} {f}2{x}" for f in "FRBL" for x in "24"} & c.look())
    end, used, _ = bot.solve(c)
    if end == "finished" and not any(T.yellow_ok(M.run(y, c.st) if y else c.st) for y, _ in R.F.HOLDS):
        end = "yellow broken"
    line = f"{name} | {down} down | {end} | " + "; ".join(f"after {t}: {colour} {n}: {m}" for n, colour, t, m in used)
    if end != "finished":
        line += " | tiles now at " + ", ".join(sorted(c.look()))
    return line, end, used, down


def job(a):
    i, st = a
    out = []
    for r in range(3):
        c = Cube(tuple(st))
        bot = Robot(PAGE, random.Random(f"{i}:{r}"), any_order=r > 0)
        end, used, blocked = bot.solve(c)
        yellow = any(T.yellow_ok(M.run(y, c.st) if y else c.st) for y, _ in R.F.HOLDS)
        out.append((end if yellow else "yellow broken", used, blocked))
    return out


if __name__ == "__main__":
    if WHAT == "photo":
        import step2_photo_cube as P
        for seed in range(3):
            c = Cube(P.build(MINE))
            end, used, _ = Robot(PAGE, random.Random(seed)).solve(c)
            print(f"robot {seed + 1}: {end};", "; ".join(f"after {t}: {colour} case {n}: {m}" for n, colour, t, m in used))
    elif WHAT == "new":
        import time
        seed, n, out = NEW[0], int(NEW[1]), NEW[2]
        t0, got = time.time(), []
        with mp.Pool() as p, open(out, "w") as f:
            for k, x in enumerate(p.imap(fresh, [(seed, i) for i in range(n + 1)], chunksize=2), 1):
                got.append(x)
                f.write(x[0] + "\n")
                f.flush()
                if k % max(1, (n + 1) // 20) == 0 or k == n + 1:
                    left = (time.time() - t0) / k * (n + 1 - k)
                    print(f"[{'#' * (20 * k // (n + 1)):20}] {100 * k // (n + 1)}%, {left:.0f} s left, failed so far {sum(y[1] != 'finished' for y in got)}", flush=True)
        print(got[0][0])
        print(f"{n} fresh cubes, seed {seed}:", dict(Counter(y[1] for y in got[1:])), f"| cases a cube {sum(len(y[2]) for y in got) / len(got):.1f}, most "
              f"{max(len(y[2]) for y in got)}")
        print("tiles down at the start:", dict(sorted(Counter(y[3] for y in got[1:]).items())), "| colours:", dict(Counter(u[1] for y in got for u in y[2])))
        for y in got:
            if y[1] != "finished":
                print("FAILED:", y[0])
    else:
        with mp.Pool() as p:
            res = [x for r in p.map(job, list(enumerate(CUBES)), chunksize=4) for x in r]
        print(len(CUBES), "cubes, 3 robots each:", dict(Counter(x[0] for x in res)), "| blocked turns", sum(x[2] for x in res),
              f"| cases a cube {sum(len(x[1]) for x in res) / len(res):.1f}, most {max(len(x[1]) for x in res)}")
        print("colours:", dict(Counter(u[1] for x in res for u in x[1])), "| cases:", dict(sorted(Counter(u[0].rstrip("m") for x in res for u in x[1]).items())))
