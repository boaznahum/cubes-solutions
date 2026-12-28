// "About" speaks of photos only in an app that has photos (#180): the shared menu with and without them, English and Hebrew; and every app of the repository says the right one: photos: false only where there is no src/photos.js.
//   NODE_PATH=$(npm root -g) node apps/shared/test/about.cjs [APP]      (without APP: all of them)
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { pathToFileURL } = require('url');
const ROOT = path.join(__dirname, '../../..'), WORDS = { en: ['Free, nothing to install, no sign-up.', 'Your photos never leave your phone.'], he: ['בחינם, בלי התקנה ובלי הרשמה.', 'התמונות לא יוצאות מהטלפון.'] }, bad = [];
(async () => {
  const server = http.createServer((q, r) => { if (q.url === '/') { r.setHeader('content-type', 'text/html'); return r.end('<div class="crumb"><span class="home"><button id="menuBtn"></button></span></div>'); } fs.readFile(path.join(ROOT, q.url), (e, d) => { r.statusCode = e ? 404 : 200; r.setHeader('content-type', 'text/javascript'); r.end(d); }); }).listen(0);
  const browser = await chromium.launch(), at = `http://localhost:${server.address().port}/`;
  const said = async (about, lang) => {
    const p = await browser.newPage(); await p.goto(at); await p.evaluate(async ([about, lang]) => { document.documentElement.lang = lang; (await import('/apps/shared/menu.js')).menu({ version: '1', notes: [], guide: '/', code: '/', does: { en: 'x', he: 'x' }, ...about }); }, [about, lang]);
    await p.click('#menuBtn'); await p.click('[data-part=about]'); const text = await p.locator('#menu .m-in p').allTextContents(); await p.close(); return text;
  };
  const check = (text, lang, photos, who) => { const want = photos ? WORDS[lang].join(' ') : WORDS[lang][0]; if (!text.includes(want) || !photos && text.some(t => t.includes(WORDS[lang][1]))) bad.push(`${who}, ${lang}: ${text.join(' | ')}`); };
  for (const lang of ['en', 'he']) for (const [about, photos] of [[{}, true], [{ photos: true }, true], [{ photos: false }, false]]) check(await said(about, lang), lang, photos, JSON.stringify(about));
  const apps = fs.readdirSync(path.join(ROOT, 'apps')).filter(a => fs.existsSync(path.join(ROOT, 'apps', a, 'src/notes.js')) && (!process.argv[2] || a === process.argv[2]));
  for (const app of apps) { const { ABOUT } = await import(pathToFileURL(path.join(ROOT, 'apps', app, 'src/notes.js'))), photos = fs.existsSync(path.join(ROOT, 'apps', app, 'src/photos.js')); for (const lang of ['en', 'he']) check(await said({ photos: ABOUT.photos }, lang), lang, photos, app); }
  await browser.close(); server.close(); console.log(bad.length ? bad.map(b => 'WRONG: ' + b).join('\n') : `ok: "About", with photos and without, English and Hebrew; ${apps.join(', ')}`); process.exitCode = +!!bad.length;
})();
