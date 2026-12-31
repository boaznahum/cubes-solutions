Saved 2026-12-31 15:01 UTC, commit aa51184ea

# polaris-guide: memory (2026-12-31, 17:01 Israel time, before a clear)

**The guide itself is live (aa434dce8). NOW: #220, the links into the app: done, on claude/role-polaris-guide, waits for the app.**

## Where it stands
- Commit 5d6992016 (page, tools, READMEs): the QA wrote "good, links and captions only" (qa:258). After it only `tools/polaris-cube/app_swap.py` and its README line were committed: the QA hasn't approved that commit, name it when you report.
- **Not on main, on purpose:** the QA writes when the app is live. The App needs first: ready cubes p14 to p20 (`app_examples.py --json`), page ids `gaps` and `stays` in the introduction; a wish: "This is an example" in place of "Your cube must look like this now" (guide:119).
- #220 has the label `working`.

## Next, when the QA says the app is live
1. Merge origin/main. 2. In the background: `NODE_PATH=$(npm root -g) node tools/polaris-cube/app_links.cjs OUT` (some minutes; 46 links, no bad line; ONLY=ready or ONLY=learn for a part). The App may have given other ids: then change the links and IDS in app_examples.py. 3. The checks of HOW-TO-MAKE-A-GUIDE.md. 4. `git push origin HEAD:main`, look at the live page, `tools/polaris-cube/live_same.py`. 5. #220: comment, `working` off, `live-check` and `polaris-live` on. Tell the QA.

## How the links are built
- `<span class="inapp">` in the figcaption; not printed. "This puzzle" = the picture's own puzzle; "another" or "the same case" = a different one with that case.
- Links stay inside figures: from_guide.py (app) strips figures, so its hashes don't change. `from_guide.py` WRITES guide.js when it is run with anything but --check: never run it here without --check.
- No link: corner 2 at the bottom back left (the app never meets it).

## How the guide is built
- model.py: LETTERS R L B F r f (B = ULB, F = DLF), ELEVATOR, LAST, LAST_BACK, GET_READY, check_step3. figures.py: STEP3, VIEW3 and MOVE_VIEW3 (yaw -10), step3_pictures. Pictures: tools/polaris-cube/real3d_guide.py, never figures.py alone. all_cases.py solves by the page's own list.
- from_guide.py takes sentences from the parts turns, corners, stars, story: keep them word for word.

## Always
No timers, no listener: `role.sh news` at the start, when rung, before a turn ends; after each talk.sh send ring the one it names. Opus, effort medium. Commands under a minute, long ones in the background. No scripts left in the scratch folder. Times in Israel time.

## Open
#218 (arrows), #120, #194, #155 wait for Boaz or the QA. The clips with the new letters are the Video's.
