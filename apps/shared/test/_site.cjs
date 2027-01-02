// The pages of an app for the shared tests, asked for in the same way in every app: const own = require('./_site.cjs')(app), s = await own.open(address), p = await s.page(hash, look, before); await own.ready(p, n)      n: a ready cube of its list
// Nearly all apps have it so in their own test/site.cjs. The Bandaged 3x3 asks with width and height, and its ready(p) only waits for the start.
// The Polaris asks with the look first and has no ready(): it gets the same form only with require('./_site.cjs')(app, true), because older tests here speak to it in its own way.
module.exports = (app, same = false) => {
  const own = require(`../../${app}/test/site.cjs`), polaris = same && app === 'polaris-cube'; if (app !== 'bandaged-3x3-tiles' && !polaris) return own;
  const ready = async (p, n) => { await p.click('#choose'); await p.waitForSelector('#list button'); await p.locator('#list button').nth(n).click(); await p.waitForSelector('#guide:not([hidden])'); };
  if (polaris) return { ...own, ready, open: async address => { const s = await own.open(address || ''); return { ...s, page: async (hash = '', look, before = null) => { const p = await s.page(look, { at: hash, before }); p.setDefaultTimeout(120000); return p; } }; } };      // (a picture takes it a second without a graphics card)
  return { ...own, ready, open: async (...a) => { const s = await own.open(...a); return { ...s, page: (hash = '', { viewport: { width, height } = {}, ...look } = {}, before = null) => s.page(width, height, { hash, before, voice: true, ...look }) }; } };
};
