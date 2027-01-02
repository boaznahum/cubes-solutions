Saved 2027-01-02 12:18 UTC, commit 961228583

AFTER THE CLEAR, FIRST: run `PYTHONUTF8=1 python3 tools/designer/context_look.py`, write in your chat "Context after the clear: N tokens" (first step, and now), and send the same line to the manager: `bash tools/manager/wake.sh add hw < file`. Then take this line out of the memory (`role.sh save`).

**Read first:** skill `video-server`, `tools/local-machine-remote-control/STATE.md` on main. `NW` = `not-worktrees` beside the work trees. Queue and every finished order: `NW/hw-queue.md`. The long old memory (where all pictures are, logos, speaker timer, what was learned): `NW/hw-memory-2026-12-31.md`; read only the part that you need.

**FIRST after a start or /clear, unless it runs:** in the background `LISTEN_SECONDS=604800 bash tools/talk.sh wait white-white-324 hw`. hw reads its inbox by itself, nobody rings it (Boaz, 31 December); this is its exception to "nothing waits in the background". Woken: first start it again, then read the output of the old one, then work.

**In work, 2 January 2027, 12:00 Israel time: waits for Boaz's yes, Q-dc04:** video-2x2x3:3, two repaired films, made: `NW/video-output/2x2x3/for-drive-2` (films 0 and 2, made-2.sha) replace those in Drive 2x2x3/For YouTube; old ones to the trash first, then copy, no "(1)"; answer video-2x2x3.
**Last done** (hw-queue.md, 56 to 68):
- video-2x2x3:2, hw:164: five 2x2x3 films in Drive 2x2x3/For YouTube.
- video-bandaged-3x3-tiles:2, hw:163: nine Bicube films, realistic cube, in Drive Temp. KEEP `NW/video-output/bicube-real/cubes`. Card idle while drawing: look for `c.denoising_use_gpu = True` after graphics_card().
- video-skewb:2, hw:161: six Skewb films, 48 files, in Drive Skewb/For YouTube. Ubuntu has no ffprobe: stand-in `NW/video-output/skewb/bin`.
- video-polaris:52, hw:158: the five finished Polaris films and their files (40) are in Drive Polaris Cube/For YouTube, no longer in Temp. Nobody uploads before Boaz says so.
- KEEP `NW/video-output/polaris/film`: FILM pictures, silent films, sounds. Hebrew films only if ordered, no join needed: "0, 4 silent, 3", "1 silent, 2", "2, 3 silent"; pattern `film-third-sound.sh`.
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
- Paid Google voice: only after the manager's yes, `PAID_VOICE=CUBE:CHARACTERS` before the command (in WSL inside its bash); unsent ledger lines: in Git Bash `PAID_VOICE_UNSENT=FILE python tools/paid_voice.py send`. gcloud is signed in in Windows: Cloud Monitoring shows the voice's requests, not characters or money (infra:35). Never write project, account or token in a talk.
