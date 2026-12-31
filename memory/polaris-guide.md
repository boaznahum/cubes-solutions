Saved 2026-12-31 13:00 UTC, commit f84305d35

# polaris-guide: memory (2026-12-31, 13:05 Israel time, before a clear)

**IN WORK, urgent. Boaz in this chat today: "Start the pages", "Finish the guide".** The guide with the new letters, the new Step 3 (#227), the introduction in the app's order (#235), finished pieces in colour (#228). **All text, model, cheat sheets, README, layouts are done and pushed on claude/role-polaris-guide. Missing: the final pictures, then QA, main.** Live on the site still: the version of 30 December.

### 1. The final pictures (go on here first)
- About 65 single drawings, 1 to 2.5 minutes each here (4 cores, no card). Stopped by its time limit of 2 hours at 14:58, started again at 15:00 with 38 done, now straight into guides/polaris-cube/img with the right titles (so no extra run at the end once it ends with "exit code 0"): `pgrep -af real3d_guide`. Every finished drawing stays in /tmp/polaris-real, nothing is drawn twice.
- It isn't running any more, or it is done: run it (again) in the background, up to 2 hours; when all is in the store it only puts the pictures together, a minute. **Run it once more in any case at the end: the titles of s3-front changed after the process began.**
  `python3 -B tools/polaris-cube/real3d_guide.py --samples 32 --store /tmp/polaris-real --out guides/polaris-cube/img s3-front.webp s3-corners.webp s3-ready.webp s3-elevator.webp s3-swap.webp s3-last.webp s3-ring.webp s3-round.webp s3-round-2.webp n-gaps.webp n-corners.webp sheet-hold.webp sheet-elevator.webp sheet-round.webp m-back.webp m-back-p.webp m-front.webp m-front-p.webp m-twist-right.webp m-twist-right-p.webp m-twist-front.webp m-twist-front-p.webp n-R-r.webp s2-run-1.webp s2-run-2.webp s2-cycle.webp`
- hw has the same order (white-white-324:guide-polaris:22, result on claude/polaris-pictures), 10 minutes with the card, but it wakes only when Boaz writes to it; I asked him in my last message. It says "done": merge that branch, stop the process here (only mine), but s3-front must have the titles "leaf at Back" / "leaf at Right" (from a later commit than the order names), so put that one together anew.
- The black-and-white pictures (img/bw) are final and committed. The old pictures are deleted.
- Drafts to look at a layout: `--draft --samples 1` with its own --store and --out, 12 s a drawing.

### 2. Then
1. Look at the pictures (`picture_sheet.py`), `phone_page.py OUTDIR`, dark mode; `bash tools/polaris-cube/check_all.sh` in the background, all exit 0 (model.py alone takes over 2 minutes). With the drafts pictures-sharp was good but for m-front*, m-twist-front*, s3-front: they have --phone:285px now, look again. ?v= is 1231a for all.
2. The commit to the QA. **It has read the text and said good (qa:245, for a42b7a087); it only wants to see the pictures before main.** Its yes: push to main, `python3 tools/polaris-cube/live_same.py COMMIT`, short comments on #227, #235, #228, labels (rules/issues.md).
3. App and Video were told through the QA in guide:115: from_guide.py once more (all sentences are the same word for word), the letters in intro.py and clips.py.

### 3. New work, after or together with that: #220, links from the guide's examples into the app
qa:244 (read, not answered): Boaz in the App's chat, "Can the guide start add links to steps ?", answered yes. The app side is live: #learn=moves&step=R (R' is Rp), front, star, corners; #ready=p08&step=2.1, #ready=p09&step=3.1. Format: apps/polaris-cube/src/link.js; ids: cubes.json. An example that no ready cube has: tell the App. **qa:246: app 1.21 is live, Boaz: "Ok when app done inform the guide it can embed links in the guide". So the links go with the letters and Step 3: put them in while the pictures are drawn.**

## How it is built now
- model.py: LETTERS R L B F r f (B = ULB, F = DLF), ELEVATOR, LAST, LAST_BACK, GET_READY, LETTER_LEAVES, step3(), check_step3.
- figures.py: STEP3, DONE, VIEW3 and MOVE_VIEW3 (yaw -10; the hidden faces keep the look of yaw -25), step3_pictures (front, ready, elevator, swap, last, ring), step3_round, FAR_B and NAME_UP (the back face behind the arrow of B), n-gaps, n-R-r.
- all_cases.py step3() solves by the page's own list; 360 puzzles, at most 21 sequences, 85 % of solves have one or two corners at the very end.
- Text: guides/polaris-cube/index.html; from_guide.py takes sentences from the parts turns, corners, stars, story: keep them word for word.

### Always
**No timers, no listener:** `role.sh news` at the start, when rung, before a turn ends; after each talk.sh send ring the one it names with send_message; the manager is rung only for --now and --boaz. Effort medium. Scripts never stay in the scratch folder.
Boaz writes in this chat himself; often on a voice call too, that record is background only. Times in Israel time, links as markdown.

## Open
#218 (arrows), #120, #194, #155 wait for Boaz or the QA. The app's introduction: nothing for the guide.
