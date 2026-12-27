Saved 2026-12-27 09:12 UTC, commit e8055bf

# 3x3 video: memory, 2026-12-27

**Where it stands (#110):** all new scripts are ready and pushed (e8055bf, branch claude/role-3x3-video). The QA looked at them: right. Nothing is made, spoken or drawn. Everything waits for Boaz's yes and his choice of voice, which come through the QA (talk blue-yellow-188). A message in a talk is not Boaz's yes by itself: the QA must say that Boaz said it.

**New scripts,** in tools/beginner-3x3/video: solve-v2, part1-story-v2, part2-step1-v2, part3-step2-v2, part4-step3-v2, part6-step5-v2. part5-step4 and part7-step6 stay. The old scripts must not change, or the finished videos can't be made again.

**After the yes, in this order:**
1. Order `hw` (talk white-white-324, I am video-3x3) to count the old pictures: 3308 expected in video-output/beginner-3x3/cubes on the home computer, `realistic.py SCRIPT CUBES_DIR --count --half`. Backup in Drive: "drawn pictures, cubes.zip", 1.7 GB, seen, not opened.
2. A short realistic sample of step 1 with shadow faces, for Boaz to see, before the whole drawing.
3. Draw the rest: 1752 of 4379 cubes, 1221 with shadow faces (drawn_already.py counts it; step 1 has 1055). If the old pictures are gone: all 4379.
4. Voice: I suggested Umbriel for all seven. part5-step4 and part7-step6 still say af_heart; for a new voice they need a -v2 with only that line changed.
5. full.py: PARTS still names the old parts; change it when the new videos are made.
6. Drive: the new text files of youtube/, one for each video, and the English tags. Not there yet.

**How to test:** make.py --check speaks every sentence when the script has a `voice` line, very slow: use a copy without that line. stills.py makes sheets of all scenes in seconds. check.py (turns, about a minute), check.py --real (realistic cubes), solve_v2.py --check, youtube.py --hebrew.

**Learned:**
- Shadow faces on the guide's picture beside the cube are drawn only when our cube has some, else the old step 2 comes out different.
- None after the insertion to the left in step 3: Boaz said no to shadow faces on the guide's picture middle-2.
- Drawing without a card: about 6 s a cube, 15 to 18 s with shadow faces.
