"""Line 1 (#317): the guide's model.py against the QA's own engine: colours, every turn, every sequence, both ways up.

    python3 tools/redi-barrel/qa_model.py [FOLDER of model.py]      # default guides/redi-barrel
"""
import pathlib, random, sys
import numpy as np
import qa_engine as qa
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else str(pathlib.Path(__file__).parents[2] / "guides/redi-barrel"))
import model as m
NAMES = dict(R="red", B="blue", Y="yellow", G="green")
H = {"y": np.array(m.Y), "flip": np.array(m.FLIP)}
b = qa.Barrel()
assert set(b.m) == set(m.PIECES) and all(NAMES[qa.home_colour(p)] == m.COLOUR[p] for p in b.m); print("ok  the colours of all 20 pieces")
assert np.array_equal(H["y"] @ (-1, 1, 1), (1, 1, 1)) and np.array_equal(H["flip"] @ (1, 1, 1), (-1, -1, 1)); print("ok  y and flip")
same = lambda st, b: all(np.array_equal(st[p], b.m[p]) for p in b.m)
random.seed(11)
for _ in range(400):
    b, st, words = qa.Barrel(), m.start(), []
    for _ in range(25):
        w = random.choice("1234") + random.choice(["", "i"]); words.append(w); b.do(w)
        if random.random() < .3:
            w = random.choice(["y", "flip"]); words.append(w); b.m = {p: H[w] @ r for p, r in b.m.items()}
    st = m.run(" ".join(words)); assert same(st, b), words
    assert m.solved(m.run(" ".join(m.inverse(w) if w[0] in "1234" else " ".join([w] * (3 if w == "y" else 1)) for w in reversed(words)), st))
print("ok  the same as the QA's engine on 400 scrambles of 25 turns with the barrel turned between them, and back again")
assert [c[1] for c in m.CHECKS] == qa.SEQUENCES or sorted(c[1] for c in m.CHECKS) == sorted(qa.SEQUENCES); print("ok  the seven sequences of the plan")
