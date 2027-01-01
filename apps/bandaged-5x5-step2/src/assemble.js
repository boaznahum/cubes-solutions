// Six read faces, in any order and any way round -> one cube. The light and the colours: apps/shared/light.js.
import { assign } from '../../shared/assign.js';
import { colourReader, far, mid, spun } from '../../shared/light.js';
import { big, CELLS, Cube, PIECES, FACES, kind, pieceOf } from './cube.js';

export const COLOUR_OF = { F: 'B', R: 'R', B: 'G', L: 'O', U: 'Y', D: 'W' };
export const NAMES = { B: 'blue', R: 'red', G: 'green', O: 'orange', Y: 'yellow', W: 'white' };
const FACE_OF = Object.fromEntries(Object.entries(COLOUR_OF).map(([f, c]) => [c, f])), CS = Object.keys(NAMES);
const LONG = .75;                     // a line this bright (against its squares) is no black line: one long tile. Real photos: 0.97+ or under 0.52

const PLAIN = { Y: [236, 226, 50], W: [226, 224, 222], B: [90, 164, 220], G: [47, 160, 80], R: [189, 47, 69], O: [240, 122, 44] };
const { NOMINAL, centres, inLight, ownLights, shining } = colourReader({ n: 5, plain: Object.fromEntries(CS.map(c => [c, PLAIN[c]])), middle: 3 }), spin = spun(5);

/** One photo's 25 squares in plain light -> their colours. The centre's is known. */
function squaresIn(g, middle) {
  let now = NOMINAL;
  const pick = (v, k) => (k === 12 ? middle : CS.reduce((a, b) => (far(v, now[b]) < far(v, now[a]) ? b : a)));
  for (let n = 0; n < 4; n++) {
    const to = {};
    g.forEach((v, k) => { const c = pick(v, k); (to[c] = to[c] || []).push(v); });
    now = Object.fromEntries(CS.map(c => [c, to[c] ? [0, 1, 2].map(j => { const k = Math.min(1, to[c].length / 3); return NOMINAL[c][j] * (1 - k) + mid(to[c].map(v => v[j])) * k; }) : NOMINAL[c]]));
  }
  return g.map(pick);
}

/** The best ways to say which photo has which centre, each photo in its own light (#19): [{centre, read}, ...] */
const ownReads = faces => ownLights(faces, 5).map(({ centre, lamps }) => ({ centre, read: faces.map((f, i) => squaresIn(inLight(f, centre[i], lamps[i]), centre[i])) }));

/** The colour of every square, from the six photos: the centres first (six different colours, one light), then each photo. */
function colours(faces) {
  const { centre, lamp, own, twice } = centres(faces);
  if (twice.length) return { error: 'twice', twice: twice.map(i => own[i]), missing: twice.map(i => centre[i]), photos: own.flatMap((c, i) => (twice.some(k => own[k] === c) ? [i] : [])) };
  // read[t][i]: photo i in the light of the six centres (t = 0), in plain light (2), in between (1). A phone may colour each photo its own way.
  const read = [1, 0, .5].map(t => faces.map((f, i) => squaresIn(inLight(f, centre[i], lamp.map(v => v ** t)), centre[i])));
  return { centre, read };
}

export const RING = PIECES.map(ids => ({ ids, type: kind(ids[0]) }));
/** A piece's name by its colours, the same whichever way it sits. An edge half also has a left and a right form. */
export function nameOf({ ids, type }, col) {
  const t = ids.map(id => col[id]);
  if (type === 'corner') { const o = handed(ids) ? t : [t[0], t[2], t[1]]; return [0, 1, 2].map(i => o[i] + o[(i + 1) % 3] + o[(i + 2) % 3]).sort()[0]; }
  if (type === 'midge') return t.slice().sort().join('');
  return 'half ' + (halfForm(ids) ? t[0] + t[1] : t[1] + t[0]);
}
const AX = { U: [0, 1, 0], D: [0, -1, 0], F: [0, 0, 1], B: [0, 0, -1], R: [1, 0, 0], L: [-1, 0, 0] };
const det = (a, b, c) => a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
const handed = ids => det(...ids.map(id => AX[id[0]])) > 0;
function halfForm(ids) {                                           // which way along the edge the half lies, seen from its first square
  const [a, b] = ids, r = +a[1] - 3, c = +a[2] - 3, n = AX[a[0]], m = AX[b[0]];
  // the step from the middle of the edge to this half, as a direction in space
  const rowDir = { F: [0, -1, 0], R: [0, -1, 0], B: [0, -1, 0], L: [0, -1, 0], U: [0, 0, 1], D: [0, 0, -1] }[a[0]], colDir = { F: [1, 0, 0], B: [-1, 0, 0], R: [0, 0, -1], L: [0, 0, 1], U: [1, 0, 0], D: [1, 0, 0] }[a[0]];
  const along = Math.abs(r) === 1 ? rowDir.map(v => v * r) : colDir.map(v => v * c);
  return det(n, m, along) > 0;
}
const SOLVED = Object.fromEntries(CELLS.map(id => [id, COLOUR_OF[id[0]]]));
/** Every piece of this cube, by its name: how many there are */
export const WANT = {};
for (const p of RING) { const n = nameOf(p, SOLVED); WANT[n] = (WANT[n] || 0) + 1; }
const NEIGHBOUR = new Set();                                       // two places that a long tile can join: one step apart
for (const a of CELLS) for (const b of CELLS) if (a[0] === b[0] && Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) === 1) NEIGHBOUR.add(a + b);

/** What doesn't fit: pieces the cube doesn't have, and long tiles that can't be. 0 = a real cube. */
function wrong(col, pairs) { const t = tilesOf(pairs); return pieces(col) + t.bad + strangers(col, t.tiles).length; }
function pieces(col) {
  const n = {};
  for (const p of RING) { const t = nameOf(p, col); n[t] = (n[t] || 0) + 1; }
  let bad = 0;
  for (const t in { ...n, ...WANT }) bad += Math.abs((n[t] || 0) - (WANT[t] || 0));
  return bad;
}
// Which two pieces each long tile holds: on this cube always the same two. The colours of the pieces alone can fit in more than one way round (#53).
const HOME = [...'FRBL'].flatMap(f => ['1', '2', '3', '4', '5'].map(c => [`${f}1${c}`, `${f}2${c}`])), BY_ID = Object.fromEntries(RING.flatMap(p => p.ids.map(id => [id, p]))), INNER = ['x', 't'];
const holds = ([a, b], col) => [a, b].map(id => (INNER.includes(kind(id)) ? kind(id) + col[id] : nameOf(BY_ID[id], col))).sort().join(' ');
const REAL = new Set(HOME.map(t => holds(t, SOLVED)));
/** The long tiles that this cube doesn't have: other pieces, or two colours. */
const strangers = (col, tiles) => {
  const seen = new Map(), where = t => t.map(id => (BY_ID[id] ? BY_ID[id].ids.join('') : id)).sort().join();      // a tile on an edge of the cube shows on two faces: still one tile
  return tiles.filter(t => { const h = holds(t, col), at = where(t), bad = !REAL.has(h) || (seen.get(h) || at) !== at || col[t[0]] !== col[t[1]]; seen.set(h, at); return bad; });
};
/** The long tiles from the joined squares. A corner tile shows on two faces: both must show it. */
function tilesOf(pairs) {
  const has = new Set(pairs.map(p => p.slice().sort().join())), tiles = [], count = { 'corner,wing': 0, 'midge,t': 0, 'wing,x': 0 };
  let bad = 0;
  for (const [a, b] of pairs) {
    const k = [a, b].map(kind).sort().join();
    if (!(k in count)) { bad++; continue; }
    if (k === 'corner,wing') {
      const twin = pieceOf(a).flatMap(x => pieceOf(b).filter(y => x[0] === y[0] && x[0] !== a[0] && NEIGHBOUR.has(x + y)).map(y => [x, y].sort().join()))[0];
      if (!has.has(twin)) bad++;
      else if ([a, b].sort().join() > twin) continue;              // counted once
    }
    count[k]++; tiles.push([a, b]);
  }
  bad += Math.abs(count['corner,wing'] - 4) + Math.abs(count['midge,t'] - 4) + Math.abs(count['wing,x'] - 8);
  return { tiles, bad };
}

const LIMIT = 6;
/** One light for all photos, or plain light, or between: what gives the most real cube. */
function common(faces, c) {
  // the light that gives the most real cube, first one for all photos, then photo by photo
  const make = use => ({ use, ...together(faces, c.centre, use.map((t, i) => c.read[t][i])) });
  let best = make([0, 0, 0, 0, 0, 0]);
  for (const t of [1, 2]) if (best.bad) { const r = make(Array(6).fill(t)); if (r.bad < best.bad) best = r; }
  for (let go = true; best.bad && go;) {
    go = false;
    for (let i = 0; i < 6; i++) for (const t of [0, 1, 2]) if (best.bad && t !== best.use[i]) {
      const r = make(best.use.map((u, j) => (j === i ? t : u)));
      if (r.bad < best.bad) { best = r; go = true; }
    }
  }
  return best;
}

const each25 = col => CS.every(c => CELLS.filter(id => col[id] === c).length === 25);
// Square by square a sticker with a lamp on it can't be told from another colour. But every piece is there once: of all real cubes the one is taken whose colours are nearest to the photos.
/** A piece's squares in the order in which its colours are compared: a corner clockwise, an edge half as in its name. */
const order = ({ ids, type }) => (type === 'corner' ? (handed(ids) ? ids : [ids[0], ids[2], ids[1]]) : type !== 'midge' && !halfForm(ids) ? [ids[1], ids[0]] : ids);
const SPOTS = [...['corner', 'midge', 'wing'].map(t => RING.filter(p => p.type === t).map(order)), ...INNER.map(t => CELLS.filter(id => kind(id) === t).map(id => [id]))].map((spots, k) => ({ spots, turns: [3, 2, 1, 1, 1][k], homes: spots.map(s => s.map(id => SOLVED[id])) }));
/** The nearest cube with all the right pieces. d: {square: {colour: how far}}. */
function nearest(d) {
  const col = Object.fromEntries(FACES.split('').map(f => [f + '33', CS.find(c => d[f + '33'][c] === 0)])); let cost = 0, gap = 1e9;
  for (const { spots, turns, homes } of SPOTS) {
    const way = spots.map(s => homes.map(h => { let least = [1e9]; for (let by = 0; by < turns; by++) { const c = h.reduce((t, x, i) => t + d[s[(i + by) % s.length]][x], 0); if (c < least[0]) least = [c, by]; } return least; }));
    const to = assign(way.map(r => r.map(x => x[0])));
    to.forEach((h, i) => to.slice(0, i).forEach((g, j) => { if (homes[h].join() !== homes[g].join()) gap = Math.min(gap, way[i][g][0] + way[j][h][0] - way[i][h][0] - way[j][g][0]); }));
    to.forEach((h, i) => { const [c, by] = way[i][h]; cost += c; homes[h].forEach((x, k) => { col[spots[i][(k + by) % spots[i].length]] = x; }); });
  }
  return { col, cost, gap };
}
/** No light alone gives a real cube: a lamp may shine on some stickers (#139). The nearest real cube whose long tiles are real too, if the photos need little bending for it. */
function shone(faces, c, best) {
  const first = d => CS.reduce((a, b) => (d[b] < d[a] ? b : a)), own = ownLights(faces, 2); let top = null;
  for (const { centre, lamps } of [...(c.error ? [] : [{ centre: c.centre }]), ...own]) {
    const look = shining(faces, centre, lamps), read = look.map(sq => sq.map(first)), nr = Object.fromEntries(centre.map((x, i) => [FACE_OF[x], i]));
    for (const w of orderly(sidesOf(faces, centre, read))) {
      const d = {}; for (const f in w.at) w.at[f].forEach((id, k) => { d[id] = look[nr[f]][k]; });
      const { col, gap } = nearest(d), bad = wrong(col, w.prs); if (bad) continue;
      const bent = CELLS.reduce((t, id) => t + d[id][col[id]] - d[id][first(d[id])], 0);
      if (!top || bent < top.bent) top = { bad, col, prs: w.prs, bent, gap };
    }
  }
  return top && top.bent < BENT && top.gap > GAP ? top : best;
}
/** BENT: the photos may be bent only so little for it. Made-up shine on six cubes: right ones mostly under 8, wrong ones from 21.
 *  GAP: every other real cube must be so much further away. Two small squares of a face can change places and it is still a real cube: wrong ones had 0 to 5. */
const BENT = 8, GAP = 7;

/** faces: six of readFace(). Returns {cube, bad, yellow, counts} or {error, ...}. bad = 0: every piece and every long tile is real;
 *  badTiles = 0: the long tiles are (all that step 2 needs). */
export function assemble(faces) {
  const c = colours(faces); let best = { bad: 1e9 };
  if (!c.error) best = common(faces, c);
  if (best.bad) for (const o of ownReads(faces)) {
    let r = { use: [], ...together(faces, o.centre, o.read) };
    if (r.bad && !c.error && o.centre.join() === c.centre.join()) for (let i = 0; i < 6; i++) for (const t of [0, 1, 2]) { const read = (r.read || o.read).map((v, j) => (j === i ? c.read[t][i] : v)), x = together(faces, o.centre, read); if (x.bad < r.bad) r = { ...x, read }; }
    if (r.bad < best.bad) best = r; if (!best.bad) break;
  }
  if (!each25(best.col)) best = shone(faces, c, best);             // (each colour 25 times and still no real cube: stickers changed places, no light does that)
  if (c.error && best.bad > LIMIT) return c;
  const t = tilesOf(best.prs);
  const r = judge(new Cube(best.col, t.tiles), best.bad, t.bad);
  // stickers that changed places: every colour is still there 25 times, but the pieces don't fit. A square that was read wrong changes the count (#15)
  return { ...r, moved: r.unsure && Object.keys(NAMES).every(c => r.counts[c] === 25) };
}

/** One face its four ways round: [{name: colour}, pairs of joined names]. Only the different ones: a face that looks the same after a turn has fewer. */
function waysOf(face, colours, joined) {
  let at = [...Array(25).keys()]; const seen = new Set();          // photo square -> square on the face
  return [0, 1, 2, 3].map(() => {
    const id = k => face + (Math.floor(at[k] / 5) + 1) + (at[k] % 5 + 1), out = [Object.fromEntries(colours.map((v, k) => [id(k), v])), joined.map(([a, b]) => [id(a), id(b)]), colours.map((_, k) => id(k))];
    at = at.map(spin);
    return out;
  }).filter(([col, prs]) => { const k = Object.keys(col).sort().map(id => col[id]).join('') + prs.map(p => p.slice().sort().join()).sort(); return !seen.has(k) && seen.add(k); });
}
/** The six faces with these colours, turned so that they make the most real cube. */
function together(faces, centre, read) {
  return best(sidesOf(faces, centre, read))[0];
}
const sidesOf = (faces, centre, read) => Object.fromEntries(faces.map((f, i) => [FACE_OF[centre[i]], waysOf(FACE_OF[centre[i]], read[i], f.joins.filter(j => j[2] > LONG))]));
/** All cubes that these six photos can show: [cube, ...]. More than one: the photos can't tell, only the reader can (#53). */
export function fits(cube) {
  const pairs = Object.entries(cube.long()).filter(([a, b]) => a < b), nr = id => (id[1] - 1) * 5 + +id[2] - 1, seen = new Set();
  return best(Object.fromEntries([...FACES].map(f => [f, waysOf(f, CELLS.filter(id => id[0] === f).sort().map(id => cube.colours[id]), pairs.filter(p => p[0][0] === f).map(p => p.map(nr)))])))
    .map(r => new Cube(r.col, tilesOf(r.prs).tiles)).filter(c => { const k = CELLS.map(id => c.colours[id]).join('') + c.look().sort(); return !seen.has(k) && seen.add(k); });
}
/** sides: {face: its ways round}. The ways to put them together, the most likely ones first: [{col, prs, at}, ...] */
function* orderly(sides) {
  // two faces that meet: how many squares along their edge are pieces the cube doesn't have
  const meet = {};
  for (const p of RING) if (p.ids.length === 2) {
    const [a, b] = p.ids.map(id => id[0]);
    for (let i = 0; i < sides[a].length; i++) for (let j = 0; j < sides[b].length; j++) if (!WANT[nameOf(p, { ...sides[a][i][0], ...sides[b][j][0] })]) { const k = a + i + b + j; meet[k] = (meet[k] || 0) + 1; }
  }
  const pairs = [...new Set(RING.filter(p => p.ids.length === 2).map(p => p.ids.map(id => id[0]).join('')))];
  const ways = [];
  for (let n = 0; n < 4096; n++) {
    const w = Object.fromEntries([...FACES].map((f, i) => [f, (n >> (2 * i)) & 3]));
    if ([...FACES].some(f => w[f] >= sides[f].length)) continue;
    ways.push([pairs.reduce((s, [a, b]) => s + (meet[a + w[a] + b + w[b]] || 0), 0), w]);
  }
  ways.sort((a, b) => a[0] - b[0]);
  for (const [n, [off, w]] of ways.entries()) {
    if (n >= 60 && off > ways[0][0]) break;                        // (the best ones all, of the others enough)
    yield { col: Object.assign({}, ...[...FACES].map(f => sides[f][w[f]][0])), prs: [...FACES].flatMap(f => sides[f][w[f]][1]), at: Object.fromEntries([...FACES].map(f => [f, sides[f][w[f]][2]])) };
  }
}
/** All ways to put the sides together that are equally good, and none is better: [{bad, col, prs}, ...] */
function best(sides) {
  let top = [];
  for (const { col, prs } of orderly(sides)) {
    const bad = wrong(col, prs);
    if (!top.length || bad < top[0].bad) top = []; if (!top.length || bad === top[0].bad) top.push({ bad, col, prs });
  }
  return top;
}

/** Where a square is wrong: a piece that the cube doesn't have, or has too often (then all of them: one is wrong), and a long tile with two colours. */
function odd(cube) {
  const col = cube.colours, long = cube.long(), n = {}, name = Object.fromEntries(RING.map(p => [p.ids[0], nameOf(p, col)]));
  for (const t of Object.values(name)) n[t] = (n[t] || 0) + 1;
  const off = new Set(RING.filter(p => n[name[p.ids[0]]] > (WANT[name[p.ids[0]]] || 0)).flatMap(p => p.ids));
  for (const id of strangers(col, cube.tiles).flat()) off.add(id);
  return CELLS.filter(id => long[id] && col[long[id]] !== col[id] || off.has(id));
}
/** Everything the app wants to know about a cube that was read, or changed by hand. */
export function judge(cube, bad = pieces(cube.colours) + strangers(cube.colours, cube.tiles).length, badTiles = 0) {
  const counts = {}, col = cube.colours;
  for (const id of CELLS) counts[col[id]] = (counts[col[id]] || 0) + 1;
  const row = f => ['11', '13', '15'].map(k => col[f + k]);
  const yellow = ['U11', 'U13', 'U15', 'U31', 'U35', 'U51', 'U53', 'U55'].every(id => col[id] === 'Y') && [...'FRBL'].every(f => new Set(row(f)).size === 1);
  const strange = odd(cube), unsure = !!bad || strange.length > 0 || Object.keys(NAMES).some(c => ['x', 't'].some(k => CELLS.filter(id => col[id] === c && kind(id) === k).length !== 4));      // a wrong square in the middle of a face makes no piece that can't be: only the count shows it: 4 of each kind in each colour
  // not done: hard to read (every square of the layer that is wrong is a strange one), or really not done yet. first: the corners and the edge middles are all real, so step 1 can begin
  const layer = yellow ? null : yellowDone(cube).colours, off = CELLS.filter(id => layer && layer[id] !== col[id]), nearly = !yellow && off.length < 7 && off.every(id => strange.includes(id)), first = !strange.some(big);
  return { cube, bad, unsure, badTiles, yellow, nearly, first, counts, odd: strange, tiles: cube.look() };
}

/** The reader says the yellow layer is done, the photos were hard to read: the same cube with that layer's colours put right. */
export function yellowDone(cube) {
  const c = cube.copy();
  for (const k of ['11', '13', '15', '31', '35', '51', '53', '55']) c.colours['U' + k] = 'Y';      // only that layer's own pieces: steps 3 and 4 need the others as they are
  for (const f of 'FRBL') {
    const row = [1, 3, 5].map(k => cube.colours[f + '1' + k]), most = row.find(v => row.filter(x => x === v).length > 1) || cube.colours[f + '33'];
    for (const k of [1, 3, 5]) c.colours[f + '1' + k] = most;
  }
  return c;
}
