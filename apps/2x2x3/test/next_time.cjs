// What a second tap on Next costs, for both ways: from the tap to the first painted picture of the new move, the longest time the page was busy, and the functions that took it. It only measures; next_twice.cjs judges.
//   NODE_PATH=$(npm root -g) node test/next_time.cjs [live]
const { open, ready, next } = require('./site.cjs');
(async () => {
  const site = await open(process.argv[2]);
  for (const way of ['beginner', 'advanced']) {
    const p = await site.page(); await ready(p, 7); await p.click('#sound'); if (way === 'advanced') await p.click('[data-way=advanced]');
    const row = () => p.evaluate(() => document.querySelectorAll('#title span').length); for (let k = 0; k < 90 && await row() < 3; k++) await next(p);
    const c = await p.context().newCDPSession(p); await c.send('Profiler.enable'); await c.send('Profiler.setSamplingInterval', { interval: 500 }); await c.send('Profiler.start');
    const l = await p.evaluate(async () => {
      const sleep = ms => new Promise(r => setTimeout(r, ms)), press = () => document.getElementById('next').click(), busy = [], out = []; new PerformanceObserver(o => busy.push(...o.getEntries().map(e => [e.startTime, e.duration]))).observe({ entryTypes: ['longtask'] });
      const at = () => JSON.parse(localStorage.getItem('2x2x3')).at; press(); await sleep(400);
      for (let k = 0; k < 3; k++) {
        const t0 = performance.now(), was = at(); press(); const click = performance.now() - t0, painted = await new Promise(r => requestAnimationFrame(() => { const m = new MessageChannel(); m.port1.onmessage = () => r(performance.now() - t0); m.port2.postMessage(0); }));
        await sleep(500); const b = busy.filter(([t]) => t >= t0 - 5 && t < t0 + 500); out.push({ to: at() === was ? 'the next move' : 'the next page', click, painted, longest: Math.max(0, ...b.map(x => x[1])), blocks: b.map(([t, d]) => `${Math.round(t - t0)}+${Math.round(d)}`).join(' ') });
        if (at() !== was) { press(); await sleep(400); }                                              // a new page: its first tap begins its turn
      }
      return out;
    });
    const { profile } = await c.send('Profiler.stop'), own = {}, name = Object.fromEntries(profile.nodes.map(n => [n.id, `${n.callFrame.functionName || '(no name)'} ${n.callFrame.url.split('/').pop()}:${n.callFrame.lineNumber + 1}`]));
    profile.samples.forEach((id, i) => { own[name[id]] = (own[name[id]] || 0) + profile.timeDeltas[i] / 1000; });
    for (const x of l) console.log(`${way}, ${x.to}: the click ${Math.round(x.click)} ms, painted after ${Math.round(x.painted)} ms, longest busy ${Math.round(x.longest)} ms (${x.blocks})`);
    console.log(`  ${way}, most time in: ` + Object.entries(own).filter(([n]) => !/^\((idle|program|root)/.test(n)).sort((a, b) => b[1] - a[1]).slice(0, 7).map(([n, t]) => `${n} ${Math.round(t)} ms`).join('; ')); await p.close();
  }
  await site.close(); process.exit();
})().catch(e => { console.error(e.message); process.exit(2); });
