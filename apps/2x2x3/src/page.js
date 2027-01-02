// The rules, read from the guide's page itself: its text (HTML) in, cases out. Nothing is added here. The cases are the marked words
// (<code data-case="1 three">); their moves are the text that the reader sees.

const plain = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
/** The three steps of the guide, and the two shorter ways of "Advanced": their place in the page. */
export const SECTIONS = ['white', 'corners', 'middle', 'advanced'];
/** All cases that engine.js asks for. One that is missing or new on the page: an error, and nobody is led wrong. */
export const CASES = { white: ['1 over', '1 side/side', '1 side/across', '1 across/side', '1 across/across', '1 three'], corners: ['2 one pair', '2 no pair'], middle: ['3 two side', '3 two across', '3 one', '3 none'], advanced: ['adv across', 'adv circle'] };
const MOVES = /^(?:[UDEy]['2]?|[RLFB]2|z2)(?: (?:[UDEy]['2]?|[RLFB]2|z2))*$/;

/** The moves of one text: "F2 (R2 U2) ×3 F2" -> eight moves */
function written(text) {
  const moves = text.replace(/\(([^)]*)\) ×(\d)/g, (_, row, n) => Array(+n).fill(row).join(' '));
  if (!MOVES.test(moves)) throw new Error('these are no moves: ' + text);
  return moves.split(' ');
}

/** {cases, words}: every case {section, case, moves}; words[section] = the text that engine.js follows as code. */
export function readPage(html) {
  const cases = [], words = {};
  for (const section of SECTIONS) {
    const a = html.indexOf(`<h2 id="${section}">`), b = html.indexOf('<h2 ', a + 5);
    if (a < 0 || b < 0) throw new Error(`the step "${section}" is not on the page`);
    const part = html.slice(a, b);
    for (const [, marks, text] of part.matchAll(/<code((?: data-\w+="[^"]*")+)>(.*?)<\/code>/gs)) {
      const c = { section };
      for (const [, k, v] of marks.matchAll(/data-(\w+)="([^"]*)"/g)) { if (k !== 'case') throw new Error(`the page has a new kind of mark: data-${k}`); c[k] = v; }
      if (!CASES[section].includes(c.case) || cases.some(o => o.case === c.case)) throw new Error(`the page has a new case, or one twice: ${c.case}`);
      cases.push({ ...c, moves: written(plain(text)) });
    }
    for (const k of CASES[section]) if (!cases.some(c => c.case === k)) throw new Error(`the page has no moves for the case "${k}"`);
    // the moves of the cases may change: the app follows by itself. All other words are followed by engine.js
    words[section] = plain(part.replace(/<figure.*?<\/figure>/gs, '').replace(/<code data-case[^>]*>.*?<\/code>/gs, '…'));
  }
  return { cases, words };
}
