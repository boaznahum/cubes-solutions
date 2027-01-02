"""Is the stress test strict? Pages spoiled in many ways: each must be found. Called by: python3 test/stress.py broken
The comparison of the moves with the real page is switched off here, so each fault is found by what it does to the cube, or already when the page is read."""
import multiprocessing as mp, os, tempfile, time  # noqa: E401
import stress as S

PAGES = {n: open(os.path.join(S.ROOT, "guides", n, "index.html"), encoding="utf-8").read() for n in ("4x4", "big-cubes", "beginner-3x3")}
ROW, ONE, FLIP, PAIR = "<code>l' F2 l</code></span>", "<code>l' F r F' l F r' F'</code></span>", "<code>R F' U R' F</code></span>", "<code>d R F' U R' F d'</code></span>"
A, LONG, B = "<code>r' U2 r' U2 r' U2 r' U2 r'</code></span>", "<pre>r' U2 l F2 l' F2 r2 U2\nr U2 r' U2 F2 r2 F2</pre>", "<code>r2 U2 r2 Uw2 r2 Uw2 U2</code></span>"
SPOILED = [  # page, what stands there, what stands there instead
    ("4x4", ROW, ROW.replace("l'", "r'")), ("4x4", ROW, ROW.replace("F2 l<", "F2<")), ("4x4", ROW, ROW.replace("F2", "F")), ("4x4", ROW, ROW.replace("l' F2 l", "l F2 l'")), ("4x4", ROW, ROW.replace("l' F2 l", "L' F2 L")),
    ("4x4", ONE, ONE.replace("l' F r F' l", "l F r F' l'")), ("4x4", ONE, ONE.replace(" F'<", "<")), ("4x4", ONE, ONE.replace("r'", "r")), ("4x4", ONE, ONE.replace("l' F r F' l F r' F'", "l F r' F' l' F r F'")), ("4x4", ONE, ONE.replace("F r F'", "F R F'").replace("r'", "R'")),
    ("4x4", FLIP, FLIP.replace("U", "U'")), ("4x4", FLIP, FLIP.replace(" F<", "<")), ("4x4", FLIP, FLIP.replace("R F'", "R F")),
    ("4x4", PAIR, PAIR.replace("d'", "d")), ("4x4", PAIR, PAIR.replace("<code>d ", "<code>u ").replace("d'", "u'")), ("4x4", PAIR, PAIR.replace("d ", "D ", 1).replace("d'", "D'")), ("4x4", PAIR, PAIR.replace(" d'<", "<")),
    # (Dw for d in the pairs isn't here: it joins the pair just as well. A run without "broken" finds it, by comparing the moves with the page's)
    ("4x4", A, A.replace(" r'<", "<")), ("4x4", A, A.replace("r'", "R'")), ("4x4", A, A.replace("r'", "Rw'")), ("4x4", A, A.replace("U2", "U")), ("4x4", A, A.replace(" U2 r'<", "<")),
    ("4x4", LONG, LONG.replace(" F2</pre>", "</pre>")), ("4x4", LONG, LONG.replace("\nr U2", "\nr' U2")), ("4x4", LONG, LONG.replace("l F2 l'", "l' F2 l")), ("4x4", LONG, LONG.replace("l F2 l'", "L F2 L'")),
    ("4x4", B, B.replace("Uw2", "U2")), ("4x4", B, B.replace("Uw2", "u2", 1)), ("4x4", B, B.replace("r2", "R2")), ("4x4", B, B.replace("r2 U2 r2", "r2 U r2")), ("4x4", B, B.replace("<code>r2 U2 ", "<code>r2 ")),
    ("4x4", 'data-case="flipped"', 'data-case="flipped-long"'), ("4x4", 'data-case="centre-one"', 'data-case="centre-two"'), ("4x4", ' data-case="corner-swap"', ""), ("4x4", 'data-case="edge-pair"', 'data-what="edge-pair"'), ("4x4", '<h3 id="swap-do">', '<h3 id="swap">'), ("4x4", A, A.replace("r'", "m'", 1)),
    ("big-cubes", 'data-at="UF"', 'data-at="UL"'), ("big-cubes", '<h3 id="edge-right">', '<h3 id="right">'),
    ("beginner-3x3", 'data-case="swap" data-at="UF" data-to="UL">', 'data-case="swap" data-at="UB" data-to="UL">'), ("beginner-3x3", "U R U' R' U' F' U F", "U R U' R' U' F' U"), ("beginner-3x3", "U R U' L' U R' U' L", "U R U' L' U R' U' L'"), ("beginner-3x3", "(R' D' R D) ×2", "(R' D' R D) ×3"),
]
for at, moves, wrong in (("UR", "R'", "R"), ("DR", "R", "R'"), ("BR", "R2", "R"), ("UF", "U' R'", "U R'"), ("UB", "U R'", "U' R'"), ("UL", "U2 R'", "U R'"), ("DF", "D R", "D' R"), ("DB", "D' R", "D R"), ("DL", "D2 R", "D R"), ("BL", "B2 R2", "B2")):
    SPOILED.append(("big-cubes", f'data-at="{at}"><code>{moves}<', f'data-at="{at}"><code>{wrong}<'))
MIXES = [S.mixed("broken", i) for i in range(40)]


def one(n):
    page, old, new = SPOILED[n]
    assert old in PAGES[page] and old != new, ("this is not on the page", page, old)
    with tempfile.TemporaryDirectory() as folder:
        with open(os.path.join(folder, page + ".html"), "w", encoding="utf-8") as f:
            f.write(PAGES[page].replace(old, new))
        answers = S.ask(MIXES, folder)
    if isinstance(answers, str):
        return "when the page is read: " + next((x for x in answers.splitlines() if x.startswith("Error")), "error")
    for k, a in enumerate(answers):
        try:
            bad = S.judge(MIXES[k // 2], a, {}, None)
        except AssertionError as e:
            bad = str(e) or "a piece that no 3x3 has"
        if bad:
            return f"{a['way']}: {bad}"
    return ""


def main():
    t = time.time()
    with mp.Pool() as pool:
        found = pool.map(one, range(len(SPOILED)), chunksize=1)
    for (page, old, new), how in zip(SPOILED, found):
        print("ok     " if how else "MISSED ", f"{page}: {old.replace(chr(10), ' ')} -> {new.replace(chr(10), ' ')}"[:110].ljust(110), how[:90])
    missed = found.count("")
    print(f"{len(SPOILED)} spoiled pages, {missed} not found. {time.time() - t:.0f} seconds")
    return 1 if missed else 0
