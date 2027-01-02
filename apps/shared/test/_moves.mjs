// The list "Moves" (#257) against the steps and the model: every letter that the steps use is there once, none too many, and each arrow goes the way in which the model turns the squares.
// The app gives: MOVES and arrowsOf (its src/moves.js), used: the moves of its steps, pairs(move): [where a square is, where it goes], in space, for some squares that turn. slope: so far may an arrow go up and down (the corner of a Skewb); also: letters that only some cubes need, not the ready ones.
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], dot = (a, b) => a.reduce((s, v, i) => s + v * b[i], 0), sum = list => list.reduce((s, v) => s.map((x, i) => x + v[i]), [0, 0, 0]), unit = v => { const l = Math.hypot(...v); return v.map(x => x / l); };
export function check({ MOVES, arrowsOf, used, pairs, slope = .25, also = [] }) {
  const wrong = [], letters = new Set(used.map(m => m.replace(/['2]$/, '')));
  for (const l of letters) if (!MOVES.includes(l)) wrong.push(`${l} is in the steps, not in the list`);
  for (const m of MOVES) if (!letters.has(m) && !also.includes(m)) wrong.push(`${m} is in the list, in no step`);
  if (new Set(MOVES).size !== MOVES.length) wrong.push('a letter twice');
  for (const m of MOVES) {
    const way = unit(sum(pairs(m).map(([a, b]) => cross(a, b)))), list = arrowsOf(m); if (!list.length) wrong.push(`${m}: no arrow`);
    for (const { pts, axis } of list) {
      const flat = pts.map(p => p.map((v, i) => v - dot(p, way) * way[i])), turned = dot(sum(flat.slice(1).map((p, i) => cross(flat[i], p))), way), size = sum(flat.map(p => [Math.hypot(...p), 0, 0]))[0] / flat.length;
      if (turned < .3 * size ** 2) wrong.push(`${m}: the arrow goes the other way, or not round the axis (${(turned / size ** 2).toFixed(2)})`);
      const up = pts.map(p => dot(p, way)); if (Math.max(...up) - Math.min(...up) > slope * size) wrong.push(`${m}: the arrow leaves its layer`);
      if (axis && Math.abs(dot(unit(axis), way)) < .999) wrong.push(`${m}: the axis is another one`);
    }
  }
  console.log(wrong.length ? 'WRONG\n  ' + wrong.join('\n  ') : `all right: ${MOVES.length} moves, as in the steps, and each arrow goes the way of its move`); process.exitCode = wrong.length ? 1 : 0;
}
