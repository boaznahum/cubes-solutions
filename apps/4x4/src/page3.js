// Word for word apps/beginner-3x3/src/page.js: it reads the 3x3 guide. Never change it here: test/like3.mjs compares the two.
// The rules, read from the guide's page itself: its text (HTML) in, cases out. Nothing is added here. The cases are the marked words
// (data-case, put there by tools/beginner-3x3/marks.py); their moves are the text that the reader sees.

const plain = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
/** The steps of the guide: their place in the page, and what comes after. */
export const SECTIONS = ['cross', 'corners', 'middle', 'yellow-cross', 'corner-places', 'twist'];
const KNOWN = ['case', 'at', 'shows', 'to', 'top', 'do', 'times'], MOVES = /^[UDLRFBEy]['2]?( [UDLRFBEy]['2]?)*$/;

/** The moves of one text, in parts: "(R' D' R D) ×2" -> two parts of four moves */
function written(text) {
  const m = /^\(([^)]*)\) ×(\d)$/.exec(text), moves = m ? m[1] : text;
  if (!MOVES.test(moves)) throw new Error('these are no moves: ' + text);
  return Array(m ? +m[2] : 1).fill(moves.split(' '));
}

/** {cases, words}: every case {section, case, at, shows, to, top, parts, moves}: parts = its moves as the
 *  page groups them ("U'", the swap, "U"), moves = all of them in one row; words[section] = the text that engine.js follows as code. */
export function readPage(html) {
  const cases = [], words = {};
  for (const section of SECTIONS) {
    const a = html.indexOf(`<h2 id="${section}">`), b = html.indexOf('<h2 ', a + 5);
    if (a < 0 || b < 0) throw new Error(`the step "${section}" is not on the page`);
    const part = html.slice(a, b);
    for (const [, tag, marks, text] of part.matchAll(/<(\w+)((?: data-\w+="[^"]*")+)>(.*?)<\/\1>/gs)) {
      const c = { section };
      for (const [, k, v] of marks.matchAll(/data-(\w+)="([^"]*)"/g)) { if (!KNOWN.includes(k)) throw new Error(`the page has a new kind of mark: data-${k}`); c[k] = v; }
      const codes = [...text.matchAll(/<code>(.*?)<\/code>|\bswap\b/gs)].map(m => (m[1] ? written(plain(m[1])) : ['swap']));
      c.parts = c.do ? null : tag === 'code' || tag === 'pre' ? written(plain(text)) : codes.flat();
      cases.push(c);
    }
    // the moves of the cases may change: the app follows by itself. All other words are followed by engine.js
    words[section] = plain(part.replace(/<figure>.*?<\/figure>/gs, '').replace(/<(code|pre) data-case[^>]*>.*?<\/\1>/gs, '…').replace(/(<(?:td|li|span) data-case[^>]*>)(.*?)(<\/(?:td|li|span)>)/gs, (_, x, t, y) => x + t.replace(/<code>.*?<\/code>/g, '…') + y));
  }
  const swap = cases.find(c => c.case === 'swap');
  for (const c of cases) if (c.parts) c.parts = c.parts.flatMap(m => (m === 'swap' ? swap.parts : [m]));
  for (const c of cases) if (c.do) {
    const [name, at, ...rest] = c.do.split(' '), same = cases.find(x => x.case === name && x.at === at && (x.to === rest[0] || x.shows === rest.join(' ')));
    c.parts = Array(+(c.times || 1)).fill(same.parts).flat();
  }
  for (const c of cases) c.moves = c.parts.flat();
  return { cases, words };
}
