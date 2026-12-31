Saved 2026-12-31 17:31 UTC, commit e1df79d4c

# polaris-guide: memory (2026-12-31, evening, Israel time, before a clear)

**The guide is finished and live, main has everything of mine. No work open: it waits for Boaz's review.** He asked "Guide is done?"; answered yes, but for the two small points below.

## Live today
- b9278b172: the open points of the second audit (list with what was done: guides/polaris-cube/AUDIT.md, "The Guide's points, 31 December 2026"). New Figure 31 (s1-order), so every later number is one higher.
- 6c0f78d40: #220, the links into the app (1.23). 46 links, 37 addresses, all tested. #220 has live-check.

## Small and open (Boaz knows, nobody ordered it)
- Step 1 on a phone: pictures with a floating face on both sides show the puzzle smaller; needs new pictures (Blender).
- A4 cheat sheets: empty room, pictures could be larger (audit point 11).
- #217 and #221 have the label `working`, though the guide's part is live. Their last comments (app 1.19: "The guide does not have this yet") are old.
- guides/polaris-cube/README.md still sends a new session to HANDOFF.md of 6 December: old.

## Waits for others
- Boaz's review: #235 #228 #227 #222 #220 #218 #194 #120. #120 also: new photos on a plain background, if he still wants them. The videos (#155) and the clips with the new letters: Video.

## How the guide is built
- model.py: LETTERS R L B F r f (B = ULB, F = DLF), check_step3. Pictures: tools/polaris-cube/real3d_guide.py, never figures.py alone (one flat picture: `python3 -B -c "import figures; figures.face()"`). all_cases.py solves by the page's own list. Black and white sheet: bw_sheet.py after a change of cheat-sheet.html.
- Links into the app: `<span class="inapp">` in the figcaption; after a change `tools/polaris-cube/app_links.cjs OUT` (ONLY=ready and ONLY=learn side by side). No link: corner 2 at the bottom back left.
- The app takes sentences from the guide: apps/polaris-cube/build/from_guide.py --check (without --check it WRITES). Changed words: tell the QA for the App.
- Step 1 pictures on a computer: max-width = file width / 3, so the puzzle is equally large.
- check_all.sh takes 2 to 3 minutes: in the background, alone.

## Always
No timers, no listener: `role.sh news` at the start, when rung, before a turn ends; after each talk.sh send ring the one it names. Opus, effort medium. Push only the commit that the QA approved. Times in Israel time.
