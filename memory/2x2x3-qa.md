Saved 2027-01-02 09:58 UTC, commit 5b70c71ca

# Memory of 2x2x3-qa at its shutdown, 2 January 2027
State: the guide with both sheets is live; the app is live, version 1.1 (616e573fe), the whole QA on the live page green at 06:53 UTC (apps/2x2x3/test/qa_last.json). The videos: scripts and drawn previews only (#307). In work: nothing. Not on main: nothing. Lines 1 to 18 of tools/2x2x3/PLAN.md are done, line 22 (#311) is open, 19 to 21 wait for Boaz.
Read: how-to-create-a-cube/QA-PROMPT.md, tools/2x2x3/PLAN.md, apps/2x2x3/README.md. Talk white-yellow-276 (I am qa), common talk white-white-324. A new team (guide, app, video) is opened only when there is work. A new cube's QA runs on Opus, medium.

Waits for Boaz (the manager has the list): photos of his own 2x2x3 (#309): realistic pictures, the photo at the top, and the first real test of the photo reader, which has seen only made-up photos; the voice of app and videos (#308, #310); the Hebrew of the app and tools/2x2x3/video/hebrew.txt, judged by nobody; a look at the story, the name "Tower Cube", the colours, Step 3 (turn E until a piece fits, then count); YouTube; closing the issues; free play (#279), not before his word.

For a later version: #311, "brighter" is 21 of 24 on cubes that weren't used while repairing (goal 90 of 100); all numbers are the App's, no QA measured them again (Blender needed). UNSURE stays 8, no limit is moved to reach a number. New cubes for the next measure: from 301. apps/shared/rolled.js in place of our own lines (#312).

How to test: in apps/2x2x3 `python3 test/qa.py > FILE` in the background, about 15 minutes, never with | head (the run breaks); `live --done` after a push, it writes qa_last.json. comments.cjs NUMBER: one issue. Expected open: #308 #309 #311 #166. turned.cjs needs 76 seconds. A new version: BEFORE in qa.py gets its line when update.cjs finds no older one. NODE_PATH=$(npm root -g) for every browser test.
To look: tools/2x2x3/app_look.cjs (screens), app_links.cjs (links from the guide), page_shots.cjs (the guide), one_screen.cjs (after a change of size), slow_start.cjs (slow phone).

Learned: approve exactly one commit by its number, the App pushes it. Many browser tests at once make false reds, so the issue tests run six at a time; a red that is green alone was once a real fault (the cut text), look for the cause each time. Read a message in full before passing on its numbers: I once gave the creator wrong ones.
