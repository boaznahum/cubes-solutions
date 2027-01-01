# The click of a turning layer: the design

**Waits for Boaz:** which sound (Q-cbe1, asked on 2027-01-01). Nobody builds it before his yes. How it is built: [`IMPLEMENTATION.md`](IMPLEMENTATION.md).

## What and why

Boaz, 2027-01-01: "How can we add sound to the cube? I mean, the sound of the clicks." And: "first I want a short clips with the movement and the sample of the sound. I want to approve it."

For all apps. The sounds he can choose from, each in a clip of 13 seconds with the same moves:

| | Name | How it is meant to sound | `kind` in `sound.js` |
| --- | --- | --- | --- |
| A | Speed cube | a light slide, then a clean plastic clack. The Designer's advice | `speed` |
| B | Old cube | scratchy, with a deep, loose clunk | `classic` |
| C | Magnetic cube | it lets go with a tick and snaps shut | `magnet` |
| D | Soft tick | one short, round tick | `soft` |

**The second round** (Boaz, 2027-01-01: "this is very good. Give me more variants", "Of the soft click sound, the D"): eight variants of D.

| | Name | How it is meant to sound | `kind` |
| --- | --- | --- | --- |
| D1 | Rounder | lower and rounder | `soft1` |
| D2 | Higher | lighter, like a small tap | `soft2` |
| D3 | Shorter | very dry | `soft3` |
| D4 | Longer | rings a little | `soft4` |
| D5 | Double tick | a tick and a soft second one | `soft5` |
| D6 | With a soft slide | the layer is heard moving, then the tick | `soft6` |
| D7 | Muffled | dark, as through cloth; a small phone speaker may hardly play it | `soft7` |
| D8 | Brighter | more snap, like hard plastic | `soft8` |

All are calculated: no recording, no licence, nothing to load. A recording of a real cube of his can take their place later. A library was not used: what was found is sold, or its licence could not be checked.

**What he chose:** the direction, D, the soft tick. Which variant: not yet.

## The design

All of this is the Designer's proposal until Boaz says yes.

- **When:** one click for each turn of a layer, as the layer closes. A half turn: one click too. Not when the whole cube is turned in the hand, and not when a picture only changes.
- **Loudness:** quiet, always under the voice. At fast forward (») less than half as loud, so that a row of turns doesn't rattle.
- **Each turn a little different,** as with a real cube; never the same sound twice in a row.
- **The voice and the clicks don't know of each other:** a click never stops or delays a sentence. The voice is off: the clicks go on.
- **Pause, "Start again", Home, another page:** the sound of a turn that is broken off stops at once, and its click doesn't come.
- **On or off:** a line in the settings (#272), kept on the phone, one for each app. **On from the start.** English "Turn sound"; Hebrew "צליל סיבוב" (proposal: the Hebrew of the apps is checked as always).
- **Phone on silent:** the click may stay silent there while the voice speaks. Don't work around it: who sets the phone to silent wants no clicks.
- **It can't work** (an old browser, sound not allowed yet): no click, no message; everything else goes on as before.
- Upright and sideways: nothing to see, so no difference.
