// "None of these" with words of the app's own, for a puzzle that isn't called a cube (#140), on an empty page: no app is needed.
//   NODE_PATH=$(npm root -g) node apps/shared/test/own_words.cjs [APP]      the same for every app
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
let bad = 0; const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
const PAGE = `<html lang="en"><body><section id="which"><h2>Which?</h2><canvas></canvas><div class="row"><button id="whichBack">Back</button></div></section><script type="module">
import { none } from './none.js';
const own = { en: { more: 'More than one Skewb fits them.', say: hold => [['Hold it', ' so: ' + hold]] }, he: { more: 'MORE-HE' } };
none({ screen: n => { document.body.dataset.screen = n; }, hold: () => 'HOLD', fresh: () => {}, ...(location.search ? { words: own } : {}) });
document.body.dataset.ready = 1;</script></body></html>`;
(async () => {
  const b = await chromium.launch(), p = await b.newPage(), errors = []; p.on('pageerror', e => errors.push(e.message));
  await p.route('http://app.test/**', r => (r.request().url().endsWith('none.js') ? r.fulfill({ contentType: 'text/javascript', body: fs.readFileSync(path.join(__dirname, '../none.js'), 'utf8') }) : r.fulfill({ contentType: 'text/html', body: PAGE })));
  const read = () => p.textContent('#whichRead'), lang = l => p.evaluate(x => { document.documentElement.lang = x; return new Promise(r => setTimeout(r)); }, l);
  await p.goto('http://app.test/?own'); await p.waitForSelector('[data-ready]', { state: 'attached' });
  ok(await read() === 'Your photos are read. More than one Skewb fits them.', 'its own words, and the shared ones for the rest');
  await p.click('#whichNone'); ok(await p.textContent('#none ol') === 'Hold it so: HOLD' && await p.textContent('#none h2') === 'None of these is your cube?', 'its own list, with how to hold it');
  await lang('he'); ok((await read()).endsWith('MORE-HE') && await p.textContent('#whichNone') === 'אף אחת מהן', 'in Hebrew too');
  await p.goto('http://app.test/'); await p.waitForSelector('[data-ready]', { state: 'attached' }); ok(await read() === 'Your photos are read. More than one cube fits them.', 'no words passed in: the shared ones');
  ok(!errors.length, 'no errors ' + errors.join()); await b.close(); process.exit(bad ? 1 : 0);
})();
