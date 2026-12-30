// The group in the corner under the cube, always there, with the voice and without it: "Auto", the play mode (Boaz, #211), and the speed (#212). The design, and how an app takes it: ../PLAY-MODE.md
// In index.html: <div id="pace" data-own></div> in #cubebox. The words and the looks are here.
// Auto: while the switch is on, the guiding goes on without Next, to the solved cube. The app gives:  box: #pace;  PACE: its times (autoBreak, autoTurn, autoLongest);
//   turned(on): the reader tapped the switch;  hold(): Pause, if something runs, because the phone was locked or shows another app.
// The app calls:  show(end, runs) whenever its buttons change;  rest() after a page;  end() where Auto is over: the last page, "I'm lost", "Start again", "New cube".
// Speed: one button, each tap the next one of slow, normal, quick, fast. The app gives:  box, PACE, and turned(to);  quick (#225) is there only when the app gives its PACE and PACE.spoken has it;  it calls show(now), and spoken(audio, rate) for the voice.
const WORDS = { en: { auto: 'Auto', plays: 'Plays by itself to the solved cube', group: 'Playing', speed: 'Speed', change: 'Change the speed', slow: 'Slow', normal: 'Normal', quick: 'Quick', fast: 'Fast' }, he: { auto: 'אוטומטי', plays: 'ממשיך לבד עד הקובייה הפתורה', group: 'ניגון', speed: 'מהירות', change: 'שינוי המהירות', slow: 'לאט', normal: 'רגיל', quick: 'זריז', fast: 'מהר' } };
const words = () => WORDS[document.documentElement.lang] || WORDS.en, SPEEDS = ['slow', 'normal', 'quick', 'fast'];
// 64 x 92 points: on a phone of 320 x 568, and on its side, there is no room for more without covering the cube
const LOOK = `#cubebox { position: relative; } #pace { position: absolute; bottom: 0; inset-inline-start: 0; width: 64px; }
#pace button { display: grid; place-items: center; align-content: center; gap: 3px; box-sizing: border-box; width: 100%; height: 46px; min-height: 0; padding: 0; font-size: .8rem; line-height: 1.1; white-space: nowrap; } #pace button:focus-visible { position: relative; z-index: 1; }
#pace #auto { border-radius: 10px 10px 0 0; } #pace #speed { border-radius: 0 0 10px 10px; border-top: 0; }
#auto i { display: block; box-sizing: border-box; width: 30px; height: 16px; border-radius: 9px; background: var(--muted); padding: 2px; } #auto i::before { content: ''; display: block; width: 12px; height: 12px; border-radius: 6px; background: var(--bg); }
#auto[aria-pressed=true] { border-color: var(--accent); color: var(--accent); } #auto[aria-pressed=true] i { background: var(--accent); } #auto[aria-pressed=true] i::before { margin-inline-start: 14px; } #auto:disabled { opacity: .45; }
#speed i { display: flex; align-items: flex-end; gap: 3px; height: 16px; } #speed b { width: 6px; border-radius: 2px; background: var(--line); } #speed b.on { background: var(--fg); }
#next.unasked:not(:disabled) { background: var(--bg); color: var(--accent); border-color: var(--accent); }`;      // Next isn't needed in Auto: an outline, not filled
/** A button of the group: a small picture, its word below. */
function add(box, id, ...picture) {
  if (!document.getElementById('paceLook')) { const looks = document.createElement('style'); looks.id = 'paceLook'; looks.textContent = LOOK; document.head.append(looks); }
  const b = document.createElement('button'), i = document.createElement('i'); b.id = id; b.dataset.own = ''; i.setAttribute('aria-hidden', 'true'); i.append(...picture); b.append(i, document.createElement('span')); box.append(b); box.setAttribute('role', 'group'); return b;
}

export class Speed {
  #now = 'normal'; #levels;
  constructor({ box, PACE, turned }) {
    const l = this.#levels = SPEEDS.filter(s => PACE ? s in PACE.spoken : s !== 'quick');
    this.button = add(box, 'speed', ...l.map((_, i) => { const bar = document.createElement('b'); bar.style.height = Math.round(7 + 8 * i / (l.length - 1)) + 'px'; return bar; }));      // the bars grow from 7 to 15 points
    this.button.onclick = () => turned(l[(l.indexOf(this.#now) + 1) % l.length]);
  }
  show(now) { this.#now = now; const w = words(), b = this.button; b.querySelectorAll('b').forEach((bar, i) => bar.classList.toggle('on', i <= this.#levels.indexOf(now))); b.dataset.now = now; b.lastChild.textContent = w[now]; b.title = w.change; b.setAttribute('aria-label', `${w.speed}: ${w[now]}`); b.parentElement.setAttribute('aria-label', w.group); }
  /** The recorded voice so many times as fast, at once, also in the middle of a sentence; the pitch stays. Both numbers: a new clip begins at the default one. */
  static spoken(audio, rate) { audio.defaultPlaybackRate = audio.playbackRate = rate; audio.preservesPitch = true; }
}

export class Auto {
  on = false; #lock = null; #asks = false; #runs = false;
  constructor({ box, PACE, turned, hold }) {
    Object.assign(this, { PACE, hold });
    const b = this.button = add(box, 'auto');
    b.onclick = () => { this.on = !this.on; turned(this.on); };
    document.addEventListener('visibilitychange', () => { if (document.hidden && this.on) this.hold(); this.#awake(); });
    this.show(false, false);
  }
  /** How the switch looks. end: the solved cube is there, nothing more comes. runs: it isn't on Pause. */
  show(end, runs) {
    const w = words(), b = this.button; b.lastChild.textContent = w.auto; b.title = w.plays; b.disabled = end; b.setAttribute('aria-pressed', this.on);
    this.#runs = runs; this.#awake();
  }
  end() { this.on = false; this.show(this.button.disabled, false); }
  /** The break after a page that waits for Next without Auto: time for the turns on the real cube. */
  after(turns) { return Math.min(this.PACE.autoLongest, this.PACE.autoBreak + turns * this.PACE.autoTurn); }
  /** Waits for ms at the reader's speed(). gate(): a promise that Pause holds. over(): something else came. It ends at once when the switch is turned off. */
  async rest(ms, speed, gate, over) {
    for (let t = 0; t < ms && this.on && !over();) { await gate(); const from = performance.now(); await new Promise(r => setTimeout(r, 50)); t += (performance.now() - from) * speed(); }      // by the clock: a slow phone doesn't rest longer
    await gate();
  }
  /** Nobody taps, so the phone would turn its screen off: not while it plays. */
  async #awake() {
    const want = () => this.on && this.#runs && !document.hidden;
    if (!want()) { this.#lock?.release().catch(() => {}); this.#lock = null; return; }
    if (this.#lock && !this.#lock.released || this.#asks || !navigator.wakeLock) return;
    this.#asks = true; try { this.#lock = await navigator.wakeLock.request('screen'); } catch { /* not allowed, or the battery is low */ } this.#asks = false;
    if (!want()) this.#awake();
  }
}
