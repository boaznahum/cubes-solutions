// The sound of a turning layer (#274): one soft tick as the layer closes, calculated here, no recording to load. The reader chooses one of nine in the settings (settings.js).
//   const click = clicks(), set = settings(KEEP, { signs: true, sound: click }, ...)      the switch "Turn sound" with the list under it, on at first; the choice is kept on the phone
//   click.unlock()        in a tap, where the app calls voice.unlock(); later taps wake it by themselves, after the page was in the background
//   In play() of the big cube, for a turn of a layer, not of the whole cube:   click.slide(ms) when it begins to turn;   click.click(quiet) once, at the first picture with f >= CLICK_AT, quiet at fast forward;
//   click.stop() where a turn is broken off.      Switched off, or no sound in this browser: all of them do nothing. The voice knows nothing of it.
export const CLICK_AT = .94;      // the layer moves with f * f * (3 - 2 * f): at f = 1 the tick would be heard too late
// hits: [ms after the click, loudness].  tones: [pitch, loudness, ms until it is gone].  snap: the noise at its start.  slide: the rubbing while the layer moves, band: its pitch, grain: how scratchy
const ONE = [[0, 1]];
export const SOUNDS = [      // in the order of the list, the first one is chosen at first
  { id: 'soft1', en: 'Round', he: 'עגול', hits: ONE, tones: [[780, .9, 12], [1350, .35, 7]], snap: .15 },
  { id: 'soft', en: 'Soft', he: 'רך', hits: ONE, tones: [[1250, .8, 9], [2100, .4, 6]], snap: .25 },
  { id: 'soft2', en: 'High', he: 'גבוה', hits: ONE, tones: [[2000, .7, 7], [3300, .4, 4]], snap: .25 },
  { id: 'soft3', en: 'Short', he: 'קצר', hits: ONE, tones: [[1300, .6, 3.5], [2300, .4, 2.5]], snap: .35 },
  { id: 'soft4', en: 'Long', he: 'ארוך', hits: ONE, tones: [[1150, .8, 24], [2050, .25, 12]], snap: .15 },
  { id: 'soft5', en: 'Double', he: 'כפול', hits: [[0, 1], [32, .5]], tones: [[1250, .8, 8], [2100, .4, 5]], snap: .25 },
  { id: 'soft6', en: 'With a slide', he: 'עם החלקה', hits: ONE, tones: [[1250, .8, 9], [2100, .4, 6]], snap: .25, slide: .07, band: 1900, grain: .1 },
  { id: 'soft7', en: 'Muffled', he: 'עמום', hits: ONE, tones: [[430, .9, 11], [820, .5, 7]], snap: .06 },
  { id: 'soft8', en: 'Bright', he: 'בהיר', hits: ONE, tones: [[1250, .5, 8], [2700, .5, 6], [4400, .3, 4]], snap: .7 },
];
const LOUD = .35, QUIET = .45, MANY = 5;      // all of it, under the voice; a click at fast forward; so many clicks of each sound, each a little different

const dice = seed => { let s = seed * 7919 + 13; const rnd = () => (s = (s * 48271) % 2147483647) / 2147483647; return { rnd, near: (v, by) => v * (1 + (rnd() * 2 - 1) * by) }; };
/** One click: { data, scale }, its loudest place at .8. scale: what it was made louder by, the slide gets the same. */
export function tick(sound, seed, rate) {
  const { rnd, near } = dice(seed), data = new Float32Array(Math.ceil(.2 * rate)); let top = 0;
  for (const [after, loud] of sound.hits) {
    const from = Math.round(near(after, .25) / 1000 * rate), much = near(loud, .12), tones = sound.tones.map(([f, a, d]) => [near(f, .05) * 2 * Math.PI / rate, near(a, .2), near(d, .15) / 1000 * rate]);
    for (let i = 0; i < .15 * rate && from + i < data.length; i++) {
      let v = (rnd() * 2 - 1) * sound.snap * Math.exp(-i / (.0016 * rate));
      for (const [w, a, d] of tones) v += a * Math.sin(w * i) * Math.exp(-i / d);
      data[from + i] += v * much * Math.min(1, i / (.0004 * rate));
    }
  }
  for (const v of data) top = Math.max(top, Math.abs(v)); const scale = .8 / top; for (let i = 0; i < data.length; i++) data[i] *= scale;
  return { data, scale };
}
/** The rubbing of a layer, two seconds of it and as loud all the way: noise through a band. How loud it is while a layer turns: slide(). */
function rubbing(sound, scale, rate) {
  const { rnd } = dice(1), data = new Float32Array(2 * rate), w = 2 * Math.PI * sound.band / rate, al = Math.sin(w) / 1.8, a0 = 1 + al; let x1 = 0, x2 = 0, y1 = 0, y2 = 0, scratch = 1, left = 0;
  for (let i = 0; i < data.length; i++) {
    const x = rnd() * 2 - 1, y = (al * (x - x2) + 2 * Math.cos(w) * y1 - (1 - al) * y2) / a0; x2 = x1; x1 = x; y2 = y1; y1 = y;
    if (--left < 0) { left = (.002 + rnd() * .012) * rate; scratch = 1 - sound.grain * rnd(); }
    data[i] = y * sound.slide * 3 * scratch * scale;
  }
  return data;
}

export function clicks() {
  let chosen = null, made = null, context = null, out = null, sliding = null, last = -1;      // chosen: null when it is switched off;  made: the buffers of the sound they are for
  const quietly = f => { try { return f(); } catch { return undefined; } };      // no sound here: the app runs on as before
  const buffer = data => { const b = context.createBuffer(1, data.length, context.sampleRate); b.getChannelData(0).set(data); return b; };
  const make = () => {
    if (!context || !chosen || made?.id === chosen.id) return;
    const ticks = Array.from({ length: MANY }, (_, i) => tick(chosen, i + 1, context.sampleRate)); last = -1;
    made = { id: chosen.id, ticks: ticks.map(t => buffer(t.data)), slide: chosen.slide ? buffer(rubbing(chosen, ticks[0].scale, context.sampleRate)) : null };
  };
  const ready = () => !!chosen && context?.state === 'running' && made?.id === chosen.id;      // what starts while it sleeps would be heard later, all at once
  const source = (b, loud) => { const s = context.createBufferSource(), g = context.createGain(); s.buffer = b; g.gain.value = loud; s.connect(g); g.connect(out); return { s, g }; };
  /** Inside a tap. Gives a promise: it is awake, or it can't be. */
  const wake = () => quietly(() => {
    if (!chosen) return null;
    if (!context) {
      const Context = globalThis.AudioContext || globalThis.webkitAudioContext; if (!Context) return null;
      context = new Context(); out = context.createGain(); out.gain.value = LOUD; out.connect(context.destination);
      addEventListener('click', () => { if (context.state !== 'running') wake(); }, true);      // after the background, a phone call
    }
    make(); return context.state === 'running' ? null : context.resume()?.catch(() => {});
  });
  const api = {
    list: SOUNDS, first: SOUNDS[0].id,
    /** settings.js says what is chosen, null: switched off. tap: the reader has just chosen it, so it is heard once. */
    choose(id, tap = false) { api.stop(); chosen = id ? SOUNDS.find(s => s.id === id) || SOUNDS[0] : null; if (tap && chosen) Promise.resolve(wake()).then(() => api.click()); },
    unlock() { wake(); },
    slide(ms) {
      api.stop(); if (!ready() || !made.slide || !(ms > 0)) return;
      quietly(() => {
        const { s, g } = source(made.slide, 0), long = ms / 1000, now = context.currentTime; s.loop = true;
        g.gain.setValueCurveAtTime(Float32Array.from({ length: 33 }, (_, i) => 4 * (i / 32) * (1 - i / 32)), now, long);      // as loud as the layer is fast
        s.start(now, Math.random()); s.stop(now + long); sliding = s;
      });
    },
    click(quiet = false) {
      if (!ready()) return;
      quietly(() => { last = (last + 1) % MANY; source(made.ticks[last], (quiet ? QUIET : 1) * (.85 + Math.random() * .15)).s.start(); });
    },
    stop() { const s = sliding; sliding = null; if (s) quietly(() => s.stop()); },
  };
  return api;
}
