// The solution of step 5 as a service for stress5.py: one line in = {stage, colours, mine, way} (bank.js's order), one line out = what src/engine5.js says.
//   node ask5.mjs PAGE.html PAGE-OF-THE-3x3.html
import fs from 'node:fs';
import readline from 'node:readline';
import { readFive, simple } from '../src/page.js';
import { next } from '../src/engine5.js';
import { ready } from '../src/bank.js';
import { spot } from '../src/cube.js';
const { cases } = readFive(...process.argv.slice(2, 4).map(f => fs.readFileSync(f, 'utf8'))), rules = { quick: cases, learn: simple(cases) };
for await (const line of readline.createInterface({ input: process.stdin })) {
  const { stage, colours, mine, way } = JSON.parse(line), c = ready({ colours, tiles: 'F33-F33' }).colours;      // only the colours: the solution never sees more
  const { rule, ...hit } = next(stage, rules[way], (at, face) => c[spot(at, face)], mine);
  process.stdout.write(JSON.stringify({ ...hit, case: rule && [rule.case, rule.at, rule.to, rule.shows, rule.top].filter(x => x !== undefined).join(' ') }) + '\n');
}
