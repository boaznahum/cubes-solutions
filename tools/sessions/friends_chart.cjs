// The team as one phone picture, for Boaz to send to friends (Boaz, 2027-01-01). Black plastic, each role a sticker.
//   NODE_PATH=$(npm root -g) node tools/sessions/friends_chart.cjs OUT.png
const { chromium } = require('playwright'), fs = require('fs'), path = require('path')
const out = process.argv[2]
if (!out) { console.error('usage: friends_chart.cjs OUT.png'); process.exit(1) }
const logo = 'data:image/png;base64,' + fs.readFileSync(path.join(__dirname, '../../guides/assets/logo/logo-round-256.png')).toString('base64')
const cubes = ['3x3', '2x2', 'Skewb', 'Polaris', 'Bandaged 3x3', 'Bandaged 5x5', 'Five Axis 5x5']
const line = (h = 34) => `<div class="v" style="height:${h}px"></div>`
const steps = [
  ['w', 'Boaz', 'tries the new zoom in the 3x3 app: “Beautiful, consider it on more cubes”'],
  ['o', 'App', 'passes the exact words up to the Manager'],
  ['b', 'Manager', 'opens a task for all the cubes and asks Infra'],
  ['t', 'Infra', 'answers which cubes it fits, and asks: may I build it?'],
  ['b', 'Manager', 'puts the question in Boaz’s queue'],
]
const cheap = [
  ['y', 'Batches', 'Messages wait in a queue, and the Manager handles them all in one round. This morning: 18 at once.'],
  ['g', 'Cache', 'An AI goes over its whole chat again at every step. What it read in the last hour comes from a cache, much cheaper. Manager today: 97% from the cache.'],
  ['o', 'Memory', 'A chat gets full? It saves its notes, is cleared, and goes on from the notes.'],
  ['t', 'Sleep', 'No message, no work: a sleeping AI costs nothing.'],
]
const row = ([c, n, t]) => `<div class="step"><div class="s ${c}"><b>${n}</b></div><p>${t}</p></div>`
const html = `<!doctype html><meta charset="utf-8"><style>
*{box-sizing:border-box;margin:0}
body{width:1080px;background:#17181c;color:#f4f4f2;font-family:Inter,sans-serif;padding:56px 48px 52px}
header{display:flex;align-items:center;gap:28px;margin-bottom:40px}
header img{width:132px;height:132px}
h1{font:800 56px/1.08 'Inter Display',Inter;letter-spacing:-.02em}
header p{font-size:28px;color:#c3c5cc;margin-top:10px}
.s{border-radius:20px;padding:20px 26px;text-align:center;margin:0 auto}
.s b{display:block;font:800 40px/1.15 'Inter Display',Inter}
.s span{display:block;text-wrap:balance;font-size:27px;line-height:1.3;margin-top:4px}
.w{background:#fff;color:#17181c}.b{background:#1f5fd0;color:#fff}.g{background:#0e7f45;color:#fff}
.y{background:#ffd52e;color:#17181c}.o{background:#ff9130;color:#17181c}.r{background:#c5252e;color:#fff}.t{background:#3a3d47;color:#fff}
.v{width:6px;background:#70747f;margin:0 auto}
.pills{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
.pills i{font:600 27px Inter;border:3px solid #70747f;border-radius:12px;padding:9px 18px}
.team{border:3px solid #70747f;border-radius:28px;padding:26px 26px 30px}
.cap{font-size:28px;text-align:center;color:#c3c5cc;margin-bottom:18px}
.fork{height:34px;margin:0 calc((100% - 32px)/6);border:6px solid #70747f;border-bottom:0;position:relative}
.fork:after{content:"";position:absolute;left:50%;top:0;width:6px;height:100%;margin-left:-3px;background:#70747f}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.three .s,.two .s{width:100%;margin:0;padding:20px 14px}
.two{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.two b{font-size:32px}.two span{font-size:25px}
h2{font:800 40px 'Inter Display',Inter;margin:48px 0 20px}
.step{display:grid;grid-template-columns:190px 1fr;gap:22px;align-items:center;margin-bottom:12px}
.step .s{width:190px;padding:13px 8px;margin:0;border-radius:14px}.step .s b{font-size:28px}
.step p{font-size:29px;line-height:1.3}
.rules{display:grid;gap:12px;font-size:29px;line-height:1.35}.rules b{color:#ffd52e}
</style><header><img src="${logo}"><div><h1>One human,<br>a whole team of AIs</h1><p>How Boaz Cubes is made</p></div></header>
<div class="s w" style="width:560px"><b>Boaz</b><span>the human: has the ideas, decides</span></div>${line()}
<div class="s b" style="width:720px"><b>Manager</b><span>leads the teams, keeps Boaz’s question queue</span></div>${line()}
<div class="team"><div class="cap">Each puzzle has its own team</div><div class="pills">${cubes.map(c => `<i>${c}</i>`).join('')}</div>
<div style="height:24px"></div><div class="s g" style="width:560px"><b>QA</b><span>leads the team, tests all its work</span></div>${line(24)}<div class="fork"></div>
<div class="three"><div class="s y"><b>Guide</b><span>writes the solution page</span></div><div class="s o"><b>App</b><span>builds the app that solves with you</span></div><div class="s r"><b>Video</b><span>makes the films and the voice</span></div></div></div>
<h2>Helping all the teams</h2><div class="two"><div class="s t"><b>Infra</b><span>code that all the apps share</span></div><div class="s t"><b>Home computer</b><span>draws the videos on its graphics card</span></div><div class="s t"><b>Watcher</b><span>keeps the map of who is working</span></div></div>
<h2>How a message travels: a true story</h2>${steps.map(row).join('')}
<h2>How it stays fast and cheap</h2>${cheap.map(row).join('')}
<h2>The house rules</h2><div class="rules"><p><b>Work goes down, questions go up.</b> Every question has its own number.</p><p><b>One shared mailbox.</b> A message wakes the one it is for.</p><p><b>Test first, then publish.</b> That is the QA’s job.</p></div>`
;(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1200 }, deviceScaleFactor: 2 })
  await p.setContent(html); await p.evaluate(() => document.fonts.ready)
  await p.screenshot({ path: out, fullPage: true }); await b.close()
})()
