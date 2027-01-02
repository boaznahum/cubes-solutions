// The pages of a cube (engine.js) in the order of the reader's choice: Beginner, Advanced, or one after the other; and what the row of buttons must know of them.
/** The cube when so many turns of this page are made; all: when it is over */
export const cubeAt = (p, made = p.moves.length) => (made ? p.before.copy().turn(p.moves.slice(0, made).join(' ')) : p.before.copy());
/** ways: [{way}, {way, from}, ...]: from: so many pages stay as they were, then it goes on in this way */
export function pagesOf(E, cube, ways) {
  let all = E.solve(cube, ways[0].way);
  for (const { way, from } of ways.slice(1)) { const was = all.slice(0, from), more = E.solve(from ? cubeAt(was[from - 1]) : cube, way), there = p => p.kind === 'begin' && was.some(q => q.kind === 'begin' && q.stage === p.stage && q.sub === p.sub); all = [...was, ...more.filter(p => !there(p))]; }
  const first = all.findIndex(p => p.kind === 'begin' && !p.pair && p.stage !== 'shape');      // there the signs are explained, once
  return all.map((p, i) => (i === all.length - 1 ? { ...p, end: true, done: true } : i === first ? { ...p, signs: true } : p));
}
/** The step of the guide that a page is in; 4: solved. In a lesson each page is one */
export const number = p => (p.says ? p.nr : p.end ? 4 : p.stage === 'hold' ? p.then : { shape: 1, bottom: 2, top: 3, advanced: 2 }[p.stage] || 4);
/** Does a sub-step begin with page i? One centre in step 1, one corner in the others; the opening and the closing words of a step, and the turn of the whole cube before it, are their own. */
export function starts(pages, i) {
  const p = pages[i], q = pages[i - 1]; if (!q || p.says || p.end || p.stage !== q.stage || ['begin', 'done'].includes(p.kind) || ['begin', 'done'].includes(q.kind) && !q.pair) return true;
  return p.stage === 'shape' ? p.sub !== q.sub : p.pair !== q.pair;
}
/** Every cube since the start, the one of now first: [{page, done, cube}] */
export function history(pages, at, turned) {
  const l = []; for (let i = at; i >= 0; i--) for (let k = i === at ? turned : pages[i].moves.length; k >= (i ? 1 : 0); k--) l.push({ page: i, done: k, cube: cubeAt(pages[i], k) });
  return l;
}
