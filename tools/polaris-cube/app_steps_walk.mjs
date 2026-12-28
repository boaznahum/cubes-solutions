// What each ready cube of the Polaris app goes through: the number of steps in each stage, and the first sentences of the last cube.
// The steps come from the app's own code, which the guide's model checks. Run:   node tools/polaris-cube/app_steps_walk.mjs
import fs from 'fs';
const app = new URL('../../apps/polaris-cube/', import.meta.url);
const { script } = await import(new URL('src/script.js', app)), { ready } = await import(new URL('src/bank.js', app));
const bank = JSON.parse(fs.readFileSync(new URL('cubes.json', app)));
for (const c of bank) {
  const n = {};
  for (const s of script(ready(c), 'beginner')) n[s.stage] = (n[s.stage] || 0) + 1;
  console.log(c.name, JSON.stringify(n));
}
const said = script(ready(bank.at(-1)), 'beginner').flatMap(s => s.acts || []).map(a => typeof a === 'string' ? a : a.say);
console.log(said.filter(Boolean).slice(0, 25).join('\n'));
