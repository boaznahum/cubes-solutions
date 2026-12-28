// Does a name stand twice in one table of texts? The second one silently replaces the first (0.6: "left" of the corners became the one of the stars).
//   node test/keys.mjs
import fs from 'fs';
/** The names that stand twice in one { } of a file. It reads the text itself: when the file runs, the first one is gone already. */
export function twice(text) {
  const out = [], open = []; let i = 0, last = '';
  const string = q => { for (i++; text[i] !== q; i++) { if (i > text.length) throw new Error('a string without its end'); if (text[i] === '\\') i++; else if (q === '`' && text[i] === '$' && text[i + 1] === '{') { let n = 1; for (i += 2; n; i++) { if ("'\"`".includes(text[i])) { string(text[i]); i--; continue; } n += (text[i] === '{') - (text[i] === '}'); } i--; } } i++; };
  const regex = () => { for (let set = false, k = ++i; ; i++) { if (i > text.length) throw new Error('a / without its end'); if (text[i] === '\\') i++; else if (text[i] === '[') set = true; else if (text[i] === ']') set = false; else if (text[i] === '/' && !set) { i++; return k; } } };
  while (i < text.length) {
    const c = text[i], now = open.at(-1);
    if (text.startsWith('//', i)) { while (i < text.length && text[i] !== '\n') i++; if (now && !text.slice(now.from, i).replace(/\/\/.*/g, '').trim()) now.from = i; continue; }
    if (text.startsWith('/*', i)) { i = text.indexOf('*/', i) + 2; continue; }
    if ("'\"`".includes(c)) string(c); else if (c === '/' && '(,=:[!&|?{'.includes(last)) regex();
    else {
      if ('{[('.includes(c)) open.push({ c, from: i + 1, keys: new Set() }); else if ('}])'.includes(c)) open.pop();
      else if (c === ',' && now) { now.from = i + 1; now.had = false; }
      else if (c === ':' && now?.c === '{' && !now.had) { const key = text.slice(now.from, i).trim().replace(/^(['"])(.*)\1$/s, '$2'); now.had = true; if (now.keys.has(key)) out.push(key); now.keys.add(key); }
      i++;
    }
    if (c.trim()) last = c;
  }
  return out;
}
const bad = []; if (twice("const a = { b: 'x, c: 1', c: [1, { b: 2 }], // b: 3\n 'd e': n => `${n ? 'f: ' : ''}`, [S.g]: /[:{]'/, b: 4, [S.g]: 5 };").join() !== 'b,[S.g]') bad.push('this test finds nothing');
for (const f of ['say', 'he', 'words', 'notes']) for (const k of twice(fs.readFileSync(new URL(`../src/${f}.js`, import.meta.url), 'utf8'))) bad.push(`${f}.js: ${k} stands twice`);
console.log(bad.length ? `WRONG ${bad.join('; ')}` : 'ok    no name stands twice'); process.exit(bad.length ? 1 : 0);
