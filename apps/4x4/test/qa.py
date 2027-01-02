"""All tests of the 4x4 app but the one in a browser (node test/screen.cjs, run it after this one), before every push. There is no GitHub workflow (rules/issues.md): this is the only run.
    python3 test/qa.py [SEED] [N]        # N mixed cubes (1000), about a minute; exit code 1 if anything is wrong
The small tests run side by side with the two long ones, which use all processors themselves and so run one after the other."""
import os, subprocess, sys, time  # noqa: E401
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
APP, ROOT = os.path.join(HERE, ".."), os.path.join(HERE, "..", "..", "..")
seed, count = (sys.argv[1:] + ["qa", "1000"][len(sys.argv) - 1:])[:2]
LONG = [["python3", "test/stress.py", seed, count], ["python3", "test/stress.py", "broken"], ["python3", "tools/4x4/qa_engine.py", ".", count, seed]]     # the last: the QA's own test, with another cube
SHORT = [["python3", "test/cube_model.py"], ["node", "test/page.mjs"], ["node", "test/like3.mjs"], ["node", "test/words.mjs"], ["node", "test/scramble.mjs"], ["node", "build/bank.mjs", "check"], ["node", "build/look.mjs", "check"], ["node", "test/guide.mjs"],
         ["python3", "tools/4x4/marks.py", "--check"], ["python3", "guides/4x4/model.py"], ["python3", "guides/big-cubes/model.py"]]


def run(cmd):
    t = time.time()
    p = subprocess.run(cmd, cwd=ROOT if cmd[1].startswith(("tools", "guides")) else APP, capture_output=True, text=True)
    return cmd, p.returncode, (p.stdout + p.stderr).strip(), time.time() - t


def show(result):
    cmd, code, text, seconds = result
    lines = text.splitlines()
    keep = lines if code else [x for x in lines if not x.startswith("ok ")][:4] if "stress.py" in cmd[1] else lines[-1:]
    print("ok   " if code == 0 else "WRONG", " ".join(cmd), f"({seconds:.0f} s)")
    print("\n".join("      " + x for x in keep[-12:]), flush=True)
    return code


if __name__ == "__main__":
    start = time.time()
    with ThreadPoolExecutor(3) as pool:
        small = pool.map(run, SHORT)
        codes = [show(run(c)) for c in LONG] + [show(r) for r in small]
    print("all right" if not any(codes) else f"{sum(map(bool, codes))} WRONG", f"{time.time() - start:.0f} s")
    sys.exit(1 if any(codes) else 0)
