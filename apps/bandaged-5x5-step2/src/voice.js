// Says sentences one after the other: a recorded clip if there is one (voice/index.json: sentence -> file), else the phone's own voice.
export class Voice {
  constructor(onSentence) { this.on = true; this.run = 0; this.clips = {}; this.audio = new Audio(); this.onSentence = onSentence; }
  async load(url) { try { const r = await fetch(url); if (r.ok) { const base = url.replace(/[^/]*$/, ''); this.clips = Object.fromEntries(Object.entries(await r.json()).map(([t, f]) => [t, f.startsWith('data:') ? packed(f) : base + f])); } } catch { /* no clips: the phone's voice */ } }
  /** Call from a tap: a phone lets a page speak only after one. */
  unlock() {
    this.audio.src = 'data:audio/wav;base64,UklGRiYAAABXQVZFZm10IBAAAAABAAEAQB8AAIA+AAACABAAZGF0YQIAAAAAAA=='; this.audio.play().catch(() => {});
    if (window.speechSynthesis) speechSynthesis.speak(new SpeechSynthesisUtterance(''));
  }
  stop() { this.run++; if (this.cut) this.cut(); this.audio.pause(); if (window.speechSynthesis) speechSynthesis.cancel(); }

  async say(list) {
    this.stop();
    const run = this.run, cut = new Promise(r => { this.cut = r; });
    for (const text of list) {
      this.onSentence(text);
      const least = new Promise(r => setTimeout(r, this.on ? 0 : 900 + text.length * 45));      // no voice: time to read the subtitle
      if (this.on) { if (!this.clips[text] || !(await this.clip(this.clips[text])) && run === this.run) await Promise.race([this.phone(text), cut]); }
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
      const u = new SpeechSynthesisUtterance(spoken(text)), v = speechSynthesis.getVoices().filter(x => /^en/i.test(x.lang));
      u.lang = 'en-US'; u.voice = v.find(x => /premium|enhanced|natural|google/i.test(x.name)) || v.find(x => x.default) || v[0] || null; u.rate = .95;
      u.onend = r; u.onerror = () => setTimeout(r, wait * .6); setTimeout(r, wait * 2);      // no voice after all: time to read
      speechSynthesis.speak(u);
    });
  }
}
/** A clip that is packed in the index itself (build/preview.py). */
const packed = uri => URL.createObjectURL(new Blob([Uint8Array.from(atob(uri.split(',')[1]), c => c.charCodeAt(0))], { type: 'audio/mpeg' }));
/** Written -> spoken: Fw' -> F W prime, r -> small R, Dw2 -> D W 2 */
export function spoken(text) {
  return text.replace(/\b(?:([UDFBLR])(w?)|([udfblr]|y))(['2]?)(?=[\s.,:]|$)/g, (_, big, w, small, t) => (small ? (small === 'y' ? 'Y' : 'small ' + small.toUpperCase()) : big + (w ? ' W' : '')) + (t === "'" ? ' prime' : t ? ' 2' : ''));
}
