// The page behind "None of these" (#145, ../none.js), for the test/which.cjs of each app: called while the question is on the screen, it goes there and back. -> what is wrong with it: [words]; shot(name): a picture
exports.none = async (p, he, hold, shot = () => {}) => {
  const bad = [], seen = s => p.locator(s).isVisible(), fits = async where => { const r = await p.evaluate(() => [document.documentElement.scrollHeight - innerHeight, document.documentElement.scrollWidth - innerWidth]); if (r[0] > 0) bad.push(`${where}: ${r[0]} px too high`); if (r[1] > 0) bad.push(`${where}: ${r[1]} px too wide`); };
  const pictures = () => p.evaluate(() => [...document.querySelectorAll('#which canvas')].map(c => c.toDataURL()).join()), was = await pictures(), text = id => p.evaluate(id => document.getElementById(id).innerText, id);
  const words = async id => { const t = (await text(id)).replace(/\s+/g, ' '); if (he ? /[a-z]{3}/i.test(t) : /[א-ת]/.test(t)) bad.push(`${id}: not in one language: ${t}`); return t; };
  if (!(he ? /התמונות נקראו/ : /Your photos are read\. More than one cube fits them\./).test(await words('which'))) bad.push('the question does not say that the photos are read'); await fits('the question');
  const [a, b] = await p.evaluate(() => ['whichBack', 'whichNone'].map(i => document.getElementById(i).getBoundingClientRect()).map(r => ({ t: r.top, h: r.height }))); if (Math.abs(a.t - b.t) > 1 || Math.abs(a.h - b.h) > 1 || a.h < 44) bad.push('the two buttons are not side by side');
  await p.click('#whichNone'); if (!(await seen('#none')) || await seen('#which')) return [...bad, '"None of these" leads nowhere']; const t = await words('none'); await fits('the page behind it'); await shot('none');
  for (const c of hold) if (!t.includes(c)) bad.push(`it does not say "${c}": ${t}`); if (await p.locator('#none li').count() !== 3) bad.push('not three points');
  await p.click('#noneBack'); if (!(await seen('#which')) || await pictures() !== was) bad.push('"Look again" does not lead back to the same pictures'); return bad;
};
/** "New photos": the first screen, and none of the old photos. Call it last. */
exports.fresh = async p => { await p.click('#whichNone'); await p.click('#noneNew'); await p.waitForTimeout(200); return await p.locator('#photos').isVisible() && !(await p.locator('#thumbs button').count()) && !(await p.locator('#onward:visible, #goOn:visible').count()); };
