// All the times of the guiding, in one place (Boaz, issue 95): those of all apps, ../../shared/pace.js, and here only the ones that are other for the Skewb.
import { pace } from '../../shared/pace.js';
export const { PACE, timeFor } = pace({
  turn: 1200,             // one move: Right down. A third of a round, more than a quarter turn of a 3x3
  wholeTurn: 1100,        // the whole Skewb a quarter
  halfTurn: 1600,
  zoom: 700,              // the Skewb grows or shrinks when other hidden faces are drawn (#271)
  flash: 800,             // one flash of an outline, while its sentence is said (#202)
  outlineNamed: 400,      // such an outline comes quickly, so that it can flash
  // Auto, the play mode (#211), and the speed with the voice too (#212): ../../PLAY-MODE.md
  autoBreak: 1500,        // the break after a page
  autoTurn: 1000,         // and so much more for each of its turns
  autoLongest: 6000,      // but never more than this
  autoLook: 3000,         // how long "Your cube must look like this now." stays
  spoken: { slow: .75, normal: 1, quick: 1.12, fast: 1.25 },      // the voice, so many times as fast: it changes less than the turns and pauses (reader), or it isn't clear any more
});
