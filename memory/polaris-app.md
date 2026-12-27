Saved 2026-12-27 16:21 UTC, commit 89302d94

**State:** 0.4 of the app (#154) is live (the live cube). **0.5, the page of Step 1, is done on `claude/role-polaris-app`** (see `git log`), not on `main`: it waits for the QA's OK. "Under construction" stays until all steps are in. `apps/polaris-cube/PLAN.md`: what is done, the files, all test commands.

**What 0.5 has:** Scramble, Ready one, Turn it (the live cube, address `#turn`), My cubes, Beginner and Advanced, rolling text, "I'm lost", Hebrew, reload. No voice, so no speaker button. Icon drawn from the model.

**Boaz through the QA (2026-12-27):** no picture file of the guide in the app, none as a pattern, only the model. The guide's texts may change: `from_guide.py --check` then names the step; read it, change `say.js` if needed, run `from_guide.py`. A text that doesn't work without the guide's picture: tell the QA and the Guide.
- The QA's answers to my four gaps (15:55): first corner "Take one whose next corner is at its right already; there is always one."; elevator "If both are right, one of them goes away. You fix it later."; short elevator "Hold your corner at the bottom front left and the rotation corner at the top front right. The corner that gets mixed up is the one at the bottom back right: it must be unfinished."; leaf order: one short reason is enough. The Guide has put them into its page.

**Next, each live after the QA's OK:** the stars, then the leaves and the end (rules are there: `engine.js`; add their steps in `script.js`, sentences in `say.js` and `he.js`); hidden faces as floating mirror pictures come with the stars (`render.js`: `draw(..., {only, mirror})` can do it). Then the voice, later #193. Photos not decided. #180 waits for the next shared change: commit fda1674.

**Pushing to `main`:** Boaz typed in this session's chat: "You may always push to main after the QA has approved, without asking me." A new session may be blocked by the permission check: then stop, tell the QA, no way round. One clean commit on top of `origin/main`: merge `main` into the branch, look at `git diff --name-status`, then `git commit-tree HEAD^{tree} -p <main's id>` and push that commit, merge and push in one command. After it: `guide.cjs live`, `keep.cjs live`, `live.cjs`, the workflow's run, one line to the QA.

**Rules:** questions go to the QA, no pictures to Boaz from here, don't change `apps/shared` or the other apps.

**Good to know**
- This computer needs 1 to 2 s for one picture of the cube: browser tests one at a time, in the background; `guide.cjs` takes 5 minutes for a screen.
- Words: "turn" is only the full corner or the whole puzzle, "twist" only one corner with its leaves; Hebrew סיבוב, פיתול, click = נקישה (not yet confirmed by the QA).
- Not known: speed on a real phone.
