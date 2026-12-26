// All the times of the guiding, in one place (Boaz, issue 96). Change a number here and it is changed for every reader; no other file has a time of its own.
// The names are the same in all apps: apps/HOW-TO-MAKE-AN-APP.md. Times are in thousandths of a second.
export const PACE = {
  // without the voice a sentence waits: sentence + letter for each letter, but never less than shortest or more than longest
  sentence: 900,
  letter: 45,
  shortest: 1000,
  longest: 7000,
  beforeMoves: 2000,      // the pause before the moves, or before the answer of a case: time to find the outlined tiles on the cube
  nextPage: 700,          // the pause before a page that comes by itself
  // the cube
  turn: 850,              // a quarter turn
  halfTurn: 1300,
  afterTurn: 260,
  firstWords: 450,        // the outlines begin to come after the first words of their sentence
  outline: 2000,          // the outlines come
  arrow: 600,             // an arrow grows
  fast: 3,                // ">>": so many times as fast
  // only in this app
  afterCase: 1200,        // the answer of a case, before the next case
  soonOutline: 700,       // outlines that come without a sentence
  flash: 650,             // one flash of an outline
  // the rolling text
  roll: 400,              // a new sentence pushes the others up
  letGo: 1500,            // the reader scrolled back and let go: then it goes on
  oldLines: 40,           // so many sentences can be scrolled back to
  // the reader's choice, only without the voice: so many times as fast
  reader: { slow: .6, normal: 1, fast: 1.7 },
};
/** How long a sentence waits without the voice. */
export const timeFor = text => Math.min(PACE.longest, Math.max(PACE.shortest, PACE.sentence + text.length * PACE.letter));
