Saved 2026-12-31 07:47 UTC, commit 4db6407de

Saved 2026-12-31 07:44 UTC, commit 452f72e37

# polaris-qa: memory (31 December, about 09:45 Israel)

**Team:** guide session_01YRgLpZQvTyx2c8ZDbo1DTr, app session_01YRgLpZ5zviQ7jM1y2sYG2r, video session_01YRgLpa8NajzTKMLX7W7fgf; infra session_01YRgLpa3nkcvXXHL6YuQfDF. Talk orange-green-242; infra also blue-yellow-188; hw: white-white-324. Auditor 2 ended: send it nothing.
**New rule:** no listener, no timer. `role.sh news` at start, when rung, before ending a turn; after talk.sh send, ring the one it names.

**State**
- Live: guide with layout C. All apps: pause stays on after leaving (#224), "Home" (#229), "Back" shared (#231, 2x2/3x3/Skewb/bandaged), colours kept (#232, bandaged 2.33). Polaris live is 1.18 on main.
- App 1.19 on claude/role-polaris-app: new letters (B top back left, F, f, r), new Step 3 (B' r B), Home, Tutorial, Back, fourth speed, #223. It ran the full qa.py (app:102). Needs my review and yes to exactly the commit; Boaz still trying; NOT to main before the guide has the new letters and Step 3 (model CHECKS first).
- Video: three silent clips of #155 drawn; voice (about 3 cents) asked of Boaz, no yes. Elevator and moves clips become wrong with #227. Sharp moves clip waits for Boaz in its chat.
- Audit (guides/polaris-cube/AUDIT.md): 15 open points, in the manager's queue.

**Open for Boaz** (asked in my chat or by the manager): publish #223 and the fourth speed first, without the new Step 3? (no answer: his "Stays paused, yes" answered #224); "Quick" name and numbers; #226 menu or "?"; #230 and Skip intro in other apps.

**Page "Cube sessions":** slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf; tools/manager/row.py + db_write.
**Review tools:** tools/polaris-cube/check_all.sh, review_shots.cjs, picture_sheet.py, live_same.py, speed_look.cjs.

**First after the clear:** app:103: 1.19 ready for my check, commit fce763185 on claude/role-polaris-app. All qa.py parts green but "Auto, its buttons" with voice ('"Go on": it plays on'; app's reading: apps/shared/test/_auto.cjs page() waits 40 s, needs 90; passed to infra). Green does NOT mean push: app goes to main only with or after the guide's new letters and Step 3.

**URGENT, newer (app:104):** Boaz in the app's chat, 31 December 09:55: "Publish the app". Check fce763185 FIRST, answer app "approved fce763185" or what is wrong, ring app; the app pushes. It no longer waits for the guide. Before the yes: the new sequences (B' r B; B' r B r B' r B; new letters) must be checked by guides/polaris-cube/model.py (CHECKS) or an equal model check: asked the Guide (#227, #235, CHECKS first). After publish: bash tools/checks.sh, tell Boaz the guide still has the old letters until its update.

app:105 (07:46 UTC): approve **5b2b08dbe** in place of fce763185 (app byte for byte the same; only shared test with 90 s). App runs "Auto, its buttons" again.
