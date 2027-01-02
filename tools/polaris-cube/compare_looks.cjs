/* One picture to compare the looks: Boaz's photo of his Polaris, two Polaris guide pictures, a 3x3 and a 2x2 one.
   Run from anywhere: node tools/polaris-cube/compare_looks.cjs OUT.png [REV]
   REV: the commit to take the Polaris pictures from (default: what is checked out), e.g. the Guide's draft. */
const {chromium} = require('playwright'), fs = require('fs'), path = require('path'), {execFileSync} = require('child_process');
const R = path.resolve(__dirname, '../..'), out = process.argv[2], rev = process.argv[3];
if (!out) { console.error('usage: node compare_looks.cjs OUT.png [REV]'); process.exit(1); }
const uri = (f, data) => 'data:image/' + (f.endsWith('svg') ? 'svg+xml' : f.endsWith('webp') ? 'webp' : 'jpeg') + ';base64,'
  + (data || fs.readFileSync(path.join(R, f))).toString('base64');
const polaris = n => { const f = 'guides/polaris-cube/img/' + n + '.webp';
  return uri(f, rev && execFileSync('git', ['-C', R, 'show', rev + ':' + f], {maxBuffer: 1 << 26})); };
const first = d => uri(d + '/' + fs.readdirSync(path.join(R, d)).find(f => f.endsWith('.svg')
  && fs.readFileSync(path.join(R, d, f), 'utf8').includes('data:image/webp')));
const items = [['Your Polaris (photo)', uri('tools/polaris-cube/photos/face-solved-yellow-straight.jpg')],
  ['Polaris guide picture', polaris('s1-goal')], ['Polaris, front', polaris('n-front')],
  ['3x3 guide', first('guides/beginner-3x3/img')], ['2x2 guide', first('guides/2x2/img')]];
(async () => {
  const b = await chromium.launch(), p = await b.newPage({viewport: {width: 1200, height: 850}});
  await p.setContent('<body style="margin:0;background:#fff;font:20px sans-serif;display:grid;grid-template-columns:repeat(3,400px)">'
    + items.map(([t, u]) => `<figure style="margin:0;padding:8px;text-align:center"><img src="${u}" style="width:384px;height:370px;object-fit:contain"><figcaption>${t}</figcaption></figure>`).join(''));
  await p.screenshot({path: out});
  await b.close();
})();
