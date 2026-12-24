// Says sentences one after the other: a recorded clip if there is one (voice/index.json: sentence -> file), else the phone's own voice.
export class Voice {
  constructor(onSentence) { this.on = true; this.run = 0; this.clips = {}; this.audio = new Audio(); this.onSentence = onSentence; }
  async load(url) { try { const r = await fetch(url); if (r.ok) { this.clips = await r.json(); this.base = url.replace(/[^/]*$/, ''); } } catch { /* no clips: the phone's voice */ } }
  /** Call from a tap: a phone lets a page speak only after one. */
  unlock() { if (window.speechSynthesis) speechSynthesis.speak(new SpeechSynthesisUtterance('')); }
  stop() { this.run++; this.audio.pause(); if (window.speechSynthesis) speechSynthesis.cancel(); }

  async say(list) {
    this.stop();
    const run = this.run;
    for (const text of list) {
      this.onSentence(text);
      const least = new Promise(r => setTimeout(r, this.on ? 0 : 900 + text.length * 45));      // no voice: time to read the subtitle
      if (this.on) await (this.clips[text] ? this.clip(this.base + this.clips[text]) : this.phone(text));
      await least;
      if (run !== this.run) return false;
    }
    return true;
  }
  clip(src) { return new Promise(r => { const a = this.audio; a.onended = a.onerror = a.onpause = r; a.src = src; a.play().catch(r); }); }
  phone(text) {
    const wait = 1200 + text.length * 90;
    if (!window.speechSynthesis) return new Promise(r => setTimeout(r, wait));
    return new Promise(r => {
      const u = new SpeechSynthesisUtterance(spoken(text)), v = speechSynthesis.getVoices().filter(x => /^en/i.test(x.lang));
      u.lang = 'en-US'; u.voice = v.find(x => /premium|enhanced|natural|google/i.test(x.name)) || v.find(x => x.default) || v[0] || null; u.rate = .95;
      u.onend = u.onerror = r; setTimeout(r, wait * 2);
      speechSynthesis.speak(u);
    });
  }
}
/** Written -> spoken: Fw' -> F W prime, r -> small R, Dw2 -> D W 2 */
export function spoken(text) {
  return text.replace(/\b(?:([UDFBLR])(w?)|([udfblr]|y))(['2]?)(?=[\s.,:]|$)/g, (_, big, w, small, t) => (small ? (small === 'y' ? 'Y' : 'small ' + small.toUpperCase()) : big + (w ? ' W' : '')) + (t === "'" ? ' prime' : t ? ' 2' : ''));
}
