// Does every link of the app into the guide have its place there?   node test/links.mjs
import fs from 'node:fs';
import { STAGES } from '../src/guide.js';
const read = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), guide = read('../../../guides/skewb/index.html');
const to = new Set(Object.values(STAGES).map(s => s[2])); for (const f of ['../index.html', '../src/app.js']) for (const [, id] of read(f).matchAll(/guides\/skewb\/#([\w-]+)/g)) to.add(id);
const none = [...to].filter(id => !guide.includes(`id="${id}"`));
console.log(none.length ? `not in the guide: ${none.join(', ')}` : `${to.size} places in the guide, all there`); process.exit(none.length ? 1 : 0);
