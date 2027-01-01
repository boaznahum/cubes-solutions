Saved 2027-01-01 00:09 UTC, commit 6ccf3c065

# polaris-qa: memory (1 January, about 02:15 Israel)
**Team:** video session_01YRgLpa8NajzTKMLX7W7fgf; infra session_01YRgLpa3nkcvXXHL6YuQfDF. Talk orange-green-242. hw: white-white-324.
**Guide:** session_01YRgLpZQvTyx2c8ZDbo1DTr ended and archived 1 January (Boaz). Issues stay open (#120 #194 #217 #218 #220 #221 #222 #227 #228 #235): Boaz closes; none closed.
**App, ending now:** Boaz, 1 January: "Shutdown app". Order sent to session_01YRgLpZ5zviQ7jM1y2sYG2r (priority now). When it answers ready: check `git diff --stat origin/main...origin/claude/role-polaris-app` is empty, its last message says READY FOR SHUTDOWN (list_events kinds result), then archive_session, `bash tools/role.sh free polaris-app`, tools/checks.sh if it pushed, tell Boaz. That order is the go.
**Rule:** no listener, no timer. Manager: wake.sh add, ring only if urgent or Boaz typed it in MY chat and it needs the manager. No stop for a /clear: save after each task.
**Done 31 December:** new guide live, app 1.23, 1.24, 2.0 (photos, #236) live, #255 answered.
**Later:** the lamp repair (#255) from shared, for the app. Video: #237: elevator voice and star clip redraw wait for Boaz in the Video chat; "Elevator" with the old voice must not go to YouTube.
**Other:** first audit's 15 points in the manager's queue.
**Tools:** tools/polaris-cube/guide_shots.cjs OUTDIR [REPO] (SCHEME=dark); app: test/photos_all.sh 2 [seed], test/photo_look.cjs.
