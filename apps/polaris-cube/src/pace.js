// All the times of the app, in one place (Boaz, issue 95); no other file has a time of its own. The names are the same in all apps: apps/HOW-TO-MAKE-AN-APP.md. Times are in thousandths of a second.
export const PACE = {
  afterTurn: 600,         // the rest after a step, before the next one comes by itself
  slowFrame: 45,          // a moving cube with more time than this between two pictures gets coarser ones
  fast: 3,                // ">>": so many times as fast; also what is left of a step when Next is pressed in the middle of it
  reader: { slow: .6, normal: 1, fast: 1.7 },      // the reader's choice: so many times as fast
};
