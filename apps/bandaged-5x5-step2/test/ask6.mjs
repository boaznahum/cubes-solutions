// The solution of step 6 as a service for stress6.py: one line in = {colours (bank.js's order), mine}, one line out = what src/engine6.js says.
//   node ask6.mjs PAGE.html ALGS.json
import fs from 'node:fs';
import readline from 'node:readline';
import { readSix } from '../src/page.js';
import { next } from '../src/engine6.js';
import { ready } from '../src/bank.js';
const cases = readSix(fs.readFileSync(process.argv[2], 'utf8'), JSON.parse(fs.readFileSync(process.argv[3], 'utf8'))), times = (m, n) => Array(n).fill(m);
for await (const line of readline.createInterface({ input: process.stdin })) {
  const { colours, mine } = JSON.parse(line), cube = ready({ colours, tiles: 'F33-F33' }), seen = {};      // only the colours: the solution never sees more
  const see = (side, u) => { const c = seen[side * 4 + u] ||= cube.copy().turn([...times('y', side), ...times('U', u)].join(' ')).colours; return id => c[id]; };
  const hit = next(cases, see, mine);
  process.stdout.write(JSON.stringify({ ...hit, case: hit.case?.id, moves: hit.do === 'case' ? hit.case.moves.split(' ') : hit.moves }) + '\n');
}
