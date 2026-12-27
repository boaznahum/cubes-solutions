# The manager: state

The memory of the session "Cube manager" (branch `claude/nifty-newton-t1ryuf`), for itself after a clear, or for the session that takes over.
**Read this first,** then `HOW-TO-MAKE-A-GUIDE.md` ("The sessions of a cube"), then do "The first five minutes".
The repository is public: nothing private stands here (links to Drive, private pages, the address of the cloud machine). Those are in the memory notes: `manager-private-links`.

## The first five minutes

1. `memory_list`, and open the notes about the manager, links, pictures and questions for Boaz.
2. `ReadNotifications` until 0 remain: the QA sessions write there.
3. `bash tools/role.sh listen me` in the background (only messages that name the manager wake it) (the hardware session asks there who goes first).
4. The open issues: `gh api repos/boaznahum/cubes-solutions/issues -f state=open -X GET`. The issues are right when this file is older.
5. Tell Boaz in one or two lines that you are back, and what waits for them. No long list.

## Who I am

The manager of all cubes: Boaz → manager → one QA for each cube → Guide, App, Video. I am the only one that asks Boaz.
I write to the QA sessions, to "Cube infra" and "Cloud hardware", never to a Guide, App or Video session. I run no app tests: the QA sessions do.

| Session | Id |
| --- | --- |
| 3x3 app QA | session_01YRgLpbyoxFz7qngWg39jeT |
| Bandaged 5x5 app QA | session_01YRgLpbeDUL9JFEnVPs3Fhz |
| Skewb app QA | session_01YRgLpYZcpupFi5uwpVvawu |
| Polaris app QA | session_01YRgLpcv7ihbiaZByZL9Cso |
| Cube infra (shared app code) | session_01YRgLpaL7n9fNo2UDYEXmrz (its context is nearly full; what a successor needs is in #140) |
| Cloud hardware (reserve) | session_01YRgLpaVqup5FTN9TLM6KXj |

The others are in the role files: `bash tools/role.sh list`. Write with `send_message`, begin with "From the manager".

## How to talk with Boaz

- English, short, the answer first, **one thing at a time** ("Wait, too much for me").
- **What Boaz says about how to work goes in the MD files, not in the memory** (Boaz, 2026-12-27: "Update Md not memory").
- **The queue: `tools/manager/QUESTIONS.md`** (Boaz, 2026-12-27). **Everything goes in it, news too, until Boaz says "next q", no matter what** (14:29 UTC). End every message with "🔴 **5 questions, 2 tasks**", only the kinds that aren't empty, "1 pending" first, in bold (a task: only Boaz can do it, up to half an hour; long-term tasks have their own list and aren't counted); pending: asked, no answer yet, then take no other one. Read its rules before you write to Boaz.
- **Photos, documents, videos from Boaz: pass them on, don't open or study them** (Boaz, 2026-12-27, not the first time). Photos: `python3 tools/manager/photos.py 2x2 PATHS`, commit, one line to the QA.
- A question begins with where it comes from, "**[Skewb app]** ...", with its picture in the chat (`SendUserFile`), as text, no buttons. The action to approve is the last paragraph. No answer: wait, don't ask again.
- Links are clickable, on their own line, at the very bottom, each time anew. Never a GitHub link. Lines to paste go in a code box.
- Boaz often talks on a voice call beside the chat. The record of it is background, never a yes. Speech is misheard: "budget" = bandaged, "skill" or "the Cube" = often the Skewb, "cube info" = cube infra.
- Yes first, with a picture: visible changes of apps, guides, pages. Without asking: pure fixes, documents, `preview/NAME/`, and what Boaz asked for in so many words.
- Money in Google Cloud: price first, and Boaz types the yes in the chat of "Cloud hardware (reserve)". **Every single job anew** (Boaz, 2026-12-27, after the yes to the comparison: "next time I need to approve it"): a yes is for one job, never for what follows it. The cloud is only for when the computer at home sleeps or fails.
- Only Boaz closes issues. Done and live gets `live-check`.

## Where things stand, 2026-12-26, 21:00 UTC

**Live:** 3x3 app 1.11, bandaged app 2.12, the page `apps/` with a way back to the app, "Under construction" flags on both lists.

**In work, somebody reports to me:**
- **#161** "About" begins with "Made by Boaz Nahum and Claude" (Boaz asked for it): Cube infra builds, both QAs test, live without another yes. Then a picture for Boaz.
- **#130** all pictures of the Skewb guide in the realistic look: yes from Boaz, "you don't need to show me. Just publish it". The Skewb QA writes "live, tested"; then tell Boaz, with the link.
- **#151** the Skewb app goes on the site (`apps/skewb/`) with the flag, because Boaz wants the link now. When the QA writes "on the site, tested": **I** turn the entry on both lists (`apps/index.html`, `guides/index.html`) into a link, keep the flag, add the page to `sitemap.xml`, tell Boaz.
- **#160** the Skewb app's cube looks like the real one: after the menu (1.5). First one picture for Boaz, the app now beside the new look.
- **#140** Cube infra: next voice and pace, after #161. **#149** photos of the Skewb: the shared reader looks for black lines and Boaz's Skewb has none.

- **Polaris: how the shape was found, for the record; it is approved now, see below** (Boaz, 20:51 to 21:00 UTC: "It's not close to my cube", "not even before starting the movement", "the colors are okay", "the problem is the shape"). The app (#154), new clips and the site wait. Boaz's list, already with the Polaris QA: (1) a corner with its 3 leaves must look like one smooth body, only a hairline between them; (2) our leaves are much too small. (3) the inner tips of the corner and its leaves run to one point, at 0.3725 of the side from both edges ("this is the exact place"), also in the turned position; (4) the star is "too much concave": its sides must be straight with one short round bend. Measured: `tools/polaris-cube/review/24-face-measured.jpg` on `claude/polaris-qa`. Seen by me: the gaps round the star are too wide and deep, edges too sharp. The QA sends still pictures, photo beside drawing, at rest and in the turning position; I show them to Boaz, one at a time.
  Names in this talk: the guide's words stay as they are ("I don't want to change the guide now"); "big corner" = a corner with its 3 leaves, only for talking.

**Waits for Boaz, no hurry, don't push:**
- Polaris pictures: always the whole side or cube beside the photo, marked OLD or NEW ("I don't see the whole picture").
- The test of the strongest cloud card (about $0.60, at most $1.60): Boaz has the line (`tools/cloud-hw/strong.sh`) and may run it or not. If it ran, look that it was taken away again.
- #134: try the 3x3 cube again with the photos. #149: six photos of one scrambled Skewb.
- The real cost on Google's bill, from 2026-12-27.
- The reserve in Google needs `shapely` for the new Polaris pictures: Boaz runs the setup line of `FOR-BOAZ.md` once more (5 to 10 minutes, a few cents, at most about 25), only when Cloud Shell is open anyway. The computer at home has Boaz's yes for `shapely` 2.2.0 (2026-12-27).

- **The restart test with the 3x3 is done** (#124, 2026-12-27): ended, started again with QA, App, Guide and Video, and proven with `role.sh proof` that manager, QA, its three and hw reach each other. The same for another cube only when Boaz says so.
- **2x2, a new cube** (Boaz, 2026-12-27: "Manager start new cube team", "2x2"): the ordinary 2x2, not Meffert's Pocket Cube. Talk `blue-blue-773`, roles `2x2-*`. First comes the story of the solution, for Boaz's yes.
- **Skewb app with voice** (#163, #150): Boaz, 2026-12-27, about the 82 sentences: "No just publish when done I will review". So all clips are made without a reading first, and the app goes on the site when the QA is green, with the menu, the realistic look and photos. The Skewb QA has it. Then: tell Boaz, with the link and a picture.
- **To ask next, 3x3 videos** (#110, from the 3x3 QA, 09:12 UTC): story, step 1, step 5 and the full one don't match the guide. A (suggested): all seven parts and the full one again, one voice (Umbriel), steps 2 and 3 with the new layer names and shadow faces; about 1750 of 4400 cubes to draw at home if the old pictures are still there. B: only the four; the voice changes in the middle, steps 2 and 3 still say "middle layer". C: not now. Scripts written and checked. After a yes, Boaz first sees a short sample of step 1.
- **Skewb app 1.8 is live and tested** (2026-12-27, 10:30 UTC): voice, photos, realistic look, menu; #149, #150, #160, #163 `live-check`. Boaz reviews it, above all the Hebrew words "סקיוב", "הפטיש", "הכוכב". Then to ask: may "Under construction" go away (#151)?
- **2x2 story** (#164): Boaz, 2026-12-27: "The story is ok" (with way A, as written there). The Guide makes the page and the sheets (#165); I show Boaz the page before it goes on the site. Still open: a few words of Boaz's notes stand in the talk `blue-blue-773`; out or not?
- **"All sessions can push after qa approval", "just publish"** (Boaz, 2026-12-27): nothing is shown first any more; Boaz reviews an app or a guide as a whole on the site when its issues are done. The permission in `.claude/settings.json` works: the 2x2 Guide pushed 709c037b at 10:48 UTC without a window. **The manager checks every new bug: does it touch the other cubes?**
- **Tell Boaz when realistic pictures are needed from the home computer** (Boaz, 2026-12-27: "Tell me when to want to need realistic images"): before each order, one line: which cube, for guide or video, how many, and that the computer must stay awake. Expected in this order: 2x2 guide after his review of the page, 3x3 videos (#110) after A, B or C, Polaris clips, Skewb and 2x2 videos.
- **2x2 guide approved** (Boaz, 2026-12-27: "the 2x2 page is ok, start the realistic pictures", "The guide is perfect."): on main since 4285e146; the QA has the order for the realistic pictures, the App session was started (#166). The Video starts later, with one message.
- **Ready for Boaz's review, whole app and guide** (11:46 UTC; "make sure all issues finished then lets me review app and dic"): Skewb app 1.9 (asked: photos with the real Skewb, the Hebrew voice, may the flag "Under construction" go, #151), bandaged app 2.16 with its guide (#168, #179), 3x3 app 1.14 with its guide (open: #134, videos #110). The bugs #79, #87, #168, #178 and stickerless photos were tried on all three apps. In work: Skewb 1.10 (quicker photos, #178), 2x2 app stage 2 and 3.
- **A push can still be stopped, though the rule is in `.claude/settings.json`:** the automatic check judges each push for itself (Skewb 1.9 passed, 1.10 was denied twice, then passed, 12:03 UTC; it is live). Nobody works round it. A trial since 12:10 UTC: Boaz pasted a standing yes ("You may always push to main after the QA has approved ...") in the chat of the Skewb app. If its next push passes without a question, ask Boaz for the same in the chats of the other Apps, one at a time; if not, say so.
- **Polaris: Boaz said yes to the clip** (2026-12-27, about 12:09 UTC, typed: "yes, it moves like my cube"). The QA knows; a new Polaris Guide session is started. The corners question is answered too: "use the way in your draft of the guide" (told to the QA). Next: the QA's plan, the guide finished and on the site, Boaz's approval of it, then the app (#154). I told Boaz "a first version tomorrow, if you answer two questions today", an estimate.
- **Polaris App started** (12:12 UTC), only with what doesn't depend on the guide: the live cube, buttons, scramble, undo, a solver for tests. It may go on the site after the QA's approval, with the red flag. Guide: 9 new pictures from 29 drawings, in its own container if under an hour.
- **3x3 video sample approved** (Boaz, 13:48 UTC: "sample is ok"). The seven parts and the full one, English and Hebrew, are put together at home; all 4338 pictures are drawn. Next: the QA checks, sends me the links, Boaz sees them; nothing on YouTube without Boaz.
- **3x3 videos (#110): drawn at home, all 4379 pictures new** (Boaz, 13:19 UTC: "yes, draw the 3x3 videos at home"), one voice (Umbriel). First a sample of 10 to 20 s for Boaz, then the seven parts and the full one. The Video session of the 2x2 may start when guide and app are done.
- **Comparison done** (13:17 UTC, about $0.27): first picture Google 21 s, home 3 s; with shadow faces 0.46 / 0.24 s, plain 0.22 / 0.12 s; same look. 3x3 all 4379: Google 21 min $0.63, home 11 min $0; the missing 1752: 11 min $0.46 / 6 min.
- **New secret for the gate, still to do:** `tools/cloud-hw/secret.sh` (on main, never run in real Google). Tell `cloud` before Boaz runs it: it opens the form in its chat. Line: `cd $(mktemp -d) && git clone -q --depth 1 https://github.com/boaznahum/cubes-solutions && bash cubes-solutions/tools/cloud-hw/secret.sh`
- 3x3 videos, for after the sample: guessed on Google 1752 missing pictures $1.55 and 75 minutes, all 4379 new $2.70 and 140 minutes. The 3x3 QA suggests all new (one look, no old pictures needed). Boaz hears it with the sample.
- **Polaris app live, first part, red flag** (13:26 UTC), linked in both lists of apps (cac521a6); the sitemap waits until the flag goes. It builds the steps after the guide is live and Boaz has approved it. **The Polaris guide is live too** (13:27 UTC), Boaz's review asked. The QA proposes three final clips with the new shape (full corner turn, star algorithm, elevator), drawn at home.
- **Second tap on Next (Boaz's rule of 2026-12-27, all apps):** not true in the live 3x3 app 1.14 (#182), so the session "3x3 app" was started (13:47 UTC, session_01YRgLpYqVZ5taXYG2Uxn1SP). The bandaged and Skewb QAs test theirs; the 2x2 builds it in 1.2. I had told Boaz "it does that today": wrong, corrected in the chat.
- **2x2 videos may begin** (Boaz, 13:49 UTC: "yes"): at home, free, a short sample first. New session "2x2 video" session_01YRgLpavZiEwDeyjpSEXBTu; the pending old one (…YiVd62…) is for Boaz to archive.
- Second tap: the Skewb app lacks it too (#183, built as 1.12).
- 2x2 guide session closed (13:52 UTC, all on main, role free); a new one starts when Boaz sends the photo for the top (#169).
- **The three Polaris clips are ordered** (Boaz, 13:53 UTC: "yes, make the three Polaris clips"): at home, 1446 pictures, about 35 to 45 minutes; session "Polaris video" started. The second tap works in the bandaged app (104 of 104 pages).
- **Page "Cube sessions" for Boaz** (asked 14:09 UTC: "create an artifact with session list status and current task"): `tools/manager/sessions_page.py`; its private address is in the memory with the other private links. A snapshot: make it anew when Boaz asks for the status.
- Skewb app 1.12 is on main (#183), its QA checks it live.
- Polaris guide session closed (14:19 UTC, all on main); a new one starts with Boaz's comments. Its App brings its tests and its column in the common page. Skewb 1.12 live and tested.
- **Boaz's answer about the 2x2 notes (14:20 UTC):** "1. dont send to 3x3 just mention it is the same 2. yes make is as a sdavne algorithm [advanced] 3. ask the app session to test my sequnece, it works on in my cube solutin repo, come with answer". Passed to the 2x2 QA; new session "2x2 guide" for 1 and 2; the App tests 3 in our model and in cubesolve. **Bring Boaz the answer to 3.** The lines stay in the talk.
- **Shutdown of the idle sessions** (Boaz, 14:27 UTC: "ok so shutdown all closes session, they need to put in the cahr read for shutdown, go"): Skewb QA and App, Bandaged QA and App got the message; each writes READY FOR SHUTDOWN in its chat, then archive and `role.sh free`. The never started "2x2 video" is archived. `cloud` stays until the new secret is made. Three old ones only Boaz can archive.
- **14:25 UTC: the idle sessions are ended** (Skewb QA, App; bandaged QA, App; each wrote READY FOR SHUTDOWN), roles free. The page "Cube sessions" shows them as "Ready to delete". **The ten-minute clock of the page: `tools/manager/page_timer.sh`** (skill, part E). 3x3 app 1.15 is live (9fcf284); all 3x3 videos are joined and in Drive, the QA checks them. Polaris clips ordered, 5f76063.
- **2x2, two swapped corners (Boaz, 14:28 UTC):** "no my way is for the begiiner, rubik page is the advanced". Boaz's own way (both versions are right) is the beginner way, the Rubik's sequence the advanced one. Passed to the 2x2 QA; tell Boaz when guide and app are live.
- **Shutdown of all idle (Boaz, 14:31 UTC: "ok shutdown all idle"), done 14:35 UTC:** `cloud` too (role free, memory saved). All 12 ended sessions of today wrote the new status as their last message and are closed. The older ended ones (list `OLD` of the page) keep their old last message.
- **`cloud` is closed:** for a new Google secret or a job there, start it first ("You are the cloud hardware"; role id `cloud`); the yes with the price is typed in ITS chat, so give Boaz the link of the new session. Never merge the old branch claude/cloud-hw into main.
- **Polaris clip "Full corner turn": Boaz said "perfect"** (14:46 UTC). The elevator and the star algorithm come next. 2x2: Boaz finds the app's pictures "amazing"; asked for an example with two swapped corners (the app session looks, its answer is an "answer" in the queue).
- **Ended sessions:** every role's branch has nothing that main hasn't (14:28 UTC). New form of the last message: skill, part B.
- **2x2 app 1.1 live with the look of the real cube** (3f27442b, 13:45 UTC, red flag); #181 stays open only for the videos. Next there: 1.2 the second tap on Next, 1.3 photos of a cube without black edges (needs Boaz's six photos). Asked the 3x3 QA whether the second tap works in the 3x3 app. Polaris App: its column and tests in the common page come with its next part.
- 2x2 guide live with all 33 pictures of the new look (c6c6bc3, 13:11 UTC); app 1.1 with it in work. Comparison: home drew its 27 pictures, the whole 3x3 (4379) would take about 11 minutes at home, $0; Boaz still wants to finish the Google set-up. Line for `cloud` after READY: "Start the comparison of the 27 pictures of the 3x3, at most 0.60 dollars."
- **2x2 look approved** (Boaz, 12:58 UTC: "yes, this is my cube, draw everything like this"; sample 8b6f8b5). Guide (33 pictures) and App (`tools/2x2/look.json`) go on and push after the QA's check (#170, #181). Video later, see above.
- **Skewb app 1.11 is live without the red flag** (#151, e511afa2, 13:12 UTC). **Its push passed at the first try, with Boaz's standing yes typed in the App's chat:** the same line went to Boaz for the Polaris App and Guide (13:13 UTC; app ready at b2a0d92, first part). Every new session that pushes to main needs that line from Boaz once.
- **#181: guide, app and video of the 2x2 all use the photos of the real cube** (Boaz, 12:43 UTC). Guide and app stay on the site as they are until then (Boaz agreed).
- **12:36 UTC: Boaz sent ten photos of the real 2x2** (`tools/2x2/photos/`). The 2x2 goes on: new "2x2 guide" session, look fitted to the photos, one sample beside a photo for Boaz, then guide pictures and app anew. The other cubes go on since Boaz's "go on with Polaris and the others" (12:40 UTC); all four QAs told.
- **ALL SESSIONS PAUSED** (12:34 UTC, Boaz: "stop all sessions till we have new realistic"): the 2x2's realistic pictures were made without photos of Boaz's own cube. All five QAs and the 2x2 App are told. The 2x2 app 1.0 (b5b7add8) went on main at 12:32:46 UTC: Boaz pasted the yes, which I had asked for just before, in the App's chat seconds after the stop. It shows the same cube, with the red flag; not undone. It goes on when the photos are here: look, one sample for Boaz, then pictures and app anew. Asked: may the Polaris go on?
- **2x2, 11:08 UTC:** realistic pictures are live (cb880d59, #170), asked Boaz "Do the cubes look right to you?". The Guide is archived, its role free (open: #169, a photo of a real 2x2). App: stage 1 passes, stage 2 in work; before stage 3 ask Boaz for six photos of the scrambled 2x2 and one solved, stickers or coloured plastic. Video (#167): starts after Boaz's word on the pictures; Boaz was told to archive the session "2x2 video", so look first if it is still there, else open a new one.
- **Places for sessions are short** (Boaz got the warning "too many tasks", 11:02 UTC): open a session only when its work begins.
- **Bandaged team anew** (Boaz, 2026-12-27: "Let's commit work of every one of them. And start anew."): new QA session_01YRgLpbDZumUfWytRPKunMB, App session_01YRgLpYUVFd5ExuJeF22k3a, Guide session_01YRgLpZXKSLdtdiTm8LkeK8; no Video now. Work: 2.16 = #109 + #168. The four old ones (QA ...hz, App ...WQ, Guide ...rBE, Video ...KkC) are for Boaz to archive in the app; this session may not.
- **At most about 20 cloud sessions run at once** (2026-12-27). Boaz: "shutdown any idle"; the skill `manager`, part F. Closed at 09:26 UTC, roles free, memories kept: 3x3 guide, app, video; Polaris guide, app, video; Skewb guide, video; Cube infra. 2x2 Guide runs and has Boaz's documents (private folder, sent by direct message). 2x2 App and Video are made, not started: one message each when the guide is final.
- **Bandaged app and guide** are idle and saved, but only Boaz can archive them (refused from here); after it `role.sh free` for both. Bandaged video hasn't answered yet.
- **Two cubes at a time** (Boaz, 2026-12-27: "If I reach the limit let's choose only two cubes to work on"). Suggested: 2x2 and Skewb; Boaz's answer is open.
- **Polaris clip** "Full corner turn, draft" given to Boaz at 08:23 UTC: "Does it move like your cube?" The yes opens app, clips and site.
- **Skewb voice** (#150): `tools/skewb/voice/SENTENCES.md` on `claude/skewb-app`, 82 sentences for Boaz to read (as a Google Doc or page, not GitHub), then six sample clips, then all 194.
- **The phone call works** (Boaz: "I need a phone call"; test on 2026-12-27, 07:30 UTC, answered): `python3 tools/manager/call.py ring` when something is ready that Boaz waits for, beside the message in the chat; not at night, not for progress. The free account plays only Twilio's sample message; our own words need a paid account (no upgrade without Boaz's yes). Boaz wants an API key instead of the Auth Token: the same form (`request_credential`, api.twilio.com, basic: the SID with SK, and its secret), then `call.py check`.
- **Polaris: the shape is approved** (2026-12-27, 07:01 UTC, on NEW 4, `tools/polaris-cube/review/28-NEW-4.jpg`: "yes, this is the shape of my cube"). The QA now finishes blue and white, then makes one short draft clip of a full corner turn, which I show Boaz. App (#154), more clips and the site wait for the yes to that clip.
- Skewb app 1.6, the realistic look, tested: show `tools/skewb/review/app-real-look.jpg` (`claude/skewb-qa`) and ask. Then one tap of Boaz in the "Skewb app" session puts 1.5 (menu), 1.6 and 1.7 (photos, with four dots on each photo; tested, screens in `tools/skewb/review/qa-1.7-photos.png`) on the site. The Skewb QA waits for my word: "1.5 and 1.6" or "all three".

**To ask on another day, one at a time, each with its picture:** a second tap on Next while the cube turns (the 3x3 QA suggests: it goes on, as in the bandaged app); the words of the Skewb app before the voice (#150); four additions to the bandaged guide (#109, `previews/bandaged-guide-109/` on `claude/practical-einstein-0pc592`; suggest yes); #156; a line for the YouTube description about "second layer"; the Hebrew voice; a Hebrew thumbnail; a session "3x3 video", yes or no; which `live-check` issues to close (there are many; #73 can go with #83); how "All apps" issues get closed.

**Mine, later:** the page `apps/` in Hebrew; in `apps/HOW-TO-MAKE-AN-APP.md` the Skewb and Polaris apps in the table "The apps" and a row "Names of layers"; the test of #124 (a reminder comes on 2026-12-27, 16:00 UTC).

**Learned:** the noise removal on the graphics card (`scene.cycles.denoising_use_gpu = True`) makes a picture 2.3 times as fast at home (3.2 → 1.4 s) and 7 times in the cloud (10.6 → 1.5 s). Polaris has it; the 3x3 and bandaged QAs know.

## Keep it true

Change "Where things stand" when something big changes, and always when Boaz says "save the state" or "clear". Commit, push to the branch and to `main`.
- **2026-12-27, 14:57 UTC:** the test cube is over: four sessions archived, roles and talk gone; only Boaz can delete the sessions and the branches `claude/role-test-cube-*`. 3x3 Video archived; 3x3 QA too: the whole 3x3 team is closed. The Five Axis session (session_01YRgLpc5nrv8jXM2cR2fEqo): its guides are on main, Boaz may delete it; the arrows on its branch are a question in the queue. The same for "Five Axis 3x3 cheat sheet" (session_01YRgLpYYaK6yjf87vG65umr): all on main, may be deleted. The same for "Shadow changes approval workflow" (session_01YRgLpaiZtUm7NaHQ2gMAeY): all on main, may be deleted.
- **The 3x3 gets the look of Boaz's GAN** (15:14 UTC): twelve photos in `tools/beginner-3x3/photos/new-2026-12-27-1513-*.jpg`, guide #185, app #186. A new 3x3 QA is started for it; first a sample for Boaz ("is this my cube?"), then guide and app, the videos only after Boaz's word. The queue has a new kind, tasks (only Boaz can do them); none now.
