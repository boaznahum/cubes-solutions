// Every sentence the Polaris app says, without walking it: its lessons, then the guiding of one ready cube (default: the last of the bank).
// For the auditor, to read the app's words against the guide's. The steps come from the app's own code.
// Run:  node tools/polaris-cube/audit_said.mjs [NUMBER of the ready cube, from 1]
import fs from 'fs';
const app = new URL('../../apps/polaris-cube/', import.meta.url);
const { script } = await import(new URL('src/script.js', app)), { ready } = await import(new URL('src/bank.js', app)), { lesson, LESSONS } = await import(new URL('src/lesson.js', app));
const bank = JSON.parse(fs.readFileSync(new URL('cubes.json', app))), words = s => (s.acts || []).map(a => typeof a === 'string' ? a : a.say || '').filter(Boolean).join(' ');
for (const name of Object.keys(LESSONS)) { console.log(`\n##### Lesson: ${LESSONS[name][0]}`); for (const s of lesson(name)) console.log(`-- ${s.title} | ${words(s)}`); }
const c = process.argv[2] ? bank[process.argv[2] - 1] : bank.at(-1);
console.log(`\n##### Ready cube: ${c.name}`);
for (const s of script(ready(c), 'beginner')) console.log(`-- ${s.stage}: ${s.title} | ${words(s)}`);
