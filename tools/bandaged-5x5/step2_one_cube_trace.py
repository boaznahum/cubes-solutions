"""Trace one stuck cube (full:SEED:i): its down tiles in each hold, then, after a given fix move
(hold, set-up, move), the page-only solver's plays. Usage: python3 step2_one_cube_trace.py i "hold setup" "move" [seed]
Design tool of the step 2 session (2026-12-21); run from anywhere."""
import sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")); sys.path.insert(0, ".")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
I, PRE, MV = int(sys.argv[1]), sys.argv[2].strip(), sys.argv[3]
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 1
sys.argv = sys.argv[:1]
import solve_test as T, model as m, step2_conditions as C
r = T.Run(T.make("full", SEED, I)); T.step1(r)
try:
    T.step2(r); print("not stuck"); sys.exit()
except T.Stuck as e:
    print("stuck:", e)
st = r.st
print("empty places:", sorted(m.step2_empties(st)))
s = m.run(PRE, st) if PRE else st
print("in hold", repr(PRE), "down:", [(m.step2_down_kind(m.where(s), p, q), " ".join(C.tile_cells(s, p, q))) for p, q in C.down_tile(s)],
      "empty:", sorted(m.step2_empties(s)))
print("legal:", m.legal(MV, s, m.BARS))
a = m.run(MV, s)
h = PRE.split()[0] if PRE and PRE.split()[0].startswith("y") else ""
a = m.run(T.inv(h), a) if h else a
r2 = T.Run(a)
try:
    T.step2(r2); print("then solved")
except T.Stuck as e:
    print("then stuck:", e)
for x in getattr(r2, "log", getattr(r2, "plays", [])): print("  ", x)
