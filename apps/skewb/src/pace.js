// All the times of the guiding, in one place (Boaz, issue 95). Change a number here and it is changed for every reader; no other file has a time of its own.
// The names are the same in all apps: apps/HOW-TO-MAKE-AN-APP.md. Times are in thousandths of a second.
export const PACE = {
  // without the voice a sentence waits: sentence + letter for each letter, but never less than shortest or more than longest
  sentence: 900,
  letter: 45,
  shortest: 1000,
  longest: 7000,
  beforeMoves: 1500,      // the pause before the moves: time to find the outlined pieces on the cube
  nextPage: 500,          // the pause before a page that comes by itself
  // the cube
  turn: 1200,             // one move: Right down. A third of a round, more than a quarter turn of a 3x3
  wholeTurn: 1100,        // the whole Skewb a quarter
  halfTurn: 1600,
  afterTurn: 260,
  firstWords: 450,        // the outlines begin to come after the first words of their sentence
  outline: 1200,          // the outlines come
  arrow: 600,             // an arrow grows
  fast: 3,                // ">>": so many times as fast
  // the rolling text
  roll: 400,              // a new sentence pushes the others up
  letGo: 1500,            // the reader scrolled back and let go: then it goes on
  oldLines: 40,           // so many sentences can be scrolled back to
  // the reader's choice, only without the voice: so many times as fast
  reader: { slow: .6, normal: 1, fast: 1.7 },
};
/** How long a sentence waits without the voice. */
export const timeFor = text => Math.min(PACE.longest, Math.max(PACE.shortest, PACE.sentence + text.length * PACE.letter));
