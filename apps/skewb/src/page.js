// The rules, read from the guide's page itself: its text (HTML) in, cases out. Nothing is added here. The cases are the marked words
// (data-case, put there by tools/skewb/marks.py); their moves are the text that the reader sees, letters or words.
const plain = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
/** The steps of the guide: their place in the page. */
export const SECTIONS = ['step1', 'step2', 'step3', 'step4'];
const KNOWN = ['case', 'at', 'shows'], SAID = { 'right down': "R'", 'right up': 'R', 'left down': 'L', 'left up': "L'", 'turn half round': 'y2' }, ROW = /^[RL]'?( [RL]'?)*$/;

/** The moves of a text, in the parts that the page writes: "R' L R L', turn half round, R' L R L'" -> three parts. */
function written(html) {
  const parts = [];
  for (const [, code, words] of html.matchAll(/<code>(.*?)<\/code>|([^<]+)/gs)) {
    if (code) { const row = plain(code); if (!ROW.test(row)) throw new Error('these are no moves: ' + row); parts.push(row.split(' ')); continue; }
    for (const [said] of words.matchAll(/right down|right up|left down|left up|turn half round/gi)) parts.push([SAID[said.toLowerCase()]]);
  }
  if (!parts.length) throw new Error('no moves in: ' + plain(html));
  return parts;
}
/** {cases, words}: every case {section, case, at, shows, parts, moves}; words[section] = the text that engine.js follows as code. */
export function readPage(html) {
  const cases = [], words = {};
  for (const section of SECTIONS) {
    const a = html.indexOf(`<h2 id="${section}">`), b = html.indexOf('<h2 ', a + 5);
    if (a < 0 || b < 0) throw new Error(`the step "${section}" is not on the page`);
    const part = html.slice(a, b);
    for (const [, tag, marks, text] of part.matchAll(/<(\w+)((?: data-\w+="[^"]*")+)>(.*?)<\/\1>/gs)) {
      const c = { section };
      for (const [, k, v] of marks.matchAll(/data-(\w+)="([^"]*)"/g)) { if (k === 'anim') continue; if (!KNOWN.includes(k)) throw new Error(`the page has a new kind of mark: data-${k}`); c[k] = v; }
      if (!c.case) continue;
      c.parts = written(tag === 'code' ? `<code>${text}</code>` : text); c.moves = c.parts.flat(); cases.push(c);
    }
    // the moves of the cases may change: the app follows by itself. All other words are followed by engine.js
    words[section] = plain(part.replace(/<figure>.*?<\/figure>/gs, '').replace(/<(\w+) data-case[^>]*>.*?<\/\1>/gs, '…'));
  }
  return { cases, words };
}
