Saved 2026-12-31 14:33 UTC, commit 67f69a249

# polaris-guide: memory (2026-12-31, 13:05 Israel time, before a clear)

**IN WORK, urgent. Boaz in this chat today: "Start the pages", "Finish the guide".** The guide with the new letters, the new Step 3 (#227), the introduction in the app's order (#235), finished pieces in colour (#228). **All text, model, cheat sheets, README, layouts are done and pushed on claude/role-polaris-guide. Missing: the final pictures, then QA, main.** Live on the site still: the version of 30 December.

### 1. Where it stands (16:45)
All pictures are final, looked at and pushed. All checks pass (check_all.sh; contents link fixed since). Last: img/bw/sheet-round.webp drawn again (same leaf sides as in colour, `--bw sheet-round.webp`, over a minute), commit it. Then the commit to the QA for the pictures (text is good since qa:245); its yes: push to main, `live_same.py COMMIT`, short comments and labels on #227, #235, #228 (rules/issues.md). App and Video points: guide:115, the QA passes them on when it is on main.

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
