# "Auto", the play mode: the design for all apps (#211)

Boaz's wish, 2026-12-28: a mode that plays the solution by itself to the end, or until the reader goes back to the regular mode; Pause works in it. **He said yes to this design on 2026-12-29.** It is the same in every app: change nothing here for one app without his word.

**The code:** the 3x3 app builds it first, on the branch `claude/role-3x3-app`; it is not tested yet and not on `main`. The common part is one file with nothing of the 3x3 in it, `apps/beginner-3x3/src/auto.js`; "Cube infra" can move it to `apps/shared/`. Look there before you write your own. The end of this page says how an app uses it.

## In short

- One new switch, **"Auto"**, in Hebrew **"אוטומטי"**, in the bottom corner of the cube's box, across from Slow, Normal, Fast (right in English, left in Hebrew). 64 x 48 points. It covers nothing in any of the five apps, also not on 320 x 568 and 667 x 331.
- On: the app goes on without Next, to the solved cube. Off: it is as before.
- All other buttons stay in their places.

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
- **Slow, Normal, Fast changes the break too** (Boaz asked, 2026-12-29), like the reading time, the pauses and the turns. As before, that choice is there only while the voice is off; with the voice the break is as in "Normal".

## What ends Auto, and what doesn't

- **Ends it:** the switch, the solved cube, "I'm lost", "Start again", "New cube", a reload. It is not kept for the next visit.
- **Only holds it:** Pause; the open menu (closed: it goes on by itself); a locked phone or another app in front (back again: it waits for "Go on").
- **Changes nothing:** the voice, the language, the way (Beginner, Advanced), Slow, Normal, Fast.
- **The screen of the phone stays on** while it plays, because nobody taps (`navigator.wakeLock`); not on Pause. Not tried on a real iPhone yet.

## How an app uses `auto.js`

The file makes the switch, its words and its looks, the length of the break, and keeps the screen on.

1. `src/pace.js`: `autoBreak: 1500, autoTurn: 1000, autoLongest: 6000, autoLook: 3000`.
2. `src/app.js`: `const auto = new Auto({ box, PACE, turned, hold })`. `turned(on)` is the row "the switch is tapped" above; `hold()` is Pause, if something runs.
3. Where the app sets its buttons (`turnOf` in the 3x3): Next isn't grey and doesn't blink in Auto, it gets the class `unasked`; then `auto.show(end, runs)`.
4. At the end of a page (`go`): `await auto.rest(auto.after(turns), tempo, () => gate, over)`. The page stays "busy" in the break, so Pause, the menu and >> work there as they do while it talks.
5. `auto.end()` on the last page and where the guiding is stopped (`halt`).

## Tests

`apps/beginner-3x3/test/auto.cjs`, on the same branch: every state with its buttons, every button in Auto, the break at three speeds, what ends and what holds it, a whole solution with one tap, small and sideways screens, Hebrew. Copy it; most of it needs only your app's name.

The trial page that Boaz saw, with its pictures, is made by the tools in `tools/beginner-3x3/app_test/play_mode/`; `places.cjs` there tries the switch in all five apps.
