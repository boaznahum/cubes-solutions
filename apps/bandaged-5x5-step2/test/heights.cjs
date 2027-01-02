// The cube never moves (issue 32): how high is every title and every sentence on each screen? The line above the cube must keep one height.
//   NODE_PATH=$(npm root -g) node test/heights.cjs
const { devices } = require('playwright'), { open, ready } = require('./site.cjs');
const SIZES = process.env.SMALL ? [[320, 568]] : [[320, 568], [360, 700], [375, 547], [390, 664], [393, 480], [440, 796], [844, 390], [1200, 800]];
(async () => {
  const site = await open(); let bad = 0;
  const todo = SIZES.flatMap(size => ['', '?he'].map(query => [size, query]));      // five pages at a time: all sixteen at once are too much beside other tests
  await Promise.all([1, 2, 3, 4, 5].map(async () => { for (let x; (x = todo.shift());) { const [[width, height], query] = x;
    const p = await site.page(query, { ...devices['iPhone 13'], viewport: { width, height } }); if (query) { await p.click('.crumb .lang'); await p.waitForTimeout(200); } await ready(p, 0); await p.click('#pause');
    const got = await p.evaluate(async () => {
      const load = f => import(new URL('src/' + f, location.href.split(/[?#]/)[0]).href), { script } = await load('guide.js'), { ready } = await load('bank.js'), { readPage, readLater } = await load('page.js'), { show } = await load('words.js'), $ = id => document.getElementById(id);
      const html = await (await fetch('../../guides/bandaged-5x5/index.html')).text(), { cases } = readPage(html), later = readLater(html, await (await fetch('../../guides/bandaged-5x5/algs.json')).json(), await (await fetch('../../guides/beginner-3x3/index.html')).text()), titles = new Map(), says = new Set();
      for (const c of await (await fetch('cubes.json')).json()) for (const way of ['learn', 'quick']) for (const s of script(ready(c), cases, way, 'photos', later)) { titles.set(s.sequence ? s.sequence.join(' ') : s.title, !!s.big); for (const a of s.acts) if (a.say || typeof a === 'string') says.add(a.say || a); for (const t of s.tries || []) t.say.forEach(x => says.add(x)); }
      { const { course, SHOWN, lessonSays } = await load('lesson.js'), bank = await (await fetch('cubes.json')).json(), pages = course(Object.fromEntries(Object.entries(SHOWN).map(([k, id]) => [k, ready(bank.find(c => c.id === id))])), cases, later); pages.forEach(p => titles.set(p.sequence ? p.sequence.join(' ') : p.title, !!p.big)); lessonSays(pages).forEach(x => says.add(x)); }      // the Tutorial
      const h = $('title'), t = $('subtitle'), top = () => Math.round($('cube').getBoundingClientRect().top + scrollY), at = {}; let small = 99; const note = (k, what) => { (at[k] = at[k] || []).push(what); };
      t.textContent = 'x'; for (const [x, big] of titles) { h.className = big ? 'big' : ''; h.textContent = big ? x : show(x); h.style.width = '99%'; await new Promise(r => requestAnimationFrame(() => setTimeout(r, 0))); h.style.width = ''; await new Promise(r => requestAnimationFrame(() => setTimeout(r, 0))); note(top(), x); if (h.scrollWidth > h.clientWidth) note('too wide', x); small = Math.min(small, parseFloat(getComputedStyle(h).fontSize)); }
      h.className = ''; h.textContent = 'x'; note(`smallest letters ${small}px`, ''); for (const x of says) { t.textContent = show(x); note(top(), x); if (t.scrollHeight > t.clientHeight + 2) note('too high', x); }
      return at;
    });
    const k = Object.keys(got).sort((a, b) => got[b].length - got[a].length), ok = k.filter(x => !/small/.test(x)).length === 1; if (!ok) bad++;
    console.log(`${ok ? 'ok' : 'WRONG'}: ${width}x${height} ${query}: ${k.map(x => `${x}: ${got[x].length}${got[x].length < 40 && k.indexOf(x) ? ` ("${got[x].slice(0, got[x].length < 9 ? 8 : 2).join('", "')}")` : ''}`).join(' | ')}`.slice(0, 900));
  } }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
