Saved 2026-12-31 08:46 UTC, commit ecc81ab7e

Saved 2026-12-31 08:39 UTC, commit 5e633b15b

Saved 2026-12-31 08:18 UTC, commit 364e16567

# polaris-qa: memory (31 December, about 10:20 Israel)

**Team:** guide session_01YRgLpZQvTyx2c8ZDbo1DTr, app session_01YRgLpZ5zviQ7jM1y2sYG2r, video session_01YRgLpa8NajzTKMLX7W7fgf; infra session_01YRgLpa3nkcvXXHL6YuQfDF. Talk orange-green-242; infra also blue-yellow-188; hw: white-white-324. Auditor 2 ended: send it nothing.
**Rule:** no listener, no timer. `role.sh news` at start, when rung, before ending a turn; after talk.sh send, ring the one it names.

## Where I am: checking the live Polaris app 1.19 (5b2b08dbe)
Published on Boaz's "Publish" (app's chat) without my approval; told Boaz and the manager.
- Done: publish success; site files = main (no difference); hand test English and Hebrew exit 0; new moves B' r B and B' r B r B' r B checked on guides/polaris-cube/model.py, good.
- NOT done: (1) the walk: `bash apps/polaris-cube/test/live_check.sh OUTDIR` was in the background; its output may be lost: rerun the walk (`node test/live_walk.cjs DIR` in apps/polaris-cube) in the background. (2) Then labels: #230 #233 #234: -working +live-check +polaris-live; #217 #221 #227: keep working, +polaris-live, one comment (app part live, guide not); #223 #224 #225 #229 #231: the polaris line "live, Boaz looks. To check: ...", +polaris-live (#225 also working is not set). Faults go to the app.
- infra:19: the Polaris "buttons in Auto" red was the test; fixed on main cab6a061. No answer needed.

## Next
- Guide: #227 and #235 are urgent (site guide still has old letters and old Step 3); given to it (qa:235, qa:237, model result there). It waits for Boaz to type /effort medium in its chat. Its pages come to me before main.
- Video: three silent clips drawn; voice (about 3 cents) asked of Boaz, no yes; elevator and moves clips are wrong with the new letters.
- Audit (guides/polaris-cube/AUDIT.md): 15 open points, in the manager's queue.

**Open for Boaz:** "Quick" name and numbers (now live in Polaris if 1.19 has it); #226 menu or "?"; #230 and Skip intro in other apps.

**Page "Cube sessions":** slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf; tools/manager/row.py + db_write.
**Review tools:** tools/polaris-cube/check_all.sh, review_shots.cjs, picture_sheet.py, live_same.py (guide only), speed_look.cjs.

infra:20: manager has no timer now (rules/all-roles.md): after wake.sh add, if it prints "RING manager NOW ...", send exactly that line. Pass this on to guide, app and video in my next message to them.

Later (08:40 UTC): the walk ran: exit 1 "end was not reached" (test stops after 1000 x 1.2 s, still in Step 3); asked the app to raise the limit and run it. So walk (1) is with the app now; labels (2) still mine. The manager-ring rule was passed to the app; still pass to guide and video.
