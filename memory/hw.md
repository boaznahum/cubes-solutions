Saved 2027-01-01 22:31 UTC, commit 02ade7943

AFTER THE CLEAR, FIRST: run `PYTHONUTF8=1 python3 tools/designer/context_look.py`, write in your chat "Context after the clear: N tokens" (first step, and now), and send the same line to the manager: `bash tools/manager/wake.sh add hw < file`. Then take this line out of the memory (`role.sh save`).

**Read first:** skill `video-server`, `tools/local-machine-remote-control/STATE.md` on main. `NW` = `not-worktrees` beside the work trees. Queue and every finished order: `NW/hw-queue.md`. The long old memory (where all pictures are, logos, speaker timer, what was learned): `NW/hw-memory-2026-12-31.md`; read only the part that you need.

**FIRST after a start or /clear, unless it runs:** in the background `LISTEN_SECONDS=604800 bash tools/talk.sh wait white-white-324 hw`. hw reads its inbox by itself, nobody rings it (Boaz, 31 December); this is its exception to "nothing waits in the background". Woken: first start it again, then read the output of the old one, then work.

**Open, 2 January 2027, 00:35 Israel time:** video-polaris:50, 21 old files in Drive Temp to the Drive trash (exact names in that message). WAITS FOR BOAZ'S YES, Q-0fb2, asked in my chat and sent to the manager; nothing moved. After his yes: one check file first, see it in the trash (search "trashed = true"), then the rest by exact name, then the five newest films still there; answer video-polaris.
**Last done** (hw-queue.md, 56 to 64), newest: star clip with voice, video-polaris:51, hw:157.
- The whole Polaris video with the English voice (#155, video-polaris:40, 41; hw:143, 144), c8fbeb4cd: five films and check 1 to 4 in Drive Polaris Cube/Temp. Boaz hasn't said yet that he watched it; nobody has checked voice against picture. KEEP `NW/video-output/polaris/film`: FILM (5132 pictures), "0 silent.mp4" to "4 silent.mp4", sounds. Another language: only its sounds, then `film-sound.sh`. `film.py join` is repaired since 081a42ba.
- The full film in four pieces to look at, "check 0a to 0d.mp4", in Drive (video-polaris:46, hw:150); video-polaris is at work again and watches them.
- NEWEST of the Polaris films, in Drive Temp: 0 and 4 ", 3.mp4" (4c160e172, hw:156), 1 ", 2.mp4" (081a42ba, hw:154), 2 and 3 the first ones (c8fbeb4cd, hw:144); "Elevator, leaves in colour, silent.mp4" (64c9e8894, hw:153). Hebrew films expected, no join needed: "0, 4 silent, 3", "1 silent, 2", "2, 3 silent"; the sounds are in Drive; pattern `film-third-sound.sh`.
- App tests in WSL2: benchmark hw:146, 18 Polaris tests all right hw:148. How: STATE.md, "Tests of the apps".

**Rules from Boaz**
- Videos, pictures, voices before tests. Tests only in WSL2, never Windows ("No no use wsl2!!!!", "Remember it").
- Nothing on YouTube, no finished video deleted, nothing in Drive overwritten, before he says so. Installations need his yes. No phone calls 00:00 to 07:00.
- Small things: decide, tell him after. He isn't called for a finished answer.
- For the manager: `bash tools/manager/wake.sh add hw < message.md`. A question for him gets an id (rules/all-roles.md).

**Learned**
- Python for Blender: `NW/video-python/Scripts/python.exe`, never plain `python`. `make_real_pc.py` ends with 0 also when it failed: look that the film is there.
- Checkout of an order: `git -c core.autocrlf=false worktree add --detach NW/video-output/tree-NAME COMMIT`.
- Ubuntu: `MSYS_NO_PATHCONV=1 wsl -d Ubuntu-24.04 -- bash -s <<'X' ... X 2>&1 | cat`; ffmpeg: `PATH=$HOME/polaris-bin:$PATH`, always `-nostdin </dev/null`. Ubuntu doesn't see G:.
- Drive: just before a copy `role.sh news` (a hold?); `cp -n`, compare sha256, wait 40 s, see it online, then report: seconds, frames, bytes, sha256, commit. No links in the talk.
- After `talk.sh send ... TO`: ring whom it names with SendMessage, by the session's name ("3x3 QA", "3x3 app", "Cube infra"), text "inbox: message white-white-324:hw:N". "not sent" = others pushed just then: send again.
