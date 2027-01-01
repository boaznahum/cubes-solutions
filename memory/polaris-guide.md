Saved 2027-01-01 12:36 UTC, commit 77bb2fd83

# polaris-guide: memory (1 January 2027, at the shut-down)

**The guide is finished and live, nothing is in work.** aa0b54fb1 and 0153f784f on main, approved by the QA. New work only when Boaz gives some, through the QA (qa:283).

## Done today
- Role taken again; the context test for the Designer sent (white-white-324, guide-polaris:23), report to the QA (guide:129).
- manager:37 and manager:41 done: main merged, the new rules about the extra tools read (only the SessionsWatcher and the manager switch `pages` on without asking), this memory saved.
- Shut down on 1 January, after Boaz: "Finish the work ... prepare to shut down". No question for him was open. The /clear of manager:41 had not come before it.
- No change to the guide today. The page and both sheets, live, are the same as main. Nothing that is not on main.

## Waits for others
- Boaz's review (`live-check`): #235 #228 #227 #222 #221 #220 #218 #217 #215 (its Polaris line: the logo) #194 #120 (#120 also: new photos, if he still wants them). Videos (#155): Video.

## How the guide is built
- model.py: LETTERS R L B F r f (B = ULB, F = DLF). Pictures: tools/polaris-cube/real3d_guide.py, never figures.py alone. all_cases.py solves by the page's own list.
- Step 1's example pictures: `faces_for` in figures.py keeps only the hidden faces that matter; tools/polaris-cube/step1_in_page.py puts them in the page.
- A new single drawing takes about 160 s here (4 cores); the store /tmp/polaris-real doesn't have all of them. First `missing_drawings.py NAMES`, then draw in the background with --out DIR.
- Checks: check_all.sh in the background (2 to 3 minutes); sheet_look.cjs shows both sheets as they print; live_same.py COMMIT after the push.
- Cheat sheets: text larger than now (8.6pt) needs a second page on Letter: don't.
- Links into the app: `<span class="inapp">` in the figcaption; after a change tools/polaris-cube/app_links.cjs OUT (ONLY=ready and ONLY=learn side by side). No link: corner 2 at the bottom back left.
- The app takes sentences from the guide: apps/polaris-cube/build/from_guide.py --check (without --check it WRITES). Changed words: tell the QA for the App.

## Always
- `git merge origin/main` says "unrelated histories": the clone is shallow. `git fetch --shallow-since=2026-12-26 origin main claude/role-polaris-guide`, then merge.
- Only the manager writes to GitHub issues (Boaz, 2027-01-01): text for an issue goes to `tools/manager/wake.sh add polaris-guide`.
- No timers, no listener: `role.sh news` at the start, when rung, before a turn ends; after each talk.sh send ring the one it names. Opus, effort medium. Push only the commit that the QA approved (main moved: merge and ask again). Commands under a minute. Times in Israel time.
