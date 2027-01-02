// A preview for Boaz of his idea for Step 3 (30 December 2026: only L, the working corner at the bottom front left): one corner from no leaf to three, drawn by the app, frame by frame. Not for a page. The question itself: leaves_rl_try.mjs
//   NODE_PATH=$(npm root -g) node tools/polaris-cube/leaves_rl_clip.cjs OUTDIR [stills]      -> OUTDIR/clip.mp4 and pictures 1.png ...; stills: only the pictures. "f" is the twist of the working corner: it has no letter yet.
const { open } = require('../../apps/polaris-cube/test/site.cjs'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const [, , out, only] = process.argv, FPS = 15, PAGES = Math.max(2, Math.min(4, require('os').cpus().length)), frames = path.join(out, 'frames');
(async () => {
  fs.mkdirSync(frames, { recursive: true }); const sites = [], box = { x: 0, y: 98, width: 390, height: 498 };
  const ready = async (scale = 2) => {
    const site = await open(''); sites.push(site);      // each page its own browser: the pages of one browser draw one after the other
    const p = await site.page({ viewport: { width: 390, height: 664 }, deviceScaleFactor: scale, hasTouch: true }, { at: '#ready=p02&step=3' }); p.setDefaultTimeout(100000); await p.waitForFunction(() => app.steps.length); await p.evaluate(() => { for (const k of ['sentence', 'letter', 'shortest', 'longest', 'beforeMoves', 'outline', 'outlineNamed', 'arrow', 'turn', 'wholeTurn', 'firstWords', 'roll']) app.PACE[k] = 1; app.PACE.nextPage = 6e5; }); await p.waitForFunction(() => !app.busy);
    const plan = await p.evaluate(async () => {
      const root = location.href.split(/[?#]/)[0] + 'src/', [{ step, solved, CORNERS, cap, nameOf }, { look, rightLeaves, leafPlace }, { arrows }, { camera }, { VIEW }, { part }] = await Promise.all(['cube', 'see', 'arrows', 'render', 'draw'].map(f => import(`${root}${f}.js`)).concat(import(`${root}../../shared/arrow.js`)));
      const C = { L: 'ULF', R: 'URF', f: 'dlf', D: 'DRF', d: 'drf', r: 'urf', b: 'urb', B: 'URB', l: 'ulf', k: 'ulb', K: 'ULB', y: 'dlb' }, m = n => ({ kind: /[A-Z]/.test(n) ? 'turn' : 'twist', what: C[n[0]] + (n[1] || '') }), play = (c, row) => row.split(' ').reduce((c, n) => step(c, m(n)).next, c), back = row => row.split(' ').reverse().map(n => (n[1] ? n[0] : n + "'")).join(' ');
      const rows = ["L f L'", 'f', "L' f' L", 'f', "L f' L'"], all = rows.join(' '), inside = (c, x) => nameOf(cap(c.pose[x], x));
      // the start: the bottom right corners are finished; the working corner has no right leaf; the others are mixed. Made backwards from the end
      globalThis.demo = []; const info = {}, begin = step(solved(), { kind: 'all', what: 60 }).next, ALL = CORNERS.map(nameOf), KEEP = ['DRF', 'DRB', 'DLF']; let cube, mixed, seed = 5; const dice = n => (seed = seed * 16807 % 2147483647) % n;
      const done = c => { const n = {}; rightLeaves(look(c)).forEach(p => { const k = p.slice(0, 3); n[k] = (n[k] || 0) + 1; }); return n; }, at = (c, place) => Object.keys(c.pose).find(q => q.startsWith('leaf') && leafPlace(c, q) === place);
      // rows that leave these three corners alone, some of them one after the other, until nothing else is right by chance
      const three = (c, [x, t, b]) => [['turn', x], ['twist', t.toLowerCase() + b], ['turn', x + "'"]].reduce((c, [kind, what]) => step(c, { kind, what }).next, c), free = ALL.flatMap(x => ALL.flatMap(t => (x === t ? [] : ['', "'"].map(b => [x, t, b])))).filter(l => KEEP.every(k => done(three(begin, l))[k] === 3));
      for (;;) { mixed = begin; for (let k = 0; k < 9; k++) mixed = three(mixed, free[dice(free.length)]); for (const k of KEEP) for (let n = 0; n < 2 && look(mixed)[`${k}.D`] !== 'R'; n++) mixed = step(mixed, { kind: 'twist', what: k.toLowerCase() }).next; cube = play(mixed, back(all)); const a = done(cube), b = done(mixed); if (KEEP.every(k => b[k] === 3) && !a.DLF && !b.DLB && ['URF', 'ULF', 'URB', 'ULB'].every(k => (b[k] || 0) < 2)) break; }
      const colours = c => { const n = done(c); return q => { if (!q.startsWith('leaf')) return true; const p = leafPlace(c, q); return n[p.slice(0, 3)] === 3 || p.startsWith('DLF') && rightLeaves(look(c)).includes(p); }; };
      const add = (seconds, o) => demo.push({ seconds, ...o }); let i = 0;
      for (const row of rows) {
        const big = row.length > 1, end = play(cube, row), leaf = big && at(end, 'DLF:D'), from = big && leafPlace(cube, leaf), spot = { place: 'DLF:D', colour: 'cyan' }, pink = { piece: leaf, colour: 'orange' }, known = colours(cube), matters = q => known(q) || q === leaf, names = row.split(' ');
        const WORDS = { 'URF:U': 'top front right corner, on top', 'URF:F': 'top front right corner, in front', 'ULB:L': 'top back left corner, on the left', 'ULB:U': 'top back left corner, on top' };
        if (big) { (info.from ||= []).push(from); add(2.6, { cube, title: names, now: -1, text: `Leaf: ${WORDS[from] || from}. It goes to the bottom of the working corner.`, marks: [spot, pink], flies: [[leaf, at(cube, 'DLF:D')]], matters, still: ++i }); }
        names.forEach((n, k) => { const a = m(n), t = step(cube, a), marks = big ? [pink] : [], text = big ? { L: 'Half the puzzle turns.', f: 'The working corner twists.' }[n[0]] : 'The next missing place comes to the bottom.'; const more = k < names.length - 1;
          add(.8, { cube, title: names, now: k, text, marks, arrow: a, matters, more: k > 0 }); add(1.1, { cube, title: names, now: k, text, marks, move: a, matters, more }); cube = t.next; add(more ? .35 : .1, { cube, title: names, now: k, text, marks, matters, more, still: row === rows[0] && cube !== mixed && i < 4 ? ++i : 0 }); });
        if (big) { const n = done(cube).DLF; const show = colours(cube); add(1.8, { cube, title: names, now: -1, text: n === 3 ? 'All 3 leaves are right: this corner is finished.' : `The leaf is in its place. ${n} of 3 leaves.`, marks: [pink], matters: show, still: n === 3 ? ++i : 0 }); if (n === 3) add(1.6, { cube, title: names, now: -1, text: 'All 3 leaves are right: this corner is finished.', marks: [], matters: show, still: ++i }); }
      }
      const d = app.drawing, $ = id => document.getElementById(id), { matters } = d; void matters; for (const id of ['pace', 'movesBtn', 'lostBtn', 'map']) $(id).style.visibility = 'hidden'; document.querySelectorAll('header, nav, #tools, #twoWays, #sound, #lang2').forEach(e => { e.style.visibility = 'hidden'; });
      const eye = camera(VIEW.yaw, VIEW.pitch).slice(6); let grown = null;
      globalThis.draw = (k, f) => {
        const s = demo[k]; d.fine = 1; d.matters = s.matters; d.leaves = true; d.faces = ['R', 'B', 'D']; d.away = !!s.more; d.arrows = s.arrow ? arrows(s.arrow, eye).map(p => ({ pts: p, axis: p.axis, far: p.far })) : s.flies ? d.flown(s.flies, s.cube) : [];
        if (s.arrow || s.flies) { grown = d.arrows; d.arrows = grown.map(a => ({ ...a, pts: part(a, Math.max(6, Math.round(a.pts.length * Math.min(1, f * 2)))) })); }
        if (s.move) { const t = step(s.cube, s.move); d.show(s.cube, s.marks, { pose: t.at(f), f, moving: t.moving, whole: false, next: t.next, faces: d.faces, more: s.more }); } else d.show(s.cube, s.marks);
        const h = $('title'); h.className = 'moves'; h.dir = 'ltr'; h.replaceChildren(...s.title.flatMap((m, i) => { const e = document.createElement('span'); e.className = i === s.now || s.now < 0 ? 'now' : 'seq'; e.textContent = m; return i ? [' ', e] : [e]; })); $('where').textContent = 'Step 3, a preview. f = the bottom left corner'; $('part').textContent = ''; document.querySelectorAll('#rolled .old').forEach(e => e.remove()); $('subtitle').textContent = s.text;
      };
      return { info, list: demo.map(({ seconds, move, arrow, flies, still }) => ({ seconds, moves: !!move, grows: !!(arrow || flies), still })) };
    }); return { p, plan };
  };
  const first = await ready(); console.log(JSON.stringify(first.plan.info)); const { list } = first.plan;
  for (const [k, s] of list.entries()) if (s.still) { await first.p.evaluate(k => draw(k, 1), k); await first.p.screenshot({ path: path.join(out, `${s.still}.png`), clip: box }); }
  if (first.p.errors.length) console.log(first.p.errors.join('; '));
  await sites.shift().close();
  if (only !== 'stills') {
    const jobs = list.flatMap((s, k) => { if (s.grows) return [...Array.from({ length: 5 }, (_, i) => ({ k, f: (i + 1) / 10, last: 1 / FPS })), { k, f: 1, last: s.seconds - 5 / FPS }];      // the arrow grows, then it stands
      const n = s.moves ? Math.round(s.seconds * FPS) : 1; return Array.from({ length: n }, (_, i) => ({ k, f: n === 1 ? 1 : (i + 1) / n, last: s.seconds / n })); }), pages = await Promise.all(Array.from({ length: PAGES }, () => ready(1.5))); console.log(`${jobs.length} frames`);
    await Promise.all(pages.map(async ({ p }, w) => { for (let j = w; j < jobs.length; j += PAGES) { await p.evaluate(([k, f]) => draw(k, f), [jobs[j].k, jobs[j].f]); await p.screenshot({ path: path.join(frames, `${j}.jpg`), type: 'jpeg', quality: 92, clip: box }); } }));
    fs.writeFileSync(path.join(frames, 'list.txt'), jobs.map((j, i) => `file ${i}.jpg\nduration ${j.last}\n`).join('') + `file ${jobs.length - 1}.jpg\n`);
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-i', path.join(frames, 'list.txt'), '-vf', `fps=${FPS},scale=584:-2`, '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '20', '-movflags', '+faststart', path.join(out, 'clip.mp4')]); fs.rmSync(frames, { recursive: true }); console.log('clip.mp4');
  }
  await Promise.all(sites.map(s => s.close()));
})().catch(e => { console.error(e.stack.split('\n').slice(0, 4).join('\n')); process.exit(1); });
