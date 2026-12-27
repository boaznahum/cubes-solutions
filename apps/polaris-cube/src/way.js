// The whole solve: engine.js is asked until the cube is solved, and every answer is done on the cube. Without a page: the tests use it too.
import { step } from './cube.js';
import { STEPS, next } from './engine.js';
import { look } from './see.js';
export const OPEN = { kind: 'all', what: 60 }, CLOSE = { kind: 'all', what: -60 };
/** {turn: 'URF'} -> {kind: 'turn', what: 'URF'} */
export const act = a => { const kind = ['hold', 'turn', 'twist'].find(k => a[k]); return { kind, what: a[kind] }; };
/** Every answer from here to the solved cube: {step, answer, before, after}. The last ones close the corners. */
export function way(cube, most = 80) {
  const out = []; if (!cube.open) { const after = step(cube, OPEN).next; out.push({ step: 'start', answer: { do: 'case', case: 'open', acts: [] }, before: cube, after }); cube = after; }
  for (const name of STEPS) {
    let mine = null;
    for (;;) {
      const answer = next(name, look(cube), mine), before = cube; if (answer.do === 'done') break;
      if (answer.do === 'case') for (const a of answer.acts) cube = step(cube, act(a)).next;
      out.push({ step: name, answer, before, after: cube }); if (answer.do === 'none' || out.length > most) return out;
      mine = answer.mine || null; if (name === 'end') break;
    }
  }
  return out;
}
