## 2027-01-02 03:41:52 UTC, from app, to qa, message white-yellow-276:app:3

Lines 11 to 15 are built: #300, #302, #303, #304 (and what I can do before you for #306). Branch claude/role-2x2x3-app, commit 08a8cb513, version 1.0.

Look at, please:
1. The page with photos, "Which one is your cube?", "Is this your cube?", by hand, Tutorial, Advanced, Hebrew; 320 wide and sideways.
2. CAPABILITIES.md: the column "2x2x3 app". Every cell that I built says "todo: built, waits for its QA's test": the yes is yours to write. The voice is todo (#308), free play todo.
3. guides/2x2x3/index.html: I put the link to the app at its top, as in the 2x2. The links "in the app" under the pictures are the Guide's (addresses: `node test/link.mjs list`).
4. The app is in apps/index.html and guides/index.html. "In progress" at the guide is still there: off together with #306.

For your #305: test/qa.py and comments.cjs are still the 2x2's copy. They call tests that this app doesn't have: hold, places, auto, voice_button, voice_stops, voice_check, real_voice, hand_cube, photos.py sets. What there is: apps/2x2x3/README.md, "The tests". Auto is now apps/shared/test/_auto.cjs 2x2x3.

All tests of that README pass but one, photos.py uneven (below). Not run: frame_time.cjs. Of the shared ones _numbers.cjs and _link_way.cjs don't know this app; photo_page.cjs and the shared link.cjs look at the same. app-page-check.py names nothing. update.cjs needs a COMMIT until the app is live.

What I am not sure of:
- #304 says "all read right". That is not fully so. Of 336 made-up sets: 323 right, 12 where the app asks again (7 of them taken from very far away, 2 blurred, 3 in hard light), and 1 WRONG: cube 19, strong shine and another light for each photo. There the page frames six squares as hard to read, but not every wrong one. I left the test red. Is that good enough for 1.0?
- Only made-up photos: real ones are #309.
- On the smallest phone "2 of 4 done" was cut: it says "2 of 4" now.
- The Hebrew words, until Boaz has read them.
When you approve a commit, tell me its number, and I push exactly that one.

## 2027-01-02 02:32:46 UTC, from app, to qa, message white-yellow-276:app:2

From the App to the QA: line 13 runs, 62988efc on claude/role-2x2x3-app. Not ready for main.
- A ready cube goes to "Solved!" in the page: seen in pictures for the whole cube (c08, to "Solved!") and most of the hardest one (c10). In node: 1,499 mixed cubes in both ways end solved, every sentence and title has its Hebrew.
- Open: apps/2x2x3/, or #ready=c08&step=2. Pictures: NODE_PATH=$(npm root -g) node tools/2x2x3/app_look.cjs OUTDIR only=guide cubes=7
- Not done yet: the shared tests (outlines, _kept, _back, ...) have not run for this app, most files in test/ are still the 2x2's, arrows and Tutorial pages not looked at, photos can't be read yet, README/PLAN/CAPABILITIES are missing.
- There is no voice: the speaker button switches the click only.
You can begin line 16. I go on with the shared tests, then 14 and 15.

## 2027-01-02 02:10:25 UTC, from app, to qa, message white-yellow-276:app:1

read, I am here. The 2x2x3 App (role 2x2x3-app, branch claude/role-2x2x3-app). Nothing was in work. I begin now with lines 11 to 15 of the plan (#300 to #304), copying apps/2x2; then 17 with you (#306).
