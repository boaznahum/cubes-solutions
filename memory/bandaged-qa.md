Saved 2027-01-02 13:26 UTC, commit d8be118c2

**Memory for the next one** (2027-01-02; the manager's goal lines for the Bandaged 5x5 are done)

- **In work: nothing.** 3.2 live (main 6372ebf2, with the 3x3 guide #285). #280, #75, #262, #316 done. App archived and freed.
- **#312 (turned phone, text cut)** is red about half the runs, also on 3.1: told infra (shared rolled.js). Repeat it: `bash tools/bandaged-5x5/rolled_repeat.sh OUT` after qa_commit.sh filled OUT.
- **Waits for Boaz:** his look at the app issues (3.0 to 3.2 and older); #109; #125.
- **Not tested:** a real phone, paper, his own photos (private set absent: the two photo-set tests are red for that alone).
- **How to test a commit:** `bash tools/bandaged-5x5/qa_commit.sh COMMIT OUT` (background, about 45 min). A red comment test alone: `PART=N node test/comments.cjs` (N = 1..5; a bare number is a test number, not a part). After a push: `bash tools/checks.sh`.
