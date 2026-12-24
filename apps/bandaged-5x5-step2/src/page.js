// The rules of step 2, read from the guide's page itself: its text (HTML) in, cases out. Nothing is added here.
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
