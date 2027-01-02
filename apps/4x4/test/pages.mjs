// The three pages as the app reads them; a folder: the pages from there (stress.py broken), else the real ones
import fs from 'node:fs';
import { readPages } from '../src/page.js';
const real = name => new URL(`../../../guides/${name}/index.html`, import.meta.url);
export const texts = folder => Object.fromEntries(['4x4', 'big-cubes', 'beginner-3x3'].map(n => { const own = folder && `${folder}/${n}.html`; return [n, fs.readFileSync(own && fs.existsSync(own) ? own : real(n), 'utf8')]; }));
export const pages = folder => readPages(texts(folder));
