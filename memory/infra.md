Saved 2026-12-28 20:57 UTC, commit 24aa2492

**State on 28 December, 21:05 UTC.**

**#140, the shared drawing: LIVE** (113daaaf): 2x2 1.19, 3x3 1.26, bandaged 2.24, Polaris 1.9, Skewb 1.20. Looked at on the site. QAs and manager know. Left in #140: "My cubes" and its buttons, not begun.

**In work: #207, a voice clip that hangs.** Repaired and tested on `claude/role-infra` (980cc2a1: `apps/shared/voice.js`, `test/voice.mjs`, `tools/cube-infra/voice_hangs.cjs`). Everything on the branch that main lacks is #207 and one test repair (`arrow_look.cjs`).
Next: when the 2x2 and the 3x3 have pushed what they hold (Boaz wants them finished first), give all five apps the next number and a note, let each QA test, `tools/cube-infra/for_main.sh`, push, look at the site. The QAs of the bandaged 5x5 and the Skewb are closed: ask the manager who tests there.

**Running:** the last Polaris walks and two voice tests on 24638dfb, only for the Polaris QA; tell it if one fails. "844x390 steps" is #208.

**Good to know**
- Before a push of all apps look whether main took the version numbers meanwhile.
- `menu.cjs` doesn't run for Polaris ("NOT RUN", exit 0): use its own `page.cjs`.
- Red on this slow computer, on main too: bandaged `menu.cjs` ("to page 4"), Polaris `comments.cjs 202` (no flash counted), Polaris `flash.cjs` with a white and red corner (the limit is too strict, random cubes), `app-page-check.py` (#208, #209, #210 not on the page).
- Long Polaris walks: `tools/cube-infra/guide_runs.sh`, 20 minutes each. Not more than 3 at a time, and nothing beside them.
- Write to the manager only with `bash tools/manager/wake.sh add infra < message.md`.
- The mark in the code is still called `orange`, on purpose; the colours are in `apps/shared/marks.js`.
- Seen, nobody told: the bandaged preview (`build/preview.py`) says "Step 6 could not be read from the guide", on main too.
