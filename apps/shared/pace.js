// All the times of the guiding (#140; Boaz, issues 95 and 96). A number changed here is changed in every app that doesn't give its own in src/pace.js; no other file has a time of its own.
// The names are the same in all apps: apps/HOW-TO-MAKE-AN-APP.md. Times are in thousandths of a second.
const TIMES = {
  // without the voice a sentence waits: sentence + letter for each letter, but never less than shortest or more than longest
  sentence: 900,
  letter: 45,
  shortest: 1000,
  longest: 7000,
  beforeMoves: 1500,      // the pause before the moves: time to find the outlined pieces on the cube
  nextPage: 500,          // the pause before a page that comes by itself
  // the cube
  turn: 850,              // a quarter turn
  halfTurn: 1300,
  afterTurn: 260,
  firstWords: 450,        // the outlines begin to come after the first words of their sentence
  outline: 1200,          // the outlines come
  arrow: 600,             // an arrow grows
  fast: 3,                // ">>": so many times as fast
  // the rolling text
  roll: 400,              // a new sentence pushes the others up
  letGo: 1500,            // the reader scrolled back and let go: then it goes on
  oldLines: 40,           // so many sentences can be scrolled back to
  // the reader's choice, also with the voice (#212): so many times as fast. quick (#225): only in an app whose `spoken` has it too
  reader: { slow: .6, normal: 1, quick: 1.3, fast: 1.7 },
};
/** {PACE: all times, with the app's own ones in place of these; timeFor(text): how long a sentence waits without the voice} */
export function pace(own = {}) {
  const PACE = { ...TIMES, ...own };
  return { PACE, timeFor: text => Math.min(PACE.longest, Math.max(PACE.shortest, PACE.sentence + text.length * PACE.letter)) };
}
