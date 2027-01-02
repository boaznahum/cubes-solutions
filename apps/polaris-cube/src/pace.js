// All the times of the app, in one place (Boaz, issue 95): those of all apps, ../../shared/pace.js, and here only the ones that are other for the Polaris. No other file has a time of its own.
import { pace } from '../../shared/pace.js';
export const { PACE, timeFor } = pace({
  turn: 1600,             // a turn or a twist: as slow as in the clips
  openTurn: 1600,         // every corner half a click
  wholeTurn: 1600,        // the whole puzzle anew
  afterTurn: 600,         // the rest after a step, before the next one comes by itself
  flash: 800,             // the outline that a sentence names: once down and up again (#202)
  outlineNamed: 400,      // it comes faster, so that there is time to flash
  zoom: 700,              // the puzzle grows or shrinks when what stands beside it changes (#271)
  slowFrame: 45,          // a moving cube with more time than this between two pictures gets coarser ones
  // Auto, the play mode (#211), and the speed with the voice too (#212): ../../PLAY-MODE.md
  autoBreak: 1500,        // the break after a page
  autoTurn: 1000,         // and so much more for each of its turns
  autoLongest: 6000,      // but never more than this
  autoLook: 3000,         // how long "Your cube must look like this now." stays
  spoken: { slow: .75, normal: 1, quick: 1.12, fast: 1.25 },      // the voice, so many times as fast: it changes less than the turns and pauses (reader), or it isn't clear any more
});
