// All the times of the guiding, in one place (Boaz, issue 95): those of all apps, ../../shared/pace.js. A time that must be another one in this app comes in here.
import { pace } from '../../shared/pace.js';
export const { PACE, timeFor } = pace({
  flash: 800,             // one flash of an outline, while its sentence is said (#202)
  zoom: 700,              // the barrel grows or shrinks when other hidden sides are drawn (#271)
  outlineNamed: 400,      // such an outline comes quickly, so that it can flash
  // Auto, the play mode (#211), and the speed with the voice too (#212): ../../PLAY-MODE.md
  autoBreak: 1500,        // the break after a page
  autoTurn: 1000,         // and so much more for each of its turns
  autoLongest: 6000,      // but never more than this
  autoLook: 3000,         // how long "Your barrel must look like this now." stays
  spoken: { slow: .75, normal: 1, quick: 1.12, fast: 1.25 },      // the voice, so many times as fast
});
