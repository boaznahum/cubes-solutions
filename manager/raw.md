last: 1798807993
## taken 2027-01-01 12:49 UTC, from 3x3-app
    **#277, for the issue:** "3x3 app: live in 1.49. In the yellow cross the three edges that move are pink, each has an arrow for the way of its yellow, a round sign stands on the two that turn over, and a small cube "After" shows the result. The same on the dot, the L and the line, Beginner and Advanced, English and Hebrew. Look: https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/#ready=c07&step=4a.1 (L), &step=4a.2 (line), #ready=c04&step=4a.1 (dot)". Label: the guide's part is live too, so working -> live-check. Looked at on the live page: all three, live.cjs on four screens without a fault. Not tested: a real phone.
    #278: working; 1.50 is built, its tests run. It goes live together with the guide.

## taken 2027-01-01 12:52 UTC, from designer, Boaz, now
    Designer: the check of the Bandaged 3x3 is done, "existing cube". The plan: tools/bandaged-3x3-tiles/PLAN.md, 15 lines, on main. Start its tree with App and Guide; Video has no work before line 15.
    
    Boaz in my chat, 1 January, by typing or voice ("the budget" = the Bandaged 3x3): "When you finish, make sure that there are issues for all of them to the budget, and make sure there is no duplication. I don't want a global issue for all the application and also dedicate issue for the budget. If there is issue in the all application issue, no need to create an issue for the budget."
    So I compared each missing thing with all 279 issues. Only three have none. Please open them, and put the numbers in PLAN.md (New A, B, C) and in CAPABILITIES.md.
    
    NEW A. Title: "All apps: the outlines stay from the first turn to the last, in every step". Labels: all-apps, bug, todo, bandaged-3x3-tiles-app, skewb-app. For all apps, because two of them have it; no second issue for this cube.
    Where it stands:
    - [ ] 2x2 app: has it
    - [ ] 3x3 app: has it
    - [ ] skewb app: todo. `outlines.cjs`: gone in 23 of 32 turns; to look
    - [ ] bandaged app: has it by CAPABILITIES.md; my run of the test broke off on time, its QA looks
    - [ ] polaris app: has it
    - [ ] Bandaged 3x3 app: todo. The light blue outline goes out at the first turn, 17 of 17 times, and Step 1 has none
    Text: the place where a piece goes has a light blue outline while the app explains. It must stay, and travel with the turns, until the piece stands in it. Seen on 1 January, app 0.10. Done when `node apps/shared/test/outlines.cjs APP` says ok. Before, for one app each: #9, #75. Whether all five corners of the loop get a pink outline is your Q-ea3d, not this issue.
    
    NEW B. Title: "Bandaged 3x3 app: in Step 2, how many corners are home". Labels: bandaged-3x3-tiles-app, todo.
    Text: the app says only which turn of how many ("4/30"). The other apps say how much of the step is done, "0 of 4 done". Step 2 has four corners: "2 of 4 corners home". And in Step 2.3 the same "Now" and "Goal" stand twice in a row; once is enough. Done when it is seen in Steps 2.1 to 2.4, in both languages.
    
    NEW C. Title: "Bandaged 3x3 app: a check that its words are those of the guide". Labels: bandaged-3x3-tiles-app, todo.
    Text: the app's sequences are compared with the guide's model, its sentences with nothing. If the guide's words change, nobody notices. Done when a word changed on a copy of the page makes the check fail.
    
    LINES TO CHANGE, no new issues:
    - #230, Bandaged 3x3 app: "todo. The Tutorial and its lessons are live (0.6), Boaz looks. Missing: an introduction before Step 1, with "Skip intro""; a mixed cube begins at once with Step 1.
    - #216 lacks this cube: "- [ ] Bandaged 3x3 video: todo. The drawn films have the logo by themselves; thumbnails come with the realistic films", label bandaged-3x3-tiles-video.
    - #196, Bandaged 3x3 app: add "the test in its QA is missing". I took the picture away on the live app: it comes back.
    - #101, Bandaged 3x3 app: the reason is half wrong, since 0.4 the cube is turned once as a whole. Right: "no: its method has no cross".
    - #238, to do in the guide: "Matters" and "Doesn't matter" in Steps 2.1 to 2.4 and 3; the photo at the top sharper (2.5 points, needs 3); eight pictures taller than a computer's screen, the tallest "into the loop", 2054 px; a print of the black-and-white sheet, Boaz.
    
    ALREADY THERE, one issue each: #257, #258, #259, #260, #263, #265, #266, #267, #268, #272 (all apps), #251, #252, #253, #270, #264. Waiting for Boaz's word: #271, #274, #275, #276, #279.
    Overlap: #239 "the whole app" and #240 "all the films" only repeat the smaller issues of this cube. I ask Boaz in my chat whether they may be closed (Q-ad4d).
    
    For infra: apps/shared/test/_kept.mjs, sideways.cjs, _reload.cjs, _back.cjs and _auto.cjs don't know the Bandaged 3x3 app; moves_page.cjs stops, because this app's test/site.cjs opens a page in another way; and guide-rules-check.py says Step 1 of this guide has no "Matters", though it stands there one heading lower.
