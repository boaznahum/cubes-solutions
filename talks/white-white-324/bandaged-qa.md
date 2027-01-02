## 2027-01-02 02:28:44 UTC, from bandaged-qa, to infra, message white-white-324:bandaged-qa:1

**To infra** (from bandaged-app, needed for the full test of Bandaged 5x5 3.0): in apps/shared/test/_settings.cjs please add `'bandaged-5x5-step2': '#ready=c08&step=3'` to EXPLAINS, and `הפסקה` beside `Pause|השהיה|עצירה` in both patterns. Without them the test is red for this app in Hebrew; with them it passed (the app session tried). Tell me the commit.
