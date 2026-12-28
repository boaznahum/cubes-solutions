// The names of the colours, and: can this Skewb be?
import { possible } from './assemble.js';
export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' };
/** {ok, squares: those that can't be so, why: a sentence for the reader} */
export function legal(colours) {
  const r = possible(colours);
  return { ...r, why: r.ok ? '' : r.unsolvable ? "Every piece is there, but this Skewb can't be solved by turning. Compare every field. Is all as on your Skewb? Then a piece was put in wrongly once." : "The pieces with an orange frame don't exist like this, or twice. Tap the wrong field." };
}
