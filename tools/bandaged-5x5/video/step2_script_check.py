"""Checks part3-step2.txt (or another script) against the guide's step 2, without making the video.

    python3 step2_script_check.py [SCRIPT]

Every case shown on a cube is the one the recipe finds first there, in the same hold; every `do` is a case's moves or only y and Dw;
in a whole step 2, all 8 tiles are up at the end; titles and spoken titles say the guide's words; no forbidden word is used.
(make.py itself refuses a case whose conditions don't hold, and moves that aren't the case's.)
"""
import os
import re
import sys

import step2_cases as C

M, V = C.M, C.V
SCRIPT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(C.HERE, "part3-step2.txt")
sys.argv = ["make.py", os.devnull]
import make  # noqa: E402
FORBIDDEN = r"\blist\b|clears the way|from picture|place behind|\bmodel\b|\btests?\b|\bboaz\b|picture \d|computer|percent|%"
shown = section = ""
state, last, whole, cid, moves, bad, cases, used = None, None, "", None, "", [], 0, {}


def first(st):
    (y, d, key, mv), _ = V.recipe(st)
    return key, M.run(" ".join(x for x in (y, d) if x), st)


def end():
    if whole and whole != "demo" and any(v is None for v in M.tile_places(state).values()):
        bad.append(f"cube {whole}: not all tiles are up at the end")


for no, ln in enumerate(open(SCRIPT, encoding="utf-8"), 1):
    cmd, _, arg = ln.strip().partition(" ")
    if cmd in ("text", "title", "card", "note") and re.search(FORBIDDEN, arg.replace("boaznahum.github.io", ""), re.I):
        bad.append(f"line {no}: forbidden word: {arg}")
    title = re.match(r"Case (\d+): (.*)", arg) if cmd == "title" else None
    if title and title[2] != C.CASES[title[1] + "-R"]["title"]:
        bad.append(f"line {no}: the guide's title is {C.CASES[title[1] + '-R']['title']}")
    if cmd == "title" and arg.startswith("A whole step 2") or cmd == "show":
        end()
        whole = ""
    if cmd == "show" and arg.startswith("step2 "):
        _, n, *turns = arg.split()
        state = last = M.run(" ".join(turns), C.after_step1(n))
        cid = None
        whole = n if section.startswith("A whole") else "demo"
    elif cmd == "show":
        state = None
    elif cmd == "cube":
        name = arg.split()[0]
        state, whole, cid = M.run(" ".join(C.cube(name).split()[1:]), make.start(C.cube(name).split()[0]), M.BARS), "", None
        shown = name.split(":")[0].replace("red-", "")
        used.setdefault(name, []).append(no)
    if cmd == "title":
        section = arg
    if cmd == "nofit":
        shown = arg
    if cmd == "text" and "take the next source" in arg.lower() and state and shown and not whole:
        for k, k_case in C.CASES.items():      # no other case of this colour may fit the same tile
            if k_case["tile"] == C.CASES[shown]["tile"] and k_case["colour"] == C.CASES[shown]["colour"] and not C.why_not(state, k):
                bad.append(f"line {no}: {k} fits this tile, so it isn't the next source's turn")
    if cmd == "match" and whole:
        key, st = first(last)
        if key != arg or st != state:
            bad.append(f"line {no}: the recipe finds {key} first, not {arg}, or in another hold")
        cid, cases = arg, cases + 1
    elif cmd == "do" and whole and state:
        state = M.run(arg, state, M.BARS, check=True)
        if cid:
            last, cid = state, None
end()
again = {k: v for k, v in used.items() if len(v) > 1}
print(f"{cases} cases in whole solves; {len(used)} other cubes" + (f", used twice: {again}" if again else ""))
print("\n".join(bad) or "ok")
sys.exit(bool(bad))
