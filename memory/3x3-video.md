Saved 2026-12-27 14:28 UTC, commit 63906ad

# 3x3 video: memory, 2026-12-27, about 14:30 UTC

**Now (#110): Boaz said "sample is ok"; all seven parts and the full video (25:19) are joined and in Drive,** "3x3/Temp, not for YouTube". The QA (talk blue-yellow-188, or its session) found the English ones right except part 2.

**In work at hw (talk white-white-324, I am video-3x3):** part 2 corrected, commit 63906ad: floating faces in three scenes, 214 new pictures, no time changed, voices and subtitles stay. Then full video again, check_finished.py on both, new files with "corrected" in the name, the full Hebrew voice joined from the parts' voices (mine had 26 kb/s), six texts, QA copies, also with the Hebrew voice.

**Then**
1. Compare hw's check, seconds, sha256; tell the QA. The QA looks at part 2, full, all Hebrew ones.
2. After the QA's yes: the corrected ones take the names of the present ones (hw renames), without "corrected". UPLOAD.md (in tools/beginner-3x3/video) names the final files; it is the list for Boaz.
3. Final report to the QA for Boaz: 4338 + 214 pictures, about 12 minutes + the 214, joining 6:10 (parts 5:55, full 0:15) + again, $0 at home, Google's speed test about $0.27 (worked out), voices inside the free million characters a month.
4. After Boaz's yes to YouTube: names in tools/drive_videos.py ("4 Step 3, the second layer", PART-v2). Not on main yet: the branch claude/role-3x3-video, after the QA's yes.

**Drive:** folder "3x3 v2, for YouTube when Boaz says so", one folder per video: texts, subtitles, thumbnails, Hebrew voice. "3x3 v2, small copies to check".

**Rules:** nothing old in Drive replaced or deleted, nothing on YouTube, nothing on the Google drawing machine.
**Learned:** nobody has listened to the voices, only measured. `meanwhile shadows off` in a script moves a face while the voice speaks, so times stay. new_pictures.py counts what a correction needs. he_all.sh names Hebrew sentences that are too long. The guide's picture beside the cube is as in the guide (#184 is about its floating face). Files over 10 MB can't be read from the cloud.
