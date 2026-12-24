"""Makes ../example.json: a scrambled cube with step 1 done, for readers without a cube.   python3 test/example.py SEED NUMBER"""
import json, os, sys  # noqa: E401
HERE = os.path.dirname(os.path.abspath(__file__))
SEED, I, sys.argv = sys.argv[1], int(sys.argv[2]), [sys.argv[0], "1"]
sys.path.insert(0, HERE)
import cube_model as C  # noqa: E402  (its names of the squares)
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tools", "bandaged-5x5"))
import step2_robot as B  # noqa: E402
M, T = B.M, B.T
run = T.Run(T.make("full", SEED, I))
T.step1(run)
st = next(M.run(y, run.st) if y else run.st for y, _ in B.R.F.HOLDS if T.yellow_ok(M.run(y, run.st) if y else run.st))
face = {i: M.FACE_OF[M.STICKERS[st[i]][1]] for i in range(150)}
json.dump({"colours": {n: "BRGOYW"["FRBLUD".index(face[i])] for i, n in C.AT.items()}, "tiles": [p.split(" ") for p in C.pairs(st)]},
          open(os.path.join(HERE, "..", "example.json"), "w"))
print("written: cube", SEED, I)
