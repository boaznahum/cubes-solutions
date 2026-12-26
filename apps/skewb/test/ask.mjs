// The app's solution for the stress test: a line of JSON in {step, squares, mine}, one out.   node test/ask.mjs PAGE.html
import fs from 'node:fs';
import readline from 'node:readline';
import { Cube } from '../src/cube.js';
import { next } from '../src/engine.js';
import { readPage } from '../src/page.js';
const { cases } = readPage(fs.readFileSync(process.argv[2], 'utf8'));
for await (const line of readline.createInterface({ input: process.stdin })) {
  const { step, squares, mine } = JSON.parse(line), cube = new Cube(squares);
  console.log(JSON.stringify(next(step, cases, (at, face) => cube.see(at, face), mine)));
}
