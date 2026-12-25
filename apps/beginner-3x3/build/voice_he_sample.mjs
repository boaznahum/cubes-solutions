// A short Hebrew sample, to hear which spelling the voice says best: each sentence in three spellings, FILE.m4a|words.   node build/voice_he_sample.mjs > voice/he-sample.txt
// A: no vowel points. B: points only on the words where masculine or feminine hangs on them. C: all points.
import { HE, spoken } from '../src/he.js';
const TRY = ['White faces the front.', 'The white face is on top, the red face is in front.', 'Now the white and red edge: orange.', 'Its place is at the top, in front: cyan.',
  'Half a turn of the front takes it straight up.', 'Now the edge goes up into its place.', 'Turn the whole cube, y: like U, so the right face comes to the front.', 'Two white edges are in their places already.', "R'.", 'U2.'];
const plain = t => spoken(t).replace(/[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]/g, '').replace(/קוביה/g, 'קובייה');
for (const [v, f] of [['A', plain], ['B', t => spoken(t, true)], ['C', t => spoken(t)]]) TRY.forEach((t, i) => console.log(`${v}-${String(i + 1).padStart(2, '0')}.m4a|${f(HE[t])}`));
