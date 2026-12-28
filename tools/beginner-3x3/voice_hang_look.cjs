/**
 * #207 as a reader of the 3x3 app meets it: voice clips that never arrive.
 * A step still ends and Next comes back (within 90 s: each hung sentence
 * costs 10 s and its reading time); Pause holds it; the speaker off and
 * on, and the other language, work in the middle of a sentence.
 *
 * Run: NODE_PATH=$(npm root -g) node tools/beginner-3x3/voice_hang_look.cjs [REPOSITORY]
 * (REPOSITORY: another checkout to test, such as a worktree of a branch)
 */
const path = require('path');
const repo = path.resolve(process.argv[2] || path.join(__dirname, '../..'));
const { open, ready, next } = require(path.join(repo, 'apps/beginner-3x3/test/site.cjs'));

(async () => {
  const site = await open();
  const p = await site.page('');
  let bad = 0;
  const ok = (is, what) => { console.log(`${is ? 'ok' : 'WRONG'}: ${what}`); if (!is) bad++; };
  let asked = 0;
  // Never answered: the request stays open, as on a network that stands still.
  await p.route('**/*.m4a', () => { asked++; });
  await p.reload();
  await p.waitForTimeout(700);
  const text = () => p.textContent('#subtitle');
  const at = () => p.evaluate(() => JSON.parse(localStorage.getItem('beginner-3x3')).at);
  const free = () => p.waitForFunction(() => !document.querySelector('#next').disabled, null, { timeout: 60000 });
  const timed = async (what) => {
    const t = Date.now();
    await free();
    const s = (Date.now() - t) / 1000;
    ok(s < 90, `${what}: Next is back after ${s.toFixed(1)} s: "${await text()}"`);
  };

  await ready(p, 5);
  await timed('first sentence, its clip hangs');
  for (let k = 0; k < 4; k++) { await next(p); await timed(`sentence ${k + 2}`); }

  await next(p);
  await p.waitForTimeout(3000);
  await p.click('#pause');
  const was = [await at(), await text()];
  await p.waitForTimeout(15000);
  ok((await at()) === was[0] && (await text()) === was[1], 'paused in a hung sentence: after 15 s nothing has moved');
  await p.click('#pause');
  await timed('after "go on"');

  await next(p);
  await p.waitForTimeout(3000);
  await p.click('#sound');
  await timed('speaker off in the middle of a sentence');
  await p.click('#sound');
  await p.waitForTimeout(1000);
  await timed('speaker on again');

  await next(p);
  await p.waitForTimeout(3000);
  await p.click('#lang2');
  await p.waitForTimeout(1500);
  ok(/[א-ת]/.test(await text()), `Hebrew in the middle of a sentence: "${await text()}"`);
  await timed('Hebrew, the clip hangs');
  for (let k = 0; k < 2; k++) { await next(p); await timed(`Hebrew sentence ${k + 2}`); }

  ok(asked > 5, `${asked} clips were asked for`);
  ok(!p.errors.length, `no errors ${p.errors}`);
  await site.close();
  process.exit(bad ? 1 : 0);
})().catch((e) => { console.error(e); process.exit(2); });
