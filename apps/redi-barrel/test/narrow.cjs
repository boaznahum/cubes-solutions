// (The link to the guide stands under the buttons, as in the 3x3 app: a short phone scrolls to it.)
// Is a text or a button of the guiding cut off or below the edge? Every page of a whole ready barrel, both ways and languages, on small phones; and every sentence in its box.
//   NODE_PATH=$(npm root -g) node test/narrow.cjs [live] [folder for screenshots]      ONLY=390,664,en before it: that screen alone
const { open, ready, next } = require('./site.cjs'), out = process.argv.slice(2).find(a => a !== 'live');
(async () => {
  const site = await open(process.argv.includes('live') ? 'live' : '', false), { all } = await import('./sentences.mjs'), { he, shown } = await import('../src/he.js'), words = await import('../src/words.js'), { steps, lessons } = await import('./sentences.mjs'); let bad = 0;
  const every = [...new Set([...steps, ...lessons].filter(s => !s.sequence).map(s => s.title))];
  await Promise.all([[390, 664], [320, 568], [375, 553]].flatMap(size => ['en', 'he'].map(lang => [...size, lang])).filter(s => !process.env.ONLY || s.join() === process.env.ONLY).map(async ([w, h, lang]) => {
    const p = await site.page('', { viewport: { width: w, height: h }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }, p => p.route('**/pace.js*', async r => { const a = await r.fetch(); return r.fulfill({ response: a, body: (await a.text()).replace(/^( *(?:turn|wholeTurn|halfTurn|afterTurn|outline|arrow|firstWords|beforeMoves): )[\d.]+/gm, '$130') }); })), found = new Map(); let pages = 0; if (lang === 'he') await p.click('#lang');
    for (const way of ['beginner', 'advanced']) for (const n of [11])     /* c12, the hardest: nearly all cases, two swapped edges too */ {
      if (await p.isVisible('#guide')) await p.click('#restart'); await ready(p, n); await p.click(`[data-way=${way}]`); await p.waitForTimeout(60);
      for (let k = 0; k < 90; k++) {
        const r = await p.evaluate(() => {
          const $ = id => document.getElementById(id), box = e => e.getBoundingClientRect(), l = [], bar = box($('bar'));
          for (const id of ['where', 'title', 'part']) if ($(id).scrollWidth > $(id).clientWidth + 1) l.push(`${id} is cut: ${$(id).textContent}`);
          for (const b of $('bar').querySelectorAll('button')) { const r = box(b), x = r.x + r.width / 2; if (!r.width) continue; if (r.bottom > innerHeight + .5 || r.right > innerWidth + .5 || r.x < 0) l.push(`${b.id} is outside the screen`); for (const y of [r.y + 3, r.bottom - 3]) if (!b.contains(document.elementFromPoint(x, y))) l.push(`something lies over ${b.id}`); if (!b.disabled && +getComputedStyle(b).opacity < 1) l.push(`${b.id} is faded`); }
          if (getComputedStyle($('bar'), '::before').content !== 'none' || getComputedStyle($('bar')).maskImage !== 'none') l.push('a soft edge at the bar');
          if (box($('cube')).bottom > bar.top + 1) l.push('the cube goes under the bar');
          for (const e of document.querySelectorAll('#guide *')) if (!e.children.length && e.textContent.trim() && e.id !== 'subtitle' && e.tagName !== 'A' && !e.closest('#rolled') && e.checkVisibility() && box(e).height && box(e).bottom > innerHeight + 1) l.push(`below the edge: ${e.textContent.trim()}`);
          for (const b of document.querySelectorAll('#guide button')) { if (!b.checkVisibility() || !b.textContent.trim()) continue; const g = document.createRange(); g.selectNodeContents(b); const t = g.getBoundingClientRect(), o = box(b); if (t.left < o.left + 2 || t.right > o.right - 2 || t.top < o.top || t.bottom > o.bottom) l.push(`the text goes over the edge of its button: ${b.textContent.trim()}`); }
          return { l, end: JSON.parse(localStorage.getItem('redi-barrel')).at, title: $('title').textContent };
        }); pages++; for (const x of r.l) if (!found.has(x)) { found.set(x, r.title); }
        if (/^(Solved!|פתורה!)$/.test(r.title)) break; await next(p); await p.waitForTimeout(20);
      }
    }
    words.page.lang = lang; const titles = every.map(words.T);                 // the titles of all barrels, not only of this one
    for (const t of await p.evaluate(l => { const h = document.getElementById('title'), was = h.innerHTML, name = h.className; h.className = ''; h.style.fontSize = ''; const r = l.filter(t => { h.textContent = t; return h.scrollWidth > h.clientWidth + 1; }); h.innerHTML = was; h.className = name; return r; }, titles)) found.set(`title is cut: ${t}`, '');
    const long = await p.evaluate(l => { const s = document.getElementById('subtitle'), box = document.getElementById('rolled'), was = s.textContent; box.classList.remove('off'); const r = l.filter(t => { s.textContent = t; const g = document.createRange(); g.selectNodeContents(s); return g.getBoundingClientRect().bottom > box.getBoundingClientRect().bottom + 2; }); s.textContent = was; return r; }, all.map(t => (lang === 'he' ? shown(he(t)) : t)));
    for (const t of long) found.set(`too long for its box with the voice: ${t}`, '');
    console.log(`${found.size ? 'LOOK' : 'ok  '} ${w} x ${h}, ${lang}: ${pages} pages, errors ${p.errors.length}`); for (const [x, t] of found) { bad++; console.log(`      ${x}${t ? `   (${t})` : ''}`); }
    if (out) await p.screenshot({ timeout: 90000, path: `${out}/cut-${w}-${lang}.png` }); await p.context().close();
  }));
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
