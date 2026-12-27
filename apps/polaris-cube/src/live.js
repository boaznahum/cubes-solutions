// The cube that the reader turns: what the buttons do with it. It knows nothing of the page, so it also runs without one.
// Every tap counts, however fast: the moves wait in a row and each one is played; with more than one waiting they go faster.
import { solved, step } from './cube.js';
import { motion } from './player.js';
import { PACE } from './pace.js';

const back = s => ({ ...s, what: s.kind === 'turn' || s.kind === 'twist' ? (s.what.endsWith("'") ? s.what.slice(0, -1) : s.what + "'") : -s.what });
const OPEN = { kind: 'all', what: 60 };
const CORNERS = ['URF', 'URB', 'ULF', 'ULB', 'DRF', 'DRB', 'DLF', 'DLB'];
/** 60 -> {kind: 'all', what: 60}: the step that is called so. */
export const read = what => {
  if (typeof what === 'number') { const kind = { 60: 'all', 90: 'cube' }[Math.abs(what)]; if (kind) return { kind, what }; }
  else if (typeof what === 'string') { const c = what.replace(/'$/, ''); if (CORNERS.includes(c)) return { kind: 'turn', what }; if (c === c.toLowerCase() && CORNERS.includes(c.toUpperCase())) return { kind: 'twist', what }; }
  throw new Error(`No such step: ${what}`);
};
/** Random turns and twists, never the same corner twice in a row: the cube is really mixed, and every one of them can be done by hand. */
export function mix(count = 30, random = Math.random) {
  const out = []; let last = '';
  while (out.length < count) { const c = CORNERS[Math.floor(random() * 8)]; if (c === last) continue; last = c; const twist = random() < .4; out.push({ kind: twist ? 'twist' : 'turn', what: (twist ? c.toLowerCase() : c) + (random() < .5 ? "'" : '') }); }
  return out;
}

export class Live {
  /** ms(step): how long it takes; show(pose); changed(): the buttons may look different now */
  constructor({ ms, show, changed = () => {} }) { Object.assign(this, { ms, show, changed, pace: 'normal', run: 0 }); this.reset(); }
  /** The solved cube, at once; what was waiting is gone. */
  reset() { this.start(solved()); }
  start(cube, from = [], plan = []) { this.run++; this.cube = this.last = cube; this.from = from; this.done = []; this.plan = plan; this.row = []; this.busy = false; this.show(cube.pose); this.changed(); }
  /** Another cube: the turning position, mixed; at once. Undo doesn't go behind it. Returns the moves. */
  scramble(count, random) { const moves = mix(count, random), from = [OPEN, ...moves]; this.start(from.reduce((c, s) => step(c, s).next, solved()), from); return moves.map(m => m.what).join(' '); }
  /** What must be written down to have this cube again, all its waiting steps done: from: the scramble, plan: what Undo can take back. Each step is its `what` alone. */
  keep() { return { from: this.from.map(s => s.what), plan: this.plan.map(s => s.what) }; }
  /** The cube of keep(), at once. false, and nothing changes: this isn't one, or its moves can't be done. */
  open(kept) {
    try { const [from, plan] = [kept.from, kept.plan].map(l => l.map(read)); this.start([...from, ...plan].reduce((c, s) => step(c, s).next, solved()), from, plan); return true; } catch { return false; }
  }
  /** Can this step be done when all that waits is done? Nothing turns while the corners aren't twisted. */
  can(s) { return s.kind === 'cube' || (s.kind === 'all' ? s.what > 0 !== this.last.open : this.last.open); }
  /** One step, {kind, what} as in cube.js. false: the puzzle can't do that now, and nothing happens. */
  do(s) { if (!this.can(s)) return false; this.plan.push(s); this.add(s); return true; }
  get canUndo() { return this.plan.length > 0; }
  /** The last step that isn't undone yet, back; a step that still waits is done first, so every tap is seen. */
  undo() { if (!this.canUndo) return false; this.add(back(this.plan.pop())); return true; }
  add(s) { this.last = step(this.last, s).next; this.row.push(s); this.changed(); if (!this.busy) this.idle = this.go(); }
  async go() {
    const mine = this.run, on = () => mine === this.run; this.busy = true; this.changed();
    while (this.row.length) {
      const s = this.row[0], { at, next } = step(this.cube, s);
      if (!await motion(this.ms(s), () => (this.row.length > 1 ? PACE.fast : PACE.reader[this.pace]), f => this.show(at(f)), on)) return;
      this.row.shift(); this.cube = next; this.done.push(s); this.changed();
    }
    this.busy = false; this.changed();
  }
  /** For the tests: the moves so far (after a scramble or a reset, those of the scramble too), the whole cube's matrix, are the corners twisted?, and the 38 matrices. As rests() in cube.js. */
  state() { const { moves, whole, open, pose } = this.cube; return { moves: moves.join(' '), whole, open, pose }; }
}
