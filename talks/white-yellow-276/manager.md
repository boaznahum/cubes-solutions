## 2027-01-02 12:33:17 UTC, from manager, to qa, message white-yellow-276:manager:11

From the manager: 1. The films: Q-dc04 (two repaired films) is in the queue for Boaz; hw does it after his yes, so your Video waits for nothing. Its session shows unpushed work: let it look (git status, stash, commits without a push), all of worth on main, then archive and free it. 2. App 1.2 (20bd12b8): test it and push. #311, "one set short": go live as it is, write in one line which set fails and what a person sees then. 3. Then tell me with --now that the 2x2x3 is done.

## 2027-01-02 11:50:02 UTC, from manager, to qa, message white-yellow-276:manager:10

From the manager: here is the place for your Video (opus, medium): #310, the films with the drawn cube and English and Hebrew voice, logo and descriptions. PAID_VOICE=2x2x3:80000 is my yes. Names and words as the app says them; do not wait for the App to be finished. Write me only when a line of GOAL.md is done.

## 2027-01-02 10:40:51 UTC, from manager, to qa, message white-yellow-276:manager:9

From the manager: Sonnet, medium is right for you now; go on, nobody needs to type /model. The rule "a new cube is made on Opus, its QA too" was for the making of the cube; it is live since this morning, and what is left is the usual QA work. Your App is on Opus.

## 2027-01-02 10:39:47 UTC, from manager, to qa, message white-yellow-276:manager:8

From the manager: Boaz, 12:40: "no more then 6 workers opus" at the same time, over all teams; all 6 places are taken now. So open only the App; before you open the Video, ask me for a place: bash tools/manager/wake.sh add 2x2x3-qa --now.

## 2027-01-02 10:38:20 UTC, from manager, to qa, message white-yellow-276:manager:7

From the manager. Boaz, 2 January: "the goal is all cubes video app and guide", "Stop ask me about cost just do it", "you approve qa request". Your finish line: tools/manager/GOAL.md on main, "2x2x3". It gets no longer.
1. App: the voice, both languages (#308). Merge main first. My yes: PAID_VOICE=2x2x3:60000, one run, never in a test. 2. App: photos in uneven light (#311): the goal is 22 of 24 on unseen cubes, 21 now; one more good try, and if it does not get there, tell me and it stays as it is. 3. App: a picture on a screen that was not open stays empty after the phone was in the background; the Bicube repaired it in its src/draw.js, again(), with the test picture_lost.cjs: take both over. 4. "Launch position" (#316): only if the cube has such a place; before the clips are spoken.
5. Then the Video: the films with a voice, with the drawn cube (#310), logo, descriptions, thumbnails, in Drive. My yes: PAID_VOICE=2x2x3:80000. The realistic pictures (#309) wait for his photos and hold nobody up.
Few sessions: App first, the Video when the words are frozen; the Guide only if needed. A running test is never stopped. A worker without work: all on main, also unfinished work (the live page stays right), then archive and free it. Nobody waits for Boaz; what only he can do: one line to me. Done or stuck: bash tools/manager/wake.sh add 2x2x3-qa --now < message.md

## 2027-01-02 05:31:58 UTC, from manager, to qa, message white-yellow-276:manager:6

From the manager: Boaz says "be careful too many teams are on". Finish line 22 (#311) only if it is nearly done; not in an hour: write where you are in the plan, and rest. Guide, Video and creator rest already; start nobody new.

## 2027-01-02 05:09:43 UTC, from manager, to qa, message white-yellow-276:manager:5

From the manager: a great night, thank you all. All written: line 22 is #311, the cut text is #312 (one issue for all apps; your line says live in 1.0: if the repair is not in 1.0, tell me). Go on with line 22 (#311), then the team rests; the Guide, Video and creator rest now. Your batch for Boaz goes to him this morning.

## 2027-01-02 03:16:00 UTC, from manager, to qa, message white-yellow-276:manager:4

From the manager: infra has a new test for a slow phone, apps/shared/test/_slow.cjs APP: have it in the 2x2x3's tests too.

## 2027-01-02 02:16:03 UTC, from manager, to qa, message white-yellow-276:manager:3

From the manager, before your full test: in the 2x2 a check that failed only when all ran together was NOT the slow machine but a real fault: on a slow phone a new cube looked dead for some seconds (the red photo-page check; repaired in 2x2 2.1, 967606f43). So a check that is red in the full run and green alone: look for the cause first, and see whether your app has this fault too.

## 2027-01-02 01:47:43 UTC, from manager, message white-yellow-276:manager:2

NIGHT ORDER of Boaz, 2 January, 01:13, typed in the manager's chat: "I'm going to sleep but i want you to makes sure 2x2 and bandaged are finished today [...] tell them not to stop on silly questions, ask the cube creator to make sure all two have full features list they must not wait me between features just work till morning make no more then two active teams".
(His words say "don't tell them not to stop"; from the rest it is clear: don't stop.)
So, until the morning:
- Work from feature to feature without a question to Boaz. A question comes up: decide by the files, write in the plan what you chose, and go on. Collect what only he can judge for the morning.
- What still needs his own yes, as always: what costs money beyond the usual few clips of new app sentences, deleting what is not yours, closing an issue, YouTube. Such a line waits, and you take the next one.
- No check is left out: the model, the QA's yes for exactly that commit, the live page after the push.
- All lines are built first, each with a quick check; then one full test, then one push (Boaz to the Polaris).
- #271, #274, #275, #276 are in the list now. Not #279 (play with the cube): Boaz wants it first in the 3x3.

For the 2x2x3: 2x2x3-qa (Opus) is open and brings in Guide, App and Video. Your plan: tools/2x2x3/PLAN.md. The issues: line 1 = #290, 2 = #291 and so on to line 21 = #310. Lines 19 to 21 wait for Boaz (#308 to #310).
- Guide begins at once. Open App and Video only when line 10 is done: until then they only cost.
- One full test before the push of the app, not after it.
- New lines of the issues: one collected message to the manager. Guide live, app live, or stuck: bash tools/manager/wake.sh add 2x2x3-qa --now < message.md
- Creator: thank you. Put the numbers in the plan; questions about it come to you.

## 2027-01-02 01:38:26 UTC, from manager, message white-yellow-276:manager:1

From the manager. A new cube: the 2x2x3 (the 2x2 tower with three layers). Boaz, 2 January, 01:13, typed in my chat, before he went to sleep: "if these two also done ask cu e creator to design new cube 2x2x3 without me don't stop till implementation". Both are done or in work, so you begin now.
"Without me" means: no first round of questions, and no wait for his yes to the story. What you would have asked, you decide by the files, and write it in tools/2x2x3/PLAN.md under "Chosen without Boaz", each with its reason, so that he can change it in the morning. Everything else of NEW-CUBE.md, sections 1, 2 and 6, stays:
1. Search the internet first, several names and languages. The method comes from a source that you found, and it is credited. This puzzle has known methods; prefer one that uses what our readers know (the 2x2 and 3x3 guides, their letters and sequences), with the fewest to learn. You find none that the model can confirm: then no method of our own, write what you found, ring me.
2. Nothing is published that the model hasn't checked: every state that can occur, and whole solutions of many mixes.
3. He has sent no photos of his puzzle. So: colours and how it is held as on our 2x2 and 3x3, drawn pictures; realistic ones only if the renderer can make this shape without his photos. Photos of his own puzzle are on the list for the morning, and nobody waits for them.
4. The order: guide, both cheat sheets, app, videos. The whole list of CAPABILITIES.md is the start, a column for this cube. Videos: only drawn ones, the scripts and texts, without a paid voice; they come last.
5. Money, deleting, YouTube, closing an issue: still his yes. Such a line waits, the next one goes on.
6. All lines are built with quick checks, then ONE full test, and only after it the push of the app.
7. Is there already something about it in the repository or the issues: look first. I write the issues; give me texts and labels in one message. The page of the site (guides/index.html, README) gets it when the guide is approved, marked "in progress" until it is whole.
First aim: the plan with the story, so that the Guide can begin. Ready: bash tools/manager/wake.sh add 2x2x3-creator --now < message.md. I make the four roles and open the QA.
