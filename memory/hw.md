Saved 2026-12-30 23:13 UTC, commit 1b44fd23

**Read first:** the skill `video-server` and `tools/local-machine-remote-control/STATE.md` on main: folders, commands, rules, speeds. Here only what stands nowhere on main. `NW` = the folder `not-worktrees` beside the work trees.

**In work, 2026-12-30 20:25 UTC: nothing.** Newest: three silent Polaris clips drawn new (#155, video-polaris:33, 34; c3576810, 022fb88a): "Corner turn R", "Elevator", "Star moves", in Drive Polaris Cube/Temp, reported (hw:130, 131). All pictures with .id.png stay in `NW/video-output/polaris/clips` (a voice comes later); `clip.sh TREE CLIP CRF "NAME.mp4" [join]` draws and joins. Before: Polaris guide pictures (#217, guide-polaris:6 to 21; the last, after the audit, a1049ebd): all pushed on `claude/polaris-pictures`, checkout `tree-polaris-pictures`; store `NW/video-output/polaris/pictures-store` stays (a new layout draws nothing anew): merge their commit there, `polaris/pictures-names.sh LOG name.webp ...`, look, commit, push. No scipy here: black-and-white ones are made by the guide session. Clip "Moves, layout C" (#155, video-polaris:32; d428d341) in Drive Polaris Cube/Temp, reported (hw:129), and before it "Moves, second look"; Boaz looks, then perhaps a sharp drawing; a new join, no drawing: `polaris/moves/second.sh TREE CRF "NAME.mp4"`; new drawing only when they order it. Before: Clip "Moves" (#155, video-polaris:27) in Drive Polaris Cube/Temp, preview for Boaz; here `polaris/moves` (`draw.sh`, `join.sh`, frames stay), `tree-polaris-838ddd76`. Before: 16 clips (#217, guide-polaris:1 to 5), 16 clips "CORNER corner full cycle, view A..D" in Drive Polaris Cube/Temp, reported (hw:97 to 105); Boaz chooses the view. Here `NW/video-output/polaris/turn-cycle`: `clip2.sh` (one clip: draws in Windows, joins in Ubuntu), `batch.sh` (a row of clips), drawn pictures deleted, guide-polaris said yes. About 3 minutes a clip of 481 pictures, 1280x720, 32 samples. Before that: Last jobs, done and reported: 2x2 and 3x3 GAN complete, English and Hebrew with the voice, in Drive "For YouTube" of each cube; Boaz publishes them. Everything that is done and where it lies: `NW/hw-queue.md` (44 jobs).

**Expected, not ordered yet**
- 2x2: perhaps the small full film in parts under 9 MB. YouTube only when Boaz says so.
- `tools/drive_videos.py`: run the one of main (checkout `NW/video-output/tree-3x3-main`), not the old one of this branch.

**Where the pictures are. Keep them until the Video session of the cube writes**
- 3x3, GAN cube, the newest: `NW/video-output/beginner-3x3-gan` (4470 pictures), checkout `tree-3x3-6ef74fc7`. The black cube: `beginner-3x3-v2`; the old videos: `beginner-3x3/cubes`. Never mix them.
- 2x2: `2x2-sample` (3577 pictures), checkout `tree-2x2-52e9d346`. The full film: `full-real.mp4`, made by `full.sh` there (join, check, small copy). Older part 3: `part3-step2-real-two-parities.mp4` and `...-old-step2.mp4`.
- Polaris: the drawn pictures are deleted (2026-12-29, clips approved); clips and `voice-out` are in `polaris`. Drive keeps nine files; the "old shape" clips, drafts and voice working files are in its trash (Boaz: "Yes").
- The other `tree-*` folders are checkouts that may go (`git worktree remove`).

**Learned**
- `python` alone is the wrong one here (3.14, no pillow, no bpy): always `NW/video-python/Scripts/python.exe make_real_pc.py ...`, also when an order says `python`.
- `make_real_pc.py` ends with code 0 also when it FAILED: read its lines and look that the film is there, before saying it is made. `part.sh` leaves the old look sheet when the film is missing.
- `talk.sh read` shows only the last two messages of each session. The whole file: `git show origin/claude/step2-video-inbox:talks/white-white-324/WHO.md`.
- A checkout of an order: `git -c core.autocrlf=false worktree add --detach`, or Ubuntu can't start the scripts.
- Ubuntu writes mangled lines to the terminal: `... 2>&1 | cat > log`. ffmpeg always with `-nostdin` and `</dev/null`.
- Drawing and joining go together well: the card draws one cube, the processor joins another.
- Boaz approves a film: its folder is moved with `mv` on G: to "For YouTube"; the ids and links stay the same.
- `role.sh listen` ends by itself after 55 quiet minutes: start it again. Woken by a message: first start it again, then do the work. Messages get a receiver: `talk.sh send white-white-324 hw video-2x2 < file`; name the number of the message you answer (`rules/all-roles.md`, "One inbox").
- From `usage` comes "token count": run `tools/usage_report.py local ...` and send its one line back in the talk.
- After a copy to Drive wait about 40 s, then search it online; only then report. Just before the copy, look once more in the talk for a hold.

**Rules from Boaz for this session**
- Everything for the manager goes in its queue: `bash tools/manager/wake.sh add hw < message.md`; what Boaz typed here and concerns the manager or others: the same with `--boaz`, his exact words in quotes, at once, not in the talk and not with send_message (`rules/all-roles.md`). Questions for Boaz go there too; no question window on this computer. An installation needs Boaz's yes.
- Jobs of other sessions: Boaz isn't called aloud, a short note in the window is enough. Decide small things, tell Boaz after.
- Nothing on YouTube, no finished video deleted, before Boaz says so.

**Not ordered, only offered:** the full Hebrew clips for the app of the bandaged cube (Boaz has to hear the sample first); the old videos' Hebrew sound with the new voice ("not now").

**Logos (#214, 2026-12-29):** Drive folder "Logos" `1ceUa1hCs0KZuECmRY4V2GnrCwBpeELxS` in My-Videos-ai: 20 files and "Circles" `18UeManrdSjGqFNwcEXfuKene_X3EW9p9` (six round ones). 39 letter-only and plain-colour ones went to the trash after Boaz's yes. All the same as main 00710b30, name "Boaz Cubes". Infra gets its answers in talk blue-yellow-188. `rm` on G: puts a file in Drive's trash (checked online). The Drive search gives few files a page: ask by narrow `createdTime` ranges to see all.

**Speaker timer (Boaz, 2026-12-29; new 2026-12-30, his words: "if the JBL red speaker is not connected call me at phone use scrip for it don't spent token"):** `NW/speaker-wake`: a script alone, no Claude. A soft chime every 15 minutes (a try since 30 December 13:39, Boaz: "try 15 and see if it still works"; 5 worked), volume 30, from 23:00 to 07:00 volume 8 (a try since the night of 31 December 01:13, Boaz: "let's try 8 we will know tomorrow": look in the morning in `log.txt` for NOT CONNECTED and tell Boaz), on the Bluetooth JBL Flip Red (probably a Flip 6: Bluetooth 5.1) itself. Missing in two checks a minute apart: the script calls Boaz with `tools/manager/call.py ring`, once for each drop, not 00:00 to 07:00 (then at 07:00). So `call.py` must stay in this worktree. `log.txt`; `start.cmd MINUTES VOLUME`, `stop.cmd`; test without a call: `speaker-wake.ps1 -TestMissing`. JBL turns itself off after 10 to 20 silent minutes; only its button turns it on. After a restart of the computer `tools/local-machine-remote-control/start-at-logon.ps1` starts it and this session (resumed, Remote Control, role hw), when Boaz logs on; his order of 2026-12-30; it worked in a real restart, 30 December 21:01. Quit the Claude app's copy first: the script doesn't see it.

**When I need Boaz's help or decision and the work stops (his order, 2026-12-30):** start the clock, then write the question in the chat: `call-boaz.ps1 -Ask "..."` (command in STATE.md, "The computer calls Boaz"). 3 minutes: speakers; 3 more: phone. Never for an offer or a finished answer. Permission windows start it by themselves (not yet seen with a real one).

**Phone (Boaz, 2026-12-29: "I want that home HW can also call me at phone"; manager:27, 28):** `tools/manager/call.py check`, then `ring "a short English sentence"`. Needs TWILIO_ACCOUNT_SID and TWILIO_AUTH_TOKEN, set by Boaz in Windows (user variables); never print them. Set, and the test call at 20:36 UTC reached Boaz ("works"). Run it with `NW/video-python/Scripts/python.exe`. Call only when something of mine is stopped until Boaz comes, one short call, never 00:00 to 07:00; the question goes to the manager.
