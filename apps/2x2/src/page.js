// The rules, read from the guide's page itself: its text (HTML) in, cases out. Nothing is added here. The cases are the marked words
// (data-case, put there by tools/2x2/marks.py); their moves are the text that the reader sees.

const plain = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
/** The three steps of the guide, and the one sequence for the advanced way of Step 2: their place in the page. */
export const SECTIONS = ['white', 'places', 'orient', 'advanced'];
const KNOWN = ['case', 'at', 'shows', 'times'], MOVES = /^[UDLRFB]['2]?( [UDLRFB]['2]?)*$/;

/** The moves of one text, in parts: "(R' D' R D) ×2" -> two parts of four moves */
function written(text) {
  const m = /^\(([^)]*)\) ×(\d)$/.exec(text), moves = m ? m[1] : text;
  if (!MOVES.test(moves)) throw new Error('these are no moves: ' + text);
  return Array(m ? +m[2] : 1).fill(moves.split(' '));
}

/** {cases, words}: every case {section, case, at, shows, parts, moves}: parts = its moves as the page groups them, moves = all of them in one row;
 *  words[section] = the text that engine.js follows as code. */
export function readPage(html) {
  const cases = [], words = {};
  for (const section of SECTIONS) {
    const a = html.indexOf(`<h2 id="${section}">`), b = html.indexOf('<h2 ', a + 5);
    if (a < 0 || b < 0) throw new Error(`the step "${section}" is not on the page`);
    const part = html.slice(a, b);
    for (const [, marks, text] of part.matchAll(/<code((?: data-\w+="[^"]*")+)>(.*?)<\/code>/gs)) {
      const c = { section };
      for (const [, k, v] of marks.matchAll(/data-(\w+)="([^"]*)"/g)) { if (!KNOWN.includes(k)) throw new Error(`the page has a new kind of mark: data-${k}`); c[k] = v; }
      c.parts = Array(+(c.times || 1)).fill(written(plain(text))).flat();
      c.moves = c.parts.flat();
      cases.push(c);
    }
    // the moves of the cases may change: the app follows by itself. All other words are followed by engine.js
    words[section] = plain(part.replace(/<figure>.*?<\/figure>/gs, '').replace(/<code data-case[^>]*>.*?<\/code>/gs, '…'));
  }
  return { cases, words };
}
