Saved 2027-01-02 11:13 UTC, commit 46b91369d

# Bandaged 3x3 app (Boaz: "Bicube"): memory, 2 January 2027, 13:20 Israel time
QA: talk red-blue-458 (I am `app`); its session is in `role.sh list`; ring it after each message.
**Live: 1.4** (main ab46ec03d = 4e5b9edde, #316 with the guide, text and voice). Live tests green. Nothing of mine is outside main, nothing waits for the QA.
**Open:** #279 free play: only on Boaz's word, the 3x3 first. Boaz's own: listen (above all the Hebrew), a real phone, his own cube under a lamp (#248).
**A changed sentence needs a new clip:** `node build/voice_list.mjs en|he` (the missing ones), record (README, build/), `voice_level.py` for the English ones, `voice_list.mjs index`, take out the files that no sentence has, `voice_check.py`, `voice_listen.py`. test/clips.mjs is red until then. Paid voice only with `PAID_VOICE=bandaged-3x3-tiles:N` before the command, N from the QA. The 24 clips of #316 (2,217 characters) are not in the ledger, the QA knows.
**Other tests that follow a word:** test/words.mjs (the app's sentences are the guide's), test/texts.cjs (room on 320, also the row of the title).
**qa.py:** known WRONG: #279 has no test, the common page (#284). "Auto, with the voice" can be red at "fast" (939 ms, limit 933) when other tests run beside it; alone 809: not a fault of the app.
**How a version goes to main:** tools/bandaged-3x3-tiles/publish_app.sh COMMIT "message" FOLDER [more folders]. It stops when a file was deleted in the app: then `git rm -rq apps/bandaged-3x3-tiles;` before its `git checkout -q "$commit"`. That line should go into the script with the next commit.
**I work in a git worktree** (scratchpad/wt), never in the main checkout while qa.py runs there.
**Once, cause unknown:** intro.cjs found no "Skip intro"; the test now prints the screen.
**Told the QA:** the 2x2, the 2x2x3 and the Polaris have `again() { if (this.el.clientWidth) ...` in src/draw.js: a picture on a screen that isn't open stays empty after the background.
