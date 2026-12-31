// Every link from the guide's examples into the app (#220): is there a page for it, and which one opens?   NODE_PATH=$(npm root -g) node app_links.cjs OUT [CUBES.json]
// OUT gets a phone picture of each page of the app that opens, and links.txt. CUBES.json: read in place of the app's cubes.json, to try new ready cubes before the app has them. ONLY=learn or ONLY=p16: only those. A few minutes for all: run it in the background.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), root = path.resolve(__dirname, '../..'), [, , out, cubes] = process.argv;
const TYPE = { '.js': 'text/javascript', '.html': 'text/html', '.json': 'application/json', '.css': 'text/css', '.svg': 'image/svg+xml' };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const s = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html'), f = cubes && u.endsWith('polaris-cube/cubes.json') ? path.resolve(cubes) : path.join(root, u); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': TYPE[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); });
  await new Promise(r => s.listen(0, r)); const at = `http://localhost:${s.address().port}/`, b = await chromium.launch(), bad = [], lines = [];
  const phone = { viewport: { width: 390, height: 664 }, hasTouch: true, isMobile: true }, g = await b.newPage(phone); await g.goto(at + 'guides/polaris-cube/');
  const links = await g.$$eval('.inapp a', l => l.map(a => [a.closest('figure').querySelector('img').getAttribute('src').replace(/^img\/|\.webp.*/g, ''), a.textContent, a.href]));
  const low = await g.$$eval('.inapp a', l => l.filter(a => a.getBoundingClientRect().height < 40).map(a => a.textContent)); if (low.length) bad.push(`too low for a finger: ${low}`);
  const only = new RegExp(process.env.ONLY || '.'), todo = links.map((l, i) => [i, ...l]).filter((l, i, all) => only.test(l[3]) && all.findIndex(k => k[3] === l[3]) === i);      // each address once
  const one = async () => { const c = await b.newContext(phone), p = await c.newPage(); for (let t; (t = todo.shift());) {
    const [i, fig, text, href] = t; await p.goto('about:blank'); await p.goto(href);
    try { await p.waitForFunction(() => globalThis.app && !document.getElementById('guide').hidden, null, { timeout: 30000 }); } catch { bad.push(`${fig}: ${href} opens no page`); continue; }
    const asked = new URLSearchParams(new URL(href).hash.slice(1)), seen = await p.evaluate(() => { const s = app.steps[app.at]; return { id: s.id, title: s.title, where: document.getElementById('where').textContent }; });
    if (asked.has('learn') && asked.get('step') && seen.id !== asked.get('step')) bad.push(`${fig}: ${href}: the app has no page "${asked.get('step')}", it opens "${seen.title}"`);
    console.log(lines[i] = `${fig} | ${text} | ${href.replace(/.*#/, '#')} | ${seen.where} | ${seen.title}`); await p.screenshot({ path: path.join(out, `${String(i).padStart(2, '0')}-${fig}.png`) });
  } await c.close(); };
  await one(); fs.writeFileSync(path.join(out, 'links.txt'), lines.filter(Boolean).join('\n') + '\n');
  console.log(bad.join('\n') || `ok: ${links.length} links`); await b.close(); s.close(); process.exitCode = +!!bad.length;
})().catch(e => { console.error(e.message.split('\n')[0]); process.exit(1); });
