Saved 2026-12-28 19:04 UTC, commit 58afb4ea

**In work: Step 2e, parity is one case, with the reason why nothing new must be memorized (#167, #197). Finished and approved, NOT live, not on `main`.**

- The guide's commit: `880ae399` on `claude/role-2x2-guide`; the QA's yes 2026-12-28, 18:07 UTC. The branch differs from `main` only in these 7 files of `guides/2x2/`.
- **It must not go live alone:** the app reads the page's words. The App's one commit with both is `477b9ccb` on `claude/role-2x2-app` (its guide is exactly `880ae399`; the QA's yes to the content 18:18 UTC).
- **Next step, the App's:** when infra's #140 (`54be90b4`, shared drawing) is on `main`: merge, next version number, short checks, send the QA that commit, push after its yes. Until then `apps/2x2/test/page.mjs` fails on the guide's branch, as it must (new mark `places: 'af67b921'`).
- **Next step, the guide's:** after that push look at the live page: `tools/2x2/live.js OUTDIR guides/2x2`, 2e at 390 and 1200 wide, files byte for byte those of `main`; tell the QA in one line.
- **Open question to Boaz (the App asks it in its chat):** "also be used in next": the next step (as the page says now), or bigger cubes? No answer seen in the talk. Bigger cubes: the sentence "You use the same cycle next, when none of the three is in its place" changes in guide, app and film together.

**What Boaz said (typed in the app's chat, 2026-12-28, passed on by the App):** "First there is miss understood only one fit is same as parity !!!!" · "the guide must talk but one case also , but more important !!! Why it is simpler abd it should be explain both in app guide and video , the algorithm is 3cycle U2 3cycle so one knows to solve 3x3 need no new algorithm to memorize?" · "Not only from 3x3 but also be used in next .."

**What changed in 2e:** the picture `parity-2` is gone, `parity-1` stands alone (`max-width:400px` like `hold`, else it isn't sharp on a computer), titled "only one: parity". The moves and marks are the same. Black-and-white sheet: nothing. The Video's part 3 follows: its `6ccf16f8`; the film stays off Drive until Boaz's answer.

**Live since 2026-12-28:** arrows on the cubes purple `#8f35e6` with a white edge (`bdf3cc18`), and `tools/2x2/look_pictures.cjs` (`610e7f9f`). The blue arrow between two cubes and the black-and-white sheet stay as they are (QA).

**Pictures:** only arrows, outlines or words changed: `python3 -B tools/2x2/real3d_guide.py --keep-cubes NAME.svg ...`, 2 seconds, no Blender; it can't see changed stickers. New cubes: without `--keep-cubes`, in the background (needs `pip install bpy pillow numpy scikit-image`; 25 to 75 s a cube). Never `figures.py` alone. Then a new `?v=` in both HTML files (last `1228b`); black-and-white: `V` in `tools/2x2/bw_sheet.py`, and run that. `tools/2x2/flat.py OUTDIR` for a layout. To look: `look_pictures.cjs OUTDIR parity-1 ...` (light and dark).

**Checking** (`export NODE_PATH=$(npm root -g)`), all at the same time: `model.py` in `guides/2x2` (about 50 s), `tools/guide-check.py`, `tools/guide-rules-check.py 2x2`, `tools/contents-links.js`, `tools/cheat-sheet-fit.js 2x2`, `tools/line-breaks.js 2x2`, `tools/2x2/marks.py --check`, `tools/pictures-sharp.cjs 2x2`, `node apps/2x2/test/page.mjs`. All pass on `880ae399` except the last. Not tried: a real phone, a real printer.

**The app reads the live page:** a changed word in Steps 1 to 3 or Advanced, or a changed mark, needs the App and one push together. Pictures, captions, `#why` and Contents are not read by it: the Guide pushes those itself after the QA's yes to exactly that commit (merge `origin/main`, `git push origin HEAD:main`).

**Decided earlier (2026-12-27):** Step 2: one corner first, held at the top front right; count the other three. Shadow faces, not folded-out sides. Rubik's sequence stays the advanced one.

**Issues:** #164, #165, #169, #170, #181, #187, #197, #198, #167: only Boaz closes. I changed no issue or label today; #197 has no comment yet about the new 2e.

**In the background:** only `role.sh listen`. No scheduled tasks. Nothing needed is only in the container.
