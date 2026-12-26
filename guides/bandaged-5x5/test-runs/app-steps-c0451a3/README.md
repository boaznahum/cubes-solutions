# Bandaged 5x5 app, every step: big runs for the app's QA session, watcher session, 2026-12-26

Branch `claude/bandaged-app-qa`, commit c0451a3 (the app's files as on main f3b182e), `apps/bandaged-5x5-step2/test/stressN.py SEED N OUT.txt`.
Each solves with the app's own engine and has a referee after every answer. New seeds (q6, q5, q34, q1, q).

| Step | Test | Cubes | Finished | FAILED | Most |
|---|---|---|---|---|---|
| 6 | stress6.py q6 10000 | 20000 (10000 after steps 1-5 + 10000 mixed) | **20000** | 0 | 403 turns (mean 284), 47 answers |
| 5 | stress5.py q5 10000 | 20000 | **20000** | 0 | 173 turns (mean 112) |
| 3, 4 | stress34.py q34 10000 | 20000 | **20000** | 0 | 13 cases (mean 8.5) |
| 1 | stress1.py q1 10000 | 10000 (half step by step, half advanced) | **10000** | 0 | 71 turns (mean 45) |
| 2 | stress.py q 10000 (stricter referee) | 10000 + Boaz's cube + 4 stuck cubes | **10005** | 0 | 10 cases (mean 5.4) |

Cases that never came up: none. Every case id of steps 3, 4 and 6 on the page was used (s6b-parity as "s6b-parity swapped", 9992
times); every one of the 11 step 2 cases (case 11: 6 times, case 10: 40). Steps 1 and 5 (the 3x3 page's cases): every kind the
tests name came up; their names don't separate the two "three round" directions of step 5, or show which step 1 answers used the new
y way of the white cross (#88), so those two can't be confirmed from these summaries. Per-case counts: `summary*.txt`; one line a cube: `q*.txt`.
