# "Auto", the play mode, and the speed: the design for all apps (#211, #212)

Boaz's wish, 2026-12-28: a mode that plays the solution by itself to the end, or until the reader goes back to the regular mode; Pause works in it. **He said yes to this design on 2026-12-29.** It is the same in every app: change nothing here for one app without his word.

**The code:** live in the 3x3 app since version 1.30 (2026-12-29), tested, on `main`. The common part is one shared file, `apps/shared/auto.js`: import it, write no own code for it; only "Cube infra" changes it. The end of this page says how an app uses it.

## In short

- **One small group in the bottom corner of the cube's box** (left in English, right in Hebrew), 64 x 92 points, always there, with the voice and without it. On top the new switch **"Auto"**, in Hebrew **"אוטומטי"**; below it **one speed button**.
- The group covers nothing, and the cube stays as big as it was. Don't make it higher: on 320 x 568 and 667 x 331 there is room for these two and no more.
- On: the app goes on without Next, to the solved cube. Off: it is as before.
- All other buttons stay in their places.

## The speed (#212)

Boaz, 2026-12-29: "speed mode is only when voice is off I think it is a bug", and Auto "belongs near" it. Designed with a UX expert.

- **One button in place of three:** it shows the speed that is chosen, three bars and the word. Each tap is the next one: Slow, Normal, Fast, and Slow again. Hebrew: לאט, רגיל, מהר.
- **It works with the voice too.** One choice for both, kept for the next visit under the same name as before (`<app>-pace`).

| | Slow | Normal | Quick (#225) | Fast |
| --- | --- | --- | --- | --- |
| The voice (`spoken`) | 0.75 | 1 | 1.12 | 1.25 |
| Turns, pauses, arrows, the break of Auto, the time to read (`reader`) | 0.6 | 1 | 1.3 | 1.7 |

- **A fourth speed, between Normal and Fast** (#225; Boaz, 2026-12-30: "I want something between normal and fast, additional level", "start with the Polaris application"). The word "Quick", in Hebrew זריז, and its two numbers are a proposal, not his word. An app has it as soon as its `spoken` has `quick` and it gives `PACE` to `Speed` (step 3 below); until then it has three speeds and three bars.

- The voice changes less than the rest, or it isn't clear any more. Its pitch stays.
- **A tap in the middle of a sentence** changes it at once; the sentence isn't said again.
- Never grey, also not at the solved cube, because Repeat works there.
- For a screen reader: "Speed: Normal"; the group is called "Playing".
- **Tried and left out:** Auto on top of three speed buttons (covers the cube on small phones); a strip between the cube and the buttons (the cube gets 48 points smaller).

## The states of the screen

| State | What happens | When the page is over | The switch is tapped |
| --- | --- | --- | --- |
| Regular: talks and turns | as before | Regular: waits for Next | Auto: talks and turns; the page isn't begun again |
| Regular: waits for Next | as before | | Auto: the next page comes at once |
| Regular: paused | as before | | Auto: it goes on, as with "Go on" |
| Auto: talks and turns | the same as in Regular | Auto: short break | Regular: the page plays to its end, then it waits for Next |
| Auto: short break | nothing moves, then the next page comes by itself | | Regular: waits for Next, at once |
| Auto: paused | nothing moves, also in the break | | Regular: paused |
| The end: the solved cube | Auto is off | | the switch is grey |

## The buttons in each state

| Button | Regular: talks | Regular: waits | Regular: paused | Auto: talks | Auto: break | Auto: paused | The end |
| --- | --- | --- | --- | --- | --- | --- | --- |
| To the start of the step, Back | on | on | on | on | on | on | on |
| The middle button | Pause | Repeat | Go on | Pause | Pause | Go on | Repeat |
| Next | grey with the voice, on without it | on, filled, blinks | on, filled | on, an outline | on, an outline | on, an outline | grey |
| >> | on | on | on | on | on | on | grey |
| To the next step | on | on | on | on | on | on | grey |
| Auto | on | on | on | on | on | on | grey |

On the very first page "To the start of the step" and "Back" are grey, as before. Next never blinks in Auto.

## What each button does in Auto (it stays on)

- **Back, to the start of the step:** as before, then it plays on from there.
- **Pause:** holds everything, also the break. Then the button says "Go on".
- **Next:** shows the turns of this page that are left, without the talk, then the next page. In the break: the next page at once.
- **>>:** fast to the next part, then on at normal speed.
- **To the next step:** "Your cube must look like this now." stays for 3 seconds without talk, then it plays on.

## The break

- After a page that waits for Next without Auto: **1.5 seconds and one more for each turn of the page, at most 6.** So a reader with the cube in hand can nearly keep up.
- After a page that goes on by itself anyway: its short pause, as before (`nextPage`).
- **Slow, Normal, Fast changes the break too** (Boaz asked, 2026-12-29), like the reading time, the pauses and the turns, with the voice and without it.

## What ends Auto, and what doesn't

- **Ends it:** the switch, the solved cube, "I'm lost", "Start again", "Home", a reload. It is not kept for the next visit.
- **Only holds it:** Pause; the open menu (closed: it goes on by itself); a locked phone or another app in front (back again: it waits for "Go on"; without Auto too, #224, in `bar.js`).
- **Changes nothing:** the voice, the language, the way (Beginner, Advanced), Slow, Normal, Fast.
- **The screen of the phone stays on** while it plays, because nobody taps (`navigator.wakeLock`); not on Pause. Not tried on a real iPhone yet.

## How an app uses `auto.js`

The file makes the group with both buttons, their words and their looks, the length of the break, and keeps the screen on. **An app takes the whole file and changes nothing in it.**

1. `src/pace.js`: `autoBreak: 1500, autoTurn: 1000, autoLongest: 6000, autoLook: 3000, spoken: { slow: .75, normal: 1, fast: 1.25 }`. `index.html`: the group is `<div id="pace" data-own></div>` in `#cubebox`; the three old buttons and the looks of `#pace` go away (in the Polaris it stays at the top left, also in Hebrew: the hidden faces and the corner "straight on" have the two corners below; one line of CSS).
2. `src/app.js`: every app has the row of buttons from `apps/shared/bar.js` already. Give it `auto: { box: $('pace'), PACE }`, and take `const { auto } = bar;`. With that the switch, Pause, Next, the menu and "to the next step" do in Auto what the tables above say.
3. After it: `import { Speed } from '../../shared/auto.js'`, `const speed = new Speed({ box: $('pace'), PACE, turned: to => { keep the choice; quiet(); } })`. With `PACE` the button has the speeds of the app's `spoken`: `quick: 1.12` in it is the fourth one (#225).
4. At the end of a page (`go`): `await auto.rest(auto.after(turns), tempo, () => bar.gate, over)`. The page stays "busy" in the break, so Pause, the menu and >> work there as they do while it talks. At its beginning: `if (bar.looks(i))` the look at the cube, `PACE.autoLook`, without talk.
5. The speed: `tempo()` is `PACE.reader[pace]`, with the voice too; `quiet()` calls `speed.show(pace)` and `Speed.spoken(voice.audio, PACE.spoken[pace])`, and hides nothing any more.
6. `auto.end()` on the last page and where the guiding is stopped (`halt`).

The example is the 3x3's `src/app.js`.

## Tests

`apps/beginner-3x3/test/auto.cjs`: every state with its buttons, every button in Auto, the break at three speeds, the speed of the voice and of the turns, a change in the middle of a sentence, what ends and what holds it, a whole solution with one tap, small and sideways screens, Hebrew. **Every other app: `apps/shared/test/_auto.cjs APP`,** the same test for all; a new app gets one line in its table `APPS` and four lines in its `qa.py` (as the Skewb's).

The trial page that Boaz saw, with its pictures, is made by the tools in `tools/beginner-3x3/app_test/play_mode/`; `places.cjs` there tries the switch in all five apps.
