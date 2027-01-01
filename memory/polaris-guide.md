Saved 2027-01-01 00:04 UTC, commit 6ccf3c065

# polaris-guide: memory (1 January 2027, at the shut-down)

**Shut down on 1 January** (Boaz, in the QA's chat: "Guide is done close it", "shut it down because I will not do it tonight"). The issues stay open for his review. All is on main.

**The guide is finished and live, nothing is in work.** Boaz's `/goal finish the guide` is met: aa0b54fb1 on main, approved by the QA (qa:269), all 121 live files the same, comment in #222.

## Done last (31 December)
- 0153f784f live: the box of the app names the six photos (app 2.0, #236).
- Step 1's 14 example pictures keep only the hidden faces that matter (`faces_for` in figures.py), the puzzle is nearly equally large on a phone; `tools/polaris-cube/step1_in_page.py` puts them in the page.
- Both cheat sheets: larger pictures on paper. Larger text too (8.6pt) needs a second page on Letter: don't.
- README, HANDOFF, AUDIT: the old parts say that they are history.

## Waits for others
- Boaz's review: #235 #228 #227 #222 #220 #218 #194 #120 (#120 also: new photos, if he still wants them). Videos (#155): Video.
- #217 and #221 still have `working`: the guide's part is live; the QA asked the app about its part and sets the label.

## How the guide is built
- model.py: LETTERS R L B F r f (B = ULB, F = DLF). Pictures: tools/polaris-cube/real3d_guide.py, never figures.py alone. all_cases.py solves by the page's own list.
- A new single drawing takes about 160 s here (4 cores); the store /tmp/polaris-real doesn't have all of them. First `missing_drawings.py NAMES`, then draw in the background with --out DIR.
- Checks: check_all.sh in the background (2 to 3 minutes); sheet_look.cjs shows both sheets as they print; live_same.py COMMIT after the push.
- Links into the app: `<span class="inapp">` in the figcaption; after a change tools/polaris-cube/app_links.cjs OUT (ONLY=ready and ONLY=learn side by side). No link: corner 2 at the bottom back left.
- The app takes sentences from the guide: apps/polaris-cube/build/from_guide.py --check (without --check it WRITES). Changed words: tell the QA for the App.

## Always
No timers, no listener: `role.sh news` at the start, when rung, before a turn ends; after each talk.sh send ring the one it names. No stop for a /clear: save after each task. Opus, effort medium. Push only the commit that the QA approved (main moved: merge and ask again). Commands under a minute. Times in Israel time.
