// The rules of steps 1 to 6, read from the guide's page itself: its text (HTML) in, cases out. Nothing is added here.
// Used by the app when it opens (so it follows the page), by the build (data/rules.json) and by the tests.

const plain = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();

export function readPage(html) {
  const a = html.indexOf('<h2 id="step2">'), b = html.indexOf('<h2 id="step3">');
  if (a < 0 || b < a) throw new Error('step 2 is not on the page');
  const part = html.slice(a, b), cases = [];
  for (const [, text] of part.matchAll(/<section class="s2-case[^>]*>(.*?)<\/section>/gs)) {
    const head = /<h4 id="step2-p(\d+)" data-colour="(\w+)">(.*?)<\/h4>/s.exec(text), rank = /<span class="s2-rank">(.*?)<\/span>/.exec(head[3]);
    const pics = [...text.matchAll(/<img ([^>]*data-tile[^>]*)>/g)].map(([, t]) => {
      const d = Object.fromEntries([...t.matchAll(/([\w-]+)="([^"]*)"/g)].map(([, k, v]) => [k, plain(v)]));
      const known = ['data-tile', 'data-red', 'data-free', 'data-alsofree', 'data-occupied', 'data-moves'], odd = Object.keys(d).filter(k => k.startsWith('data-') && !known.includes(k));
      if (odd.length) throw new Error(`case ${head[1]}: the page has a new kind of mark: ${odd}`);
      return { tile: d['data-tile'], free: d['data-free'] || null, alsofree: d['data-alsofree'] || null, occupied: d['data-occupied'] || null, red: d['data-red'] ? d['data-red'].split(', ') : [], moves: d['data-moves'], picture: d.src };
    });
    if (pics.length !== 2) throw new Error(`case ${head[1]}: not two pictures`);
    cases.push({ number: +head[1], colour: head[2], title: plain(head[3].replace(/<span class="s2-n">.*?<\/span>/, '').replace(/<span class="s2-rank">.*?<\/span>/, '')), rank: rank ? rank[1] : '', text: [...text.matchAll(/<p>(.*?)<\/p>/gs)].map(m => plain(m[1].replace(/<br>/g, ' '))).join(' '), pictures: pics });
  }
  const r = part.indexOf('<h3 id="step2-recipe">'), s = part.indexOf('<h3 id="step2-colours">');
  if (!cases.length || r < 0 || s < r) throw new Error('the recipe or the cases are not where they were');
  return { recipe: plain(part.slice(r, s)), cases };
}

/** Steps 3 and 4 (and 1, 5 and 6, if the page of the 3x3 is given; to = 5: without step 6; from = 2: without step 1): the cases that stand on the page (its data-alg marks) with the condition that algs.json has for each. {3: [...], 4: [...], words: {3, 4}} */
export function readLater(html, algs, three = null, to = 6, from = 1) {
  const out = { words: {} };
  for (const step of [3, 4]) {
    const a = html.indexOf(`<h2 id="step${step}">`), b = html.indexOf(`<h2 id="step${step + 1}">`), part = html.slice(a, b), found = new Map();
    if (a < 0 || b < a) throw new Error(`step ${step} is not on the page`);
    for (const [, text, id, secret, moves] of part.matchAll(/<figcaption>([^<]*?): <code data-alg="([\w-]+):(\w+)">(.*?)<\/code>/g)) found.set(id, { id, secret, title: plain(text), moves: plain(moves) });
    for (const [, id, secret, moves] of part.matchAll(/<code data-alg="([\w-]+):(\w+)">(.*?)<\/code>/g)) {
      const c = found.get(id), rule = algs.cases.find(x => x.id === id);
      if (!c || !rule || rule.secret !== secret || c.secret !== secret || rule.moves !== plain(moves) || c.moves !== rule.moves) throw new Error(`step ${step}: ${id} is not the same everywhere`);
      c.check = rule.conditions.check;
    }
    if (algs.cases.some(x => x.step === String(step) && !found.has(x.id))) throw new Error(`step ${step}: a case is not on the page`);
    out[step] = [...found.values()].map(({ id, title, moves, check }) => ({ id, title, moves, check }));
    out.words[step] = plain(part.slice(part.indexOf('<ol>'), part.indexOf('</ol>'))) + (step === 3 ? ' ' + plain(/<p><strong>Two swaps at once<\/strong>.*?<\/p>/s.exec(part)[0]) : '');
  }
  if (three && from < 2) { out[1] = readOne(html, three); Object.assign(out.words, out[1].words); }
  if (three) { out[5] = readFive(html, three); Object.assign(out.words, out[5].words); }
  if (three && to > 5) { out[6] = readSix(html, algs); Object.assign(out.words, out[6].words); }
  return out;
}

// ---- step 6: 6a, 6b and 6c, in the same way as steps 3 and 4. {'6a': [...], '6b': [...], '6c': [...], words}
export function readSix(html, algs) {
  const out = { words: {} };
  for (const step of ['6a', '6b', '6c']) {
    const a = html.indexOf(`<h3 id="step${step}">`), b = step === '6c' ? html.indexOf('<h2 ', a) : html.indexOf('<h3 ', a + 5), part = html.slice(a, b), found = [];
    if (a < 0 || b < a) throw new Error(`step ${step} is not on the page`);
    const titles = new Map([...part.matchAll(/<figcaption>([^<]*?): <code data-alg="([\w-]+):\w+">/g)].map(([, text, id]) => [id, plain(text)]));
    for (const [, id, secret, text] of part.matchAll(/<code data-alg="([\w-]+):(\w+)">(.*?)<\/code>/g)) {
      const rule = algs.cases.find(x => x.id === id), moves = plain(text);
      if (!rule || rule.step !== step || rule.secret !== secret || rule.moves !== moves) throw new Error(`step ${step}: ${id} is not the same everywhere`);
      found.push({ id, title: titles.get(id) || rule.name, moves, check: rule.conditions.check });
    }
    if (algs.cases.some(x => x.step === step && !found.some(c => c.id === x.id))) throw new Error(`step ${step}: a case is not on the page`);
    out[step] = found;
    out.words[step] = plain(part.replace(/<figure.*?<\/figure>/gs, '').replace(/<code data-alg[^>]*>.*?<\/code>/g, '…'));
  }
  return out;
}

// ---- step 5: the bandaged guide sends the reader to the beginner 3x3 guide, steps 3 to 6, "every letter gets a w"
const SECTIONS = ['middle', 'yellow-cross', 'corner-places', 'twist'], MARKS = ['case', 'at', 'shows', 'to', 'top', 'do', 'times'], MOVES = /^([UDLRFB]w?|y)['2]?( ([UDLRFB]w?|y)['2]?)*$/;
/** The moves of one text, in parts: "(R' D' R D) ×2" -> two parts of four moves */
function written(text) {
  const m = /^\(([^)]*)\) ×(\d)$/.exec(text), moves = m ? m[1] : text;
  if (!MOVES.test(moves)) throw new Error('these are no moves: ' + text);
  return Array(m ? +m[2] : 1).fill(moves.split(' '));
}
/** The cases of these steps of the 3x3 guide {section, case, at, shows, to, top, parts, moves}, its moves with a w, and in words[section] the text that the solution follows as code. */
function readThree(three, sections, words) {
  const cases = [];
  for (const section of sections) {
    const from = three.indexOf(`<h2 id="${section}">`), to = three.indexOf('<h2 ', from + 5), part = three.slice(from, to);
    if (from < 0 || to < 0) throw new Error(`the step "${section}" is not on the page of the 3x3`);
    for (const [, tag, marks, text] of part.matchAll(/<(\w+)((?: data-\w+="[^"]*")+)>(.*?)<\/\1>/gs)) {
      const c = { section };
      for (const [, k, v] of marks.matchAll(/data-(\w+)="([^"]*)"/g)) { if (!MARKS.includes(k)) throw new Error(`the page has a new kind of mark: data-${k}`); c[k] = v; }
      const codes = [...text.matchAll(/<code>(.*?)<\/code>|\bswap\b/gs)].map(m => (m[1] ? written(plain(m[1])) : ['swap']));
      c.parts = c.do ? null : tag === 'code' || tag === 'pre' ? written(plain(text)) : codes.flat();
      cases.push(c);
    }
    words[section] = plain(part.replace(/<figure>.*?<\/figure>/gs, '').replace(/<(code|pre) data-case[^>]*>.*?<\/\1>/gs, '…').replace(/(<(?:td|li|span) data-case[^>]*>)(.*?)(<\/(?:td|li|span)>)/gs, (_, x, t, y) => x + t.replace(/<code>.*?<\/code>/g, '…') + y));
  }
  const swap = cases.find(c => c.case === 'swap');
  for (const c of cases) if (c.parts) c.parts = c.parts.flatMap(m => (m === 'swap' ? swap.parts : [m]));
  for (const c of cases) if (c.do) {
    const [name, at, ...rest] = c.do.split(' '), same = cases.find(x => x.case === name && x.at === at && (x.to === rest[0] || x.shows === rest.join(' ')));
    if (!same) throw new Error(`the page of the 3x3 has no "${c.do}"`);
    c.parts = Array(+(c.times || 1)).fill(same.parts).flat();
  }
  for (const c of cases) { c.parts = c.parts.map(p => p.map(m => m.replace(/^[UDLRFB]/, '$&w'))); c.moves = c.parts.flat(); }
  return cases;
}
/** Step 1, {cases, words}: the 3x3 guide's white cross and white corners. words[1]: what the bandaged page says about them. */
export function readOne(html, three) {
  const a = html.indexOf('<h2 id="step1">'), b = html.indexOf('<h2 id="step2">'), own = html.slice(a, b), words = {};
  if (a < 0 || b < a) throw new Error('step 1 is not on the page');
  words[1] = plain(own.slice(own.indexOf('<ol>'), own.indexOf('</ol>')));
  return { cases: readThree(three, ['cross', 'corners'], words), words };
}
/** Step 5, {cases, words}: every case of the 3x3 guide from its middle layer on. Each row of moves must stand on the bandaged page's step 5 too. words[5]: that page's text. */
export function readFive(html, three) {
  const a = html.indexOf('<h2 id="step5">'), b = html.indexOf('<h2 id="step6">'), own = html.slice(a, b), words = {};
  if (a < 0 || b < a) throw new Error('step 5 is not on the page');
  const rows = [...own.matchAll(/<code data-alg="s5-[\w-]+:\w+">(.*?)<\/code>/g)].map(m => written(plain(m[1])).flat().join(' '));
  words[5] = plain(own.slice(own.indexOf('<ol>')).replace(/<code data-alg[^>]*>.*?<\/code>/g, '…'));
  const cases = readThree(three, SECTIONS, words);
  for (const c of cases) if (c.case !== 'twist' && c.parts.some(p => p.length > 1 && !rows.includes(p.join(' '))) || c.case === 'twist' && !rows.includes(c.parts.slice(0, 2).flat().join(' '))) throw new Error(`step 5: ${c.case} is not the same on both pages`);
  return { cases, words };
}
/** Step by step has one sequence for one job (Boaz, 2026-12-24 and 25): for the cross only the one of the L, F U R U' R' F' (his issue 278). It makes a line of a dot, an L of a line, the cross of an L.
 *  A corner on top that is wrong is always taken down at the front right. And nothing is turned on the back (#102): an edge there with yellow on the side comes to the front with y first (the guide's "cross-turn", which only this way uses). */
export function simple(cases) {
  const L = cases.find(c => c.case === 'cross-up' && /^U[FB] U[LR]$/.test(c.top));
  const turned = c => c.case === 'cross-in' && cases.find(t => t.case === 'cross-turn' && t.at === c.at && t.shows === c.shows);
  return cases.filter(c => c.case !== 'cross-turn' && (c.case !== 'corner-out' || c.at === 'UFR')).map(c => (turned(c) ? { ...turned(c), case: c.case } : c)).map(c => (c.case === 'cross-up' && c.moves.length > 1 ? { ...c, moves: L.moves, parts: L.parts } : c));
}
