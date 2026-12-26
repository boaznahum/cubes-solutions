// The picture of the open menu (#141), for Boaz to decide BEFORE it is built. The menu is laid over the real apps here; no file of an app changes.
//   NODE_PATH=$(npm root -g) node tools/cube-infra/menu_preview.cjs OUTDIR
// OUTDIR/APP-WIDTH-LANGUAGE.png: four screens each: while solving (closed), open, the release notes, about. It says BAD when a release note has a second line, or when something is wider than the screen.
const fs = require('fs'), path = require('path'), { chromium, devices } = require('playwright'), out = process.argv[2]; fs.mkdirSync(out, { recursive: true });
const TEXT = {
  en: { menu: 'Menu', guide: 'The guide', notes: 'Release notes', about: 'About', now: 'Current version', safe: 'Free, nothing to install, no sign-up. Your photos never leave your phone.', code: 'Its code, open to everyone' },
  he: { menu: 'תפריט', guide: 'המדריך', notes: 'מה חדש', about: 'על האפליקציה', now: 'הגרסה הנוכחית', safe: 'בחינם, בלי התקנה ובלי הרשמה. התמונות לא יוצאות מהטלפון.', code: 'הקוד, פתוח לכולם' },
};
const APPS = {
  'beginner-3x3': { lang: '#lang', name: '3x3 app',
    does: { en: 'Photograph your 3x3, and the app guides you to a solved cube, move by move, with voice and pictures.', he: 'מצלמים את הקובייה, והאפליקציה מובילה אתכם מהלך אחר מהלך עד קובייה פתורה, עם קול ותמונות.' },
    notes: [['1.6', 'Reads shiny stickers better', 'קוראת טוב יותר תמונות עם ברק'], ['1.5', 'More room at the top', 'יותר מקום בראש המסך'], ['1.4', 'Fits the new words of the guide', 'מתאימה למילים החדשות במדריך'], ['1.3', 'New name: the second layer', 'שם חדש: השכבה השנייה'],
      ['1.2', 'Reads uneven light better', 'קוראת טוב יותר באור לא אחיד'], ['1.1', 'The cube no longer disappears', 'הקובייה כבר לא נעלמת'], ['1.0', 'From photos to a solved cube', 'מתמונות עד קובייה פתורה']] },
  'bandaged-5x5-step2': { lang: '.crumb .lang', name: 'bandaged app',
    does: { en: 'Photograph your bandaged 5x5, and the app guides you to a solved cube, move by move, with voice and pictures.', he: 'מצלמים את הקובייה, והאפליקציה מובילה אתכם מהלך אחר מהלך עד קובייה פתורה, עם קול ותמונות.' },
    notes: [['2.6', 'Guide 6b: one move corrected', 'מדריך, שלב 6b: תוקן מהלך אחד'], ['2.5', 'More room at the top', 'יותר מקום בראש המסך'], ['2.4', 'Step 1: a sentence corrected', 'שלב 1: תוקן משפט אחד'], ['2.3', 'Step 5 fits the new 3x3 guide', 'שלב 5 מתאים למדריך 3x3 החדש'],
      ['2.2', 'Step 1: no moves at the back', 'שלב 1: בלי סיבובים מאחור'], ['2.1', 'Same words as the 3x3 guide', 'אותן מילים כמו במדריך 3x3'], ['2.0', 'The voice speaks Hebrew too', 'הקול מדבר גם עברית'], ['1.0', 'From photos to a solved cube', 'מתמונות עד קובייה פתורה']] },
};
const CSS = `
#menuBtn { width: 44px; height: 44px; margin: -.5rem 0; margin-inline-start: -10px; padding: 0; border: 0; background: none; color: var(--accent); display: inline-grid; place-items: center; vertical-align: middle; }
.home { display: inline-flex; align-items: center; } #version { margin-inline-start: 0 !important; }
#menu { position: absolute; z-index: 20; inset-inline: 12px; top: 50px; max-width: 420px; background: var(--card); color: var(--fg); border: 1px solid var(--line); border-radius: 14px; box-shadow: 0 10px 34px #0006; overflow: hidden; font-size: 1rem; }
#menuShade { position: fixed; inset: 0; z-index: 19; background: #0005; } .home { position: relative; } .open .home { z-index: 21; } .open #menuBtn { background: var(--card); border-radius: 10px; width: 36px; height: 36px; margin-block: -.25rem; margin-inline: -6px 4px; }
#menu .m-row { display: flex; align-items: center; gap: 12px; min-height: 50px; padding: 0 16px; font-weight: 600; color: var(--fg); text-decoration: none; } #menu .m-row + .m-row, #menu .m-in + .m-row { border-top: 1px solid var(--line); }
#menu .m-row svg:first-child { color: var(--accent); flex: none; } #menu .m-row .m-end { margin-inline-start: auto; color: var(--muted); } [dir=rtl] #menu .m-go { transform: scaleX(-1); }
#menu .m-in { padding: 0 16px 14px; } #menu .now { color: var(--muted); font-size: .9rem; margin: 0 0 6px; } #menu ul { list-style: none; margin: 0; padding: 0; } #menu li { display: flex; gap: 10px; line-height: 1.75; } #menu li b { flex: none; width: 1.7em; color: var(--muted); font-weight: 600; } #menu li:first-child, #menu li:first-child b { font-weight: 700; color: var(--fg); }
#menu .m-in p { margin: 0 0 8px; line-height: 1.45; } #menu .m-in p:last-child { margin: 0; }
@media (max-width: 374px) { #menu { inset-inline: 6px; } #menu .m-row, #menu .m-in { padding-inline: 12px; } #menu li { gap: 6px; font-size: .95rem; } #menu .m-row { min-height: 46px; } }`;
/** In the page: the button in place of the link, and the menu, closed (''), open ('menu') or with one part open. */
const lay = ({ t, app, he, part, css }) => {
  for (const x of document.querySelectorAll('#menu, #menuShade, #menuCss')) x.remove();
  const svg = (d, c = '') => `<svg class="${c}" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`, line = document.querySelector('.crumb'), home = line.querySelector('.home');
  const style = document.createElement('style'); style.id = 'menuCss'; style.textContent = css; document.head.append(style);
  home.querySelector('a, #menuBtn').outerHTML = `<button id="menuBtn" aria-label="${t.menu}">${svg(part ? '<path d="M6 6l12 12M18 6L6 18"/>' : '<path d="M4 7h16M4 12h16M4 17h16"/>')}</button>`; line.classList.toggle('open', !!part); if (!part) return;
  const row = (icon, name, end) => `<a class="m-row">${svg(icon)}<span>${name}</span>${end}</a>`, fold = open => svg(open ? '<path d="M6 15l6-6 6 6"/>' : '<path d="M6 9l6 6 6-6"/>', 'm-end');
  const notes = `<div class="m-in"><p class="now">${t.now}: <bdi>${app.notes[0][0]}</bdi></p><ul>${app.notes.map(n => `<li><b>${n[0]}</b><span>${n[he ? 2 : 1]}</span></li>`).join('')}</ul></div>`;
  const about = `<div class="m-in"><p>${app.does[he ? 'he' : 'en']}</p><p>${t.safe}</p><p style="color:var(--accent);text-decoration:underline">${t.code}</p></div>`;
  document.body.insertAdjacentHTML('beforeend', `<div id="menuShade"></div><div id="menu">${row('<path d="M4 5a2 2 0 0 1 2-2h13v15H6a2 2 0 0 0-2 2zM4 20a2 2 0 0 0 2 1h13"/>', t.guide, svg('<path d="M9 6l6 6-6 6"/>', 'm-end m-go'))}${row('<path d="M12 3l2.6 5.8 6.2.7-4.6 4.2 1.3 6.2L12 16.7l-5.5 3.2 1.3-6.2L3.2 9.5l6.200-.7z"/>', t.notes, fold(part === 'notes'))}${part === 'notes' ? notes : ''}${row('<circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 7.500v.1"/>', t.about, fold(part === 'about'))}${part === 'about' ? about : ''}</div>`);
};
/** What is wrong with it: [words]. */
const faults = () => { const bad = [], lines = e => { const r = document.createRange(); r.selectNodeContents(e); return new Set([...r.getClientRects()].map(q => Math.round(q.top))).size; };
  for (const e of document.querySelectorAll('#menu li span, #menu .m-row span')) if (lines(e) > 1) bad.push('two lines: ' + e.textContent); if (document.documentElement.scrollWidth > innerWidth) bad.push('wider than the screen');
  const m = document.getElementById('menu')?.getBoundingClientRect(); if (m && (m.bottom > innerHeight || m.left < 0 || m.right > innerWidth)) bad.push('the menu leaves the screen'); return bad; };
(async () => {
  let wrong = 0; const b = await chromium.launch();
  const one = async (id, width, height, he) => {
    const app = APPS[id], site = await require(`../../apps/${id}/test/site.cjs`).open(), { ready } = require(`../../apps/${id}/test/site.cjs`), shots = [], t = TEXT[he ? 'he' : 'en'];
    const p = await site.page('', { ...devices['iPhone 13'], viewport: { width, height }, deviceScaleFactor: 2 }); if (he) { await p.click(app.lang); await p.waitForTimeout(400); }
    const look = async part => { await p.evaluate(lay, { t, app, he, part, css: CSS }); const bad = await p.evaluate(faults); if (bad.length) { wrong++; console.log('BAD', id, width, he ? 'he' : 'en', part || 'closed', bad.join('; ')); } return (await p.screenshot()).toString('base64'); };
    for (const part of ['menu', 'notes', 'about']) shots.push(await look(part)); await p.evaluate(() => { for (const x of document.querySelectorAll('#menu, #menuShade')) x.remove(); }); await ready(p, 3); await p.waitForTimeout(1500); await p.evaluate(() => scrollTo(0, 0)); shots.unshift(await look(''));
    await site.close(); const names = ['While solving: closed', 'A press on it', 'Release notes', 'About'], q = await b.newPage({ viewport: { width: 2 * width + 60, height: 800 }, deviceScaleFactor: 2 });
    await q.setContent(`<body style="margin:0;padding:20px;background:#c9c7c0;font:600 17px system-ui,sans-serif;color:#222;display:grid;grid-template-columns:${width}px ${width}px;gap:20px">${shots.map((s, i) => `<div>${names[i]}<img style="display:block;margin-top:6px;width:${width}px;border-radius:12px" src="data:image/png;base64,${s}"></div>`).join('')}`);
    await q.waitForTimeout(200); await q.screenshot({ path: path.join(out, `${id}-${width}-${he ? 'he' : 'en'}.png`), fullPage: true }); await q.close();
  };
  for (const [width, height] of [[390, 664], [320, 568]]) await Promise.all(Object.keys(APPS).flatMap(id => [false, true].map(he => one(id, width, height, he))));
  await b.close(); console.log(wrong ? `${wrong} BAD` : 'every release note is one line, nothing leaves the screen'); process.exit(wrong ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
