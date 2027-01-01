# The click of a turning layer: how to build it

The design: [`DESIGN.md`](DESIGN.md). **Not before Boaz's yes there.** Shared code, built once by infra in `apps/shared/`; then a few lines in each app.

The sample: [`tools/designer/click-sounds/`](../../../tools/designer/click-sounds/). `sound.js` has the numbers of each sound (`KINDS`) and shows how it is calculated; `index.html` plays it beside a cube, `clips.cjs` makes the clips. They are samples: take the numbers and the way, write the module in the manner of `apps/shared/`.

## Infra, once

1. **`apps/shared/click.js`,** only with the sound that he chose. It makes an `AudioContext` with one loudness for all. Two sounds, because a turn can change its speed on the way (») or be broken off:
   - the **slide** begins with the turn and is as loud as the layer is fast (only if the chosen sound has one: `slide` above 0; D and most of its variants have none);
   - the **click** is played at the moment when the layer looks closed. Don't plan it at the start of the turn.
2. **When does it look closed?** All apps turn with `f * f * (3 - 2 * f)`, which is nearly still at its end. The click belongs at the first picture with `f >= .94` (`CLICK_AT`), not at `f === 1`: that is heard too late.
3. **Calculate once, then play:** about five variations of the click, kept as `AudioBuffer`, one after the other, each with a little other loudness. Not at every turn.
4. **The first tap:** the context is made, or `resume()` is called, inside a tap, at the place where the app calls `voice.unlock()`. Also at the next tap after the page was in the background.
5. **The switch** in the settings of #272, with its words in both languages, on by default. Off: nothing is calculated.
6. Everything in `try`: without sound the app runs as before.

## Each app

In `src/draw.js`, `play()`: the loop that asks `over()` for `f` and draws the layer.

1. Only the big cube of the guiding, not the small pictures (`small`) and not the list of moves.
2. Before the loop: the slide begins, unless the whole cube is turned (`x`, `y`, `z`; Polaris: `hold` and `cube`; Skewb: `whole(m)`).
3. In the loop, once: the click at `f >= .94`. `this.rate` is the speed of the app: at `PACE.fast` the quieter click.
4. Where `run !== this.run` ends the turn: the slide stops, no click.

The timing of a turn (`PACE`) stays as it is.

## How it is tested

Before a `yes` stands in the table:

- One click for each turn of a layer, none for the whole cube: count the calls in a test over a whole step, at Normal and at ».
- A turn that is broken off (Pause, Home) makes no click afterwards.
- Switch off: no call at all; after a reload it is still off. A new reader has it on.
- With the voice: every sentence is said to its end.
- Without `AudioContext`: a whole step runs, no error.
- **By hand, on a real iPhone and an Android phone:** the click comes as the layer closes, also with wireless headphones as well as they allow; the phone on silent; after a phone call. None of this has been tried yet.

## About, size, who

- **Credit in "About":** none, the sound is calculated. Should it become a recording from a library: `HOW-TO-MAKE-AN-APP.md`, "Credit in About".
- **Size:** about 4 KB of code for the sample with all the sounds.
- **Who:** infra the shared part; the App session of each cube its lines; the QA tests. The issue: the manager opens it after Boaz's yes.
- **Videos:** later, as a question of its own. `clips.cjs` shows how the sound is laid on the turns of a film.

## Still open

- Which sound (Q-cbe1): D or one of its variants.
- On an iPhone on silent the clicks may be heard while a sentence plays: to be tried.
