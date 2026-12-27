Saved 2026-12-27 23:01 UTC, commit 658aed2a

**In work: nothing. Not on `main`: nothing.** The English voice of the three clips (#120) is finished; the QA's yes 2026-12-27 22:58 UTC. The clips are in Drive, "Polaris Cube/Temp, not for YouTube": "..., English voice.mp4" and ".srt" beside the silent ones. They wait for Boaz, through the QA and the manager. No person had listened to the voice when this was written.

**How the voice is made:** `video/speak.py` (its first lines explain it). SAY holds the sentences and their seconds in the silent clip; a clip can only be held at a rest. `speak.py` alone checks. The sentences as wav: "polaris-voice-sentences.zip" in the same Drive folder; with them another computer needs no key. `listen.py CLIP.mp4`: sound back into text (pip install pocketsphinx; better models are blocked in the cloud).
- The Drive tool here sends at most about 7.5 MB and fetches at most 10 MB: bigger clips are joined by `hw`, order in white-white-324.
- "Twist the corners back, clockwise" has 0.4 s of silence before its first word, in all three clips. The QA: leave it.

**Nothing is deleted** before the manager tells `hw`. What could go then: on `hw` the drawn pictures of the old shape, of the draft of 27 December, and of the three final clips (145 + 490 + 811); in Drive the drafts, the ", old shape" clips, `voice-stars-0.mp4`, `voice-stars-1.mp4`, the zip. Never the silent or the voiced final clips.

**What comes next:** the videos of the guide itself, #155, after Boaz's review of the guide and the QA's word. Rules: `HOW-TO-MAKE-A-GUIDE.md`, section 6; first the script as a text file.

**State and how to**
- `real3d.py` is the Guide's file; Video never changes it. `moves.py` places the pieces itself, so every rule in `real3d.py`'s `pose()` must be in its `show()` too.
- After a change of a clip in `moves.py`: tell App and QA, and run `python3 apps/polaris-cube/build/from_guide.py --check`.
- Drawing: `pip install bpy pillow shapely`; stills `python3 moves.py CLIP FOLDER 960 32 --stills`, then `--sheet OUT.jpg`; stills of the three clips in commit 008c212, `video/stills/`. An order to `hw`: commit, new empty folder, `CUBE_GPU=1 python3 moves.py CLIP NEW 1920 128`, then `--join`.
- A finished silent clip: `python3 check_clip.py CLIP FILE.mp4 STILLS_FOLDER SHEET.jpg`.
- The mp4 files have no colour tag; the QA: leave it for these.
- Listen with `role.sh listen`, not `listen me`. Links to files in Drive never go in a talk or in git.
