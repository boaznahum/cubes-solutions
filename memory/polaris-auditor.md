Saved 2026-12-30 16:14 UTC, commit 204151ed

# Polaris auditor: memory (30 December 2026, second audit)

**Done, and asleep.** Two audits. The second list is in the talk: message orange-green-242:auditor:4, to the QA (the first: auditor:2). Nothing of the guide, app or video was changed. On main since 204151ed: my three tools `tools/polaris-cube/audit_measure.cjs`, `audit_look.cjs`, `audit_said.mjs`; the Stop hook wants every script committed, so a next audit puts its scripts there from the start. No more rounds: I wake only when Boaz writes in my chat (rules/auditor.md).

**After the audits (30 December, Boaz in my chat):** both lists are now one file on main, `guides/polaris-cube/AUDIT.md` (commit 204151ed), with my three tools `tools/polaris-cube/audit_*`. Boaz wants it handled as ONE task: the QA adds one entry to the manager's queue, "go over the auditor's results"; told to the QA in auditor:7 (it replaces my question auditor:6). Who works on a point writes under it in the file. Nothing of mine is left off main. Boaz ends this session.

**The second list, worst first** (checked on 1a13edcb, the same as the site)
1. Dark mode: Figure 2 (`img/face.svg`) lost its labels: the page's new light card under the svg's own dark rule.
2. Figure 68 (the ring) shows places on the corner; on the puzzle the leaf from `d` lands in the left gap and the top leaf stays.
3. "The turn leaves three corners where they are": it leaves four.
4. Step 1 pictures change size (figures 32, 35, 40, 42 small on a phone; 39 is 686 px high on a laptop).
5. The five 2x2 pictures of Step 3 are 684 to 691 px: too tall for a 1366x768 laptop.
6 to 10. Guide, could be better: the story table on a phone and its words; the way of the half click in words; the far corner's twist "by hand"; the sheet's Step 1 rule and picture against the guide's map; 13 sub-sections don't end with the link.
11 to 13. Sheets: room on A4, B and R mean a colour and a move in black and white, the new line is very short.
14. Video, for the new clips: nothing marks the leaf or the corners, small text, 9 still seconds, 7 silent ones, blue in front, one `y2` missing in the stars text.
15. App 1.16: "opposite corner" against the guide's "diagonal", the wrong corner's click before or after closing, a small puzzle in the lessons.

**Found right:** the first audit's points 2 to 10; `check_all.sh` passes; `B' l' B`, `B' l B` and the ring against the model; no overflow from 320 to 1920; both sheets one page.

**Not checked:** "Star algorithm, English voice" (15.9 MB), voices by ear, trial clips, the app's Hebrew and 1.17, print, a real phone.

**How to repeat**
- All checks at once: `bash tools/polaris-cube/check_all.sh`, in the background (over a minute). Is the site the commit: `python3 tools/polaris-cube/live_same.py COMMIT`.
- The guide as a phone reader: `python3 tools/polaris-cube/phone_page.py OUTDIR`, look at every sheet. Dark mode: Playwright with `colorScheme: 'dark'`.
- The measures (picture heights, links to the contents, contents against headings): `NODE_PATH=$(npm root -g) node tools/polaris-cube/audit_measure.cjs`. Dark mode and the sheets as A4: `audit_look.cjs OUTDIR`, then `pdftoppm`. If they are not on main: `git checkout origin/claude/role-polaris-auditor -- tools/polaris-cube/audit_*`.
- **The clips can be fetched** when they are under 10 MB: Drive folder "Polaris Cube", `download_file_content` saves the file on the disk; then `ffmpeg` for a sheet of stills (`fps=1/3,scale=640:-1,tile=4x3`) and `silencedetect` for the pauses.
- The app's words without walking it: `node tools/polaris-cube/audit_said.mjs`. Its pictures: `NODE_PATH=$(npm root -g) node test/lesson_look.cjs DIR 390x664` in `apps/polaris-cube`, in the background.
