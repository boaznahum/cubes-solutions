// A link into an app, from the guide or a message (#219):   #ready=c06&step=2.3&way=advanced   opens the ready cube c06 at Step 2, its third part.
//   ready  the id of a ready cube (the app's cubes.json). An id never changes and is never used again, whatever the cube is called.
//   step   what the app's own src/link.js makes of it: pageOf(steps, step). It counts parts and not pages, because pages come and go. Without it: the first page.
//   way    beginner or advanced; without it: beginner.
/** '#ready=...' -> {ready, step, way}, or null: it is no such link. */
export function asked(hash) { const q = new URLSearchParams(hash.replace(/^#/, '')); return q.has('ready') ? { ready: q.get('ready'), step: q.get('step') || '', way: q.get('way') === 'advanced' ? 'advanced' : 'beginner' } : null; }
/** The page where part n (1, 2, ...) begins; -1: there is none. pages: [{i, round}] of one step, without its opening and its end; real(round): does this round count? One that doesn't, just before it, is the turn that brings the piece: it belongs to the part. */
export function partOf(pages, n, real = () => true) {
  const rounds = [...new Set(pages.map(p => p.round))], round = rounds.filter(real)[n - 1]; if (round === undefined) return -1;
  const before = rounds[rounds.indexOf(round) - 1], begins = before !== undefined && !real(before) ? before : round; return pages.find(p => p.round === begins).i;
}
