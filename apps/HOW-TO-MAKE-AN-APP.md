# How to make a guided app for a puzzle

Learned from the first one, [`bandaged-5x5-step2`](bandaged-5x5-step2/) (2026-12-24). An app photographs the puzzle, or takes a ready one from a list, and guides the reader through a guide's method with a drawn cube, a real voice and subtitles. To start one for the beginner 3x3: [`PROMPT-beginner-3x3-app.md`](PROMPT-beginner-3x3-app.md).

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

## 6. The clips come from Boaz's computer

The Claude session **`video-creation-hw-server`** runs on his Windows computer and does the heavy work: voice clips and Blender pictures. It has the Google key; the key is never in git, in Drive or in a chat.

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

- Work on the session's branch. When a visible change is ready and tested, ask Boaz with buttons: "Push" or "Not yet". Then push to `main`, and compare the live files with the repository.
- GitHub Pages lets a phone keep files for 10 minutes. Tell him to reload after that, and never let new code meet an old list (section 5).
- **After a push a reload can mix old and new files,** and then the app stops before it shows anything, so the cube looks forgotten. From the start: the loader at the end of `index.html` asks for the newest of each file before it starts the app, and the address carries the cube and the step after `#`, so a reload goes on there. Copy `test/update.cjs`; its new version must rename something that the old `app.js` uses, or the test shows nothing.
- If the branch also holds something he hasn't approved, take only the approved commit to `main` (`git worktree`, `git cherry-pick`).
- His comments come one by one. A clear one: fix it, test it, ask to push. "Discuss, don't fix" means only talk. A question gets a short answer first.
- Keep the plan with his answers and reviews in the app's `PLAN.md`, and how to change it in its `README.md`.

## 9. Hebrew

In work in `bandaged-5x5-step2` since 2026-12-24 (`src/he.js`, `src/words.js`), not on the page yet. The idea: the code keeps its English sentences, and one table turns each into Hebrew when it is shown or spoken, so rules and tests don't change. The page goes from right to left, but moves stay left to right (`Dw'` must not become `'Dw`). The reader is addressed in the plural, because the voice says שלך in the wrong form. Words as in the videos: slot = משבצת, tile = אריח, case = מקרה, face = פאה.
