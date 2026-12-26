# The step 2 app: what it is and why it is built this way

Boaz's wish (2026-12-24): photograph the cube with only step 1 done, faces any way round; be guided through step 2, following the guide's recipe; pauses where the reader must act, and the reader can go on or stop at any time; a real voice and subtitles; no AI while it runs; it follows every change of step 2; **it must not try anything that is not in the document**, and the stress test uses the same solution.

## His answers (2026-12-24)

1. **Where it lives:** on the existing site. It is a plain web page, so GitHub Pages is enough; no server and no Fly.io. Once on `main`, anyone with the link can open it.
2. **What it shows of the search:** two ways. *Step by step* stops at every position of the recipe and says why each case doesn't fit. *Advanced* goes straight to the case that fits.
3. **Language:** English first, Hebrew later.
4. **Photos for testing:** the Drive folder "Photos of the cube" (8 HEIC, 2026-12-22) and `tools/bandaged-5x5/photos/`. They are not copied into git.

## The solution can't cheat

`src/engine.js` gets two things: the page's cases (outlines and moves, read from `guides/bandaged-5x5/index.html`) and where the 8 long tiles lie in each of the 16 holds. It has no cube, so it can't try a move or look ahead. Its loops are the recipe's: colour, side (`y`), `Dw`, source in front, its cases from the top, the first that fits. If nothing fits, it says so and stops.

There is no second copy of the rules: the app reads the page when it opens.

## The test that was there, and the new one

The old tester (`tools/bandaged-5x5/step2_robot.py`) did not cheat: it knows only the page. But it was a second copy of the recipe, and it judged only the end. With broken moves in one case, 492 of 500 cubes still finished, because other cases saved them. `test/stress.py` uses the app's `engine.js`, and a referee checks **every case**: no blocked turn, the orange tile in its slot, no tile down that should stay, yellow whole. `stress.py broken` spoils the page in six ways and fails if one is not caught.

## Photos

The black body of the cube is found first (a net of black lines), then the 25 squares, then the long tiles (no black line between two squares). The six centres tell the faces. All 4096 ways to turn the six photos are compared, and the one whose pieces all exist wins. A photo that isn't found: the reader puts four dots on its corners. A cube that can't be real is refused.

On 2026-12-24 Boaz's six real photos were read without a mistake: every piece exists.

## "I'm lost"

The photos are read once; after that the app counts on every turn being made. So one tap shows how the cube should look now (Boaz, 2026-12-24). The reader compares and goes back turn by turn until it is the same, then goes on from there. If nothing fits: new photos.

## His review of 2026-12-24

- A face is called a "face", not a "side": "The blue face is in front now."
- The voice comes first, then the turn it speaks of. Never both at once.
- "Start again": the first step again, with the same cube.
- Ready cubes to choose from, difficult ones too, so that one can watch a solution without photos. In the 34,000 cubes of the watcher's run no cube needed a blue and a grey case in one solve, and the mirror of case 11 never came up. `build/all_colours.mjs` went backwards from the grey ones and found cubes with all three colours; one is in the list.

Second review, the same day:

- Each case is introduced: "Look at case 2" while its outlines slowly fade in, about 2 seconds to find them on the cube, and only then the answer. The answer isn't on the screen before it is said.
- Pause holds everything where it is; "Go on" says the last sentence again and continues.

Third, the same day:

- A slow start: only the cube ("This is your cube", or "the cube you chose"), how it is held, then the orange outlines of the tiles that are down fade in and out again, one sentence on what comes, "Press Next to start". No case before that.
- Next is off while the page speaks or the cube turns, and lights up when the page waits for the reader. Who wants to skip presses Pause: then Next is on.
- The page always opens on the first screen; "Go on with your last cube" continues where the reader was.

On `main` with the recorded voice since 2026-12-24, on Boaz's word.

## Still to do

- A new sentence needs a new clip: `video-creation-hw-server` makes them from the lines of `voice/sentences.txt`. All clips are also in Google Drive, "Needed by the tools, keep".
- New photos of the real cube, in other light.
- More photo tests with the realistic drawn pictures (`tools/bandaged-5x5/video/real3d.py`).
- Hebrew, voice and subtitles (Boaz, 2026-12-24: "Start with the Hebrew voice and subtitles"). `src/he.js` has the Hebrew of every text, `src/words.js` gives a text in the reader's language. Still to do: use them in `app.js`, `draw.js`, `voice.js` and `index.html`, a button עברית / English, the page from right to left, `voice/he/` with its own list, the tests in Hebrew, the clips (Umbriel) from `video-creation-hw-server`. On the site for everyone since 2026-12-25 (his button: "Show it now"), as text; the clips are still to be made.

## After it went on the site (Boaz, 2026-12-24)

- The newest case must always be seen: the list has its own place between the cube and the buttons. The newest line is on top and pushes the older ones down (his idea: a FIFO, as far as there is place).
- Several tiles in front: the cases of the tile before stay under those of the new one. During the moves the line "Case N fits" stays.
- The guide's step 2 links to the app.
- Several tiles in front: say at the start how many, show them all, then take them one by one.
- Step by step says at the start that cases for tiles that aren't in front are skipped.
- Never the phone's own voice (2026-12-25): the first sentence waits for the list of the clips ("The voice is loading …"), and a sentence without its clip is only a subtitle.
- "Not in place yet", not "down": some of these tiles lie on yellow. At the start: how many at the top, how many at the bottom.
- While it is said why a case doesn't fit, the outline that is meant flashes. In the list "Case N" has the colour of the case.
- During the moves of a case the orange outline stays on the tile: it turns with it, and stays where the tile ends.
