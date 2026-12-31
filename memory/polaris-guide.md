Saved 2026-12-31 17:33 UTC, commit dfe18b58b

# polaris-guide: memory (2026-12-31, evening, Israel time, before a clear)

**The guide is finished and live. Boaz then typed `/goal finish the guide`: do the small points that are left (below). He then said "Prepare to clear", so I stopped in the middle of point 1.** Go on with it after the clear.

## Work open, in this order
1. **Step 1's pictures on a phone: the puzzle is smaller in some.** The code is committed on claude/role-polaris-guide (figures.py, `faces_for`), NOT run yet, no picture drawn, not tested, not on main. The idea, by Boaz's rule "hidden faces that show nothing of the picture's subject make the cube small: leave them out": a done corner is on the bottom face already; the back only for a corner at the top back right (ex-4, hid-4) or where the hidden corner is the subject (hid-1); the right one not beside the ring of R. The places of the faces (his choice "C") stay.
   - Draw, in the background: `python3 -B tools/polaris-cube/real3d_guide.py s1-ex-1.webp ... s1-ex-7.webp s1-hid-1.webp ... s1-hid-5.webp s1-down.webp s1-twisted.webp` (first with --out DIR to look). The single drawings are in the store /tmp/polaris-real (1110 files), so it should be mostly putting together; `--count` alone took over a minute.
   - Then in index.html: new ?v= on these pictures; `max-width` = file width / 3 for each (the same size of puzzle on a computer); alt texts say "The back, the right side and the bottom float beside": say only the faces that are there; the caption of hid-2 ("you see it only on the floating faces") -> the bottom face. Look at all of them on a phone (390) and a computer.
2. **A4 cheat sheets: empty room at the bottom of columns 2 and 3** (audit point 11). In cheat-sheet.html, `@media print`: img 70 %, .small 52 %, .near 48 %: make them larger, as far as tools/cheat-sheet-fit.js polaris-cube still says 1 page on A4, Letter and iPhone. A little room between the word "front" and the text under the picture. Then `python3 guides/polaris-cube/bw_sheet.py`; look at both as PDF.
3. **Old notes:** guides/polaris-cube/README.md still sends a new session to HANDOFF.md (6 December) and "Where we are (2026-12-04)": say that they are history. AUDIT.md: write points 4 and 11 as done.
4. #217 and #221 have the label `working` though the guide's part is live: tell the QA (the app's part may be done too).
Then: check_all.sh (2 to 3 minutes, alone, in the background), commit, QA's yes to exactly that commit, push HEAD:main, live_same.py, a comment in #222.

## Live today
- b9278b172: the second audit's points. 6c0f78d40: #220, the links into the app 1.23 (46 links, 37 addresses, all tested), live-check on.

## Waits for others
- Boaz's review: #235 #228 #227 #222 #220 #218 #194 #120 (#120 also: new photos, if he still wants them). The videos (#155): Video.

## How the guide is built
- model.py: LETTERS R L B F r f (B = ULB, F = DLF). Pictures: tools/polaris-cube/real3d_guide.py, never figures.py alone. all_cases.py solves by the page's own list.
- Links into the app: `<span class="inapp">` in the figcaption; after a change tools/polaris-cube/app_links.cjs OUT (ONLY=ready and ONLY=learn side by side). No link: corner 2 at the bottom back left.
- The app takes sentences from the guide: apps/polaris-cube/build/from_guide.py --check (without --check it WRITES). Changed words: tell the QA for the App.

## Always
No timers, no listener: `role.sh news` at the start, when rung, before a turn ends; after each talk.sh send ring the one it names. Opus, effort medium. Push only the commit that the QA approved. Commands under a minute. Times in Israel time.
