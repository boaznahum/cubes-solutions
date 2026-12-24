// The solution as a service for stress.py: one line in = the 16 views of a cube (4 sides x 4 Dw), one line out = what src/engine.js says.
//   node ask.mjs PAGE.html
import fs from 'node:fs';
import readline from 'node:readline';
import { readPage } from '../src/page.js';
import { search } from '../src/engine.js';
const { cases } = readPage(fs.readFileSync(process.argv[2], 'utf8'));
for await (const line of readline.createInterface({ input: process.stdin })) {
  const views = JSON.parse(line), { fit } = search(cases, (side, dw) => views[side * 4 + dw]);
  process.stdout.write(JSON.stringify(fit && { side: fit.side, dw: fit.dw, colour: fit.colour, number: fit.fit.number, mirror: fit.fit.mirror, ...fit.fit.picture }) + '\n');
}
