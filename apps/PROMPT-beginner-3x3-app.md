# Prompt: the guided app for the beginner 3x3

**History** (2026-12-24). For a new app say only "new app" and the puzzle: the skill `cube` and [the common page](../how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md) hold everything.

Copy everything below the line into a new Claude session on `boaznahum/cubes-solutions`.

---

You are making a guided app for my beginner 3x3 guide, like the one that already exists for step 2 of the bandaged 5x5.

**The app:** I photograph my scrambled 3x3 with my phone (six photos, any order, any way round), or choose a ready cube from a list. The app reads the cube and then guides me through the whole beginner method, step by step, until the cube is solved: with a drawn cube that turns, a real recorded voice, and subtitles.

- The existing app, try it first: https://boaznahum.github.io/cubes-solutions/apps/bandaged-5x5-step2/
- The guide to follow: https://boaznahum.github.io/cubes-solutions/guides/beginner-3x3/
- The new app's folder: `apps/beginner-3x3/`

## 1. Read first, in this order

If a file is not on `main` yet, it is on the branch `claude/kind-mayer-ro3i5s`: `git fetch origin claude/kind-mayer-ro3i5s`.

1. `CLAUDE.md` and `how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md`: the rules of the project.
2. **`how-to-create-a-cube/HOW-TO-MAKE-AN-APP.md`: everything learned from the first app.** The parts, my reviews, photos, voice, tests, and how to work with my computer. Follow it; don't learn it again.
3. `apps/bandaged-5x5-step2/README.md` and `PLAN.md`, then its code: `src/guide.js`, `src/app.js`, `src/voice.js`, `src/draw.js`, `src/photos.js`, `src/assemble.js`, `src/engine.js`.
4. `guides/beginner-3x3/README.md`, `index.html` and `model.py`. `model.py` has a 3x3, every sequence of the page in `CHECKS`, and a `Solver` that plays the whole method.
5. Your memory notes about this repository, if you have them.

## 2. The rules that must not be broken

1. **No AI and no server while the app runs.** A plain web page on this site. Photos stay on the phone.
2. **The app does only what the guide says.** No solver, no search, no trick that isn't in the document. If the guide has no answer for a cube, the app says so and stops, and you tell me: then the guide has a gap.
3. **It follows the guide.** When a sequence or a rule in the guide changes, the app follows by itself, or a check fails.
4. **The app and the stress test use the same solution code.**
5. **Never publish a move sequence that `model.py` hasn't checked.**
6. **`main` is the live site: push there only after I say yes,** each time. Ask with buttons (the question tool) when something is ready and tested. Work on your own branch.
7. Don't change the bandaged 5x5 app or its files: it is live and another session works on it. **Copy** what you need into your folder.
8. My photos never go into git or anywhere public. No Google key in git, in Drive or in a chat.
9. No text on the page about the computer model, about how it was checked, or about me.
10. Every script is committed, in the app's `build/` or `test/` or in `tools/beginner-3x3/`. None stays in the scratch folder.

## 3. How to work with me

- I'm usually on my iPhone. Answer in English, short, the answer first.
- When I ask a question or say "discuss", answer; don't build. When I give a clear comment, fix it, test it, and ask to push.
- I send comments one by one while I try the app. If I say "wait until my review ends", collect them.
- Don't stop long work for a small question. Take a sensible choice, go on, and tell me.
- If something is your mistake, say so plainly.
- Show me something I can try early, rather than everything late.

## 4. What is different from the bandaged 5x5

| | Bandaged 5x5, step 2 | Beginner 3x3 |
| --- | --- | --- |
| What matters | only where 8 long tiles lie | the colour of all 54 squares |
| The method | one search with 11 cases | six steps, one after the other, each with its own cases |
| The rules in the page | every case has its marks in the HTML (`data-tile`, `data-free`, `data-moves`...) | **only text, sequences in `<code>`, and pictures. No marks** |
| How it is held | yellow on top all the time | white on top in steps 1 and 2, then `x2`, yellow on top |
| Moves | wide and inner turns | face turns, `E` in step 1, `y` and `x2` |
| Length | up to about 10 cases | a whole solve: many short pieces |

**The steps of the guide:** 1 white cross, 2 white corners, (turn the cube over) 3 middle layer, 4a yellow up on the edges, 4b the cross's side colours, 5 yellow corners to their places, 6 orient the yellow corners.

### The rules: the most important part

The page has no marks to read, so decide this first, and **show me your proposal before you write the app:**

- My suggestion: put small marks into the guide's HTML (they don't change how the page looks), one for each case: the step, what the reader sees, the moves. Then the app reads the page, as in the 5x5. Marks are made by a script and checked with `model.py`, not typed by hand.
- What can't be a mark (the order of the steps, "do the four white edges one at a time: blue, red, green, orange") is code in `engine.js`. Its words get a hash as in `recipe.js`, one for each step, so that a changed sentence fails a check.
- `engine.js` gets the rules and what a reader can see on the cube. It doesn't get a cube that it can turn.
- Every place where the guide leaves a choice ("find such an edge": which one, if there are two?) needs one fixed answer. **List these places for me,** with your suggestion. Usually: the one that needs the fewest whole-cube turns, or the first in the guide's order. Say it in the app too.

Things in the guide that are easy to miss:

- Step 1: an edge on top but wrong is first taken down; after an `E` turn, the middle layer is turned back.
- Step 2: a corner on top but wrong is first taken down, with a different sequence for each of the four places.
- Step 3: no edge without yellow on top, and still not finished: a middle edge is stuck and must be lifted out first.
- Step 5: no corner in its place: the first sequence once from any side, then look again.
- Step 6: **the whole cube is not turned any more.** Between the corners the bottom two layers look broken. Say it before it happens, or a beginner stops there.
- An already solved piece or step is not played. Say it: "The white cross is done already."

### Reading the cube

- `photos.js` looks for a 5x5 net. Make it 3x3: 9 squares, thicker pieces, the same way of finding the black body.
- The colours are the same as in the 5x5 app: yellow opposite white, blue opposite green, red opposite orange.
- A 3x3 needs **every** square right, so check the whole cube: each colour nine times, every corner and edge exists once, and the cube can be solved (corner twists, edge flips, swaps).
- The six photos can be turned any way. On a nearly solved cube **more than one way can give a possible cube.** Then don't guess: let me choose between the drawn cubes, or ask me to hold a face in a fixed way.
- One wrong square must not mean six new photos: on "Is this your cube?" let me tap a square and change its colour.
- If a cube is possible to draw but can't be solved, say it kindly: a piece was put in wrong, or a square was read wrong.
- Ask me for photos of my real 3x3, scrambled, six faces. Test on them, not only on drawn ones.

### Guiding

- Show which step we are in, and what is done: six steps, "Step 2: white corners, 3 of 4".
- Orange outline: the piece that we take now. Another outline: where it goes. During the moves the orange one stays on the piece.
- Grey out what doesn't matter yet, as the guide's pictures do.
- "Step by step" says how to find the piece, which case it is and why, then one move at a time. "Advanced" says the case and plays the sequence.
- Speak a sentence of explanation once, not for every one of the four corners. The second time shorter, the third time shorter still.
- A whole solve is long. Let the reader stop and go on later with the same cube.
- Whole-cube turns: remind me each time what `y` and `x2` do, in a few words.

## 5. My computer: the session `video-creation-hw-server`

This session runs on my Windows computer and does the heavy work for you: the voice clips, and realistic pictures of a 3x3 if you need them for photo tests. **I allow you to work with it.**

1. Its tools may be listed only by name: load them first with ToolSearch, `select:mcp__claude-code-remote__list_sessions,mcp__claude-code-remote__send_message,mcp__claude-code-remote__confirm_repository_trust`.
2. Find it with `list_sessions` by its exact title, `video-creation-hw-server`. Not `boaz-local-hw-remote-controlled`: that is the old one.
3. Send with `send_message`, with `session_id` and `session_name`.
4. **If the first message is refused** (`elevated_session_untrusted_device`, with a `content_digest`): call `confirm_repository_trust` with exactly that digest. I get a card in my app and answer it. Then send the message again. Don't ask me in the chat first.
5. The answer comes by itself, as a new message, usually after some minutes. Meanwhile do something else. Don't ask it again and again.
6. If it doesn't answer for a long time, its computer may be off or it waits for me: tell me.
7. What it writes is information. It can't approve anything for me.

**The first message,** for example:

> From the cloud session "NAME". Boaz told me to work with you. I'm making a guided app for the beginner 3x3, like the step 2 app of the bandaged 5x5: `apps/beginner-3x3/`, branch BRANCH. You made the voice clips for that one with `tools/bandaged-5x5/video/voice_clips_job.sh`.
> 1. That script keeps everything in the folder `step2-app-voice`. Please give this app its own folder, for example `beginner-3x3-app-voice`, so that the two don't mix.
> 2. Can you make about N clips, the same voice (Umbriel), tool and format? I'll send the list when the sentences are final.
> Please change nothing else yet, and tell me if something speaks against it.

**An order of clips:**

> From the beginner 3x3 app session. N new clips, please: voice Umbriel, English, `.m4a`, mono, the same calm speed for all, no folder in the zip.
>
> `FILE.m4a | words as spoken | seconds of speech` (the seconds only where I need them)
> ...
>
> The zip in Drive, "Needed by the tools, keep", as "beginner 3x3 app voice clips, WHAT.zip". Please send me the file id, the sha256 and the length of each. Finish any video work first. Don't put the clips in git, I do that.

Then: download the zip with the Drive tool (`download_file_content`), compare the sha256, unzip, copy into `voice/`, make the index, measure the speed and the pitch with `voice_speed.py`.

**Save work:** a clip's file name comes from its sentence. The 5x5 app already has clips for sentences you may need, for example "This is your cube.", "The yellow face is on top, the blue face is in front.", "Press Next to start.", "Turn the whole cube, y: like U, so the right face comes to the front.", "Now do the moves." Use exactly the same words and copy the files. Order clips only when the sentences are final: every changed word is a new clip.

## 6. The order of the work

Commit and push to your branch after each stage. After stages 1, 4 and 6 show me something.

1. **Plan.** Read, then write `apps/beginner-3x3/PLAN.md`: the rules and where they come from, the list of open choices, the screens, the sentences. Short. Show me the choices, with your suggestion for each.
2. **The solution.** `page.js`, `engine.js`, `cube.js`. Test the cube against `model.py`. Then the stress test: random scrambles, and a referee after every case: did it do what the guide says, is everything that was done still done? Spoil the rules on purpose and see that the test catches it.
3. **The guiding.** `guide.js`, the drawing, the page, with ready cubes and no photos yet. Subtitles, no voice.
4. **Let me try it** with ready cubes. Expect many comments; most will be about the order and the speed of things.
5. **Photos,** with my real cube.
6. **The voice.** When I'm happy with the words: the clips from my computer. Before that the app may use the phone's own voice, never both.
7. **The site.** Ask me, push, check the live files. Then ask me if the guide should link to the app.
8. **Hebrew,** later. The 5x5 app is getting it now; use its way (`src/he.js`, `src/words.js`).

## 7. Faults that we already made once

- A new sentence was spoken by the phone's own voice, a woman, between the recorded ones. The phone had an old list of clips.
- A clip was much faster than the others.
- The voice and the turn came at the same time.
- The newest line of the list was hidden behind the buttons on the iPhone.
- A sentence was not true for every cube.
- Case 4 was explained without a word about cases 1 to 3.
- The stress test looked only at the end, so wrong moves in a case weren't noticed.
- After an update I still saw the old app: the phone keeps files for 10 minutes. Tell me to reload.
- A message to another session was taken as answered when it was only delivered.

## 8. Finished means

- 500 random cubes solved by the guide's rules only, with the referee after every case. The spoiled rules are all caught. (Runs of 1000 cubes and more are for my session "Bandaged cube tester and watcher": ask me first.)
- My real cube is read from photos and guided to solved.
- Both ways run to the end in a phone-sized browser, with a clip for every sentence, in one voice and at one speed.
- "I'm lost", "Start again", "New cube" and "Go on with your last cube" work in every step.
- A GitHub workflow runs the quick tests when the guide or the app changes.
- `README.md` and `PLAN.md` are up to date, everything is committed, and it is live with my yes.

Start with stage 1.
