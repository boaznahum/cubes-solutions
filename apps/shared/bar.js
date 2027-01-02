// The row of buttons under the drawing: to the start of the step, Back, Pause, Next, >>, to the next step (#140; issues 29, 36, 83, 95; Auto: #211).
// It knows how each button looks at every moment, and what a tap does; and it holds the page: Pause, the open menu. The pages themselves (go) and what Next does in the middle of a page are the app's.
// In index.html: #first, #back, #pause with a span or an aria-label and one <path>, #next, #fast, #skip.
import { Auto } from './auto.js';

/** Pause, Go on, Repeat: one button, with the symbol of what a tap does now. */
const DRAWN = { Pause: 'M7 5h3.5v14H7zM13.5 5H17v14h-3.5z', 'Go on': 'M7 4.5v15l12-7.5z', Repeat: 'M12 5V1.8L7 6l5 4.2V7a5.5 5.5 0 1 1-5.5 5.5h-2A7.5 7.5 0 1 0 12 5z' };
const $ = id => document.getElementById(id), AGAIN = 2000;            // AGAIN: a second tap on "to the start of the step" within so many ms goes to the step before

/**
 * T: the app's translation.  voice: its Voice.  now(): { steps, at, busy, turned }: the pages, the one that is there, does it run, how many of its turns are made.
 * number(i): the step of the guide that page i is in.  go(i): shows page i.  next(): Next was tapped.  runOn(): >> while the page waits: on to the next sub-step.
 * auto: { box, PACE, thing } with "Auto" (auto.js), thing only when the puzzle isn't called a cube (thing.js); without it the app has none.
 * If the app has more to do:  hurried(): the speed is other now;  rushes(): right before >> runs;  held(): Pause;  shown(): the buttons are set;  named(b, word): how #pause gets its word;  goal(i): may "to the next step" lead there?
 */
export class Bar {
  paused = false; holds = 0; gate = Promise.resolve();                 // gate: what waits for it stops at Pause; holds: how many times it was held, so that a sentence is said again after it
  rush = false;                                                        // >>: three times the speed, over as many pages as it takes, to the start of the next sub-step
  waits = false;                                                       // the page waits for the reader
  jumped = -1; tapped = 0;                                             // jumped: where a button to the start of a step went last; tapped: when the button back to it was tapped last
  auto = null; #gone = false; #look = -1; #app; #release = () => {}; #menuHolds = false; #menuShut = Promise.resolve(); #shutIt = () => {};
  constructor({ auto = null, ...app }) {
    const none = () => {}, a = this.#app = { hurried: none, rushes: none, held: none, shown: none, goal: () => true, named: (b, word) => b.setAttribute('aria-label', app.T(word)), ...app };
    // Auto: on, it goes on without Next. Turned on while the page waits: the next page at once; on Pause: it goes on. Turned off: this page plays to its end, then it waits for Next
    if (auto) this.auto = new Auto({ ...auto, turned: on => { const { busy, at } = a.now(); if (on && this.paused) $('pause').click(); else if (on && !busy) a.go(at + 1); else this.show(this.waits); } });
    // The reader leaves for another app, or locks the phone: Pause, the voice too, and it stays so until they tap "Go on", with Auto and without (Boaz, #224). gone: they left between two pages
    document.addEventListener('visibilitychange', () => { if (!document.hidden || $('guide').hidden) return; if (!a.now().busy) this.#gone = true; else if (!this.paused) this.hold(); });
    $('next').onclick = () => { this.tapped = 0; a.next(); };
    $('back').onclick = () => { const { at } = a.now(); this.tapped = 0; if (at) a.go(at - 1); };
    // At any moment: it stops the voice and runs. There the page begins as always. Next and >> are two buttons, each always in its own place
    $('fast').onclick = () => { this.tapped = 0; if (!a.now().busy) { a.runOn(); return; } if (this.rush && !this.paused) return; a.rushes(); this.hurry(true); a.voice.stop(); this.goOn(); this.show(false); };
    // In Auto the reader first looks whether the cube is the same
    $('skip').onclick = () => { const to = this.ahead(); this.tapped = 0; if (to) { this.jumped = to.i; this.#look = this.auto?.on && !to.s.done ? to.i : -1; a.go(to.i); } };
    // Back as in a music player: to the start of this step; again within 2 seconds, or at the start already, to the start of the one before
    $('first').onclick = () => {
      const { at, turned } = a.now(), again = this.tapped && performance.now() - this.tapped < AGAIN, start = this.#startAt(at), i = start && (again || (at === start && !turned)) ? this.#startAt(start - 1) : start;
      this.tapped = performance.now(); this.jumped = i; a.go(i);
    };
    $('pause').onclick = () => { const { busy, at } = a.now(); if (!busy) a.go(at); else if (this.paused) { this.goOn(); this.show(false); } else this.hold(); };
  }
  /** Found by going back from here: after a change between Beginner and Advanced the steps begin anew. */
  #startAt(i) { while (i && this.#app.number(i - 1) === this.#app.number(i)) i--; return i; }
  /** The start of the next step, or the solved cube: { i, s }; null: there is none. */
  ahead() { const { steps, at } = this.#app.now(), { number, goal } = this.#app, n = number(at), i = steps.findIndex((s, k) => k > at && number(k) > n && !s.none && goal(k)); return i < 0 ? null : { i, s: steps[i] }; }
  /** All buttons as they must be now. reader: the page waits for them. With the voice Next is on only then; without it, and in Auto, at any moment. >> is on always, but at the very end. */
  show(reader) {
    this.waits = reader; if (this.#app.now().busy) this.#gone = false; const { steps, at, busy } = this.#app.now(), n = $('next'), f = $('fast'), end = !!steps[at].end, plays = !!this.auto?.on;
    n.disabled = end || this.#app.voice.on && !reader && !plays; n.classList.toggle('calls', reader && !end && !this.paused && !plays); if (this.auto) n.classList.toggle('unasked', plays);
    this.auto?.show(end && !busy, busy && !this.paused); f.disabled = !busy && end; f.className = this.rush ? 'on' : ''; f.setAttribute('aria-pressed', this.rush); this.#app.shown();
  }
  /** What a tap on the middle button does now: Pause, Go on, Repeat. */
  says(word) { const b = $('pause'); b.className = word === 'Go on' ? 'on' : ''; b.title = this.#app.T(word); this.#app.named(b, word); b.querySelector('path').setAttribute('d', DRAWN[word]); }
  hurry(on) { this.rush = on; this.#app.hurried(); }
  /** Pause holds the page where it is: the sentence is said again when the reader goes on. */
  hold() { this.paused = true; this.holds++; this.gate = new Promise(r => { this.#release = r; }); this.#app.voice.stop(); this.says('Go on'); this.show(true); this.#app.held(); }
  free() { this.paused = false; this.#release(); }
  /** The end of Pause, if it was on. */
  goOn() { if (this.paused) { this.says('Pause'); this.free(); } }
  /** The page that "to the next step" has opened in Auto begins: true, once. */
  looks(i) { const is = this.#look === i; this.#look = -1; return is; }
  /** The menu is open: Pause, and it goes on after it, but not when the reader had pressed Pause before. left: they went to the guide, so it stays on Pause. */
  menu(on, left) {
    if (on) this.#menuShut = new Promise(r => { this.#shutIt = r; }); else this.#shutIt(!left || this.#menuHolds); const { busy } = this.#app.now();
    if (on) { this.#menuHolds = !$('guide').hidden && busy && !this.paused; if (this.#menuHolds) this.hold(); } else if (this.#menuHolds) { this.#menuHolds = false; if (!left && busy && this.paused) $('pause').click(); }
  }
  /** A page that goes on by itself waits until the menu is shut. true: they went to the guide or to another app meanwhile, so it stays. */
  async left() { if (await this.#menuShut !== false) return this.#gone; this.#menuShut = Promise.resolve(); return true; }
}
