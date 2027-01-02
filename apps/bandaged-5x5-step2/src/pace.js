// All the times of the guiding, in one place (Boaz, issue 96): those of all apps, ../../shared/pace.js, and here the ones that are other or only in this app. Thousandths of a second.
import { pace } from '../../shared/pace.js';
export const { PACE, timeFor } = pace({
  beforeMoves: 2000,      // the pause before the moves, or before the answer of a case: time to find the outlined tiles on the cube
  nextPage: 700,          // the pause before a page that comes by itself
  outline: 2000,          // the outlines come
  zoom: 700,              // the cube grows or shrinks, when hidden faces come or go (#271)
  // only in this app
  afterCase: 1200,        // the answer of a case, before the next case
  soonOutline: 700,       // outlines that come without a sentence
  flash: 650,             // one flash of an outline
  flashNamed: 800,        // one soft flash of the outline that a sentence names (#202)
  outlineNamed: 400,      // such an outline comes quickly, so that it can flash
  // Auto, the play mode (#211), and the speed with the voice too (#212): ../../PLAY-MODE.md
  autoBreak: 1500,        // the break after a page
  autoTurn: 1000,         // and so much more for each of its turns
  autoLongest: 6000,      // but never more than this
  autoLook: 3000,         // how long "Your cube must look like this now." stays
  spoken: { slow: .75, normal: 1, quick: 1.12, fast: 1.25 },      // the voice, so many times as fast: it changes less than the turns and pauses (reader), or it isn't clear any more
});
