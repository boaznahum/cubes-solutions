// Says sentences one after the other with recorded clips (voice/index.json: sentence -> file). Never two voices (Boaz, 2026-12-24): a clip that is
// missing or doesn't load leaves its sentence to the subtitle. The phone's own voice speaks only when there are no clips at all, and then all of it.
import { spokenHe } from './he.js';
import { lang, T } from './words.js';

export class Voice {
  constructor(onSentence) { this.on = true; this.run = 0; this.clips = {}; this.audio = new Audio(); this.onSentence = onSentence; }
  async load(url) { this.clips = {}; const mine = this.url = url; try { const r = await fetch(url, { cache: 'no-cache' });      // always the newest list: an old one doesn't know the new sentences
    if (r.ok) { const base = url.replace(/[^/]*$/, ''); const list = await r.json(); if (mine === this.url) this.clips = Object.fromEntries(Object.entries(list).map(([t, f]) => [t, f.startsWith('data:') ? packed(f) : base + f])); } } catch { /* no clips: the phone's voice */ } }
  /** Call from a tap: a phone lets a page speak only after one. */
  unlock() {
    this.audio.src = 'data:audio/wav;base64,UklGRiYAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQIAAAAAAA=='; this.audio.play().catch(() => {});
    if (window.speechSynthesis) speechSynthesis.speak(new SpeechSynthesisUtterance(''));
  }
  stop() { this.run++; if (this.cut) this.cut(); this.audio.pause(); if (window.speechSynthesis) speechSynthesis.cancel(); }

  async say(list) {
    this.stop();
    const run = this.run, cut = new Promise(r => { this.cut = r; });
    for (const en of list) {
      const text = T(en);
      this.onSentence(en);
      const least = new Promise(r => this.on ? r() : read(text).then(r));
      if (this.on) {
        const src = this.clips[text];
        if (!Object.keys(this.clips).length) await Promise.race([this.phone(text), cut]);
        else if (!src || !(await this.clip(src)) && run === this.run && !(await this.clip(src)) && run === this.run) await Promise.race([read(text), cut]);      // a second try, then only the subtitle
      }
      await Promise.race([least, cut]);
      if (run !== this.run) return false;
    }
    return true;
  }
  /** Plays a clip; false: it can't be played here (then the phone's voice says the sentence). */
  clip(src) { return new Promise(r => { const a = this.audio; a.onended = () => r(true); a.onerror = () => r(false); a.onpause = () => { if (!a.ended) r(true); }; a.src = src; a.play().catch(e => r(e.name === 'AbortError')); }); }
  phone(text) {
    const wait = 1200 + text.length * 90;
    if (!window.speechSynthesis) return new Promise(r => setTimeout(r, wait));
    return new Promise(r => {
      const u = new SpeechSynthesisUtterance(lang === 'he' ? spokenHe(text) : spoken(text)), v = speechSynthesis.getVoices().filter(x => (lang === 'he' ? /^(he|iw)/i : /^en/i).test(x.lang));
      u.lang = lang === 'he' ? 'he-IL' : 'en-US'; u.voice = v.find(x => /premium|enhanced|natural|google/i.test(x.name)) || v.find(x => x.default) || v[0] || null; u.rate = .95;
      u.onend = r; u.onerror = () => setTimeout(r, wait * .6); setTimeout(r, wait * 2);      // no voice after all: time to read
      speechSynthesis.speak(u);
    });
  }
}
/** No voice: time to read the subtitle. */
const read = text => new Promise(r => setTimeout(r, 900 + text.length * 45));
/** A clip that is packed in the index itself (build/preview.py). */
const packed = uri => URL.createObjectURL(new Blob([Uint8Array.from(atob(uri.split(',')[1]), c => c.charCodeAt(0))], { type: 'audio/mpeg' }));
/** Written -> spoken: Fw' -> F W prime, r -> small R, Dw2 -> D W 2 */
export function spoken(text) {
  return text.replace(/\b(?:([UDFBLR])(w?)|([udfblr]|y))(['2]?)(?=[\s.,:]|$)/g, (_, big, w, small, t) => (small ? (small === 'y' ? 'Y' : 'small ' + small.toUpperCase()) : big + (w ? ' W' : '')) + (t === "'" ? ' prime' : t ? ' 2' : ''));
}
