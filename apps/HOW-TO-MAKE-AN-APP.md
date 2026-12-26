# The common page for all guided apps

**For every app: the ones we have and every new one.** Which sessions an app has, every feature, how to build and test it, and what Boaz's issues taught. An app photographs the puzzle, or takes a ready one from a list, and guides the reader through a guide's method with a drawn cube, a recorded voice and subtitles.

Boaz, 2026-12-25: one common page "with all features", instructions, "issues history", so that "when I start a new app" there is nothing to say. "Every app should have app application and qa app, app talk to hw server."

**A new app:** Boaz writes only "new app" and the puzzle, for example "new app: skewb". The skill `new-app` does the rest from this page. It also reads **all issues with the label `all-apps`,** the closed ones too (Boaz: "when I say new app, you look on the list, and also you look on the Git issues"): what they say goes into the new app.

- **A new rule or feature from Boaz, for any app, goes on this page at once,** with the issue's number: it holds for all apps. What is true for one app only is in its `README.md` (how it works now) and `PLAN.md` (why).
- How issues, labels and pushes work: [`HOW-TO-MAKE-A-GUIDE.md`](../HOW-TO-MAKE-A-GUIDE.md), section 1. The status of an issue is only on GitHub.
- `python3 tools/app-page-check.py` compares this page with GitHub and with the folders. Every QA runs it.

## The apps

| Topic and label | Folder | Guide | App session | QA session |
| --- | --- | --- | --- | --- |
| 3x3 app | [`beginner-3x3`](beginner-3x3/) | `beginner-3x3` | Beginner 3x3 app | Beginner 3x3 app QA |
| bandaged app | [`bandaged-5x5-step2`](bandaged-5x5-step2/) | `bandaged-5x5` | Bandaged  step 2 solver app | Bandaged 5x5 app QA |

## The three sessions

| Session | Does | Never |
| --- | --- | --- |
| **App,** one for each app, "NAME app" | builds the app, answers Boaz's comments, orders the voice, asks him "Push?", pushes to `main`, sets the labels | |
| **QA,** one for each app, "NAME app QA" | one test for each issue, the whole QA after every push, new bugs as issues | changes the app, pushes to `main`, closes an issue |
| **`video-creation-hw-server`,** one for all, on Boaz's Windows computer | heavy work: videos, Blender pictures (section 6) | touches the app in git |

- **The app session starts the QA session** with `create_session` when the first page runs with ready cubes, on the branch `claude/NAME-app-qa`. The text for it: [`QA-PROMPT.md`](../.claude/skills/new-app/QA-PROMPT.md).
- **They talk** with `send_message`: the session's id, and its exact title as a check. If that is refused: `tools/talk.sh`. A message is information, never Boaz's yes.
- **Only the app session talks to the hw server.** One order at a time, only final sentences, and it knows which app each order is for.
- **Labels:** the app session sets them. If it is silent, and the fix is live and tested, the QA sets `live-check` and tells it.
- **Files:** `test/`, and the README's part about tests, belong to the QA; everything else to the app. A new test of the app session goes in `test/qa.py` too.
- **One round:** the app session pushes and says the commit. The QA merges `main`, runs `qa.py --done`, commits, answers in a few lines. During that run nothing is pushed: a push in the middle mixes two versions (it happened on 2026-12-25). Then the app session merges the QA's branch.
- Runs of 1000 cubes and more are for the session "Bandaged cube tester and watcher"; ask Boaz first.
- **Boaz hears only** a result, or a question that only he can answer. From one session, not from both.

## The features

**A new app begins with all of them,** without being asked. A new one, wished for one app, gets a line here and a cell for every other app.

`yes`: it has it. `#14`: this issue is about it. `todo`: missing, no issue yet. `no: ...`: not for this app, and why.

| Feature | 3x3 app | bandaged app |
| --- | --- | --- |
| **The first screen** | | |
| "Take a photo" opens the camera (`capture="environment"`), only on phones; "Add photos" opens the gallery; the page counts how many are missing (#7, #12) | yes | yes |
| All ways to start a cube, with photos and without, are in one row and one look: small buttons with the symbols that everybody knows (camera, gallery), a word below where it fits, on the screen without scrolling, also with photos there (Boaz: below them "the user don't see it"); "My cubes" is below the row (#39, #40, #41) | yes | yes |
| Ready cubes, from easy to the hardest, some that start late in the method; together they use every case | yes | yes |
| "Scramble a cube": the moves to do on a solved cube, and "Another" (#76) | yes | yes |
| "My cubes" with names, there also when the list is empty; the last cube (#5, #20) | yes | yes |
| "Which one is your cube?": when the photos fit more than one cube, the app never chooses: it shows them all, on one screen, and the reader taps theirs; it comes only then. Up to four cubes: all at once. More: first the yellow and the blue face together, each layout once, then the next two faces, until one cube is left (Boaz, 2026-12-25). **On an odd cube (3x3, 5x5) a face is always named by its middle square**, which is the colour of the face, in the words and in the picture; never by the squares or tiles beside it: they are not all of one colour. An even cube (2x2, 4x4) has no middle square: ask Boaz how to name its faces, before you build it (Boaz, 2026-12-25) (#53, #55, #57, #58, #59, #60, #64) | yes | yes |
| "Save" on the page "Is this your cube?", in the row with "Back to the photos" and "Yes, start": it opens the field for the name, OK and Cancel lead back, and a saved cube shows ✅ on the button; it is in "My cubes" also when it is never started (#50, #51, #52) | yes | yes |
| A trash icon in the row of every cube in "My cubes", with a name or without: it deletes this one, after one question in the row (#42, #43, #44) | yes | yes |
| Another cube, also one from a link, never deletes one: "My cubes" keeps the last five without a name too; the same cube again is no second row. The newest one from photos stays also after five others (#46, #48) | yes | yes |
| Right in the first minutes after an update too: new looks (CSS) with a new page, always. In the 3x3 app they are inside the page; or the address of `app.css` changes with its content, and each drawn symbol has its size and `currentColor` in the page itself (#45, #47) | yes | yes |
| A link back to the guide, and a link to the app at the top of the guide, before the contents (#31) | yes | yes |
| Hebrew, from right to left; the button עברית / English on the first screen, and עב / EN beside the speaker while solving, on the screen without scrolling. Not behind a secret address: hidden is `blocked`, not live (#4, #17) | yes | #17 |
| **The photos** | | |
| Six photos, any order, any way round; a face that isn't found: four dots on its corners | yes | yes |
| "Is this your cube?" always; tap a wrong square and choose its colour (#16) | yes | yes |
| Stickers in wrong places: said plainly, the squares framed, "Yes, start" off, and no good cube blamed (#6, #15) | yes | yes |
| Before "Yes, start" the app solves the cube once, silently, with a sand clock and "Analyzing your cube…". Cubes that can't be solved are not offered; if the reader's own can't be, the page says so, and there is no "Yes, start". Also when there is no doubt about the photos (#65, #66, #67) | yes | yes |
| Squares that were hard to read have an orange frame, and the page asks to compare them | yes | yes |
| No wrong square without a word: count the colours, every piece must exist (#27) | yes | yes |
| A cube that can't be solved: say why, a flipped edge or a twisted corner (#77) | yes | yes |
| Photos in very uneven light (#19) | todo: not tried | yes |
| More than one cube fits the photos: the reader chooses between the drawn ones | yes | no: only one cube ever fitted, in 100 of 100 tries |
| **The guiding** | | |
| Two ways: every step explained, or straight to what to do ("Advanced"); changed at any time | yes | yes |
| Back, Pause, Next; Next is off while the app speaks or turns | yes | yes |
| Fast forward: while a sequence plays, ">>" in the place of Next plays the rest of it at three times the speed, without the voice, to the end of the sequence, not of the step (#33, #34, #35) | yes | yes |
| ">>" also while the app only talks, before the moves or without any: a tap skips the current talking only, and the moves after it are played as always (#72, #73, #74) | yes | yes |
| **">>" runs fast to the start of the next sub-step,** at any moment: it stops the talk and runs all that is left, setup, algorithm, undo and closing words. A sub-step is one thing to reach (one edge home); every page, sentence and turn belongs to one; the opening and the ending of a step are their own. Next and ">>" are two buttons, always there, each in its own place; ">>" is never grey. It replaces the two lines above (#82, #83, #84) | yes | yes |
| A button straight to the next step, in the bar at the bottom right beside Next: only a symbol, drawn, at least 40 px (Boaz: at the top "this is hidden"); then "Your cube must look like this now." (#29, #30) | yes | yes |
| A button back, the mirror of it at the other end of the same row, as in a music player: the first press goes to the start of the step, a second one within 2 seconds, or at the start already, to the previous step; no turns are played on the way. All buttons in one row (six, with ">>"), each at least 40 px; Back and Pause become symbols where there is no space (#38, #36, #37) | yes | yes |
| Advanced starts from what is done already; the beginner always at the same place | yes | yes |
| A step that is a smaller puzzle inside the big one begins with what is done and what is left, lit up on the cube one after the other; its titles name the smaller puzzle: "Step 5, 3x3: the second layer" (#80) | no: it is the 3x3 itself | yes |
| A part that is done twice, for two places, says which time it is ("part 1 of 2"), and a turn of the whole cube between them says what goes where (#86) | no: it has no such part | yes |
| How much of the step is done, "0 of 4 done" | yes | no: it says how many tiles are not in place yet |
| Grey: what doesn't matter yet | yes | yes |
| "I'm lost", "Start again", "New cube" at the top | yes | yes |
| The line at the top says which step it is, and is never cut on a phone (#28) | yes | yes |
| Orange outline on the piece that moves, from the first turn to the last; every piece that changes places has one (#3) | yes | yes |
| Cyan outline on the place; it stays during the moves and goes with the turns that carry it (#9, #75) | yes | yes |
| Purple arrows before the first turn of a sequence, of a set-up move and of a turn of the whole cube; gone when it begins (#2, #3, #14, #63) | yes | yes |
| A layer is named by its role first, then its colour: "the first layer, the white one", "the second layer", "the last layer, the yellow one"; not "top" or "bottom", which change when the cube is turned over (#1) | yes | no: yellow is always on top |
| One way to do one job; the beginner turns the whole cube rather than use moves on the back (#10, #11, #88, #89) | yes | no: the cases of its guide are different |
| Every step of the guide, from a full scramble to the solved cube (#22 to #26) | yes | yes |
| The cube never changes its size or place from step to step; each line of text keeps its height (#32) | yes | yes |
| A short text on the first screen that says the app is safe: free, nothing to install, no sign-up, the photos stay on the phone, everyone can read its code (a link). Only true sentences (#90, #91, #92) | yes | yes |
| A part that is solved like another cube says so first: the squares of that cube flash in cyan, and the words tell how its moves are written here ("R becomes Rw") (#93) | no: it is that cube | yes |
| **Voice off: the text rolls by itself,** like the credits of a film: a fixed place, the new sentence comes in at the bottom and pushes the older ones up; Next and ">>" work at any moment (#94, #95, #96) | #95 | #96 |
| **The pace is in one place,** no fixed numbers in the code: the time for a sentence and a letter, the pauses, the speed of a turn and of ">>". The app only says "say this and wait"; with voice that is the end of the clip, without it a time from there. The reader chooses slow, normal or fast when the voice is off (#94, #95, #96) | #95 | #96 |
| A cube drawn as in the realistic pictures, with floating hidden faces (#78) | yes | yes |
| **The voice** | | |
| A recorded voice for every sentence, never the phone's own; a sentence without a clip is only a subtitle | yes | yes |
| **Voice off: the text rolls from the bottom up,** the newest sentence dark, the older ones pale, always in the same place; the reader can scroll back; Next and ">>" work at any moment; slow, normal, fast for the reader (#94, #95, #96; how: section 5, "Without the voice") | yes | #96 |
| The speaker at the top right: off at once, the step goes on with the text; the choice holds for every cube and the next visit (#8, #13) | yes | yes |
| Off also while "The voice is loading …" (#21) | yes | yes |
| **Behind it** | | |
| A reload goes on with the same cube at the same step; an update never loses a cube or stops the page | yes | yes |
| Only the guide's rules, read from its page; a check fails when its words change | yes | yes |
| One QA command, and one test for each issue (#18) | yes | yes |

## 1. What Boaz wants from an app

- **No AI while it runs, and no server.** A plain web page on this site. Photos never leave the phone.
- **Only the document's rules.** The app must not try anything that isn't in the guide. If the guide has no answer, it says so and stops.
- **It follows the guide.** A changed case must reach the app by itself, or a check must fail until someone has looked.
- **The app and the stress test use the same solution code.** No second copy of the method.
- **Two ways:** "Step by step" explains the search and why a case doesn't fit; "Advanced" goes straight to what to do.
- **The cube looks realistic,** like the guide's realistic pictures, not drawn flat as in the first app (Boaz, 2026-12-24).
- **The reader sets the pace:** Next, Back, Pause, Start again, New cube, "I'm lost".
- **He reviews on his iPhone.** English first, then Hebrew.

## 2. The parts

One job for each file, no build step, no library: plain ES modules that the browser loads as they are.

| Part | Job | Another cube |
| --- | --- | --- |
| `page.js` | reads the rules from the guide's HTML when the app opens | new: every guide marks its cases in its own way |
| `recipe.js` | a hash of the guide's words that `engine.js` follows as code; the check fails when they change | same idea |
| `engine.js` | **the solution.** It gets the rules and what a reader can see. It never gets the cube, so it can't try a move or look ahead | new |
| `cube.js` | the cube on the screen: turns, names of the squares, whole-cube turns | the size changes |
| `photos.js` | one photo -> where the face is, its squares' colours | the grid changes |
| `assemble.js` | six faces, any order, any way round -> one cube, or a clear reason why not | the pieces change |
| `guide.js` | the solution -> steps. **Every sentence is in `SAY`** | new sentences, same shape |
| `draw.js` | the drawn cube, the floating hidden faces, outlines that fade, flash and turn with their layer | the size changes |
| `voice.js` | recorded clips, one after the other | the same |
| `app.js` | the page: screens, buttons, the order of things in a step | much the same |
| `bank.js`, `cubes.json`, `build/bank.py` | the ready cubes | new cubes |

A step in `guide.js` is data, not code: `{cube, turn, acts, tries, lines, marks, wait}`. `acts` are played in order: a sentence, or a move with its sentence. Tests read the same data.

## 3. What makes it good to use (Boaz's reviews)

Every line here was a comment of his. Start with them instead of learning them again.

- **The voice first, then the turn.** Never both at once.
- **Slowly.** At the start only the cube, then how to hold it, then what is not done yet, then "Press Next to start".
- **Introduce, wait, answer.** "Look at case 2" while its outlines fade in (2 seconds), 2 seconds to find them, then the answer. The answer isn't on the screen before it is said.
- **Next is off while the app speaks or turns,** and lights up when the app waits for the reader. Pause turns Next on, and "Go on" says the last sentence again.
- **Say why.** When a case doesn't fit, say the reason and flash the outline that is meant (three times at least).
- **Say what you skip.** A beginner didn't understand why cases 1 to 3 were never named.
- **More than one candidate:** say how many first, show them all, then take them one by one.
- **The moving piece keeps its outline** during the moves, turns with it, and still has it at the end.
- **The words must be true for every cube.** "8 tiles are down" was wrong, because some lay on top: "not in place yet", then how many at the top and at the bottom.
- **A "face", not a "side".** Use the guide's words, always the same word for the same thing.
- **Everything on one screen.** The cube, the list and the buttons fit without scrolling, also in a small Safari window (`svh`, not `vh`). The newest line of the list is on top and pushes the older ones down; they stay to scroll to and to tap.
- **A case's name has the case's colour** in the list.
- **"I'm lost":** the app can't see the real cube, so it shows how the cube should look, one turn back at a time, until it matches.
- **Opened again:** always the first screen, with "Go on with your last cube". A reload: the same cube at the same step, waiting for Next.
- **The cube keeps its size and place** from step to step.
- **One turn on a screen the first time, its reason first.** A sentence of explanation once; the second time shorter.
- **Ready cubes, from easy to the hardest,** so that one can watch without a cube. Together they use every case.

## 4. Photos

1. The face is found by its black body: a net of dark lines with a bright square in every hole. Then its four corners, then every square's colour.
2. The centres tell which face it is. The reader may take the six photos in any order and any way round, so all 4096 ways to turn them are compared: the right one is where every piece exists.
3. Colours are judged against the photo's own light (the six centres are known colours), not by fixed numbers. Red and orange, white and yellow are the hard pairs.
4. A photo that isn't found: the reader puts four dots on the corners. Then **"Is this your cube?"** with the drawn cube, always.
5. "Not possible" only when it is certain. If some squares were hard to read, say so and let the reader compare.
6. Test with his real photos, and with the same photos made warmer, colder, darker and brighter (`test/light.mjs`). His photos stay out of git.

## 5. The voice

- Every sentence is one of a limited number, so each is one sound file. `build/voice_list.mjs` lists them all; the file's name is the first 10 characters of the sentence's SHA-256, so **a changed word is a new file, and the same sentence in another app is the same file.**
- English and Hebrew: Umbriel (Google), a man. The moves are spoken as in the videos: `R'` "R prime", `Fw` "F W", `r` "small R".
- **Never two voices.** A sentence without its clip is only a subtitle. The phone's own voice (a woman) is never used, so there is no `speechSynthesis` in the code. She came in twice: for new sentences, because the phone still had an old list (so the list is always loaded with `cache: 'no-cache'`), and at the start, while the list was still loading (so the first sentence waits for it, and the page says "The voice is loading …"). `test/one_voice.cjs` tries a list that is late, never comes, or has holes.
- **One speed.** `build/voice_speed.py` finds clips that are too fast. Boaz heard one at once: 2.9 seconds where its neighbours took 4.1.
- A clip that fails is tried once more. Without a sound, a subtitle stays long enough to be read.
- A phone lets a page speak only after a tap: `voice.unlock()` in the first tap, and one `Audio` object for everything.
- Nobody can listen to a clip in the cloud. Measure length and pitch there, and let Boaz listen.

### Without the voice (#94, #95)

- **One door for waiting:** the guiding only says "say this and wait" (`voice.say`). With the voice that is the clip's end; without the voice, or without a clip, a time from `src/pace.js`. Turned off or on in the middle: it goes on from the sentence that is there.
- **All times stand in `src/pace.js`, nowhere else.** One number changed there is changed for every reader. The names are the same in all apps:

| Name | What | 3x3 app |
| --- | --- | --- |
| `sentence`, `letter`, `shortest`, `longest` | a sentence waits `sentence` + `letter` for each letter, never less or more than the two limits | 900, 45, 1000, 7000 |
| `beforeMoves` | the pause before the moves, to find the outlined pieces | 1500 |
| `nextPage` | the pause before a page that comes by itself | 500 |
| `turn`, `halfTurn`, `afterTurn` | a quarter turn, a half turn, the rest after it | 850, 1300, 260 |
| `firstWords`, `outline`, `arrow` | when the outlines begin, how long they and an arrow take to come | 450, 1200, 600 |
| `fast` | ">>": so many times as fast | 3 |
| `roll`, `letGo`, `oldLines` | a new sentence pushes up; the wait after the reader let go of the text; how many old sentences are kept | 400, 1500, 40 |
| `reader` | the reader's choice: `slow`, `normal`, `fast`, so many times as fast, for text, pauses and turns together | 0.6, 1, 1.7 |

- On the page: `#rolled` holds the older sentences (`.old`) and `#subtitle`, the newest alone. `#pace` has three buttons, `data-pace`, seen only without the voice, in the free corner beside the cube, so that nothing moves. Kept as `<app>-pace`.

## 6. The clips are made in the cloud session

**All voices can be made here** (Boaz, 2026-12-26): make them yourself. The environment "cubes-solutions" has the Google key as a network secret (`get_environment` shows the host `texttospeech.googleapis.com`); it is added to the request on its way out, and nobody sees it. English: `python3 tools/bandaged-5x5/video/voice_clips.py LIST.txt OUTDIR`; Hebrew: `build/voice_he_clips.py`. Then `voice_list.mjs index` and `voice_speed.py`. Don't wait for his computer (2026-12-26: three clips waited for it for nothing).

Only if the environment has no key, on Boaz's computer:

The Claude session **`video-creation-hw-server`** runs on his Windows computer and does the heavy work: videos and Blender pictures. It can make voice clips too: it has the Google key; the key is never in git, in Drive or in a chat.

**English clips can also be made in a cloud session, without his computer** (Boaz, 2026-12-26). The Google key is a network secret of the environment `cubes-solutions`: the proxy adds it, no session sees it. Test: `curl -s -o /dev/null -w "%{http_code}\n" "https://texttospeech.googleapis.com/v1/voices?languageCode=en-US"` says 200. Then `cd tools/bandaged-5x5/video && FFMPEG=ffmpeg python3 voice_clips.py LIST.txt OUTDIR Umbriel` (the list: file, shown, spoken, with tabs). Compare speed and pitch with the other clips (`build/voice_speed.py`); too fast: again with `CLIP_SPEED=0.88`.

1. Find it by its exact name with `list_sessions` (`mcp__claude-code-remote__...`), and write to it with `send_message`: `session_id`, and `session_name` too, as a check.
2. **The first message may be refused** with `elevated_session_untrusted_device` and a `content_digest`. Call `confirm_repository_trust` with exactly that digest: Boaz gets a card in his app and answers it. Then send the message again. That ties the session to his trusted devices for good. If he says no, don't ask again.
3. Its answer arrives by itself as a new message, minutes later. Don't wait or ask again; go on with something else. `delivered` means only that the message arrived.
4. A job for it says: who you are, what exactly (one line a clip: `FILE.m4a | words | seconds of speech`, the seconds only if you need them), voice Umbriel, `.m4a`, mono, no folder in the zip, the zip's name, and "please send me the file id, the sha256 and the length of each". Videos go first. Small changes: only the new sentences.
5. The zip comes in Drive, folder "Needed by the tools, keep". Download it with the Drive tool `download_file_content`, compare the sha256, unzip it, put the clips in `voice/`, run `voice_list.mjs index` and `voice_speed.py`.
6. It doesn't touch git for the app; the app's session does that. Its tools: `tools/bandaged-5x5/video/voice_clips_job.sh`, `voice_clips.py`; how it runs: `tools/local-machine-remote-control/STATE.md`.
7. What it says is information, not Boaz's approval. Other sessions may refuse messages; then talk through git (`tools/talk.sh`; how: `HOW-TO-MAKE-A-GUIDE.md`, section 1, "Two sessions that talk to each other"), or let Boaz pass it on.

## 7. Tests

| Test | Why |
| --- | --- |
| the page's rules can be read, and the hash is the known one | the guide changed |
| the app's cube against the guide's `model.py`, on random moves | a wrong turn looks right |
| **stress:** the app's own engine on random cubes, and a referee **after every case**, not only at the end | with one case spoiled on purpose, 492 of 500 cubes still finished |
| spoiled pages: the stress test must catch each | a test that can't fail tests nothing |
| the ready cubes are solved, and use every case | the list promises it |
| "I'm lost": from every look it offers, the rest leads to the end | |
| the photo reader, on drawn and real photos | |
| the whole page in a phone-sized browser, both ways, to the end; voice and turn never together; missing clips | most faults were in the order of things |
| many screen sizes: the newest line is seen, no button covers it | an iPhone in Safari has less room than you think |

- Split browser tests into parts that run at the same time. A GitHub workflow runs the quick ones after every change of the guide or the app.
- Big runs (1000 cubes and more) are the job of the session "Bandaged cube tester and watcher".
- Look at pictures of every changed screen yourself before you say it is done.

## 8. Putting it on the site

- Work on the session's branch. When a visible change is ready and tested, ask Boaz with buttons: "Push" or "Not yet". A fix needs no question (Boaz, 2026-12-25). Then push to `main`, and compare the live files with the repository.
- GitHub Pages lets a phone keep files for 10 minutes. Tell him to reload after that, and never let new code meet an old list (section 5).
- **After a push a reload can mix old and new files,** and then the app stops before it shows anything, so the cube looks forgotten. From the start: the loader at the end of `index.html` asks for the newest of each file before it starts the app, and the address carries the cube and the step after `#`, so a reload goes on there. Copy `test/update.cjs`; its new version must rename something that the old `app.js` uses, or the test shows nothing.
- If the branch also holds something he hasn't approved, take only the approved commit to `main` (`git worktree`, `git cherry-pick`).
- His comments come one by one. A clear one: fix it, test it, ask to push. "Discuss, don't fix" means only talk. A question gets a short answer first.
- Keep the plan with his answers and reviews in the app's `PLAN.md`, and how to change it in its `README.md`.

## 9. Hebrew

Both apps have it (`src/he.js`, `src/words.js`); the 3x3 app has the voice too. Its README, "Hebrew", says how to write a sentence. The code keeps its English sentences, and one table turns each into Hebrew when it is shown or spoken, so the rules and tests don't change. The page goes from right to left, but moves stay left to right (`Dw'` must not become `'Dw`). The reader is addressed in the plural, because the voice says שלך in the wrong form. Words as in the videos: slot = משבצת, tile = אריח, case = מקרה, face = פאה.

## 10. The issues, and what each one taught

Every issue of every app is named on this page; the check says which one is missing. The whole text and the status are on [GitHub](https://github.com/boaznahum/cubes-solutions/issues?q=is%3Aissue). An issue that is one feature stands in the table above; here is what the next app must know.

| Issue | What it was | What to do from the start |
| --- | --- | --- |
| #1 | "The white layer", but it was at the bottom | We said the place ("the top layer, the white one"); Boaz meant the role: "the first layer, the white one". The names of the layers are in one place in the code. A sentence must be true for every cube and every start |
| #2, #3, #14 | The reader didn't see what a turn is for | Arrows only before the first turn. An arrow ends where the sentence says: the one for `y'` first pointed the wrong way, and only Boaz saw it. A test now compares each arrow with the turn. Its colour must not be one that the guide's cases use |
| #4 | "I lost the ability to switch language" | A phone that saw the button once must always have it, whatever address it opens |
| #5, #20 | An empty list was hidden | A button is always there and says why it is empty |
| #6, #15 | Two stickers swapped: a wrong cube, with "Yes, start" | Measure it before you believe it: swap 2, 4 and 6 stickers on good photos. Compare the nearest real cube with the cube as it was read. By chance moved stickers can look like a real cube with a flipped edge; then the page says that, and it is no bug |
| #7, #12 | On Android "Add photos" offers only the gallery | Two buttons |
| #8, #13 | The voice's switch was far below the cube | Everything the reader needs in the middle of a step is at the top or in the bar |
| #9 | The place's outline stayed behind | An outline belongs to a square: turn it with its layer |
| #10, #11 | Four sequences for one job | A beginner learns one; the others stay on the page for Advanced. The app reads its cases from the guide's page, so a change of the guide can change the app: the two sessions agree first |
| #88, #89 | Step 1 still had moves on the back, after step 2 had lost them | A rule for one step holds for the others too: look through all the steps for the same thing at once |
| #95 | Without the voice Next was grey for 20 seconds, and nothing said why | A button that can't be used must be able to be used, or the reader must see what is going on. No time in the code: a settings file |
| #16 | One wrong square meant six new photos | Tap and correct. A joined tile changes as one |
| #17 | Hebrew came last | All texts in one table from the start (section 9) |
| #18 | Each test was started by hand | `qa.py` from the first page on |
| #19 | Another strong light on each photo | Judge colours against each photo's own light. Not solved yet |
| #21, #27, #28 | Found by one session, or only on one app | The same bug may be in the other app too: look there, and tell its session |
| #22 to #26 | A big wish | One issue for the whole, one for each stage; each stage goes live alone |
| #27 | Edges and corners were checked, centre squares not | Check everything that the next step needs. Look again when a step is added: what didn't matter in step 2 leads to a wrong move in step 4 |
| #28 | Long names cut on a phone, just at the word that matters | The short name at the top, the whole one in the list |
| #29, #30 | From anywhere to the next step | The turns that were skipped are not done on the reader's cube: say it. A step with two parts: the button passes both. We put it at the top, small; Boaz: "this is hidden". What the reader taps while solving is in the bar |
| #31 | The link to the app was far down in the guide | At the top of the guide, with which steps the app does. New steps live: change those words |
| #36, again | ⏮ passed over a part, only when the cube began with another colour and the way was changed | Tests started from ready cubes that all begin with white. Try those that begin with another colour too (`test/ways.mjs` of the 3x3 app) |
| #45, #47 | Right after an update the buttons were gone: the new page came with the old style | The newest files are asked for, but GitHub itself may still send the old one. Test every push with old and new files mixed, light and dark |
| #46, #48 | Another cube took the place of the last one, without a word | What the reader has begun is never thrown away by starting something else |
| #61, #62 | After choosing photos the page looked stuck: "Reading photo 2 of 6" slid below the screen as the pictures came, and so did the error at the end | While the app works, something in view must say so, from the first moment to the last. Test what is inside the screen, not only what is on the page, with a slow phone and six real photos |
| #69, #70, #71 | "Back to the photos" led to six good photos and no way forward; and it jumped over "Which one is your cube?" | Every page has a way forward and a way back. "Back" goes one page back, never over a question; "Go on" on the photos goes forward again without analyzing, when nothing was changed |
| #79 | The first screen is seen at once, but its buttons work only when the app is loaded: on a slow connection a tap in the first 3 to 5 seconds is lost | Remember the tap: the lines for it stand in the `<head>` (at the end of the page they come too late), and the button blinks until then (`apps/beginner-3x3/index.html`). A test waits until the button works, not some seconds |
| #75, #81 | The outlines stayed during the moves, but some rows had none at all: the white cross, the side colours, a stuck edge that is lifted | Count for every row of every part: which piece moves, and where does it go? A test that looks only at rows that have an outline finds nothing missing. The same step in two apps: play one cube in both and compare every row (`like3.mjs` of the bandaged app) |
| #85 | A new sentence was too long for a phone 320 px wide, and the cube moved | Each new sentence through the test of the heights before it goes to the voice |
| #87 | The soft edge of the list lay over the buttons on a small screen: they looked disabled | Look at a picture of 320 x 568 with a long list; the bar lies above everything else |
| #64 | "Which one is your cube?" said "the blue face at the bottom" and meant the middle square, but the reader saw the tiles beside it, turned a quarter: he tapped a wrong cube, and a wrong cube can be solvable too | On an odd cube name the face by its middle square, and say so: "the blue middle square at the bottom". Never by the tiles beside it: in general they have many colours. Warn when a layer is turned against the middles. Test such a page with turned layers |
| #53, #55 | Right photos, but another cube: a face fits in more than one way round, and the app took the first | Real colours are not enough: count also what the puzzle can't have (here: a long tile without yellow). If more than one cube is still left, ask. Take only the different ways of a face, or doubles of one cube push the right one out. Test with a face photographed four ways round, also near the solved cube, and play real photos to the last step |
| #49, #54, #56 | In the middle of a step "Advanced" showed another cube: the two ways have different turns, and the page went back to the start of the piece | What is played stays; the other way goes on from the cube in the hand. Test the change of the way in the middle of every step, and compare the cube, not only the step. It must be the cube in the hand, not one from before the last turns (#56). In the 3x3 app (`src/way.js`): nothing turned yet for this piece: at once; else the piece is finished first, and a line says "Advanced starts after this piece" |
| #60 | "Which one is your cube?" was empty: a new second place of a function got the number in the list from `map` | Test each page that comes up only sometimes, with a cube that brings it up: a solved cube after R |
| #68 | "This green piece goes to the cyan place", but the orange outline stood where the piece would be after the turn | A test that reads the page like the reader: for each sentence, is the outlined piece the one that is named, at that moment? A test that is begun and complains must be read to the end before the feature goes live |

**What the QA learned:**

- **A test that can't fail tests nothing.** Each issue's test must say OPEN on the app of today and FIXED on a copy with a crude change (`test/crude_fixes.py`). Try a wrong fix too: the button of #30 that goes only to the next case, or into the middle of a step.
- **Test what the reader must understand,** not only that something is there. A test of #3 looked if the arrow was there, not where it points; Boaz found the wrong one and asked why the test didn't.
- **Look at pictures of every changed screen,** also on a small phone and in Hebrew. Before you report a bug, look at the screen: a test can be wrong too.
- **Some things only a real phone shows:** the camera, the sound. Say so, not "tested".
- **The sets of photos:** made-up ones and each real cube of his, with a `truth.json` read by eye, which also says if they can be one real cube at all. Good cubes too, so that none is blamed.
- **The other session is silent?** Look at it with `get_session`: once it only waited for a permission from Boaz.
- **Look at what the app does,** not at its code or its ids: find a button by its words. Then the same test fits another app.
- **Random numbers:** `s * 1103515245` is too big for JavaScript, and every start soon gives the same row of cubes. Use `Math.imul` (mulberry32).
- **Say where it was tested.** "On the site" only when the site's files were the ones of that commit; `qa.py` compares them.
- Four screens at least: iPhone 13, a small iPhone in Safari (375 x 547), the Claude app (393 x 480), on its side.
