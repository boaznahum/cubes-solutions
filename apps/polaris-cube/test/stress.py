"""Many mixed cubes: does the app's cube stay a real Polaris?   python3 test/stress.py [NAME] [HOW_MANY]     broken: is this test strict?

NAME gives the cubes: another name, other cubes (push; qa and a number). Each cube is mixed as the page mixes it, and after every
move all 78 coloured surfaces are compared with the guide's model.py (states.py). Then other cubes, tapped into the buttons at the
same moment and all undone, against a second reader of the matrices (tools/polaris-cube/app_state_check.py).
broken: copies of the app with one crude change each; every one must be found. Needs node and numpy."""
import os
import shutil
import subprocess
import sys
import tempfile
import zlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../.."))
CHANGES = [("cube.js", "back ? 120 : -120", "back ? -120 : 120", "a turn and a twist go the wrong way"),
           ("cube.js", "dot(cap(cube.pose[q], q), axis) === 3", "dot(cap(cube.pose[q], q), axis) === 3 && q !== 'leaf:URF.R'", "a twist leaves a leaf behind"),
           ("cube.js", "low < -1e-6 && high > 1e-6) stuck.push(q); else if", "low < -9 && high > 1e-6) stuck.push(q); else if (q !== 'star:F' &&", "a turn leaves a star behind"),
           ("cube.js", "next.open = what > 0", "next.open = false", "the cube forgets that its corners are twisted"),
           ("live.js", "this.row.shift(); this.cube = next;", "this.row.shift(); if (this.done.length !== 7) this.cube = next;", "one of many quick taps is lost"),
           ("live.js", "this.add(back(this.plan.pop()))", "this.add(this.plan.pop())", "Undo does the move once more")]


def run(root, name, many):
    seed, app, env = str(zlib.crc32(name.encode()) % 100000 + 1), os.path.join(root, "apps/polaris-cube"), {**os.environ, "PYTHONPATH": os.path.join(root, "guides/polaris-cube"), "PYTHONDONTWRITEBYTECODE": "1"}
    for cmd in ([os.path.join(app, "test/states.py"), str(many), seed], [os.path.join(root, "tools/polaris-cube/app_state_check.py"), app, str(max(2, many // 4)), seed]):
        r = subprocess.run([sys.executable, *cmd], capture_output=True, text=True, env=env, cwd=app)
        if r.returncode:
            return False, (r.stdout + r.stderr).strip().split("\n")[-1][:200]
        said = r.stdout.strip()
        if root == ROOT:
            print(said)
    return True, ""


def broken():
    missed = 0
    for file, old, new, what in CHANGES:
        with tempfile.TemporaryDirectory() as top:
            for d in ("apps/polaris-cube/src", "apps/polaris-cube/build", "apps/polaris-cube/test", "apps/shared", "tools/polaris-cube", "guides/polaris-cube"):
                shutil.copytree(os.path.join(ROOT, d), os.path.join(top, d), ignore=lambda _, names: [n for n in names if n.endswith((".jpg", ".png", ".webp", ".svg", ".html"))])
            shutil.copy(os.path.join(ROOT, "apps/polaris-cube/package.json"), os.path.join(top, "apps/polaris-cube"))
            if what == CHANGES[0][3]:      # first the copy as it is: it must be right
                good, said = run(top, "strict", 2)
                if not good:
                    sys.exit(f"WRONG: the copy without a change is not right: {said}")
            path = os.path.join(top, "apps/polaris-cube/src", file)
            text = open(path, encoding="utf-8").read()
            if text.count(old) != 1:
                sys.exit(f"WRONG: {file} has changed, this test can't make its change any more: {old}")
            text = text.replace(old, new)
            if "a star behind" in what:
                text = text.replace("&& (high > 1e-6) out.push(q)", "&& high > 1e-6) out.push(q)").replace("mine.size !== (k === 'turn' ? 19 : 4)", "false")
            if "leaf behind" in what:
                text = text.replace("mine.size !== (k === 'turn' ? 19 : 4)", "false")
            open(path, "w", encoding="utf-8").write(text)
            good, said = run(top, "strict", 2)
        missed += good
        print(f"{'WRONG: not found' if good else 'ok  found'}: {what}{'' if good else ' (' + said[:90] + ')'}")
    return missed


if __name__ == "__main__":
    if sys.argv[1:2] == ["broken"]:
        sys.exit(1 if broken() else 0)
    fine, why = run(ROOT, (sys.argv[1:] or ["push"])[0], int((sys.argv[2:] or [40])[0]))
    print("all right" if fine else f"WRONG: {why}")
    sys.exit(0 if fine else 1)
