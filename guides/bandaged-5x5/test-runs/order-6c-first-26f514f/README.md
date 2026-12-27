# Can 6c (last centres) come before 6a and 6b (edge halves)? Watcher session, 2026-12-26

Boaz's question, run on main 26f514f: `python3 tools/bandaged-5x5/order_6c_first.py 1000 1`. 1000 real scrambles (kind "full",
seed 1, the same cubes as solve_test.py), whole solves, steps 1-6, page algs only. Order 2 checks what each step really keeps: 6c first
leaves every non-centre piece where it was (up to a turn of the top); 6a and 6b leave every centre's colour as it was (after parity's
u: as u left them). Nothing in solve_test.py or on the page changed.

| | 1. guide's order: 6a, 6b, 6c | 2. 6c first: 6c, 6a, 6b (+ 6c again) |
|---|---|---|
| Solved | **1000** | **1000** |
| Stuck / FAIL | 0 / 0 | 0 / 0 |
| Parity in 6b | 523 | 523 |
| 6c done twice | - | 523 (exactly the parity cubes) |
| Turns, mean (all cubes) | 491.9 | 554.4 (+62.5) |

The second 6c costs 124 turns on each parity cube (64.9 a cube over all 1000). So 6c first works, on every cube, but costs about
62 turns a cube on average: nothing on the cubes without parity, about 124 more on the half that meet parity (parity's u moves 12
side centre pieces, which 6c then has to fix again).

All 6a and 6b moves kept every centre's colour, and all 6c-first moves kept every edge half and corner: no step met a move
that the other order forbids.
