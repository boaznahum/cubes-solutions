"""Can a script that has only the document solve step 2 (Boaz, 2026-12-22)? The robot (class Robot) gets two things:
  1. the page of step2_human_page.py: its pictures in order, and in each the outlines that are drawn and the moves;
  2. a cube in the hand: it can see where the long tiles lie, and it can turn. A blocked turn is refused.
It has no model, remembers nothing between two pictures and does what "What to do" on the page says. The free slot, the Dw
turn and the mirror are tried in a random order, as people do.
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html CACHE.json       # every start cube, 3 robots each
    python3 tools/bandaged-5x5/step2_robot.py PAGE.html photo            # Boaz's stuck cube of 2026-12-22, move by move
With a third word the robot follows the recipe of the chat word for word instead (Boaz: "I think you have a bug on the recipe"):
    ... CACHE.json|photo short       # free slot, opposite, first Dw that brings a tile to orange, red; any no: next free slot
    ... CACHE.json|photo long        # the recipe on the page: red filled, go on with the Dw round first (short: 4 of 1200 stuck)
    ... CACHE.json|photo opposite    # as long, but "opposite" taken as the slot opposite the cyan one in every picture
    ... CACHE.json|photo tiles       # Boaz: "you need to iterate the store the tiles": every loose tile that can come to orange,
                                     # each looked at once (a tile on yellow, Picture 8, stays at orange: only the first look)
    photo with a third word prints every question and its answer (first robot)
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
    HOW = sys.argv[3] if len(sys.argv) > 3 else ""
    CUBES = [None] if WHAT == "photo" else json.load(open(WHAT))
    sys.argv = [sys.argv[0], "none"]
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import step2_reds as R  # noqa: E402  (only for the cube in the hand)
M, T = R.F.M, R.F.T
SEEN_AS = {tuple(s): R.grid(s) for s in R.SPOTS}


class Recipe(Robot):
    """Picture by picture, one free slot at a time, four questions in order."""
    how, talk = "long", False

    def __init__(self, page, rng):
        super().__init__(page, rng)
        self.after_red = []                                 # (tiles with red filled first, tiles down, the answers) of each fit

    def one(self, cube, used):
        side = {"2": "left", "4": "right"}
        faces = "FRBL"
        for num, both in self.pictures:
            free = [(f, c) for f in faces for c in "24" if f"{f}1{c} {f}2{c}" not in cube.look()]
            self.rng.shuffle(free)
            for f, c in free:
                draw = both[c == "2"]                       # right of its centre: first drawing; left: mirror
                turns = (faces.index(f) - faces.index(draw["free"][0])) % 4
                hold = ["", "y", "y2", "y'"][turns]
                cube.turn(hold)
                assert draw["free"] not in cube.look()
                say = [f"Picture {num}{'m' if c == '2' else ''}, free slot {f} {side[c]} (turn {hold or 'nothing'})"]
                if self.questions(num, draw, cube, say):
                    self.moves = draw["moves"]
                    used.append((num + ("m" if c == "2" else ""), hold, self.dw, self.moves))
                    if self.talk:
                        print("  ", "; ".join(say), "-> FITS:", self.moves)
                    return True
                if self.talk:
                    print("  ", "; ".join(say))
                cube.turn(["", "y'", "y2", "y"][turns])
        return False

    def questions(self, num, draw, cube, say):
        want = "free" if "alsofree" in draw else "occupied" if "occupied" in draw else ""
        if want:
            slot = draw.get("alsofree") or draw["occupied"]
            if self.how == "opposite":
                a, b = draw["free"].split()
                slot = " ".join({"F": "B", "B": "F", "L": "R", "R": "L"}[x[0]] + x[1] + {"2": "4", "4": "2"}[x[2]] for x in (a, b))
            now = "occupied" if slot in cube.look() else "free"
            say.append(f"opposite {now}")
            if now != want:
                say.append("no")
                return False
        self.red_first = 0                                  # tiles that came to orange with red filled, before the one that fits
        for i in range(4):
            if self.how == "tiles" and i and draw["tile"][0] == "U":
                break
            if draw["tile"] in cube.look():
                filled = set(draw["red"].split(", ")) & cube.look()
                say.append(f"tile at orange after {i} Dw, red {'filled ' + str(sorted(filled)) if filled else 'empty'}")
                self.red_first += bool(filled)
                if not filled:
                    self.after_red.append((self.red_first, 8 - sum(f"{f}1{c} {f}2{c}" in cube.look() for f in "FRBL" for c in "24"), "; ".join(say)))
                    self.dw = ["", "Dw", "Dw2", "Dw'"][i]
                    return True
                if self.how == "short":
                    cube.turn(["", "Dw'", "Dw2", "Dw"][i])
                    return False
            cube.turn("Dw")
        say.append("no tile with red empty" if "orange" in say[-1] else "no tile comes to orange")
        return False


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


if __name__ == "__main__":
    Recipe.how = HOW
    PLAYER = Recipe if HOW else Robot


def job(a):
    i, st = a
    out = []
    for r in range(3):
        c = Cube(tuple(st))
        bot = PLAYER(PAGE, random.Random(f"{i}:{r}"))
        end, used, blocked = bot.solve(c)
        yellow = any(T.yellow_ok(M.run(y, c.st) if y else c.st) for y, _ in R.F.HOLDS)
        out.append((end if yellow else "yellow broken", [u[0] for u in used], blocked, getattr(bot, "after_red", [])))
    return out


if __name__ == "__main__":
    if WHAT == "photo":
        import step2_photo_cube as P
        TILES = ["B12 B22 green", "B44 B54 orange", "L14 L24 orange", "F14 F24 red", "F12 F22 blue", "R12 R22 red", "R14 R24 green", "U21 U22 blue"]
        for seed in range(3):
            c = Cube(P.build(TILES))
            Recipe.talk = seed == 0
            end, used, _ = PLAYER(PAGE, random.Random(seed)).solve(c)
            print(f"robot {seed + 1}: {end};", "; ".join(f"[{h or 'as held'}] {d or 'no Dw'}, Picture {n}: {m}" for n, h, d, m in used))
    else:
        with mp.Pool() as p:
            res = [x for r in p.map(job, list(enumerate(CUBES)), chunksize=4) for x in r]
        print(len(CUBES), "cubes, 3 robots each:", dict(Counter(x[0] for x in res)), "| blocked turns", sum(x[2] for x in res),
              f"| pictures a cube {sum(len(x[1]) for x in res) / len(res):.1f}, most {max(len(x[1]) for x in res)}")
        print("used:", dict(sorted(Counter(n.rstrip('m') for x in res for n in x[1]).items())))
        fits = [x for r in res for x in r[3]]
        if fits:
            late = [x for x in fits if x[0]]
            print(f"pictures that fit only with a later tile, the first one had a red outline filled: {len(late)} of {len(fits)}")
            print("  e.g. 3 tiles down:", *[x[2] for x in late if x[1] == 3 and x[2].startswith("Picture 1")][:3], sep="\n    ")
