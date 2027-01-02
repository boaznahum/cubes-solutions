"""Line 13 (#329): only the words of the app, played on the QA's own engine: every turn and every turn of the whole barrel comes from a sentence.

    python3 tools/redi-barrel/qa_app_words.py [N]        # N random barrels, both ways
"""
import json, pathlib, re, subprocess, sys
import numpy as np
import qa_engine as qa
ROOT = pathlib.Path(__file__).resolve().parents[2]
LEFT_TO_FRONT = np.array([[0,0,1],[0,1,0],[-1,0,0]])                      # left (-1,0,0) -> front (0,0,1), made here by hand
assert (LEFT_TO_FRONT @ (-1,0,0) == (0,0,1)).all()
WHOLE = {"the left side comes to the front": LEFT_TO_FRONT, "the right side comes to the front": LEFT_TO_FRONT.T, "the back comes to the front": LEFT_TO_FRONT @ LEFT_TO_FRONT,
         "Turn the barrel over": np.diag([-1,-1,1])}
runs = json.loads(subprocess.run(["node", str(ROOT / "tools/redi-barrel/qa_app_words.mjs"), sys.argv[1] if len(sys.argv) > 1 else "300"], capture_output=True, check=True, text=True).stdout)
home = {p: p for p in qa.Barrel().m}; most = 0
def whole(b, m): b.m = {p: m @ r for p, r in b.m.items()}
def flat_top(b): return sum((b.m[c] @ (0, c[1], 0))[1] == 1 for c in qa.CORNER.values() if b.at(c)[1] == 1)
for r in runs:
    b = qa.Barrel()
    for w in r["mix"]: whole(b, LEFT_TO_FRONT) if w == "y" else whole(b, WHOLE["Turn the barrel over"]) if w == "flip" else b.do(w)
    stage, turns = "start", 0
    for p in r["pages"]:
        if stage == "1a" and p["stage"] == "1b" or stage == "2a" and p["stage"] == "2b": assert flat_top(b) == 4, ("corners not flat after " + stage, r["mix"])
        stage = p["stage"]; done = []
        for s in p["said"]:
            for words, m in WHOLE.items():
                if words in s: whole(b, m); break
            else: assert not re.search("whole barrel|over:", s), "a turn that I don't know: " + s
            if re.fullmatch(r"([1-4]i? ?)+\.", s): b.do(s[:-1]); done += s[:-1].split()
        if re.fullmatch(r"([1-4]i? ?)+", p["title"]): assert done == p["title"].split(), ("the title says " + p["title"], done)
        else: assert not done, p
        turns += len(done)
    one = next(iter(b.m.values())); assert all((x == one).all() for x in b.m.values()), ("not solved", r["way"], r["mix"]); most = max(most, turns)
print(f"ok  {len(runs)} times from mixed to solved by the app's words alone, at most {most} turns")
