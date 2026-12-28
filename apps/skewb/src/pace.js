// All the times of the guiding, in one place (Boaz, issue 95): those of all apps, ../../shared/pace.js, and here only the ones that are other for the Skewb.
import { pace } from '../../shared/pace.js';
export const { PACE, timeFor } = pace({
  turn: 1200,             // one move: Right down. A third of a round, more than a quarter turn of a 3x3
  wholeTurn: 1100,        // the whole Skewb a quarter
  halfTurn: 1600,
  flash: 800,             // one flash of an outline, while its sentence is said (#202)
  outlineNamed: 400,      // such an outline comes quickly, so that it can flash
});
