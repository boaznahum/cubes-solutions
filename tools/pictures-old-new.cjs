// Every changed picture of a guide, the old one left and the new one right, on sheets of 12: to look through a full new set
// (another look of the cube, say) and see that the cases, pieces, arrows and moves are still the same. For the QA.
//
//     NODE_PATH=$(npm root -g) node tools/pictures-old-new.cjs GUIDE OLD NEW OUTDIR
//     NODE_PATH=$(npm root -g) node tools/pictures-old-new.cjs beginner-3x3 origin/main origin/claude/role-3x3-guide /tmp/out
//
// GUIDE: a folder in guides/. OLD and NEW: commits or branches (git fetch first). It writes OUTDIR/0.png, 1.png, ...
const { chromium } = require('playwright'), fs = require('fs'), os = require('os'), path = require('path'), { execFileSync } = require('child_process');
const [guide, before, after, out] = process.argv.slice(2), PER = 12;
if (!out) throw new Error('see the top of this file');
const root = path.join(__dirname, '..'), tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pictures-')), img = `guides/${guide}/img`;

const unpack = (ref, name) => {
  const to = path.join(tmp, name);
  fs.mkdirSync(to);
  execFileSync('tar', ['x', '-C', to], { input: execFileSync('git', ['-C', root, 'archive', ref, img], { maxBuffer: 1 << 30 }) });
  return path.join(to, img);
};

(async () => {
  const a = unpack(before, 'old'), b = unpack(after, 'new'), svg = d => fs.readdirSync(d).filter(f => f.endsWith('.svg'));
  const same = f => fs.existsSync(path.join(a, f)) && fs.readFileSync(path.join(a, f)).equals(fs.readFileSync(path.join(b, f)));
  const changed = svg(b).filter(f => !same(f)), gone = svg(a).filter(f => !fs.existsSync(path.join(b, f)));
  console.log(`${changed.length} changed or new, gone: ${gone.join(' ') || 'none'}`);
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch(), sheets = [];
  for (let i = 0; i < changed.length; i += PER) sheets.push(changed.slice(i, i + PER));
  await Promise.all(sheets.map(async (names, k) => {
    const cell = f => `<div style="border:1px solid #999"><b>${f}</b><div style="display:flex">` +
      [a, b].map(d => `<img style="width:50%;object-fit:contain" src="file://${path.join(d, f)}">`).join('') + '</div></div>';
    const html = path.join(tmp, `${k}.html`), page = await browser.newPage({ viewport: { width: 1500, height: 900 } });
    fs.writeFileSync(html, `<body style="margin:6px;font:13px sans-serif;display:grid;grid-template-columns:repeat(3,1fr);align-items:start;gap:8px">${names.map(cell).join('')}`);
    await page.goto('file://' + html, { waitUntil: 'networkidle' });
    await page.screenshot({ path: path.join(out, `${k}.png`), fullPage: true });
  }));
  await browser.close();
  fs.rmSync(tmp, { recursive: true });
})();
