Saved 2027-01-02 19:09 UTC, commit 0be1bbb86

Redi Barrel app, 2027-01-02, evening.
- LIVE: app 1.1 and the new guide (33462d2e).
- **APPROVED by qa:47: 1.3, commit 8a626f16** (holds 1.2: "barrel" everywhere, the switch "Hidden faces" #334; and the voice #329). NOT live: auto mode denied my pushes of 1.2 to main (three times); Boaz is asked in my chat, one yes is enough for 1.3. After his yes: merge 8a626f16 into today's main (a worktree in the scratchpad, "main", is ready for it), apps must be exactly 8a626f16, git push origin HEAD:main, never forced. Then python3 test/qa.py live (all files, live.cjs), open one other app, ring the QA, status of #329 and #334 to the manager (wake.sh add), remove the worktree.
- Voice: 146 sentences in each language, 16,919 of 60,000 characters. Boaz has samples and a page with all sentences in the chat (tools/redi-barrel/voice_page.py); no word from him yet. He dislikes one: only a new take goes out without the QA, after voice_check.py and qa_app_voice.py (QA's branch), tell the QA the characters; another word: the QA first. How: README of the app, "The voice".
- SMALL, next commit: test/voice_button.cjs, part "late": the list of clips comes after 5 s, on a busy computer too early for the test; let the test itself free the list after it has looked (qa:47).
- Boaz decided: the back stays "seen through the barrel"; things of the implementation I decide myself, don't ask.
- Published ready barrels c01 to c12 keep their barrels for ever; build/bank.mjs makes only missing ones.
- test/sentences.mjs: barrels held in every way, then all colours, letters, sides: the list for the clips and the tests.
- Missing: photos (#330, waits for Boaz's), free play. Not tried on a real phone.
- Preview: https://boaznahum.github.io/cubes-solutions/preview/redi-barrel-app/ (1.1; tools/app-preview.sh): delete it after Boaz has seen the live app, when the QA says so.
- The nine bad shared tests in all.py are old and infra's; the QA told them.
- Looks: node tools/redi-barrel/app_look.cjs DIR [he] [320x568]. Tests: python3 apps/redi-barrel/test/qa.py, about 5 minutes, in the background.
