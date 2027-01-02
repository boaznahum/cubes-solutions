// What Step 3 says and turns: for the ready cubes and 400 random ones, how many lessons' turns per page, which moves,
// and in how many solves "first four" / "last four" is said (PLAN.md line 10).   node tools/polaris-cube/step3_says.mjs
import fs from 'node:fs';
const A = new URL('../../apps/polaris-cube/src/', import.meta.url).pathname;
const { lesson, LESSONS } = await import(A + 'lesson.js'), { script } = await import(A + 'script.js'), { ready } = await import(A + 'bank.js'), { mix } = await import(A + 'live.js'), { step, solved } = await import(A + 'cube.js'), { OPEN, CLOSE } = await import(A + 'way.js');
for (const n in LESSONS) console.log(n, lesson(n).map(s => `${s.id || s.title}:${s.turn.length}/${s.acts.filter(a => a.marks).length}`).join(' | '));
let seed = 5; const rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647;
const cubes = JSON.parse(fs.readFileSync(A + '../cubes.json')).map(ready);
for (let n = 0; n < 400; n++) cubes.push([OPEN, ...mix(3 + n % 30, rnd)].reduce((c, m) => step(c, m).next, solved()));
const seen = {}, parts = {}; let adv = {};
for (const way of ['beginner', 'advanced']) for (const c of cubes) {
  const st = script(c, way, {});
  for (const s of st) {
    for (const m of s.turn) { const k = `${way} ${s.stage} ${m.kind} ${m.kind === 'all' ? '' : m.what}`; seen[k] = (seen[k] || 0) + 1; }
    if (s.stage === 'leaves') for (const a of s.acts) { const t = a.say || a; if (/first four|last four|first 4/i.test(t)) parts[way + ' ' + t] = (parts[way + ' ' + t] || 0) + 1; }
    if (s.stage === 'stars') for (const a of s.acts) { const t = a.say || a; if (/last four/i.test(t)) parts[way + ' ' + t] = 1; }
  }
}
console.log(seen); console.log(parts);
// the beginning of the leaves: does every solve say which four
let no = { first: 0, last: 0 }, cnt = 0;
for (const way of ['beginner', 'advanced']) for (const c of cubes) { const st = script(c, way, {}).filter(s => s.stage === 'leaves' && s.count !== null); const t = st.flatMap(s => s.acts.map(a => a.say || a)); const f = t.findIndex(x => /First the four corners/.test(x)), l = t.findIndex(x => /now the last four/.test(x)); cnt++; if (f < 0) no.first++; if (l < 0) no.last++; no[way + ' firstNoTurnHold'] ||= 0; }
console.log(cnt, no);
