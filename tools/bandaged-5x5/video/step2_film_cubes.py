"""Are the cubes in step2_film_cubes.txt and ../step2_advanced_cubes.txt still those of the day of the films? Exit 1: no.

    git worktree add --detach OLD 4b114d4e8              # the tools of that day (2026-12-24)
    python3 step2_film_cubes.py OLD                      # compares; prints the lines of step2_film_cubes.txt as OLD makes them
    git worktree remove OLD

For a new film: run it with "." as OLD, on the day of the film, and put its new cubes in FILM and in the .txt.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILM = ["48", "335", "5554"]                               # "show step2 48" in part3-step2.txt
ADVANCED = [f"adv1-{n}" for n in range(1, 7)]              # step2-advanced-1.txt
# Runs in a process of its own, with the tools of one checkout: {name: [cube, moves of step 1]}
CODE = """import json, sys
sys.path.insert(0, sys.argv.pop(1)); film, advanced = json.loads(sys.argv.pop(1))
import step2_cases as C
out = {i: [repr(C.after_step1(i)), C.V.start(int(i))[1]] for i in film}
out.update({i: [repr(C.after_step1(i)), ""] for i in advanced})
print(json.dumps(out))"""


def cubes(root):
    video = os.path.join(os.path.abspath(root), "tools", "bandaged-5x5", "video")
    return json.loads(subprocess.check_output([sys.executable, "-c", CODE, video, json.dumps([FILM, ADVANCED])], cwd=video))


if __name__ == "__main__":
    old, now = cubes(sys.argv[1]), cubes(os.path.join(HERE, "..", "..", ".."))
    for i in FILM:
        print(f"{i} full:1:{i} {old[i][1]}")
    other = [i for i in old if old[i][0] != now[i][0]]
    print("other cubes: " + ", ".join(other) if other else f"ok: {len(old)} cubes, the same")
    sys.exit(bool(other))
