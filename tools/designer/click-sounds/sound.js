// The sound of one turn of a layer, calculated: no recording, no licence, nothing to load.
// turnSound(kind, ms, seed, rate) -> Float32Array: the sound of a turn that takes ms. It starts with the turn; the click comes at CLICK_AT, when the layer looks closed.
const CLICK_AT = .94;
const KINDS = {
  // slide: loudness of the rubbing while the layer moves, band: its pitch; grain: how scratchy. hits: [ms after the click, loudness]. tones: [pitch, loudness, ms until it is gone]. start: a small click when the layer lets go
  soft: { slide: 0, band: 0, grain: 0, hits: [[0, 1]], tones: [[1250, .8, 9], [2100, .4, 6]], snap: .25, start: 0 },
  speed: { slide: .05, band: 2600, grain: .25, hits: [[0, 1], [7, .45], [17, .22]], tones: [[880, .55, 15], [1720, .6, 11], [2950, .45, 8], [4300, .25, 5]], snap: .6, start: .12 },
  classic: { slide: .15, band: 1500, grain: .85, hits: [[0, 1], [11, .6], [26, .35], [39, .15]], tones: [[410, .8, 26], [760, .7, 20], [1380, .5, 14], [2300, .3, 8]], snap: .5, start: .3 },
  magnet: { slide: .02, band: 3400, grain: .1, hits: [[0, 1], [13, .75]], tones: [[1500, .4, 7], [3100, .7, 7], [5200, .45, 4]], snap: .8, start: .38 },
  // the second round: variants of the soft tick (Boaz, 2027-01-01: "Give me more variants", "of the soft click sound, the D")
  soft1: { slide: 0, band: 0, grain: 0, hits: [[0, 1]], tones: [[780, .9, 12], [1350, .35, 7]], snap: .15, start: 0 },
  soft2: { slide: 0, band: 0, grain: 0, hits: [[0, 1]], tones: [[2000, .7, 7], [3300, .4, 4]], snap: .25, start: 0 },
  soft3: { slide: 0, band: 0, grain: 0, hits: [[0, 1]], tones: [[1300, .6, 3.5], [2300, .4, 2.5]], snap: .35, start: 0 },
  soft4: { slide: 0, band: 0, grain: 0, hits: [[0, 1]], tones: [[1150, .8, 24], [2050, .25, 12]], snap: .15, start: 0 },
  soft5: { slide: 0, band: 0, grain: 0, hits: [[0, 1], [32, .5]], tones: [[1250, .8, 8], [2100, .4, 5]], snap: .25, start: 0 },
  soft6: { slide: .07, band: 1900, grain: .1, hits: [[0, 1]], tones: [[1250, .8, 9], [2100, .4, 6]], snap: .25, start: 0 },
  soft7: { slide: 0, band: 0, grain: 0, hits: [[0, 1]], tones: [[430, .9, 11], [820, .5, 7]], snap: .06, start: 0 },
  soft8: { slide: 0, band: 0, grain: 0, hits: [[0, 1]], tones: [[1250, .5, 8], [2700, .5, 6], [4400, .3, 4]], snap: .7, start: 0 },
};
function turnSound(kind, ms, seed = 1, rate = 44100) {
  const k = KINDS[kind], n = Math.ceil((ms * CLICK_AT + 190) / 1000 * rate), out = new Float32Array(n);
  let s = seed * 7919 + 13; const rnd = () => (s = (s * 48271) % 2147483647) / 2147483647, near = (v, by) => v * (1 + (rnd() * 2 - 1) * by);      // each seed a little different, as real turns are
  const hit = (at, loud) => {
    const from = Math.round(at / 1000 * rate), tones = k.tones.map(([f, a, d]) => [near(f, .05) * 2 * Math.PI / rate, near(a, .2), near(d, .15) / 1000 * rate]);
    for (let i = 0; i < .15 * rate && from + i < n; i++) {
      let v = (rnd() * 2 - 1) * k.snap * Math.exp(-i / (.0016 * rate));
      for (const [w, a, d] of tones) v += a * Math.sin(w * i) * Math.exp(-i / d);
      out[from + i] += v * loud * Math.min(1, i / (.0004 * rate));
    }
  };
  if (k.slide) {                                                     // rubbing: noise through a band, as loud as the layer is fast
    const w = 2 * Math.PI * near(k.band, .08) / rate, al = Math.sin(w) / 1.8, a0 = 1 + al; let x1 = 0, x2 = 0, y1 = 0, y2 = 0, scratch = 1, left = 0;
    for (let i = 0, m = ms / 1000 * rate; i < m && i < n; i++) {
      const f = i / m, x = rnd() * 2 - 1, y = (al * (x - x2) + 2 * Math.cos(w) * y1 - (1 - al) * y2) / a0; x2 = x1; x1 = x; y2 = y1; y1 = y;
      if (--left < 0) { left = (.002 + rnd() * .012) * rate; scratch = 1 - k.grain * rnd(); }
      out[i] += y * k.slide * 4 * f * (1 - f) * scratch * 3;
    }
  }
  if (k.start) hit(ms * .05, k.start);
  for (const [after, loud] of k.hits) hit(ms * CLICK_AT + near(after, .25), near(loud, .12));
  let top = 0; for (const v of out) top = Math.max(top, Math.abs(v)); for (let i = 0; i < n; i++) out[i] *= .8 / top;
  return out;
}
/** The clicks in a recording: [Float32Array], each cut out with its loudest place at the same moment (lead ms after its start). */
function clicksIn(data, rate, lead = 40, most = 6) {
  const step = Math.round(.005 * rate), e = []; for (let i = 0; i + step <= data.length; i += step) { let t = 0; for (let j = 0; j < step; j++) t = Math.max(t, Math.abs(data[i + j])); e.push(t); }
  const top = e.reduce((a, b) => Math.max(a, b), 0); if (top < .01) return [];
  const peaks = e.map((v, i) => [v, i]).filter(([v]) => v > top * .45).sort((a, b) => b[0] - a[0]), take = [];
  for (const [, i] of peaks) if (take.length < most && take.every(j => Math.abs(i - j) > 50)) take.push(i);          // 50 steps: 250 ms
  return take.sort((a, b) => a - b).map(i => {
    const from = i * step - Math.round(lead / 1000 * rate), len = Math.round((lead + 200) / 1000 * rate), c = new Float32Array(len), fade = .01 * rate; let m = 0;
    for (let j = 0; j < len; j++) { c[j] = (data[from + j] || 0) * Math.min(1, j / fade, (len - j) / (fade * 4)); m = Math.max(m, Math.abs(c[j])); }
    for (let j = 0; j < len; j++) c[j] *= .8 / (m || 1); return c;
  });
}
if (typeof module !== 'undefined') module.exports = { turnSound, clicksIn, KINDS, CLICK_AT };
