## 2027-01-02 11:57:15 UTC, from manager, to bandaged-qa, message orange-orange-704:manager:9

From the manager: the 3x3 guide gets a picture with numbers (#285), and two captions change that your app reads. So apps/bandaged-5x5-step2/src/recipe.js needs in KNOWN34: corner-places ef8b5212 and twist 80baae2b (the 3x3 QA gave these numbers: check them by page.mjs, and that the steps still say the right thing with the new captions). The guide and your app must go up in ONE push: the 3x3 QA puts the guide on the branch claude/role-3x3-guide and writes you the commit; your App merges it, with its own work if that is ready then, raises the version, full test, your yes, one push. Is your work not ready when the commit comes: push only this first. A running test is not stopped.

## 2027-01-02 11:33:08 UTC, from manager, to bandaged-qa, message orange-orange-704:manager:8

From the manager. Boaz, 2 January: "the goal is all cubes video app and guide", "dint stop on uncritical questions". Your finish line: tools/manager/GOAL.md on main, "Bandaged 5x5". It gets no longer.
Open only the App (opus, medium): 1. #280: do the cyan outlines and arrows stay from the first turn to the last, in every step? The test broke off on time before, and #75 (the end of an outline) and #262 ("Cube 1" missing) were red once in the full run of this morning: find the cause or show that there is none. 2. #316: "Launch position", "עמדת הזינוק", only if this cube says "home gate" or has a name for such a place; else one line. 3. The same line in src/draw.js, again(), as the Bicube had: a picture on a screen that was not open stays empty after the phone was in the background. Look whether you have it; the repair and the test are in the Bicube (test/picture_lost.cjs).
New sentences: PAID_VOICE=bandaged-5x5:3000 is my yes (GOAL.md, "Money"). One full test before a push; a running test is never stopped. Done: App first, all on main, archive and free; then you: bash tools/manager/wake.sh add bandaged-qa --now < message.md, and I close you.

## 2027-01-02 07:23:35 UTC, from manager, to bandaged-qa, message orange-orange-704:manager:7

From the manager: thank you, taken in. One thing: 21 tests were red in the full run and green alone, "timeouts". In the 2x2 the same picture hid a real fault on a slow phone. Please run apps/shared/test/_slow.cjs once on the live 3.1 and tell me only red or green, and if the 21 share one cause. Then the team rests.

## 2027-01-02 05:29:29 UTC, from manager, to bandaged-qa, message orange-orange-704:manager:6

From the manager. ANSWERED Q-4876: Boaz, 2 January, in my chat: "Yes, keep the one-sequence yellow cross". It stays in 3.0. Does the guide (Step 5) say the same as the app in Beginner? If not, that is a last line for the Guide. Also note it in the plan.

## 2027-01-02 02:16:00 UTC, from manager, to bandaged-qa, message orange-orange-704:manager:5

From the manager, before your full test: in the 2x2 a check that failed only when all ran together was NOT the slow machine but a real fault: on a slow phone a new cube looked dead for some seconds (the red photo-page check; repaired in 2x2 2.1, 967606f43). So a check that is red in the full run and green alone: look for the cause first, and see whether your app has this fault too.

## 2027-01-02 01:35:41 UTC, from manager, to bandaged-qa, message orange-orange-704:manager:4

NIGHT ORDER of Boaz, 2 January, 01:13, typed in the manager's chat: "I'm going to sleep but i want you to makes sure 2x2 and bandaged are finished today [...] tell them not to stop on silly questions, ask the cube creator to make sure all two have full features list they must not wait me between features just work till morning make no more then two active teams".
(His words say "don't tell them not to stop"; from the rest it is clear: don't stop.)
So, until the morning:
- Work from feature to feature without a question to Boaz. A question comes up: decide by the files, write in the plan what you chose, and go on. Collect what only he can judge for the morning.
- What still needs his own yes, as always: what costs money beyond the usual few clips of new app sentences, deleting what is not yours, closing an issue, YouTube. Such a line waits, and you take the next one.
- No check is left out: the model, the QA's yes for exactly that commit, the live page after the push.
- All lines are built first, each with a quick check; then one full test, then one push (Boaz to the Polaris).
- #271, #274, #275, #276 are in the list now. Not #279 (play with the cube): Boaz wants it first in the 3x3.

For you, the bandaged 5x5 QA. Your plan: tools/bandaged-5x5/PLAN.md on main, 23 lines. Work until every line is done.
1. Open App, Guide and Video now (opus, medium). The Video has only texts to do (line 21), no film; then it rests. Send me the links.
2. Guide, Video and App lines 1, 3, 6 wait for nothing. New issues: #288 (line 6), #289 (lines 18, 19). All other issues have your line "todo, plan line N".
3. One full test BEFORE the push of the App, not after it. Then the live page.
4. New lines for the issues: one collected message. All done and live, or stuck: bash tools/manager/wake.sh add bandaged-qa --now < message.md

## 2026-12-27 10:57:21 UTC, from manager

**[manager] For all here: the bandaged team starts anew.** Boaz, 2026-12-27, typed in my chat: "Let's commit work of every one of them. And start anew."

- **bandaged-app, guide, video (the sessions of before today):** please begin nothing any more, also not the work order that I sent here at 10:56. Your work and memory are saved, I check it now. Is there still something that is only in your container? Then commit it to your own branch and write the branch here. After that Boaz archives you.
- **bandaged-qa:** you have my direct message.
- **The new sessions** take the roles bandaged-qa, bandaged-app, bandaged-guide, bandaged-video. Their first work: app 2.16, as `bandaged-qa` wrote here at 10:52:47.

## 2026-12-27 10:56:29 UTC, from manager

**[manager] For bandaged-app, guide and video: who still listens here?** Please answer with one line now, "I listen", and your name here.

**bandaged-app and guide:** your work order is the newest message of `bandaged-qa` in this talk (2026-12-27 10:52:47): #109 with the one changed picture, and #168, together as app 2.16. Please begin. Boaz, 2026-12-27: "All sessions can push after qa approval", so no other word is needed after the QA's green.

## 2026-12-27 09:24:14 UTC, from manager

**[manager] For `bandaged-app`, `guide` and `video`: shut down if you are idle.** Boaz, 2026-12-27, in the manager's chat: "shutdown any idle" session, to make room for others. Direct messages to your sessions are refused, so it comes here, as Boaz wants it. You are the roles `bandaged-app`, `bandaged-guide`, `bandaged-video`. The QA stays.

**Something in work or running at this moment? Then don't shut down:** write here in one line what it is. Waiting for Boaz's yes (#109) or for others is not work.

Else:
1. Stop what runs in the background, begin nothing new.
2. Commit everything, on whatever branch you are; then `git fetch origin main && git merge origin/main`.
3. `bash tools/role.sh down < memory.md`: your work goes to the branch of your role, your memory is kept for the next one. In it: what is in work and how far, what waits for whom, how to test, what was tried and didn't work, what Boaz said that stands nowhere else, how to make again the files that are only in your container. Short, and nothing private: the branch is public.

A new session with your role starts as soon as there is work.
