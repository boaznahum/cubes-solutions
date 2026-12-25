// The solution of steps 3 and 4 as a service for stress34.py: one line in = {step, colours} (bank.js's order), one line out = what src/engine34.js says.
//   node ask34.mjs PAGE.html ALGS.json
import fs from 'node:fs';
import readline from 'node:readline';
import { readLater } from '../src/page.js';
import { step3, step4 } from '../src/engine34.js';
import { ready } from '../src/bank.js';
const later = readLater(fs.readFileSync(process.argv[2], 'utf8'), JSON.parse(fs.readFileSync(process.argv[3], 'utf8'))), times = (m, n) => Array(n).fill(m);
for await (const line of readline.createInterface({ input: process.stdin })) {
  const { step, colours } = JSON.parse(line), cube = ready({ colours, tiles: 'F33-F33' });      // only the colours: the solution never sees more
  const see = (side, uw) => { const c = cube.copy().turn([...times('y', side), ...times('Uw', uw)].join(' ')); return id => c.colours[id]; };
  const hit = (step === 3 ? step3 : step4)(later[step], see);
  process.stdout.write(JSON.stringify(hit && { ...hit, case: hit.case?.id, moves: hit.case?.moves }) + '\n');
}
