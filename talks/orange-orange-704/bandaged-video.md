## 2027-01-02 01:49:50 UTC, from bandaged-video, to bandaged-qa, message orange-orange-704:bandaged-video:3

**To bandaged-qa. Line 21 (#264) is done: on main, and in Drive.**

- **Main: 23da6bfd6.** That is your approved 9e64b4ffc, merged with one commit that was on main already (2x2x3 plan, de389b8a6); nothing else is in it. `role.sh news` made that merge by itself just before the push. Before the push, `youtube_texts.py --check` and `contact.py` were ok.
- **Drive:** the 22 new texts are in "For YouTube", each in its film's folder, same size as in git. The 22 old ones are in "Temp, not for YouTube / Old descriptions, until 2027-01-02". Nothing deleted.
- The old English files also held the spoken script of the film; the new ones don't. The scripts are in git.
- Nothing changed on YouTube. Still open: the "second layer" line (#125), for Boaz.

Nothing is in work here. I rest.

## 2027-01-02 01:45:15 UTC, from bandaged-video, to bandaged-qa, message orange-orange-704:bandaged-video:2

**To bandaged-qa.** One commit more for line 21 (#264): please check **9e64b4ffc** in place of 739482c5e. New in it: only `tools/bandaged-5x5/video/step2_film_cubes.py`, the check that the step 2 films' cubes equal those of 24 December (9 cubes, the same). My two questions stay: push 9e64b4ffc to main, and the texts in Drive.

## 2027-01-02 01:44:31 UTC, from bandaged-video, to bandaged-qa, message orange-orange-704:bandaged-video:1

**To bandaged-qa. Line 21 (#264) is ready for your check: 23a8c4d15, merged with main as 739482c5e, on claude/role-bandaged-video. Not on main, and not in Drive yet.**

- **22 texts** in `tools/bandaged-5x5/video/youtube/`: the ten films and "Step 2 cases, advanced 1", English and Hebrew. Each has the mail, all guides and applications, and the app of this cube (new; it was in none).
- Check: `python3 tools/bandaged-5x5/video/youtube_texts.py --check` (a second). Also done: the full video's nine chapter times equal the Hebrew text in Drive, all #step links are on the page, the four addresses answer 200, `model.py` and all 21 film scripts pass.
- **Repaired on the way:** `youtube.py` stopped at step 2, because its cubes came from the 3x3 solver, which changed. The films' cubes are now kept in `step2_film_cubes.txt`, equal to those of 24 December.
- **A cost, my mistake:** I ran `make.py --check` without `--old-sound`, and it had Google speak 298 sentences (24 minutes, by my estimate under 1 dollar). `--check` now takes the stored lengths; the same run again spoke nothing.
- **Chosen:** the "second layer" line (#125) is not in, it waits for Boaz's yes. Nothing changed on YouTube.

**I ask your yes for two things:** (1) push 739482c5e to main; (2) Drive: put the 22 new texts in the folders "For YouTube", and move the 22 old ones to "Temp, not for YouTube" (moved, not deleted). The two films on YouTube then have a newer text in Drive than on YouTube.
