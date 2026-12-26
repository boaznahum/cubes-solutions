// Says sentences one after the other with recorded clips (voice/index.json: sentence -> file). Only this one voice (Boaz, 2026-12-24 and 25): the phone's
// own voice is never used. The first sentence waits until the list of the clips is there; a clip that is missing or doesn't load leaves its sentence to the subtitle.
import { T } from './words.js';
import { timeFor } from './pace.js';
export const LOADING = 'The voice is loading …';
const later = ms => new Promise(r => setTimeout(r, ms));
export class Voice {
  constructor(onSentence) { this.on = true; this.run = 0; this.clips = {}; this.audio = new Audio(); this.onSentence = onSentence; this.loaded = Promise.resolve(); }
  /** The list of the reader's language; a list that comes after the language has changed is left out. Three tries, 10 seconds each at most; after that there are only subtitles. */
  load(url) {
    this.clips = {}; this.ready = false; this.url = url;
    const base = url.replace(/[^/]*$/, ''), get = async () => {
      for (const wait of [0, 1000, 3000]) {
        await later(wait);
        const stop = new AbortController(), timer = setTimeout(() => stop.abort(), 10000);
        try { const r = await fetch(url, { cache: 'no-cache', signal: stop.signal });      // always the newest list: an old one doesn't know the new sentences
          if (r.ok) { const list = await r.json(); if (url === this.url) this.clips = Object.fromEntries(Object.entries(list).map(([t, f]) => [t, f.startsWith('data:') ? packed(f) : base + f])); return; } } catch { /* once more */ } finally { clearTimeout(timer); }
      }
    };
    return this.loaded = get().then(() => { if (url === this.url) this.ready = true; });
  }
  /** Call from a tap: a phone lets a page play sound only after one. */
  unlock() { this.audio.src = 'data:audio/wav;base64,UklGRiYAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQIAAAAAAA=='; this.audio.play().catch(() => {}); }
  /** On or off, also in the middle of a sentence: it goes on with the sentence that is there, the other way (Boaz, issue 96). */
  turn(on) { if (on === this.on) return; this.on = on; if (this.switched) this.switched(); if (!on) this.audio.pause(); }
  stop() { this.run++; if (this.cut) this.cut(); this.audio.pause(); }

  /** The one door for waiting: "say this and wait". With the voice: until the clip has ended. Without the voice, or without a clip: the time from pace.js. The caller doesn't know which. False: something else came. */
  async say(list) {
    this.stop();
    const run = this.run, cut = new Promise(r => { this.cut = r; }), here = () => run === this.run;
    for (const text of list) {
      for (let again = true; again;) {                                    // the voice was turned on or off: the same sentence once more, the other way
        const switched = new Promise(r => { this.switched = () => r(true); }), mine = this.now = {}, still = () => here() && this.now === mine;
        if (this.on && !this.ready) {
          await Promise.race([this.loaded, cut, switched, later(400)]);              // a moment is not worth a word
          if (still() && this.on && !this.ready) { this.onSentence(LOADING); await Promise.race([this.loaded, cut, switched]); }
          if (!here()) return false;
        }
        this.onSentence(text);
        again = await Promise.race([this.one(text, still), cut, switched]) === true;
        if (!here()) return false;
      }
    }
    return true;
  }
  /** One sentence: its clip, a second try, or the time to read it. */
  async one(text, still) {
    const src = this.on && this.clips[T(text)];
    if (src && (await this.clip(src) || still() && await this.clip(src)) || !still()) return;
    const speed = this.speed;
    for (let left = this.time(text), t = performance.now(); left > 0 && still();) { await later(Math.max(4, Math.min(50, left / speed()))); const now = performance.now(); if (!this.held()) left -= (now - t) * speed(); t = now; }
  }
  /** Without the voice: how long a sentence waits, how fast that time goes, and is it held just now? The page sets them. */
  time = timeFor; speed = () => 1; held = () => false;
  /** Plays a clip; false: it can't be played here. */
  clip(src) { return new Promise(r => { const a = this.audio; a.onended = () => r(true); a.onerror = () => r(false); a.onpause = () => { if (!a.ended) r(true); }; a.src = src; a.play().catch(e => r(e.name === 'AbortError')); }); }
}
/** A clip that is packed in the index itself (build/preview.py). */
const packed = uri => URL.createObjectURL(new Blob([Uint8Array.from(atob(uri.split(',')[1]), c => c.charCodeAt(0))], { type: 'audio/mpeg' }));
/** Written -> spoken: Fw' -> F W prime, r -> small R, Dw2 -> D W 2 */
export function spoken(text) {
  return text.replace(/\b(?:([UDFBLRMES])(w?)|([udfblr]|[yz]))(['2]?)(?=[\s.,:]|$)/g, (_, big, w, small, t) => (small ? ('yz'.includes(small) ? small.toUpperCase() : 'small ' + small.toUpperCase()) : big + (w ? ' W' : '')) + (t === "'" ? ' prime' : t ? ' 2' : '')).replace(/3x3/g, '3 by 3');
}
