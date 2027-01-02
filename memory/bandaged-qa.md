Saved 2027-01-02 09:57 UTC, commit 36f27c2f0

**Memory for the next one** (2027-01-02; Boaz: "Yes, shut down all six": team closed)

- **In work: nothing.** All 23 lines of `tools/bandaged-5x5/PLAN.md` are done and live: app 3.1, the guide with the one-sequence yellow cross (Boaz said yes, Q-4876), the video texts.
- **Live check of 3.1:** full `qa.py --quick` marked parts 1-3 red; all 21 tests passed alone on the live site, `_slow` green. Likely slow loading in parallel, not proven.
- **Waits for Boaz:** his look at the app issues of 3.0 and 3.1 and the older ones; #109 (4-page colour sheet); #125 (YouTube description line).
- **Never asked of Boaz yet:** should the introduction also appear in "Advanced", as it does now?
- **Not tested:** a real phone, paper, his own photos (private set absent), about 100 new voice clips.
- **How to test a commit:** `bash tools/bandaged-5x5/qa_commit.sh COMMIT OUT` (background, 30-75 min). A red comment test: alone, `node test/comments.cjs N`. After a push: `python3 test/qa.py --quick --done` in apps/bandaged-5x5-step2 (background, no short timeout), then `bash tools/checks.sh`. `_slow.cjs` tests only the local copy.
