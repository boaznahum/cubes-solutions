# The click of a turning layer: the design

**Chosen, 2027-01-01** (Q-cbe1): all nine soft ticks, D and D1 to D8; the reader chooses one in the settings. How it is built: [`IMPLEMENTATION.md`](IMPLEMENTATION.md).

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

**What he chose** (2027-01-01): "Actually, I like all." So no single one: a switch in the settings turns the sound on and off, and while it is on, the reader chooses one of the nine. A, B and C are out.

## The design

The switch and the choice are Boaz's. The rest is the Designer's proposal: he sees it in the first cube that has it, and says there what to change.

- **When:** one click for each turn of a layer, as the layer closes. A half turn: one click too. Not when the whole cube is turned in the hand, and not when a picture only changes.
- **Loudness:** quiet, always under the voice. At fast forward (») less than half as loud, so that a row of turns doesn't rattle.
- **Each turn a little different,** as with a real cube; never the same sound twice in a row.
- **The voice and the clicks don't know of each other:** a click never stops or delays a sentence. The voice is off: the clicks are off too (Boaz, 2027-01-01: "When sound is off, voice is off, the click sound is also off.").
- **Pause, "Start again", Home, another page:** the sound of a turn that is broken off stops at once, and its click doesn't come.
- **In the settings (#272), two things,** kept on the phone, for each app on its own:
  1. **A switch,** English "Turn sound", Hebrew "צליל סיבוב". On from the start.
  2. **Under it, only while it is on, the list of the nine sounds,** one chosen, with a mark that is not only a colour. **A tap on a name chooses it and plays it at once.** The settings stay open, so the reader can try one after the other. Each line at least 48 pixels high; the list may scroll on a phone held sideways.
  - **The first one is D1, "Round"** (Boaz, 2027-01-01: "Make sure the rounder is the default"). Switched off and on again: the choice is still there.
  - The voice is speaking while a sound is tried: it goes on, the try-out is as quiet as the click.
- **Phone on silent:** the click may stay silent there while the voice speaks. Don't work around it: who sets the phone to silent wants no clicks.
- **It can't work** (an old browser, sound not allowed yet): no click, no message; everything else goes on as before.
- Upright and sideways: only the list in the settings is seen; it must fit in both, also at 320 pixels and in Hebrew.

## The names in the list

In this order. The letters D to D8 are only for us, never on the screen. The Hebrew is a proposal, checked as always.

| | `kind` | English | Hebrew |
| --- | --- | --- | --- |
| D1 | `soft1` | Round | עגול |
| D | `soft` | Soft | רך |
| D2 | `soft2` | High | גבוה |
| D3 | `soft3` | Short | קצר |
| D4 | `soft4` | Long | ארוך |
| D5 | `soft5` | Double | כפול |
| D6 | `soft6` | With a slide | עם החלקה |
| D7 | `soft7` | Muffled | עמום |
| D8 | `soft8` | Bright | בהיר |
