// A picture of an app's guiding at the first sentence with this word, on a phone 320 wide: does what is said fit what is drawn? (#156)
//   NODE_PATH=$(npm root -g) node tools/cube-infra/words_look.cjs APP OUT.png 'pink|ורוד' [he]      not for the Polaris app, whose site.cjs can't go to a step
const [app, out, word, he] = process.argv.slice(2), { open, ready, next } = require(`../../apps/${app}/test/site.cjs`);
(async () => {
  const site = await open(''), p = await site.page('', { viewport: { width: 320, height: 568 }, deviceScaleFactor: 1 });
  if (he) await p.evaluate(() => [...document.querySelectorAll('button, a')].find(b => b.textContent.trim() === 'עברית')?.click());
  await ready(p, 3); let there = false;
  for (let i = 0; i < 14 && !(there = new RegExp(word).test(await p.evaluate(() => document.body.innerText))); i++) { await next(p).catch(() => {}); await p.waitForTimeout(900); }
  await p.waitForTimeout(1200); await p.screenshot({ path: out }); console.log(`${there ? 'ok' : 'NOT MET'}: ${await p.textContent('#subtitle')}`); await site.close(); process.exit(+!there);
})().catch(e => { console.error(e.message); process.exit(1); });
