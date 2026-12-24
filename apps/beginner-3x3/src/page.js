// The rules, read from the guide's page itself: its text (HTML) in, cases out. Nothing is added here. The cases are the marked words
// (data-case, put there by tools/beginner-3x3/marks.py); their moves are the text that the reader sees.

const plain = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
/** The steps of the guide: their place in the page, and what comes after. */
export const SECTIONS = ['cross', 'corners', 'middle', 'yellow-cross', 'corner-places', 'twist'];
const KNOWN = ['case', 'at', 'shows', 'to', 'top', 'do', 'times'], MOVES = /^[UDLRFBE]['2]?( [UDLRFBE]['2]?)*$/;

/** "(R' D' R D) ×2" -> the moves one by one */
function written(text) {
  const m = /^\(([^)]*)\) ×(\d)$/.exec(text), moves = m ? Array(+m[2]).fill(m[1]).join(' ') : text;
  if (!MOVES.test(moves)) throw new Error('these are no moves: ' + text);
  return moves.split(' ');
}

/** {cases, words}: every case {section, case, at, shows, to, top, moves}; words[section] = the text that engine.js follows as code. */
export function readPage(html) {
  const cases = [], words = {};
  for (const section of SECTIONS) {
    const a = html.indexOf(`<h2 id="${section}">`), b = html.indexOf('<h2 ', a + 5);
    if (a < 0 || b < 0) throw new Error(`the step "${section}" is not on the page`);
    const part = html.slice(a, b);
    for (const [, tag, marks, text] of part.matchAll(/<(\w+)((?: data-\w+="[^"]*")+)>(.*?)<\/\1>/gs)) {
      const c = { section };
      for (const [, k, v] of marks.matchAll(/data-(\w+)="([^"]*)"/g)) { if (!KNOWN.includes(k)) throw new Error(`the page has a new kind of mark: data-${k}`); c[k] = v; }
      const codes = [...text.matchAll(/<code>(.*?)<\/code>|\bswap\b/gs)].map(m => (m[1] ? written(plain(m[1])) : 'swap'));
      c.moves = c.do ? null : tag === 'code' || tag === 'pre' ? written(plain(text)) : codes;
      cases.push(c);
    }
    // the moves of the cases may change: the app follows by itself. All other words are followed by engine.js
    words[section] = plain(part.replace(/<figure>.*?<\/figure>/gs, '').replace(/<(code|pre) data-case[^>]*>.*?<\/\1>/gs, '…').replace(/(<(?:td|li) data-case[^>]*>)(.*?)(<\/(?:td|li)>)/gs, (_, x, t, y) => x + t.replace(/<code>.*?<\/code>/g, '…') + y));
  }
  const swap = cases.find(c => c.case === 'swap');
  for (const c of cases) if (Array.isArray(c.moves)) c.moves = c.moves.flatMap(m => (m === 'swap' ? swap.moves : m));
  for (const c of cases) if (c.do) {
    const [name, at, ...rest] = c.do.split(' '), same = cases.find(x => x.case === name && x.at === at && (x.to === rest[0] || x.shows === rest.join(' ')));
    c.moves = Array(+(c.times || 1)).fill(same.moves).flat();
  }
  return { cases, words };
}
