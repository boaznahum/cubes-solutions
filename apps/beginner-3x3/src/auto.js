// "Auto", the play mode (Boaz, #211): while the switch is on, the guiding goes on without Next, to the solved cube. Nothing of the 3x3 is in here: it is written so that all apps can take it (then it moves to ../../shared).
// The app gives:  box: the box of the cube, the switch stands in its bottom corner, across from Slow, Normal, Fast;  PACE: its times (autoBreak, autoTurn, autoLongest);
//   turned(on): the reader tapped the switch;  hold(): Pause, if something runs, because the phone was locked or shows another app.
// The app calls:  show(end, runs) whenever its buttons change;  rest() after a page;  end() where Auto is over: the last page, "I'm lost", "Start again", "New cube".
const WORDS = { en: ['Auto', 'Plays by itself to the solved cube'], he: ['אוטומטי', 'ממשיך לבד עד הקובייה הפתורה'] };
const LOOK = `#auto { position: absolute; bottom: 0; inset-inline-end: 0; width: 64px; height: 48px; padding: 0; border-radius: 10px; display: grid; place-items: center; align-content: center; gap: 3px; font-size: .8rem; line-height: 1.1; }
#auto i { display: block; box-sizing: border-box; width: 30px; height: 16px; border-radius: 9px; background: var(--muted); padding: 2px; } #auto i::before { content: ''; display: block; width: 12px; height: 12px; border-radius: 6px; background: var(--bg); }
#auto[aria-pressed=true] { border-color: var(--accent); color: var(--accent); } #auto[aria-pressed=true] i { background: var(--accent); } #auto[aria-pressed=true] i::before { margin-inline-start: 14px; }
#auto:disabled { opacity: .45; } #next.unasked:not(:disabled) { background: var(--bg); color: var(--accent); border-color: var(--accent); }`;      // Next isn't needed in Auto: an outline, not filled

export class Auto {
  on = false; #lock = null; #asks = false; #runs = false;
  constructor({ box, PACE, turned, hold }) {
    Object.assign(this, { PACE, hold });
    const looks = document.createElement('style'); looks.textContent = LOOK; document.head.append(looks);
    const b = this.button = document.createElement('button'); b.id = 'auto'; b.dataset.own = ''; b.append(document.createElement('i'), document.createElement('span')); box.append(b);
    b.onclick = () => { this.on = !this.on; turned(this.on); };
    document.addEventListener('visibilitychange', () => { if (document.hidden && this.on) this.hold(); this.#awake(); });
    this.show(false, false);
  }
  /** How the switch looks. end: the solved cube is there, nothing more comes. runs: it isn't on Pause. */
  show(end, runs) {
    const [word, title] = WORDS[document.documentElement.lang] || WORDS.en, b = this.button; b.lastChild.textContent = word; b.title = title; b.disabled = end; b.setAttribute('aria-pressed', this.on);
    this.#runs = runs; this.#awake();
  }
  end() { this.on = false; this.show(this.button.disabled, false); }
  /** The break after a page that waits for Next without Auto: time for the turns on the real cube. */
  after(turns) { return Math.min(this.PACE.autoLongest, this.PACE.autoBreak + turns * this.PACE.autoTurn); }
  /** Waits for ms at the reader's speed(). gate(): a promise that Pause holds. over(): something else came. It ends at once when the switch is turned off. */
  async rest(ms, speed, gate, over) { for (let t = 0; t < ms && this.on && !over(); t += 50 * speed()) { await gate(); await new Promise(r => setTimeout(r, 50)); } await gate(); }
  /** Nobody taps, so the phone would turn its screen off: not while it plays. */
  async #awake() {
    const want = () => this.on && this.#runs && !document.hidden;
    if (!want()) { this.#lock?.release().catch(() => {}); this.#lock = null; return; }
    if (this.#lock && !this.#lock.released || this.#asks || !navigator.wakeLock) return;
    this.#asks = true; try { this.#lock = await navigator.wakeLock.request('screen'); } catch { /* not allowed, or the battery is low */ } this.#asks = false;
    if (!want()) this.#awake();
  }
}
