"""The guide's steps in the app (src/engine.js) against the guide's model.py: many mixed cubes, and a referee for every single answer.

    python3 test/way.py [NAME] [HOW_MANY] [--count]      # another name, other cubes; --count: how long the solves are, how often each case comes; then all are well mixed, 30 moves
    python3 test/way.py broken                           # is this test strict? copies of the engine with one change each

The app mixes a cube (turns, twists, other holds) and asks its engine until it is solved. Here the same moves are done with model.py.
Before each answer the app's colours must be the model's; after it the referee looks if the case did what the guide says, if everything
that was right stayed right, and at the end if the puzzle is solved. Needs node only."""
import json
import multiprocessing as mp
import os
import random
import shutil
import subprocess
import sys
import tempfile
import zlib
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../.."))
sys.path.insert(0, os.path.join(ROOT, "guides/polaris-cube"))
sys.dont_write_bytecode = True
import model as M  # noqa: E402

COLOUR = dict(zip("UDFBRL", "ORYWGB"))
CODE = """import(process.argv[1] + '/src/cube.js').then(async ({ solved, step }) => {
  const { way, act, OPEN } = await import(process.argv[1] + '/src/way.js'), { look } = await import(process.argv[1] + '/src/see.js');
  let text = ''; for await (const x of process.stdin) text += x;
  for (const mixed of JSON.parse(text)) {
    const cube = mixed.reduce((c, a) => step(c, act(a)).next, step(solved(), OPEN).next), out = way(cube);
    process.stdout.write(JSON.stringify(out.map(({ step, answer, before }) => ({ step, answer, see: look(before) }))) + '\\n');
  }
})"""


def held(s, what):
    """The whole puzzle anew: the face what[0] comes to the top, what[1] to the front."""
    up, front = M.AXIS[what[0]], M.AXIS[what[1]]
    right = M.cross(up, front)
    return M.whole(s, lambda v: (M.dot(v, right), M.dot(v, up), M.dot(v, front)))


def do(s, act):
    return held(s, act["hold"]) if "hold" in act else M.run(act.get("turn") or act["twist"], s)


def colours(s):
    out = {}
    for place, piece in s.items():
        if place[0] == "leaf":
            c, f = piece[5:].split(".")
            out[f"{M.cname(place[1])}:{M.FACE[place[2]]}"] = COLOUR[f] + COLOUR[M.FACE[M.rot(M.corner(c), M.AXIS[f])]]
        elif place[0] == place[1]:
            out[M.FACE[place[0]]] = COLOUR[piece[5:]]
        else:
            out[f"{M.cname(place[0])}.{M.FACE[place[1]]}"] = COLOUR[M.shows(s, *place)]
    return out


def stars_home(s):
    """The stars that are on the face whose four corners have their colour."""
    out = set()
    for f in M.AXIS.values():
        have = set.intersection(*[set(M.piece_at(s, c)) for c in M.CORNERS if M.dot(c, f) > 0])
        out |= have & {s[(f, f)][5:]}
    return out


def leaves_right(s):
    """The leaves that lie beside the corner side with their own name: that is home, by the pieces' names and not by colours."""
    return {s[p][5:] for p in M.LEAF_PLACES if s[p][5:] == s[(p[1], p[2])][7:]}


def full(right):
    """The corners with all three leaves right."""
    n = Counter(x.split(".")[0] for x in right)
    return {c for c in n if n[c] == 3}


def judge(step, a, was, now, seen):
    """One answer: what is wrong with it, or None. seen: what this solve had until here."""
    case, moved, acts = a["case"], [x for x in a["acts"] if "hold" not in x], a["acts"]
    if step == "corners":
        row = seen["row"]
        if case == "first":
            seen["row"] = [M.piece_at(now, M.DRF)]
            return None if "B" in seen["row"][0] and not moved else "no white corner at the bottom front right"
        ring = [M.DLF, M.DLB, M.corner("DRB")]                                  # after "Turn left"
        if case != "left" and [M.piece_at(now, p) for p in ring][:len(row)] != row[::-1]:
            return "a corner that was done is gone"
        if case in ("there", "right-down", "right-up"):
            come = M.piece_at(now, M.DRF)
            want = {M.WHITE, M.next_colour(now, M.DLF)}
            if not want <= set(come) or come == row[-1]:
                return "not the corner that comes next"
            row.append(come)
        return None
    if step == "stars":
        if not M.corners_placed(now):
            return "a corner left its place"
        seen["runs"] += 1
        n, first = Counter(seen.get("stars", ())), seen.setdefault("first", None)
        before, after = stars_home(was), stars_home(now)
        seen.setdefault("stars", []).append(case)
        if first is None:
            seen["first"] = first = (a["mine"] or {}).get("first")                # the colour of the first star
        name = {COLOUR[c]: c for c in M.AXIS}[first]
        opposite = {COLOUR[c]: c for c in M.AXIS}[{"W": "Y", "Y": "W", "B": "G", "G": "B", "R": "O", "O": "R"}[first]]
        if case.startswith("first"):
            return None if first == "W" and not before and not n and name in after else "the white star didn't come home, or one was in place already"
        if name not in before & after:
            return "the first star wasn't in place, or it left"
        if case == "second":
            return None if not n["second"] and opposite not in before and opposite in after else "the opposite star didn't come home, or it was there already"
        if opposite not in before & after:
            return "the opposite star wasn't in place, or it left"
        if case == "none":
            return None if not n["none"] and len(before) == 2 and len(after) == 3 else "after it not exactly one of the last four is in place"
        return None if case == "last" and len(before) == 3 and len(after) == 6 else "the last star moves don't finish"
    if step in ("leaves", "end") and not (M.corners_placed(now) and len(stars_home(now)) == 6):
        return "a corner or a star left its place"
    if step == "leaves":
        before, after = leaves_right(was), leaves_right(now)
        if not full(before) <= full(after):
            return "a corner that was finished is broken"
        if case == "round":
            return None if len(after - before) == 3 and before < after else "the corner's three leaves aren't right"
        c = {q: M.piece_at(was, M.corner(q)) for q in (a["corner"], a.get("source") or a["other"])}
        mine, other = c[a["corner"]], c[a.get("source") or a["other"]]
        gone, come = before - after, {x for x in after - before if x.split(".")[0] == mine}
        if len(come) != 1 or any(x.split(".")[0] != other for x in gone) or len(gone) != a["breaks"]:
            return f"right before and not after: {sorted(gone)}, new at the corner: {sorted(come)}"
        if case == "elevator" and len(after - before) != 1 + a["second"]:
            return "it says that more leaves come home, or doesn't say it"
        names = [x.get("say") for x in acts if x.get("say") in ("Up", "Down")]
        if names != ["Up", "Down"]:
            return "not Up and Down"
    return None


def solve(job):
    """Judges one solve. -> (why it is wrong or None, counts)"""
    mixed, rows = job
    s, count, long = M.START, Counter(), Counter()
    for a in mixed:
        s = do(s, a)
    seen = {"row": [], "runs": 0}
    for i, r in enumerate(rows):
        a = r["answer"]
        if colours(s) != r["see"]:
            return f"answer {i + 1}: the app's cube isn't the model's", count, long
        if a["do"] != "case":
            return f"answer {i + 1}: the guide has no answer in {r['step']}: {json.dumps(a)}", count, long
        was = s
        for act in a["acts"]:
            s = do(s, act)
            long[r["step"]] += "hold" not in act
            long["holds"] += "hold" in act
        wrong = judge(r["step"], a, was, s, seen)
        if wrong:
            return f"answer {i + 1}, {r['step']} {a['case']}: {wrong}", count, long
        name = f"{r['step']} {a['case']}"
        count[name] += 1
        if a.get("breaks"):
            count[name + ", a right leaf goes away"] += 1
        if a.get("second"):
            count[f"{name}, {1 + a['second']} leaves come home"] += 1
        if a["case"] == "round":
            count[name + (" clockwise" if a["clockwise"] else " anticlockwise")] += 1
    long["all"] = sum(long[k] for k in ("corners", "stars", "leaves", "end"))
    long["runs"] = seen["runs"]
    if not rows or rows[-1]["step"] != "end":
        return "it stops before the end", count, long
    if len({M.shows(s, c, f) for f in [M.AXIS["U"]] for c in M.CORNERS if M.dot(c, f) > 0}) != 1 or not any(held(s, u + f) == M.START for u in M.AXIS for f in M.AXIS if f not in (u, M.OPP[u])):
        return "it says that it is solved, and it isn't", count, long
    return None, count, long


def mixed(r, only=0):
    names, faces, out = [M.cname(c) for c in M.CORNERS], list(M.AXIS), []
    for _ in range(only or r.choice((3, 8, 40, 40, 40, 40))):
        c, back = r.choice(names), r.choice(("", "'"))
        out.append({"turn": c + back} if r.random() < .6 else {"twist": c.lower() + back})
    u = r.choice(faces)
    return [*out, {"hold": u + r.choice([f for f in faces if f not in (u, M.OPP[u])])}]


def rows():
    """The corners can lie in few ways, relative to each other. In each: how many white corners are in a row already, at best?"""
    names = [M.cname(c) + d for c in M.CORNERS for d in ("", "'")]
    key = lambda s: min(tuple(M.piece_at(M.whole(s, a), p) for p in M.CORNERS) for a in M.ROTATIONS)  # noqa: E731
    seen, todo, out = {key(M.START): M.START}, [M.START], Counter()
    while todo:
        s = todo.pop()
        for t in (M.run(n, s) for n in names):
            if seen.setdefault(key(t), t) is t:
                todo.append(t)
    for s in seen.values():
        best = 0
        for t in (M.whole(s, a) for a in M.ROTATIONS):
            n = 1 if M.WHITE in M.piece_at(t, M.DRF) else 0
            while 0 < n < 4:
                t = M.turn_left(t)
                if not {M.WHITE, M.next_colour(t, M.DLF)} <= set(M.piece_at(t, M.DRF)):
                    break
                n += 1
            best = max(best, n)
        out[best] += 1
    return out


def play(app, jobs):
    r = subprocess.run(["node", "-e", CODE, app], input=json.dumps(jobs), capture_output=True, text=True)
    if r.returncode:
        return None, r.stderr.strip().split("\n")[-1][:200] or "node stopped"
    return [json.loads(x) for x in r.stdout.splitlines()], ""


def test(app, name, many, pool):
    r = random.Random(zlib.crc32(name.encode()))
    jobs = [mixed(r, 30 if "--count" in sys.argv else 0) for _ in range(many)]
    parts = [jobs[i:i + 50] for i in range(0, many, 50)]
    count, longs = Counter(), defaultdict(list)
    for part, (rows, why) in zip(parts, pool.starmap(play, [(app, p) for p in parts])):
        if rows is None:
            return why, count, longs
        for job, (wrong, n, long) in zip(part, pool.map(solve, list(zip(part, rows)), 5)):
            if wrong:
                return f"{wrong}\n   mixed: {' '.join(next(iter(a.values())) for a in job)}", count, longs
            count += n
            for k, v in long.items():
                longs[k].append(v)
            for k in n:
                longs["solves with: " + k].append(1)
    return None, count, longs


CHANGES = [("engine.js", "const white = [...c].find(f => see[`${c}.${f}`] === 'W'); return white && see[`${c}.${after(c, white, 2)}`]", "const white = [...c].find(f => see[`${c}.${f}`] === 'W'); return white && see[`${c}.${after(c, white, 1)}`]", "Step 1 reads the corner clockwise"),
           ("engine.js", "if (at === 'ULF') return play('right-down', [FOUR[0]]", "if (at === 'ULF') return play('right-down', [FOUR[2]]", "Right up in place of Right down"),
           ("engine.js", "go('first', { B: star, U: white }", "go('first', { F: star, U: white }", "the white star in front, not at the back"),
           ("engine.js", "go('first-opposite', { F: star, B: white }", "go('first-opposite', { B: star, F: white }", "white opposite its home: at the back, not in front"),
           ("engine.js", "go('second', { D: first, B: at(other) }", "go('second', { L: first, B: at(other) }", "the first star at the left, not at the bottom"),
           ("engine.js", "sides(now) && home[now('B')] === now('U')", "sides(now)", "the star at the back doesn't belong on top"),
           ("engine.js", "go('none', { B: f }, { ...about, safe: [first, other] }, sides)", "go('none', { B: f }, { ...about, safe: [first, other] })", "the two finished stars aren't at the sides"),
           ("engine.js", "twist: wait === 'L' ? 'ulf' : \"ulf'\"", "twist: wait === 'F' ? 'ulf' : \"ulf'\"", "the leaf is twisted out of the gap"),
           ("engine.js", "m = until('DRF', to, 'R'), gap", "m = 0, gap", "the target corner isn't twisted"),
           ("engine.js", "const breaks = right(source, gap), second", "const breaks = false, second", "a right leaf goes away without a word"),
           ("engine.js", "if (lifts.length) return least(lifts);", "if (lifts.length && places.length > 1) return least(lifts);", "a leaf at a diagonal corner is forgotten"),
           ("engine.js", "t = onward ? \"ulf'\" : 'ulf'", "t = onward ? 'ulf' : \"ulf'\"", "the last leaves go the wrong way round"),
           ("engine.js", "see[`${c}.${f}`] === see[after(c, f, n)]", "see[`${c}.${f}`] === see[after(c, f, 2 * n)]", "a corner closes with the wrong colours"),
           ("see.js", "see[`${c}:${f}`] = at[f] + at[AFTER[c][f]]", "see[`${c}:${f}`] = at[AFTER[c][f]] + at[f]", "the app sees the leaves the wrong way round")]


def broken(pool):
    missed = 0
    for file, old, new, what in [("engine.js", "", "", None), *CHANGES]:
        with tempfile.TemporaryDirectory() as top:
            shutil.copytree(os.path.join(HERE, "../src"), os.path.join(top, "src"))
            shutil.copy(os.path.join(HERE, "../package.json"), top)
            path = os.path.join(top, "src", file)
            text = open(path, encoding="utf-8").read()
            if what and text.count(old) != 1:
                sys.exit(f"WRONG: {file} has changed, this test can't make its change any more: {old}")
            if what:
                open(path, "w", encoding="utf-8").write(text.replace(old, new))
            why = test(top, "strict", 200, pool)[0]
        if not what:
            if why:
                sys.exit(f"WRONG: the engine without a change is not right: {why}")
            continue
        missed += not why
        print(f"ok  found: {what} ({why.splitlines()[0][:110]})" if why else f"WRONG: not found: {what}")
    return missed


def middle(l):
    return sorted(l)[len(l) // 2]


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--count"]
    with mp.Pool() as pool:
        if args[:1] == ["broken"]:
            sys.exit(1 if broken(pool) else 0)
        many = int((args[1:] or [300])[0])
        why, count, longs = test(os.path.join(HERE, ".."), (args or ["push"])[0], many, pool)
    if why:
        sys.exit(f"WRONG: {why}")
    if rows() != {2: 3, 3: 8, 4: 1}:
        sys.exit("WRONG: not always two white corners in a row at the start of Step 1: the guide's special case for the second corner is needed")
    print("ok  the corners can lie in 12 ways; in each at least two white ones are in a row already")
    print(f"ok  {many} mixed cubes, {sum(v for k, v in count.items() if ',' not in k and 'clockwise' not in k)} answers: each does what the guide says, all solved")
    if "--count" in sys.argv:
        for k in ("corners", "stars", "leaves", "end", "all", "holds", "runs"):
            print(f"   {k}: middle {middle(longs[k])}, most {max(longs[k])}")
        for k, v in sorted(count.items()):
            print(f"   {k}: {v}, in {len(longs['solves with: ' + k]) / many:.1%} of the solves")
