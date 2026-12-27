// What the buttons do with a row of steps: <<, Next, >>, Slow / Normal / Fast. It knows nothing of the cube, so it also runs without a page.
// Next always plays a step, it never jumps (#157, #158): pressed in the middle of a step, the rest of that step runs fast and then the next one is played.
import { PACE } from './pace.js';

const frame = () => new Promise(r => { let done = false; const go = () => { if (!done) { done = true; r(); } }; globalThis.requestAnimationFrame?.(go); setTimeout(go, globalThis.requestAnimationFrame ? 100 : 5); });      // (a hidden page gets no frames)
/** One motion from 0 to 1 in so many ms; rate(): how fast now; on(): false when it is not wanted any more. Returns true when it came to its end. */
export async function motion(ms, rate, show, on) {
  let f = 0, t = performance.now();
  while (f < 1) { await frame(); if (!on()) return false; const now = performance.now(); f = Math.min(1, f + (now - t) * rate() / ms); t = now; show(f); }
  return true;
}
export class Player {
  /** steps: [{ms}]; show(i, f): step i is done up to the part f (0 to 1), (steps.length, 0) is the end; changed(): the buttons may look different now */
  constructor({ steps, show, changed = () => {} }) { Object.assign(this, { steps, show, changed, at: 0, busy: false, rush: false, wanted: 0, pace: 'normal', run: 0 }); }
  get end() { return this.at + this.wanted >= this.steps.length; }      // nothing is left for Next
  begin() { this.run++; this.at = this.wanted = 0; this.busy = this.rush = false; this.show(0, 0); this.changed(); }
  /** One step more. */
  next() { if (this.end) return; this.wanted++; if (!this.busy) return this.go(); this.changed(); }
  /** All that is left, each step seen, three times as fast; again: back to one step at a time. */
  fast() { if (this.rush) { this.rush = false; this.wanted = 1; this.changed(); return; } if (!this.busy && this.end) return; this.rush = true; this.wanted = this.steps.length - this.at; if (!this.busy) return this.go(); this.changed(); }
  async go() {
    const mine = ++this.run, on = () => mine === this.run; this.busy = true; this.changed();
    while (this.wanted) {
      if (!await motion(this.steps[this.at].ms, () => this.rate, f => this.show(this.at, f), on)) return;
      this.at++; this.wanted--; this.show(this.at, 0); this.changed();
      if (this.wanted) { await new Promise(r => setTimeout(r, PACE.afterTurn / this.rate)); if (!on()) return; }
    }
    this.busy = this.rush = false; this.changed();
  }
  get rate() { return this.rush || this.wanted > 1 ? PACE.fast : PACE.reader[this.pace]; }
}
