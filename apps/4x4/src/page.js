// The rules, read from the pages themselves: guides/4x4/, guides/big-cubes/ and guides/beginner-3x3/ (page3.js). Text (HTML) in, cases out. Nothing is
// added here. The cases are the marked words (data-case, put there by tools/4x4/marks.py); their moves are the text that the reader sees.
import { readPage as read3 } from './page3.js';

const plain = s => s.replace(/<[^>]+>/g, ' ').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
/** The parts of the two pages that engine.js follows: the ids of their headings. */
export const SECTIONS = { '4x4': ['centres', 'pairs', 'like-3x3', 'flipped-pair', 'flipped-see', 'flipped-do', 'flipped-advanced', 'corner-swap', 'swap-see', 'swap-do'],
  'big-cubes': ['centres', 'colour-order', 'centre-row', 'centre-one', 'centre-side', 'edges', 'edge-right', 'edge-pair', 'edge-flip', 'last-edges'] };
/** Every case of the two pages, in this order. */
const CASES = ['centre-row', 'centre-one', 'edge-flip', 'edge-pair', 'flipped', 'flipped-long', 'corner-swap', ...Array(10).fill('edge-right')];
const MOVE = "(?:[UDLRFB]w?|[udlrfb])['2]?", MOVES = new RegExp(`^${MOVE}( ${MOVE})*$`);

function readMarked(name, html) {
  const cases = [], words = {};
  for (const id of SECTIONS[name]) {
    const a = html.search(new RegExp(`<h[23] id="${id}">`)), b = a < 0 ? -1 : a + 5 + html.slice(a + 5).search(/<h[23] /);
    if (a < 0 || b < a + 5) throw new Error(`the part "${id}" is not on the page ${name}`);
    const part = html.slice(a, b), marked = /<(span|div)((?: data-\w+="[^"]*")+)>(.*?)<\/\1>/gs;
    for (const [, , marks, text] of part.matchAll(marked)) {
      const c = { section: id };
      for (const [, k, v] of marks.matchAll(/data-(\w+)="([^"]*)"/g)) { if (!['case', 'at'].includes(k)) throw new Error(`the page has a new kind of mark: data-${k}`); c[k] = v; }
      const moves = plain(text);
      if (!MOVES.test(moves)) throw new Error('these are no moves: ' + moves);
      c.moves = moves.split(' '); c.parts = [c.moves];
      cases.push(c);
    }
    // the moves of the cases may change: the app follows by itself. All other words are followed by engine.js
    words[`${name}#${id}`] = plain(part.replace(/<figure.*?<\/figure>/gs, '').replace(/<p class="back">.*?<\/p>/gs, '').replace(/<!--.*?-->/gs, '').replace(marked, '…'));
  }
  return { cases, words };
}

/** pages: {'4x4', 'big-cubes', 'beginner-3x3'}: the text of each -> {cases: those of the 4x4, cases3: those of the 3x3 guide, words} */
export function readPages(pages) {
  const a = readMarked('4x4', pages['4x4']), b = readMarked('big-cubes', pages['big-cubes']), three = read3(pages['beginner-3x3']);
  const cases = [...a.cases, ...b.cases], found = cases.map(c => c.case);
  if (found.join() !== CASES.join()) throw new Error('the pages have other cases: ' + found.join(' '));
  const at = cases.filter(c => c.case === 'edge-right').map(c => c.at).sort().join(' ');
  if (at !== 'BL BR DB DF DL DR UB UF UL UR') throw new Error('the table of the edges has other places: ' + at);
  return { cases, cases3: three.cases, words: { ...a.words, ...b.words, ...Object.fromEntries(Object.entries(three.words).map(([k, v]) => ['beginner-3x3#' + k, v])) } };
}
