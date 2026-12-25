// Says sentences one after the other with recorded clips (voice/index.json: sentence -> file). Only this one voice (Boaz, 2026-12-24 and 25): the phone's
// own voice is never used. The first sentence waits until the list of the clips is there; a clip that is missing or doesn't load leaves its sentence to the subtitle.
const later = ms => new Promise(r => setTimeout(r, ms));
export class Voice {
  constructor(onSentence) { this.on = true; this.run = 0; this.clips = {}; this.audio = new Audio(); this.onSentence = onSentence; this.loaded = Promise.resolve(); }
  /** Three tries; after that there are only subtitles. */
  load(url) {
    const mine = this.list = {}; this.ready = false; this.clips = {};             // another language: its own list
    const base = url.replace(/[^/]*$/, ''), get = async () => {
      for (const wait of [0, 1000, 3000]) {
        await later(wait);
        try { const r = await fetch(url, { cache: 'no-cache' });      // always the newest list: an old one doesn't know the new sentences
          if (r.ok) { const l = await r.json(); if (mine === this.list) this.clips = Object.fromEntries(Object.entries(l).map(([t, f]) => [t, f.startsWith('data:') ? packed(f) : base + f])); return; } } catch { /* once more */ }
      }
    };
    this.loaded = get().then(() => { if (mine === this.list) this.ready = true; });
  }
  /** Call from a tap: a phone lets a page play sound only after one. */
  unlock() { this.audio.src = 'data:audio/wav;base64,UklGRiYAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQIAAAAAAA=='; this.audio.play().catch(() => {}); }
  /** On or off, also in the middle of a sentence: off goes on with the subtitles, from the sentence that is there, and no longer waits for the clips. */
  turn(on) { this.on = on; if (!on) { this.audio.pause(); if (this.quiet) this.quiet(); } }
  stop() { this.run++; if (this.cut) this.cut(); this.audio.pause(); }

  async say(list) {
    this.stop();
    const run = this.run, cut = new Promise(r => { this.cut = r; }), here = () => run === this.run;
    if (this.on && !this.ready) {
      const off = new Promise(r => { this.quiet = r; });               // turned off: nothing to wait for
      await Promise.race([this.loaded, cut, off, later(400)]);              // a moment is not worth a word
      if (here() && this.on && !this.ready) { this.onSentence('The voice is loading …'); await Promise.race([this.loaded, cut, off]); }
      if (!here()) return false;
    }
    for (const text of list) {
      this.onSentence(text);
      const src = this.on && this.clips[text];
      if (!src || !(await this.clip(src)) && here() && !(await this.clip(src)) && here()) await Promise.race([read(text), cut]);      // a second try, then only the subtitle
      if (here() && src && !this.on) await Promise.race([read(text), cut]);      // turned off in the middle: time to read it
      if (!here()) return false;
    }
    return true;
  }
  /** Plays a clip; false: it can't be played here. */
  clip(src) { return new Promise(r => { const a = this.audio; a.onended = () => r(true); a.onerror = () => r(false); a.onpause = () => { if (!a.ended) r(true); }; a.src = src; a.play().catch(e => r(e.name === 'AbortError')); }); }
}
/** No voice: time to read the subtitle. */
const read = text => later(900 + text.length * 45);
/** A clip that is packed in the index itself (build/preview.py). */
const packed = uri => URL.createObjectURL(new Blob([Uint8Array.from(atob(uri.split(',')[1]), c => c.charCodeAt(0))], { type: 'audio/mpeg' }));
/** Written -> spoken: R' -> R prime, U2 -> U 2, y' -> Y prime, x2 -> X 2 */
export function spoken(text) {
  return text.replace(/\b([UDFBLRE]|[xy])(['2]?)(?=[\s.,:]|$)/g, (_, m, t) => m.toUpperCase() + (t === "'" ? ' prime' : t ? ' 2' : ''));
}
