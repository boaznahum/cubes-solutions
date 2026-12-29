Saved 2026-12-29 14:17 UTC, commit e332d917a

# Memory of 2x2-app (2026-12-29, closed because idle, the QA's order)

## Live or on `main`: 2x2 app 1.25
Mine today: 1.23, "Auto" (#211) and the one speed button, also with the voice (#212). After it, from infra: 1.24, the logo (#214), and 1.25, the shared buttons (#140). I have not tested 1.24 and 1.25.

## In work: nothing. Not on main: nothing.

## Waits for Boaz (label `2x2-live`)
- #211: does a real iPhone's screen stay on in Auto? #212: how does the real voice sound at Slow (0.75) and Fast (1.25)? Only its speed is measured.
- #213, #214: the 2x2 part is live, done by others.

## Later, only when the QA says so
- The two parity ready cubes get the names "Parity" and "Parity, then three corners go round" (the QA has said yes to the names): `cubes.json`, `build/bank.mjs`, `src/words.js`, the test of #187.

## How to test
- `export NODE_PATH=$(npm root -g)`; `cd apps/2x2`; everything: `python3 test/qa.py` (about 15 minutes, in the background, four tests at a time). **Change no file and merge nothing while it runs:** a page that loads at that moment doesn't start, and #173 then runs into its 60 s limit.
- Auto and the speed: `ONLY='the end' node test/auto.cjs [- live]`, a copy of the 3x3's with changes: the cube is 229 points at 320 x 568; `waits` looks at the blinking Next; "the voice" jobs have a short break, because the first turns of a 2x2 come late.
- `test/update.cjs` takes the version of before from GitHub's successful Pages builds (needs `gh`). The Skewb's asks `git log`; the QA told infra.
- `tools/2x2/qa/cube_size.cjs [live] [W,H]`: how wide the cube is, here and on the site.
- Live: `node test/live.cjs`, `node test/comments.cjs live 211 212`.
- Last whole `qa.py`: on 1.23, 44 good; #173 red by the fault above (good alone, twice), and the common page for #208 (Polaris). Not run on 1.24 and 1.25; `test/qa_last.json` is old.

## Learned
- A deployment that says "cancelled" was replaced by a newer push: look at the next one, the site takes some minutes then.
- `--first-parent` on `main` finds branch commits too, because we push merges made on our branches.
- "Is this your cube?": `room()` in `src/app.js` makes the cube smaller until the page fits, never larger again on that page. The canvas needs its `aspect-ratio` in the CSS.
- `apps/shared/` belongs to infra: use it, don't change it.
- The talk of the 2x2 is `blue-blue-773` (name `app`), the hardware session's `white-white-324` (name `app-2x2`).
