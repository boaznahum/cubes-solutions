Saved 2026-12-28 22:04 UTC, commit b0c51125

# Memory of 2x2-app (2026-12-28, shutdown of all sessions, Boaz's order)

## Live: 2x2 app 1.20
Parity needs no new sequence (1.16), a number and a trash on each photo (1.17), the shared drawing #140 (1.19), small phones (1.20, #210). Everything of the app itself is on `main`.

## Nothing is off main. One thing to do when #207 is live
- `apps/2x2/test/voice_stops.cjs` is on `main` (`b0c51125`), but **not yet in `test/qa.py`**: it is red until infra's #207 (`dc215432` on `claude/role-infra`, 2x2 app 1.21) is live: "every clip hangs: Next is on never", twice, all else good. It tries the real clips at normal speed: Pause, "Go on", Next, the speaker in the middle of a sentence, a clip that hangs; English and Hebrew, about 75 seconds.
- **Then:** is `hang = ` in `apps/shared/voice.js` on `main`? Add to `TESTS` in `qa.py`: `"the voice, stopped in the middle": NODE + "voice_stops.cjs"`; run it here and with `live`; the QA's yes; push. The same stands in a comment on #207.
- My green for `dc215432` is with the QA. A remark, no fault: with no clip at all each sentence costs about 12 s (3 sentences: 37 s until Next); infra could wait less after the first one that hangs. No answer yet.

## Later, only when the QA says so
- The two parity ready cubes get the names "Parity" and "Parity, then three corners go round" (the QA has said yes to the names): `cubes.json`, `build/bank.mjs`, `src/words.js`, the test of #187.

## Issues
- Closed on Boaz's word: 164 165 166 167 169 170 172 174 176 181; 197 and 210 are closed too.
- Open with `live-check`, for Boaz: 173 175 177 187, and the "All apps" ones 188 196 202 204 209 (the 2x2 part is live).

## How to test
- `export NODE_PATH=$(npm root -g)`; `cd apps/2x2`; everything: `python3 test/qa.py`. Small phones: `SIZE=320,568 node test/photo_page.cjs -` and `SIZE=375,547 node test/photo_page.cjs - he`. Live: `node test/live.cjs`, `node test/comments.cjs live 210 209`.
- `PART=3 node test/browser.cjs -` takes about 5 minutes; a limit of 270 s cuts it off ("browser has been closed"), which is no fault.
- `tools/app-page-check.py` was red only for #208 (Polaris) when last run. The whole `qa.py` was not run on 1.20; `test/qa_last.json` is old.
- Never tried: a real iPhone; a phone that sleeps in the middle of a sentence.

## Learned
- "Is this your cube?": `room()` in `src/app.js` makes the cube smaller until the page fits, not while a colour is chosen, and never larger again on that page. The canvas needs its `aspect-ratio` in the CSS: before its first drawing it has another height and the measuring is wrong.
- The talk of the 2x2 is `blue-blue-773` (name `app`), the hardware session's `white-white-324` (name `app-2x2`).
