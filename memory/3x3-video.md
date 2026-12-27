Saved 2026-12-27 14:45 UTC, commit 1b1a035

# 3x3 video: memory, 2026-12-27, about 14:46 UTC

**Now (#110): everything is made and in Drive, "3x3/Temp, not for YouTube"** (commit 1b1a035 on claude/role-3x3-video): full video (25:19) and seven parts, English (QA: right, the corrected ones have the plain names) and with the Hebrew voice (hw's report of 14:44, all checks ok). The QA tests the Hebrew ones now; the material for the final report is in talk blue-yellow-188.

**Then**
1. The QA's yes; the QA reports to Boaz. UPLOAD.md in tools/beginner-3x3/video is Boaz's list for YouTube.
2. After Boaz's yes to YouTube: names in tools/drive_videos.py ("4 Step 3, the second layer", PART-v2).
3. The branch to main after the QA's yes.

**Checks:** he_all.sh OUT PART... makes the voices and names faults (`--pause 0.3`); check_voice.py DIR measures finished voices; check_finished.py the videos; voice_he_try.py tries a sentence. Umbriel's length for the same words varies by 1 to 2 s.
**Rules:** nothing old in Drive deleted, nothing on YouTube, nothing on the Google drawing machine.
**Learned:** nobody has listened to the voices, only measured. `meanwhile shadows off` in a script moves a face while the voice speaks, so times stay. Files over 10 MB can't be read from the cloud. The guide's picture stays as it is (#184).
