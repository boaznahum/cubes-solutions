// Pictures of single pages of the guiding, to look at: the arrows, a turn on its way, the list "Moves".
//   node test/look.cjs FOLDER [en|he] [names, with a comma between]
const { chromium } = require('playwright'), { spawn } = require('child_process'), path = require('path');
const [, , out, lang = 'en', only = ''] = process.argv, PORT = 8352;
// [name, cube, step, way, title of the page, ms after it began]
const WANT = [['row', 'd10', '1.2', 'beginner', "l'", 2600], ['one', 'd10', '1.3', 'beginner', "l' F", 2600], ['join', 'd10', '2.1', 'beginner', 'd R', 2400], ['flip', 'd10', '2.1', 'beginner', "R F'", 2000], ['short', 'd01', 'A', 'beginner', "r' U2", 1900], ['long', 'd01', 'A', 'advanced', "r' U2 l", 1900], ['turning', 'd01', 'A', 'advanced', "r' U2 l", 5600], ['swap', 'd03', 'B', 'beginner', 'r2', 1700], ['again', 'd03', 'B', 'beginner', 'Once more', 1500], ['cross', 'd07', '3.1', 'beginner', 'F', 2600], ['yellow', 'd06', '3.4', 'beginner', "F", 4200], ['corners', 'd06', '3.5', 'beginner', "U R", 3000]].filter(w => !only || only.split(',').includes(w[0]));
(async () => {
  const server = spawn('python3', ['-m', 'http.server', PORT], { cwd: path.join(__dirname, '..', '..', '..'), stdio: 'ignore' }); await new Promise(r => setTimeout(r, 700));
  const browser = await chromium.launch(); let k = 0;
  const one = async ([name, cube, step, way, title, ms]) => {
    const c = await browser.newContext({ viewport: { width: 390, height: 844 } }); await c.addInitScript(l => localStorage.setItem('4x4-lang', l), 'en'); const p = await c.newPage();
    await p.goto(`http://localhost:${PORT}/apps/4x4/#ready=${cube}&step=${step}&way=${way}`); await p.waitForFunction(() => document.getElementById('subtitle').textContent);
    let n = 0; while (!(await p.textContent('#title')).startsWith(title) && n++ < 60) { await p.evaluate(() => document.getElementById('next').click()); await p.waitForTimeout(60); }
    if (n > 59) console.log(`${name}: no page "${title}"`); if (lang === 'he') await p.click('#lang2'); await p.waitForTimeout(ms); await p.screenshot({ path: path.join(out, `look-${name}.png`) });
    if (name === 'row') { await p.click('#movesBtn'); await p.waitForTimeout(500); await p.screenshot({ path: path.join(out, 'look-moves.png') }); } await c.close();
  };
  await Promise.all([0, 1, 2, 3].map(async () => { while (k < WANT.length) await one(WANT[k++]).catch(e => console.log(e.message.split('\n')[0])); })); await browser.close(); server.kill();
})();
