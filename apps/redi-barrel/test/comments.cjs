// Is each issue of the app done? From outside, as a reader on a phone.   NODE_PATH=$(npm root -g) node test/comments.cjs [live] [issues] [NUMBER ...: only these]
// One test for each issue, by its number. It says FIXED or OPEN; that an issue is open is not an error.
// issues: also compares with GitHub: an open issue of the app without a test here, or live (../../shared/test/_live.cjs) and not done (exit 1 for each).
// An issue of all apps that is not here yet: its row in CAPABILITIES.md says so, and the QA writes its test when it looks at that row.
const { execFile, execFileSync } = require('child_process'), path = require('path'), { live } = require('../../shared/test/_live.cjs'), { open, ready, next } = require('./site.cjs'), args = process.argv.slice(2), only = args.filter(a => /^\d+$/.test(a)), LIVE = args.includes('live') ? ['live'] : [];
/** Test files of this folder or the shared one, one after the other. */
const run = (says, ...files) => ({ says, test: async () => { for (const [f, ...more] of files) { const shared = f.startsWith('_') || ['menu.cjs', 'shadows.cjs', 'help.cjs', 'logo.cjs', 'link.cjs', 'moves_page.cjs', 'outlines.cjs'].includes(f), r = await new Promise(d => execFile('node', [path.join(__dirname, shared ? '../../shared/test' : '.', f), ...(shared ? ['redi-barrel'] : []), ...more], { timeout: 300000, maxBuffer: 1e8 }, (e, out, err) => d([!e, (out + err).trim().split('\n')]))); if (!r[0]) return [false, `${f}: ${(r[1].filter(l => /WRONG|rror/.test(l)).slice(0, 3).join('; ') || r[1].at(-1)).slice(0, 400)}`]; } return [true, files.map(f => f[0]).join(', ')]; } });
const TESTS = {
  ...require('../../shared/test/_common.cjs')('redi-barrel'),
  135: run('the menu at the top left', ['menu.cjs']), 219: run('links to a step', ['link.mjs'], ['link.cjs', ...LIVE]), 223: run('a reload in the middle of a page', ['_reload.cjs', ...LIVE]), 226: run('"How to use the app"', ['help.cjs']), 230: run('the Tutorial, an introduction that can be skipped', ['lesson.mjs'], ['_slow.cjs', ...LIVE]),
  231: run('"Back" at the top', ['_back.cjs', ...LIVE], ['_lost_back.cjs', ...LIVE]), 257: run('the button "Moves"', ['moves.mjs'], ['moves_page.cjs', ...LIVE]), 259: run('the arrows first, then all moves on one page', ['script.mjs', '100']), 272: run('the settings, with a switch for the signs', ['_settings.cjs', ...LIVE]), 275: run('icons at the top', ['_top.cjs', ...LIVE]), 280: run('the outlines stay while the moves are played', ['outlines.cjs', '4', ...LIVE]),
  282: run('the recipes are read from the guide', ['page.mjs']),
  260: { says: 'an axis and a ring when the whole barrel turns', test: async () => { const a = await import('../src/arrows.js'), turns = ['y', "y'", 'y2', 'flip'], bad = turns.filter(m => !a.ring(m).some(x => x.axis)); return [!bad.length, bad.length ? `no axis for ${bad}` : turns.join(', ') + ' have an axis']; } },
  316: { says: 'no "Home gate"; the "Launch position" is gone with the method that had it (#332)', test: async () => { const { all } = await import('./sentences.mjs'), bad = all.filter(t => /home.?gate|launch/i.test(t)); return [!bad.length, bad[0] || 'nobody says either']; } },
  326: run('the solution, ready barrels, Scramble', ['legal.mjs'], ['../build/bank.mjs', 'check'], ['page.mjs']), 327: run('the barrel in 3D', ['play.cjs']), 328: run('by hand', ['hand.mjs'], ['hand.cjs', ...LIVE]),
  329: { says: 'the guiding, in English and Hebrew', test: async ({ site }) => {
    const more = run('', ['script.mjs', '200'], ['hebrew.mjs']), r = await more.test(); if (!r[0]) return r;
    for (const he of [false, true]) { const p = await site.page(); if (he) await p.click('#lang'); await ready(p, 0); let t, n = 0; for (; n < 30; n++) { t = await p.evaluate(() => document.getElementById('title').textContent.trim()); if (/^(Solved!|פתורה!)$/.test(t)) break; await next(p); await p.waitForTimeout(25); } const bad = p.errors.length || n >= 30; await p.context().close(); if (bad) return [false, `${he ? 'Hebrew' : 'English'}: no end, "${t}" ${p.errors}`]; }
    const clips = await new Promise(d => execFile('python3', [path.join(__dirname, '../build/voice_check.py')], { timeout: 300000 }, e => d(!e))); return [clips, clips ? 'to the solved barrel in both languages, and each sentence has a good clip' : 'the clips aren\'t right']; } },
  330: { says: 'photos', test: async () => [false, 'they wait for photos of a scrambled barrel'] },
  334: run('a switch in the settings for the hidden sides', ['shadows.cjs', ...LIVE]),
};
(async () => {
  const site = await open(LIVE[0], false), done = {}; let bad = 0; const wait = Object.keys(TESTS).filter(n => !only.length || only.includes(n));
  await Promise.all(Array.from({ length: 3 }, async () => { for (let n; (n = wait.shift());) { let r; try { r = await TESTS[n].test({ site }); } catch (e) { r = [false, 'ERROR ' + e.message.split('\n')[0]]; bad++; } done[n] = r[0]; console.log(`${r[0] ? 'FIXED' : 'OPEN '} #${n} ${TESTS[n].says}: ${r[1]}`); } }));
  if (args.includes('issues')) for (const i of JSON.parse(execFileSync('gh', ['api', 'repos/boaznahum/cubes-solutions/issues?state=open&labels=redi-barrel-app&per_page=100'], { encoding: 'utf8' }))) { if (i.pull_request) continue; if (!TESTS[i.number]) { bad++; console.log(`WRONG #${i.number} has no test: ${i.title}`); } else if (live(i.labels.map(l => l.name), 'redi-barrel') && done[i.number] === false) { bad++; console.log(`WRONG #${i.number} is live and not done`); } }
  await site.close(); process.exit(bad ? 1 : 0);
})().catch(e => { console.error(e); process.exit(2); });
