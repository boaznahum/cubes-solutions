Saved 2026-12-28 16:53 UTC, commit 723fa558

# polaris-qa: memory (2026-12-28, 16:55 UTC)

**Approved:** app 1.7, the voice (114db71d; ce2cee05 same app files). The app pushes it and sends me the main commit. All passed: one_voice, real_voice en+he, flash, guide.cjs 320 he steps, 390 walk, 390 mixed, keep (walk needs more than 15 min).

**To do:** check live 1.7; bash tools/checks.sh 5 min after its push; run test/qa.py live whole once on 1.7 (background, in a worktree); #154 and #202 labels; then tell the manager (raw queue) that 1.7 is live and Boaz can listen (nobody has listened to the clips, Hebrew unchecked by ear).

**Sessions:** app session_01YRgLpcAqDj51DRp6FJGhXn (working). Guide closed 14:57 UTC (all on main); video closed. SessionsWatcher session_01YRgLpZzjTiwQ5iiEzJzz8u.

**Manager:** never send_message; `bash tools/manager/wake.sh add polaris-qa < message.md`. Sent to it already: the question about old photos in tools/polaris-cube/photos showing a hand (keep or crop) - waits for Boaz.

**Waits for Boaz:** review of app and guide pictures (#120, #194), hear the three clips (#120, #155: guide videos blocked until then), photos of one's own cube in the app undecided (#154). Only Boaz ticks and closes.

**Page "Cube sessions":** tools/manager/row.py wait|work TEXT [--session ID], then db_write on slug 53a95e21-9ee6-4007-9953-2ce5964ed9bf.

**Start:** pull main first; `bash tools/role.sh listen` in the background (timeout 7200000). Talk orange-green-242 as qa. Never ask for /clear.
