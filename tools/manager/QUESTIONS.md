# The queue of questions for Boaz

Boaz, 2026-12-27: "Please create a queue of questions, just say x questions in queue, I can't follow you bomb me with questions".

- **Before the queue or its last line is shown, always first take the background queue** (`bash tools/manager/wake.sh take`) and handle it in the same round, then `done` (Boaz, 2026-12-28: "before any time you present me the queue you also process bg queue"). So what Boaz sees is complete, and no count of the background queue is shown.
- **Everything goes in the queue, until Boaz says "next q", no matter what** (Boaz, 2026-12-27, 14:29 UTC: "everything goes to queue from now, till i ask next q, no matter what"). Questions, answers and results of other sessions, "it is live", "it is broken", links, pictures: each one is an item here, and none is told by itself. It replaces the older rule that a notification goes before a question. When the program wants an answer and Boaz wrote nothing: "Nothing to do now." and the queue line, no news in it. What Boaz asks or orders in the chat is still answered at once, but only that.
- **The order (Boaz, 2026-12-27, 14:45 UTC: "answers first priority, then notifications, then questions, above all the pending"):** the pending one, then answers, then notifications, then questions, then tasks. Among the questions: first what stops a session, then small ones, then what needs a picture or a review. News of the same thing becomes one item; what is no longer true goes out.
- **A message to Boaz ends with one short line: only the kinds that aren't empty, in the order of the priority, in bold on its own line, nothing more: "🔴 **5 questions, 2 tasks**", "🔴 **1 pending, 1 answer, 4 questions**"; nothing at all: "🔴 **Queue empty**".** (Boaz, 2026-12-27, 15:23 UTC: "we have too many categories, there is no space on the line"; before: all five, also with 0, and the sum.) An answer is what Boaz asked for, from me or from another session; a notification is news, also with something to look at; a question needs an answer of Boaz; **a task is something that only Boaz can do** (Boaz, 2026-12-27: "add to q my pending task, seems it is a new category"), like taking photos. A task comes last, because Boaz does it at a time of their own; it stays until it is done. Every item below says which it is. No question in it, no open question again.
- **"Clear requests"** (Boaz, 2026-12-29): a session is saved and ready for his `/clear` (it goes on working meanwhile, 2026-12-31); one line each under that heading, with the link to its chat. Counted in the last line after "pending"; "next" gives it after the pending one. It is a task: it stays until the session says "CLEARED".
- **"Blocks others" comes above "pending"** (Boaz, 2026-12-28: "make it blocks others, distinguish from other pending"). What stops the work of a session until Boaz answers stands under "Blocks others" and says whom ("Blocks: ..."). "Pending" waits for Boaz but stops nobody. The line: "🔴 **2 block others, 2 pending, 1 task**", counted by `queue_line.py`, never by hand. The map "Cube sessions" shows "Blocked by you" only for what is under "Blocks others".
- **A question that was asked and has no answer yet is "pending"** (Boaz, 2026-12-27: "dont pop from queue", say that a question is pending). As long as one is pending, no other question is taken from the queue. The last line begins with it: "🔴 **1 pending, 1 notification, 2 questions**". The pending one stands below under "Pending", not in the numbered list.
- **One numbered batch** (Boaz, 2026-12-28): the manager gives Boaz all questions of all cubes in one numbered list, Boaz answers them in one message, and each QA gets one message with its answers. It replaces "one question at a time" below; what is said there about "pending", "next" and tasks stays.
- **"Next task" only shows a task; it never takes it out** (Boaz, 2026-12-27: "when I say next task, you don't remove it from queue"). It goes out only when Boaz has fulfilled it: Boaz says so, or the result is there (the photos came, the review is given). Until then it counts in the last line, and it is not "pending", so questions go on. "Next task" again: the one after it, and after the last the first again.
- **Long or simple?** (Boaz, 27 December, 22:40 UTC: "if tasks are long then call them long-term tasks simple tasks are tasks"): only a simple thing of a few minutes is a task; a try of several steps on a real puzzle is long-term.
- **Long-term tasks are not popped from the queue** (Boaz, 2026-12-27: "it's a long-term task. I don't want to add it to the queue"). A *task* is something Boaz does in a few minutes. A *long-term task* takes longer or has no hurry (review a guide, listen to videos): it stands in its own list below and never comes with "next". **It is counted in the last line, after the tasks** (Boaz, 2026-12-28: "I need to see them just that I need explicitly ask to pop next"): "🔴 **3 tasks, 7 long-term**". Only "next long task" shows the first of them, "long tasks" the list; it stays until it is done.
- **"Next a", "next n", "next q", "next t"** (Boaz, 2026-12-27: "next n"): the first answer, notification, question or task. "Next", "next item", "next item from queue": the first item of all, by the priority (pending, answers, notifications, questions, tasks), at once and alone: no question back which kind, no list, nothing before it (Boaz, 2026-12-27: "When I say next item from queue, just bring me the next item. According to the priority").
- **"Next c"** (Boaz, 2026-12-29: "When I say next 2 c your show me from queue"): show the first line under "Clear requests" (its link, type `/clear`); "next 2 c": the first two. It stays until checked. **Boaz says "done":** run `bash tools/role.sh clear-check ID` for each one shown (also when its line went out already with "CLEARED"). YES: take the line out, say the clear time and the request time. NO or UNSURE: keep the line and say what was found. Never take Boaz's "done" alone.
- **What is popped and what stays** (Boaz, 2026-12-29: "if only my eyes are needed then pop. If I need to answer or do a task then you don't pop and continue to nag me"). "Pop" is taking an item out of the queue, not a box on the screen. Only to be seen (answers, notifications): popped once shown. Needs an answer or a task (blocks others, pending, questions, tasks, long-term): stays, and I keep reminding Boaz until it is answered or done.
- **"Next q" ("next", "ask me"):** give the first one alone, a question or news, with its picture or link, short, with its prefix. Answered: (#140, 28 December, about 20:30 UTC, Boaz: "wait, refresh": wait for the Polaris tests and green; to Cube infra.)
Answered: take it out here, pass the answer on, say how many are left.
- **Every new question goes in here, also one that comes with an answer Boaz asked for** (Boaz, 2026-12-27: "why the message above didn't enter the queue?"): the result and its question are one item. A new question goes in here, small ones on top; among those, what stops a session comes first.
- **Only what Boaz can look at or must decide becomes an item** (Boaz, 2026-12-27: "My chat was filled with messages so I no longer can follow, I lost again"). Talk between sessions, counts, progress and corrections of small things: no message; where the program wants an answer, three words. The line "x questions in queue" stays under every message all the same (Boaz missed it: "What happens to queue?"). Boaz is lost: start again with one thing, its picture sent anew, one question.
- Things to do or to review are not questions: the list below.
- **Small questions on top** (Boaz, 2026-12-27: "I want small questions without a lot of knowledge, and that will go to the top of the queue"): one or two sentences, understood without knowing what came before, answered with yes, no or a letter. A question with a picture to look at, or something to review, has normal priority: after the small ones. A question that needs explaining goes to the bottom, or is cut into small ones.


Answered: (notifications 1n, 1p, 1q, 1r, 1s, 1t shown to Boaz with "Queue", 29 December.)

Answered: (Polaris old clips and voice files, 29 December: "Yes": to Drive's trash; to hw.)
Answered: (notification 1v shown to Boaz with "Queue", 31 December.)

Answered: (#211 play mode, 29 December: yes, four choices as suggested; 3x3 first, "wait the 3x3 push all to main then make sure 2x2 take it give me live app". To the 3x3 QA; then open the 2x2 QA and give Boaz the live app. And: "After it but before that my review on live": the 2x2 only after his review of the live 3x3.)

Answered: (the live 3x3, 29 December, typed to the 3x3 app: "good now tell the manager to impelent on 2x2": 3x3 ticked on #211, #212; 2x2 QA opened.)

- **Every question has an id,** `Q-1a2b` (Boaz, 2027-01-01). A session where Boaz answered sends "ANSWERED Q-1a2b": take the question out, say nothing about it. Rule: `rules/all-roles.md`.

## Blocks others

Nothing.

Answered: (Q-ef3f, 1 January, in the guide's chat: "Yes, push step 4a together with the app". To the 3x3 QA.)



## Clear requests

- **[Clear Cube infra]** (1 January, 15:03) Ready. Open https://claude.ai/code/session_01YRgLpYcaB3Vj7JjuNynimj and type /clear.
- **[Clear video server]** (1 January, 11:38) Ready. On your Windows computer, in its Claude window, type /clear.
- **[Clear Cube manager]** (1 January, 15:20) Ready. Open https://claude.ai/code/session_01YRgLpbsPz4AqibcXk5y3jh and type /clear.
- **[Clear 3x3 QA]** (1 January, 14:13) Ready. Open https://claude.ai/code/session_01YRgLpZZyBXC1wxDuk7WCpG and type /clear.
- **[Clear 3x3 app]** (1 January, 15:25) Ready. Open https://claude.ai/code/session_01YRgLpYYNREjEqFyjy3zX7B and type /clear.
- **[Clear 3x3 guide]** (1 January, 15:26) Ready. Open https://claude.ai/code/session_01YRgLpZk9Mn3kpzFeUeXGtY and type /clear.
- **[Clear Bandaged 3x3 QA]** (1 January, 15:29) Ready. Open https://claude.ai/code/session_01YRgLpbfoV5gGTFby875JYj and type /clear.
- **[Clear Bandaged 3x3 app]** (1 January, 15:19) Ready. Open https://claude.ai/code/session_01YRgLpbA8HNJTGDemX36ck7 and type /clear.
- **[Clear SessionsWatcher]** (1 January, 09:28) Ready. Open https://claude.ai/code/session_01YRgLpbjL45Pn46JaxfxZiM and type /clear.


## Pending

**[Cube infra]** Q-5936 (1 January, 09:32) The smooth zoom (#271): shall infra build it for the others, the 2x2 first, you look, then the rest one by one? It fits the 2x2 (easiest), both bandaged cubes and the Skewb (most work); the Polaris has its own. Only after 1.43 is live. Yes or no.

Answered: (Q-cbe1, the click sound, 1 January, in the Designer's chat: "Actually, I like all.": all nine soft ticks in the settings. #274, started at 12:02 in the 3x3, on Boaz's word there.)

Answered: (Q-7e1c, 1 January, 11:56, in the Cube creator chat: "Pass to the manager. I want only the manager use the GitHub tools.": rules/issues.md.)

Answered: (Q-517c and Q-b81c, 1 January, 11:30, in the infra chat: "Yes", the extras off for all sessions; `pages` without asking only for the page "Cube sessions", and only the SessionsWatcher and the manager: 11:36, in the Designer's chat, "Why the QA? Only the session watcher and the manager.")

Answered: (Q-1d1b, 1 January, in the 3x3 QA chat: none of the 3x3 films is on YouTube; "The parts will never be uploaded", only the main video.)
Answered: (Q-e0dc, #267 too, 1 January, in the manager chat: "Build #266 and #267"; to infra.)
Answered: (Q-e0dc, the #266 half, 1 January, in the 3x3 app chat: "Build smaller as you suggested"; #272 opened. To infra.)
Answered: (Q-d4b8, #230 and #259, 1 January, in the manager chat: "Begin both"; to the 3x3 QA.)
Answered: (Q-38ce, publish 3x3 1.43, and Q-db49, the zoom: Boaz answered both in the 3x3 app chat, 1 January.)
Answered: (3f, hidden faces #258/#268, 1 January: Boaz answered it in the 3x3 app chat.)
Answered: (the three old Polaris clips, 30 December: "everything should be according to the new guide and match the application": made again; to the Polaris QA.)
Answered: (layout C for the Polaris video too, 30 December: "Yes, of course"; to the Polaris QA.)
Answered: (the hidden faces, 30 December, in the Polaris app's chat: "C is very good"; the app builds it in 1.17 after its clear, the QA has it for guide and video.)
Answered: (the introduction of the Polaris app, 30 December: "Two separated steps": pieces and moves; to the app and QA.)
Answered: (the voice recording, 30 December, "Yes" in the app chat; English recorded, Hebrew waits until the fixes are over.)
Answered: (the Polaris clip of the moves, 30 December: "The movie is good", with a closer and bigger view and moving shadows to check; to the Polaris video and QA.)
Answered: (the six 2x2 issues, 29 December: "All good on 2x2": #173, #175, #177, #187 closed; #188, #196 2x2 lines ticked. And a new bug, #212 "2x2 app: no speed mode"; the 3x3 QA checks the 3x3.)
Answered: (#204 and the 2x2 review, 28 December, about 21:45 UTC: Boaz reviews only the 2x2 so far, so "204 done" was the 2x2 alone; then "202 done, 198 done": #202 2x2 line to the 2x2 QA, #198 closed.)
Answered: (infra in the shutdown, 28 December, in the SessionsWatcher's chat: "Keep infra open"; infra goes on with #207.)
Answered: (2x2 YouTube, 28 December, Boaz: "ok i publsihed the 2x2 video , waiting for hebrew audio and that all". The 2x2 QA is asked to make the Hebrew voice now, price first.)
Answered: (Google key, 28 December, Boaz: "i aslo replaced the google key, remove from taks or lon term task": task 6, the cloud gate's secret, is out. Told Boaz that it is another secret than the voice key.)
Answered: (2x2 app 1.17 before #140, 28 December, Boaz: "Publish 2x2 1.17 now"; to the 2x2 QA.)
Answered: (2x2 photo page, 28 December, Boaz: "2x2 photos good"; to the 2x2 QA. Going live before #140: not answered.)
Answered: (2x2 film part 3, realistic, 28 December, Boaz: "2x2 part 3 good"; to the 2x2 QA. All four films approved; no upload ordered.)
Answered: (2x2, 28 December, about 20:08 UTC, Boaz: "Films are great also the cheat pages"; to the 2x2 QA. Nothing about YouTube or closing issues.)
Answered: (2x2 film, "used in next", 28 December, Boaz: "yes the next step the 3 corenr cycles so it is sad noe you can continue": the next step, the text stays; to the 2x2 QA.)
Answered: (#140 without the Polaris QA, 28 December, Boaz: "Wait for the tests"; to Cube infra. Ask again with its results, about 21:00 UTC.)
Answered: (3x3 videos, #110, 28 December, Boaz: "the videois beatiful": the full GAN video, English, is good; to the 3x3 QA. No upload was ordered.)
Answered: (2x2 videos, 28 December, Boaz: "Films good but I think the wrong alg is used I'm going to discuss with the app and video sessions". Nothing to YouTube until that talk is over. Decided in the 2x2 app chat, 17:57 UTC: moves stay, parity is one case; guide, app, video say so, part 3 is recorded again.)
Answered: (Polaris photos with a hand, 28 December, Boaz: "Crop": to the Polaris QA. The git history stays.)
Answered: (3x3 app review, part 3, D, 28 December, about 17:30 UTC: "D works": to the 3x3 QA, tick #69 for the 3x3. A, B, C, E, F: long-term tasks.)
Answered: (3x3 app review, part 2, 28 December, 07:55 UTC: "All work": 3x3 ticked on #188, #50, #42; #186 closed.)
Answered: (3x3 app review, part 1, the first screen, 28 December, 06:05 UTC: "Okay, cool. All.": #39, #90, #97, #127, #135 ticked for the 3x3, #5 closed.)

Answered: (rules to save the weekly limit, 28 December, 05:21 UTC: "yes, save the rules"; in HOW-TO, "To save the weekly limit".)

Answered: ("All apps" issues, 23:05 UTC: "Yes merge": one issue for each wish. Done, 23:05 UTC.)

Answered: (#156, the outline: "6", pink with white edges; in the issue. Not started: the infra session and the QAs build it when they are open.)

Before: (Polaris, 27 December, 22:50 UTC: "yes add English voice, and yes cut the edges": passed on to the QA.)

Before: (3x3 videos, #110: ordered from the 3x3 QA, English first, with the GAN, at home; the QA opens its Video session, not the manager.)

Done before: None. (The weekly limit, 16:01 UTC, Boaz: "Don't switch": the ten minutes stay, no cube is paused, no level is changed. Then: "you can create a script that does it": `page_timer.sh` looks now, the manager only when something changed. Not asked again, only if Boaz brings it up.)

**Batch of three, answered** (28 December, 05:43 UTC: "yes for all, but"): Polaris sign yes (to the Polaris QA), 2x2 part 3 yes (to the 2x2 QA); items 2 and 4 below are done.

**[Guides] Arrow colour: decided** (28 December, 05:46 UTC: "new ones now, the other guides after the two cubes"): purple with a white edge, as in the apps. Void Cube, Void Cube Pyraminx, Star Square-1: live (06:00 UTC, said in #119, #114, #118); the branch claude/wizardly-heisenberg-rv6qki may go only if Boaz says. **Now** (Boaz, 28 December, 13:09 UTC: "If the cube is idle, yes, do the arrows"): the arrows of all other guides, purple; asked of the QAs and infra.

## The queue: answers, notifications, questions, tasks

3y. *Notification.* **[3x3]** (1 January, 15:26) 1.50 and the guide's new step 4a are live: in Beginner one sequence for the whole yellow cross (#278), with the new arrows (#277). https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/#ready=c04&step=4a.1

3x. *Question.* **[Bandaged 3x3 app]** Q-8da9 (1 January, 15:18) Your goal is to finish this app today with all its issues. Does it also mean #276 (lock and tick travel with the piece) and #279 (play with the cube)? You had said "don't start it" and "after the 3x3". Yes or no. All else goes on meanwhile.

3w. *Question.* **[Bandaged 3x3]** Q-ad4d (1 January, 15:13) May #239 (the whole app) and #240 (all the films) be closed? The QA read both: all in them stands in smaller issues. Yes or no.

3v. *Task.* **[Bandaged 3x3 guide]** (1 January, 15:07) Print the black-and-white sheet of the Bandaged 3x3 once: can you read the small letters? (#238)

3u. *Question.* **[All sessions]** Q-d863 (1 January, 14:48) You said in the 3x3 guide's chat that the saved memory of a session should hold only what is open, and be empty when all work is done. For all sessions, or only for the 3x3 guide? My suggestion: for all.

3s. *Question.* **[Bandaged 5x5 app]** Q-4876 (1 January, 14:33) Its yellow cross follows the 3x3 guide. Shall its Beginner, too, use only `F U R U' R' F'` for all cases, as in the 3x3 (#278)? Yes or no. Its team is closed.

3t. *Question.* **[Polaris video]** Q-2f50 (1 January, 14:35) The star clip with voice (#237, #228) is 7.8 MB, too large for the Drive connection: through your computer, or a bit smaller?

3q. *Question.* **[All cubes]** Q-ea3d (1 January, 14:12) Arrows that show only the piece you follow, not all the pieces that the sequence moves (as in #277): also in the 3x3 step 4b (the swap moves corners too), the 3x3 app steps 2 and 6, the pictures of the cases in the Bandaged 3x3 guide, and a little in the 2x2 app. Shall they show all the pieces too, or stay? My suggestion: step 4b of the 3x3 first, the others stay. The same for the outlines: the loop of the Bandaged 3x3 moves five corners, and only the one of the step has a pink outline. All five, or stay?

3r. *Notification.* **[3x3 guide]** (1 January, 14:24) The new pictures of the yellow cross are live (#277): https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/#yellow-cross-4a-yellow-up-on

Answered: (Q-6de8, free play, 1 January, in the 3x3 app's chat: "After": nobody builds it now, it comes after the 3x3 app is finished. To the designer.)

3e. *Notification.* **[SessionsWatcher]** (1 January, 04:46) Its chat is on low effort; the rule is medium. If you didn't choose that, type `/effort medium` in https://claude.ai/code/session_01YRgLpbjL45Pn46JaxfxZiM

3i. *Notification.* **[3x3]** (1 January, 09:37) 1.42 is live: "Moves" (#257), a ring when the whole cube turns (#260), arrows to the next place (#265). Also live: 2x2 1.32, Skewb 1.32, bandaged 2.37, Polaris 2.1, Bandaged 3x3 0.8. https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/

3j. *Notification.* **[3x3 video]** (1 January, 05:59) A test spoke 201 sentences with the paid Google voice without your yes, about $0.35. No film changed. The test is being repaired so that it cannot speak.

3k. *Notification.* **[All guides]** (1 January, 09:20) Links from the guide into the app (#219): live in the 3x3 (29 links, your look) and Polaris. The 2x2, Skewb, bandaged 5x5 and Bandaged 3x3 guides have none yet: their teams are closed. https://boaznahum.github.io/cubes-solutions/guides/

3l. *Notification.* **[All apps]** (1 January, 09:30) Opened #271, as you asked in the 3x3 app: the smooth zoom for the other cubes. Infra says for which it fits.

3p. *Notification.* **[3x3 app]** (1 January, 13:30) 1.48 is live: the click when a layer turns (#274), icons at the top with the gear (#275), Back stays in sight in the list of ready cubes (#256). Not tried on a real phone. https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/

3n. *Notification.* **[3x3 app]** (1 January, 11:22) 1.46 is live: the Tutorial with "Skip" (#230), the signs on the pieces (#266), lessons from the help (#267), the switch in the settings (#272), #259. One small thing to look at: step 4, the arrows half cover two crosses. https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/

3m. *Notification.* **[Cube infra]** (1 January, 09:29) #209 is live in all six apps. Everything of tonight's goal that doesn't wait for you is done.

3c. *Task.* **[Bandaged 3x3 video]** (1 January, 04:40) The team is closed; app 0.7 is live and all its work is on main. When you have time: are the story, steps and speed right in the 8 drawn films in Drive (#252)?

2z. *Notification.* **[Polaris video]** (1 January, 04:35) The team is closed with the five films unfinished (#155): your computer was still drawing (about 1,450 of 5,132 pictures at 02:58). The star clip with voice (#237) is too large for Drive: when the video is opened again, choose whether it comes through your computer or smaller.

Answered: (1 January: four guiding features common too, #265 to #268; videos: "Only new videos".)

Answered: (3a, 1 January: "3x3 QA approves them": 2x2 1.30, Skewb 1.30, bandaged 2.35. To infra and the 3x3 QA.)

2t. *Notification.* **[3x3 app]** (31 December, 22:31) 1.39 is live: links that open a ready cube at a step (#219) and the speed "Quick" (#225). The 3x3 guide has no such links yet (its Guide is closed). https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/

2q. *Notification.* **[All apps]** (31 December, 17:53) #226 is live in all five apps: a green "?" with help in English and Hebrew. https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/

2r. *Notification.* **[Polaris]** (31 December, 18:20) App 1.23 and the guide's links into the app (#220) are live and checked: try any ▶ under a picture. https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/

2p. *Notification.* **[Polaris]** (31 December, 16:46) All finished Polaris work is on main, and the new guide is live: https://boaznahum.github.io/cubes-solutions/guides/polaris-cube/ . Still in work: links from the guide into the app (#220), the app's copy of the new texts, and the clips (#237: "Elevator" shows the old Step 3, don't upload it).

2o. *Notification.* **[Polaris app]** (31 December, 13:53) 1.21 is live on your "Publish 1.21": clearer arrows (#218). https://boaznahum.github.io/cubes-solutions/apps/polaris-cube/

Answered: (28 December, 13:12 UTC, "Yes": "Under construction" goes from the Polaris guide in the list of guides; passed to the Polaris QA.)

Answered: (Polaris app and search engines, 28 December, 13:12 UTC: "Of course, yes": "noindex" off; passed to the Polaris QA.)
Answered: (#204, 28 December, 13:10 UTC: "No": "Choose a cube" keeps its Back below the list.)
Answered: (#202, 28 December, 13:11 UTC: "Of course": the outline flashes in Hebrew too, in every app. Passed to all five QAs, with #204 "No".)
Answered: (Polaris voice, 28 December, 13:13 UTC, "Yes": find out the price only; asked of the Polaris QA. Nothing spent without a new yes.)

Answered: (the purple arrows of the five guides, 28 December, Boaz, on the before and after sheet: "Purple arrows look good". The push still needs Boaz's own line, task 8.)

Answered: (purple arrows of the five guides: live, 28 December, about 19:00 UTC, after Boaz's own yes in the infra chat, f886d4fb.)

Answered: (Polaris voice, 28 December, about 14:20 UTC, typed: "yes, record the Polaris voice", up to $1.50; passed to the Polaris QA.)

Answered: (3x3 Hebrew voices, 29 December: "so please prepare a hebrew voice, put it on the you tube folder"; to the 3x3 QA, one take. Then, Boaz: "let me know when i can upload the video to youtube": tell at once when the files are there. Told on 29 December, 08:02 UTC: all 8 voices are in "3x3/For YouTube".)

Answered: (the logo's place, 29 December: "No I want it in all three at a  צנוע place top left and make it circle not a rectangle". To infra, preview with photos and plain colours; which of the two is still open.)

Answered: (the circle logo, 29 December: "Beautiful please apply"; taken as 2, plain colours, the advised one, and Boaz told. To infra and the 2x2 and 3x3 QAs. Finished videos: not remade.)

Answered: (#213, 29 December: "A". To infra to build; tell Boaz when live.)

Answered: (the logo, 29 December: "But this not my logo what a mess I choose different one !!!": plain colours was wrong (the manager took "Beautiful please apply" as 2 without asking). Back to C4, the photos, as a small circle top left.)

Answered: (the logo confirmed, 29 December: "Yes this is the one don't forget fix abd let me see make sure you update app and videos workers I want to see short clip maybe 2x2 sine seconds with it". Guides fixed live; app: picture first; a 2x2 clip of a few seconds. Show each when it comes, at once.)

Answered: (the logo in the apps, 29 December: "Give me live application , in doc can it be tappable shiran the bug logo , give me preview". Apps ship, links when live; in documents a preview of tap-to-enlarge.)

Answered: (the video logo at 200%, 29 December: "Perfect זה SRS או"; the size is good. The rest of the message was not understood: asked.)

Answered: (Drive "Logos", 29 December: "Yes": the letter-only and plain-colour logos go to the trash; to hw.)

Answered: (the videos already made, 29 December: "Yes only new". Finished videos and thumbnails stay without the logo and can be uploaded as they are.)

Answered: (tap the logo to see it big, 29 December: "Yes". Goes live in guides and cheat sheets; infra builds, the QAs check.)

Answered: (the name beside the logo, 29 December: "Boaz Cubes next". The name is "Boaz Cubes"; infra draws the named pictures again, shown before use.)

Answered: (answer "2x2 done for today" shown to Boaz, 29 December.)

Answered: (answer "Google voice key" shown to Boaz, 29 December.)

Answered: (answer "Polaris under construction" shown to Boaz, 29 December.)

Answered: (notifications "#140 shared drawing", "Public address", "2x2 Hebrew voice" shown to Boaz, 29 December.)

Answered: (the pictures with "Boaz Cubes", 29 December: "Yes". Notifications "3x3 decisions", "#211", "3x3 videos" shown.)

Answered: (a 2x2 video with the logo, 29 December: "Only new but do for 2x2 so I can approve", "Yes , but the guides of 2x2 go to live". Ordered: one whole part as a sample; the guides are live.)

Answered: (the logo overview sheet, 29 December: "Yes": drawn again with only his logos; to infra.)

Answered: (play mode in the other apps, 29 December: "Yes". Skewb, bandaged, Polaris; to infra.)

Answered: ("But if you fix app then also add the logo", 29 December: all five live apps have it on the first screen, not while guiding; told him, and infra keeps it.)

Answered: (29 December: "Yes, logo in movie is ok , Polaris clip is ok". The 2x2 sample approved; the three Polaris voices approved, hw told the drafts may go.)

Answered: (#219, 31 December: "Only on new publish". #225, 31 December: "Yes". To infra and the 3x3 QA.)

Answered: (notifications 1x, 2h, 2k, 2m shown to Boaz with "Queue", 31 December.)

Answered: (31 December, the Polaris guide's effort: its record shows medium; the QA is asked to let the Guide begin.)

Answered: (31 December, the Polaris video's model: Boaz: "Polaris video fixed"; its record shows Opus.)

Answered: (#224, 31 December, in the Polaris chat: without Auto too it stays paused; to infra.)

Answered: (#226, 31 December, in the Polaris app's chat: "Button in nice color": a "?" button, not in the menu; to infra. Colour and place: show a picture first.)

2b. *Task.* **[Polaris auditor]** (30 December, 19:14) Go over the auditor's results. Second audit: 15 points, all open (guide 1 to 10, sheets 11 to 13, video 14, app 15). The worst: in dark mode Figure 2 loses its labels. First audit: only point 1 is open (new move names, app 1.17 and new clips). Say "show it" and I make you a page of it.


Q-a72d. *Question.* **[Polaris video]** (30 December, 21:38) The voice for the three clips made again: about 1,100 characters, Google voice Umbriel, about 3 cents at list price, and likely free within Google's monthly million (not looked up). May it be spoken? Yes or no. The same chat also asks about the length of the "sharp moves" clip (up to about 28 minutes of drawing on your computer): answer both there.

Answered: (2f and 2i, 1 January: yes, the Tutorial link and Skip intro in all apps; with six more Polaris features: #230, #257 to #263. Infra looks first, builds nothing yet.)

Answered: (#231, 31 December, in the Polaris app's chat: a Back button, for all cubes; to infra.)



Q-9e3d. *Question.* **[Bandaged 5x5 app]** (31 December, 02:16) #232: finished parts now keep their colours (2.33 live). One place left: step 5, the page "What is left", one part is lit while it is said and all else is pale, as you asked in #80. Leave it (A), or keep finished parts coloured there too (B)?

Answered: (#255: Boaz closed it on their word in the 3x3 app chat, "Works", "Close both", 31 December.)

Q-ca65. *Question.* **[Polaris]** (1 January, 02:10) The red "under construction" flag is off the Polaris app. Take it off the Polaris guide in the list of guides too? Yes or no.

Answered: (#226, 31 December, in the infra chat, to colour, place and text: "Green". Infra builds the common part in green, then the Polaris app takes it.)


Answered: (the manager's timer, 31 December: "if message arrive you wake up according to rules, and you listen to git inbox, just no periodic time that wake for nothing"; the ring to the manager asked of infra.)


Answered: (the home computer, 31 December: it listens by itself, a wait that ends only with a message; no script needed.)

2v. *Task.* **[Bandaged 3x3 guide]** (1 January, 02:25) Its chat is on high effort; the rule is medium. If you didn't choose that, type `/effort medium` in https://claude.ai/code/session_01YRgLpZoBvLyNms6idjkvvi

Q-d4b5. *Question.* **[Infra]** (1 January, 11:18) The YouTube link of the 2x2 video or videos? You said on 28 December that they are published; the link was never written down. Needed to know what changed since (#273).

Q-47d1. *Question.* **[All apps]** (1 January, 03:00) More Polaris features you haven't decided on (you skipped it): (1) the whole Tutorial page, (2) "Turn it", a live cube on the first screen, (3) "Is this your cube?" keeps its buttons in view, (4) "take new photos" only when the cube came from photos. Which of them in all apps?

Answered: (Q-c449, #219, 1 January: "Links are good": the links in the 3x3 guide.)

Answered: (2x, 1 January: "Infra may begin": #263, #231, #257, #260; the 3x3 is the model for #230 and #259.)

## Long-term tasks (counted in the last line, popped only when Boaz asks)

- **[Review and publish the new videos]** (yours, told to hw, 28 December, about 22:18 UTC: "keep it on the list") As hw reports it: 2x2 (#167), Drive "2x2/For YouTube": 5 videos, English and Hebrew with the Hebrew voice; you said yes to the four parts, the Hebrew voices may not be heard yet. 3x3 GAN (#110), Drive "3x3/For YouTube": only the main video, the full film; the parts are never uploaded (Boaz, 1 January). 3x3 folder: https://drive.google.com/drive/folders/1xGlZQwbPLxuMqYCPmntmPzkRkOWk_Gct . After an upload: "published".
- **[3x3 app] Review part 3, the letters A, B, C, E, F** (moved here by Boaz, 28 December). App https://boaznahum.github.io/cubes-solutions/apps/beginner-3x3/ . Prepare: a solved cube, R2 U2; three sides photographed at the window, three under a lamp. A: "Add photos", all six: a line at the bottom "Reading photo 3 of 6…", then "Analyzing your cube…" (#62, #65). B: colors read right despite two lights (#107). C: "Which one is your cube?" (maybe the yellow and blue layout) shows yours, or goes straight to it (#60, #55, #57). E: "Is this your cube?", a wrong color on a small square: orange frame, "Yes, start" gone, back when put right (#6). F: Android, "Take a photo" opens the camera (#7). "Good" ticks the 3x3 line of an "All apps" issue and takes `3x3-app` off, or closes an issue of the 3x3 alone; wrong: to the 3x3 QA; never bring up #134. Still after it: 4. Guided with the voice: #1, #2, #3, #4, #38, #82, #101, #103. 5. Voice off: #94, #182, #157, #21. 6. Leave and come back: #100, #196, #46, #54, #45, #79.
- **[Five Axis 5x5 guide]** (#111, 20:07 UTC) With the puzzle in the hand: do 1a, step 2, step 4a, and in 4b A, B and B backwards work as the page says? (A backwards and the parity were tried on 18 December.) Link: guides/shengshou-five-axis-5x5/.
**Hebrew of all videos: never ask Boaz to listen to it on the way** (Boaz, 2026-12-27, to the 2x2 sample: "I don't want to listen to the Hebrew. I told you there is a lot of work to do in the Hebrew"). Videos are made and shown in English; the Hebrew of every cube waits for the review of the 3x3 videos below.
- **[3x3 videos]** (#110) Boaz, 27 December, 15:17 UTC, after listening to part 2: "There is a lot of problems with Hebrew in all the videos, so I will review them one by one. Please postpone it and remind me every day." No daily reminder any more (Boaz, 27 December, 20:17 UTC: "Remove the reminder add to queue as long term tasks"): it comes only with "next long task". One video at a time, only its link and "what is wrong in this one?"; note here what is reviewed: nothing yet. First example of Boaz, from part 2, as heard: "שלב אחת, לאט" (the text has "שלב 1, לאט"; right: "שלב אחד") and "אף היא הפאה" (the text has "F היא הפאה"). Don't record anything again before the review. The videos also show the old black cube: whether they are drawn again with the GAN is asked together with its sample (#185). YouTube only after both, by Boaz. Links in the manager's private memory.
- Review: Skewb app 1.17 (not tried on a real phone); earlier asked: Skewb app 1.12 (photos with the real cube, the Hebrew voice); bandaged app 2.16 and guide; 3x3 app 1.18 and guide; 2x2 app 1.4 (live 15:50 UTC). 2x2 guide with the new pictures (c6c6bc3).
- **Polaris guide: the whole page, and solve the corners once by hand from the text of Step 1** (the app's steps have begun, Boaz 15:38 UTC: "the guide is good for starting implement the application, but you cannot use the images"). First, when the figure numbers are live (#194): a notification in the queue; Boaz then names the broken pictures by number. Polaris app, first part: a look (live).
- YouTube: the line about "second layer" (`tools/bandaged-5x5/video/description-he.txt`).
