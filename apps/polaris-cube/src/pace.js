// All the times of the app, in one place (Boaz, issue 95): those of all apps, ../../shared/pace.js, and here only the ones that are other for the Polaris. No other file has a time of its own.
import { pace } from '../../shared/pace.js';
export const { PACE, timeFor } = pace({
  turn: 1600,             // a turn or a twist: as slow as in the clips
  openTurn: 1600,         // every corner half a click
  wholeTurn: 1600,        // the whole puzzle anew
  afterTurn: 600,         // the rest after a step, before the next one comes by itself
  flash: 800,             // the outline that a sentence names: once down and up again (#202)
  outlineNamed: 400,      // it comes faster, so that there is time to flash
  slowFrame: 45,          // a moving cube with more time than this between two pictures gets coarser ones
});
