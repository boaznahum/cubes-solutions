// The solution as a service for stress.py: one line in = {step, squares, mine}, one line out = what src/engine.js says.   node ask.mjs PAGE.html
import fs from 'node:fs';
import readline from 'node:readline';
import { readPage } from '../src/page.js';
import { next } from '../src/engine.js';
import { Cube } from '../src/cube.js';
const { cases } = readPage(fs.readFileSync(process.argv[2], 'utf8'));
for await (const line of readline.createInterface({ input: process.stdin })) {
  const { step, squares, mine } = JSON.parse(line), cube = new Cube(squares);
  process.stdout.write(JSON.stringify(next(step, cases, (at, f) => cube.see(at, f), mine)) + '\n');
}
