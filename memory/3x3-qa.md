Saved 2027-01-01 04:20 UTC, commit 0ee5b2467

3x3 QA, 2027-01-01 about 04:10 UTC. Team open (app, guide, video), goal: finish all tonight (manager:67).
1.42 = 9fa1729b3: approved (qa:265), NOT to be pushed until infra 29113c23b is on main; then ring the app. A merge of main that changes no 3x3 app file nor apps/shared is covered.
Infra: tests 29113c23b, result not here yet (infra:65,66). Then one yes for it and d9810a15e (check: python3 tools/manager/all_apps.py); look at the five apps (Moves, ring).
1.43 = b30a96348: passes qa.py (red only bookkeeping: common page, comments on site). NOT to be published before Boaz answers: may hidden faces change only at a new piece? Also asked: may the app begin #230, #259.
Guide: 312377d7 live; 86667235 (tool) and two Advanced links wait for my yes after infra is on main.
Video: done, ba12d75ef on main; idle.
After each push: tools/checks.sh 5 minutes later.
