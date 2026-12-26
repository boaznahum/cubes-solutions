// Every picture of the Skewb guide, the old one beside the new one, light and dark, as sheets to look at.
//   NODE_PATH=$(npm root -g) node tools/skewb/old-new.js NEWDIR OUTDIR [OLD, a git name, default origin/main]
// NEWDIR: where real3d_guide.py --out has drawn. Writes OUTDIR/page-light.jpg, page-dark.jpg, cheat-light.jpg.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const [newDir, outDir, old = 'origin/main'] = process.argv.slice(2);
const root = path.join(__dirname, '..', '..'), IMG = 'guides/skewb/img/';
const uri = (b) => 'data:image/svg+xml;base64,' + Buffer.from(b).toString('base64');
const names = fs.readdirSync(newDir).filter((n) => n.endsWith('.svg') && n !== 'icon.svg').sort();
fs.mkdirSync(outDir, { recursive: true });
(async () => {
  const b = await chromium.launch();
  await Promise.all([['page', 'light'], ['page', 'dark'], ['cheat', 'light']].map(async ([kind, scheme]) => {
    const p = await b.newPage({ viewport: { width: 1000, height: 600 }, colorScheme: scheme });
    const cell = names.filter((n) => n.startsWith('cheat-') === (kind === 'cheat')).map((n) => {
      const was = execFileSync('git', ['show', `${old}:${IMG}${n}`], { cwd: root, maxBuffer: 1e8 });
      return `<div class="n">${n}</div><div><img src="${uri(was)}"><img src="${uri(fs.readFileSync(path.join(newDir, n)))}"></div>`;
    }).join('');
    await p.setContent(`<style>body{margin:12px;font:15px sans-serif;background:${scheme === 'dark' ? '#17181b;color:#eee' : '#fff'}}
      div:not(.n){display:grid;grid-template-columns:1fr 1fr;gap:16px;align-items:start}img{width:100%}
      .n{margin:18px 0 4px;border-top:1px solid #999;padding-top:6px}</style><b>left: old, right: new</b>${cell}`);
    await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(outDir, `${kind}-${scheme}.jpg`), fullPage: true, quality: 85, type: 'jpeg' });
  }));
  await b.close();
})();
