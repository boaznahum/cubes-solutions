// Play with the cube (#279): which layer does a finger mean, and how far is it turned? Only numbers, no page and nothing of the 3x3: for every cube of n layers (tests: test/touch.mjs, and with a finger test/play.cjs).
// A cube lies round 0, its sides at +half and -half; x right, y up, z to the reader at the start. Everything is seen without perspective, as in all our apps.
const RAD = Math.PI / 180, dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
/** From where we look: the directions to the right, up, and to the eye. yaw 45, pitch 35.26: the picture of the guides, front on the left and right on the right. */
export const START = { yaw: 45, pitch: Math.atan(Math.SQRT1_2) / RAD };
export function look({ yaw, pitch }) {
  const y = yaw * RAD, p = pitch * RAD, eye = [Math.sin(y) * Math.cos(p), Math.sin(p), Math.cos(y) * Math.cos(p)], right = [Math.cos(y), 0, -Math.sin(y)];
  return { right, up: cross(eye, right), eye };
}
/** The matrix, column by column, that turns the cube so that the fixed camera of the 3x3 (START) sees it as from `view`. */
export function held(view) { const a = look(START), b = look(view), m = []; for (let c = 0; c < 3; c++) for (let r = 0; r < 3; r++) m.push(a.right[r] * b.right[c] + a.up[r] * b.up[c] + a.eye[r] * b.eye[c]); return m; }
/** The place on the cube under a point of the picture (x to the right, y up, in pieces, from the middle of the cube): {at, axis, side}, or null: outside the cube. */
export function touched([x, y], view, half) {
  const { right, up, eye } = look(view);
  for (let axis = 0; axis < 3; axis++) {
    const side = Math.sign(eye[axis]); if (Math.abs(eye[axis]) < .17) continue;      // a side seen from its edge (under 10 degrees) can't be touched: nobody can aim at it
    const t = (side * half - right[axis] * x - up[axis] * y) / eye[axis], at = [0, 1, 2].map(i => right[i] * x + up[i] * y + eye[i] * t);
    if (at.every((v, i) => i === axis || Math.abs(v) <= half)) return { at, axis, side };
  }
  return null;
}
/** The layer that a finger means: on `hit` it has gone by [dx, dy] (y up). n: layers of the cube. null: not clear yet, wait for more of the way.
 *  {axis, layer, way, per}: layer 0 is at the negative side; way: the direction on the picture in which the side goes when the layer turns positively about its axis; per: so many pieces of way for one radian. */
export function meant(hit, [dx, dy], view, n, sure = .12) {
  const { right, up } = look(view), far = Math.hypot(dx, dy), normal = [0, 0, 0]; normal[hit.axis] = hit.side;
  const all = [0, 1, 2].filter(a => a !== hit.axis).map(axis => {
    const a = [0, 0, 0]; a[axis] = 1; const goes = cross(a, normal), s = [dot(goes, right), dot(goes, up)], long = Math.hypot(...s) || 1e-9, way = [s[0] / long, s[1] / long];
    return { axis, layer: Math.min(n - 1, Math.max(0, Math.floor(hit.at[axis] + n / 2))), way, per: Math.max(long, .35) * n / 2, fits: Math.abs(dx * way[0] + dy * way[1]) / far };
  }).sort((p, q) => q.fits - p.fits);
  return all[0].fits - all[1].fits < sure ? null : all[0];
}
/** How far the layer is turned, in radians, when the finger has gone by [dx, dy]. */
export const angle = (m, [dx, dy]) => (dx * m.way[0] + dy * m.way[1]) / m.per;
/** The finger lets go: so many quarter turns. speed: radians in a thousandth of a second at the end. A flick counts too; a layer that was turned a little and let go goes back: 0. */
export function quartersAt(turned, speed) {
  const q = turned / (Math.PI / 2), near = Math.round(q);
  if (near === 0 && Math.abs(q) > .1 && Math.abs(speed) > .002 && Math.sign(speed) === Math.sign(q)) return Math.sign(q);
  return near;
}
/** The reader turned the cube round: so many quarter turns further round stands the front now (0 to 3). */
export const round = yaw => ((Math.round((yaw - START.yaw) / 90) % 4) + 4) % 4;
/** The letter on a button, as the reader sees the cube -> the letter of the cube. Only the four sides change; the top stays the top. */
export const named = (letter, turns) => { const i = 'FRBL'.indexOf(letter); if (i >= 0) return 'FRBL'[(i + turns) % 4]; return letter; };
/** A move written back: R -> R', and a whole row of them: "R U2" -> "U2 R'". */
export const inverse = moves => moves.split(' ').reverse().map(m => (m.endsWith('2') ? m : m.endsWith("'") ? m.slice(0, -1) : m + "'")).join(' ');
/** A move on a button, as the reader sees the cube -> the move of the cube. M and S, x and z change their letter too, and sometimes their direction; U, D, E and y stay. */
export function asCube(move, turns) {
  const c = move[0], like = { M: 'L', S: 'F', x: 'R', z: 'F' }[c]; if (!like) return named(c, turns) + move.slice(1);
  const out = ('MS'.includes(c) ? { L: 'M', R: "M'", F: 'S', B: "S'" } : { R: 'x', L: "x'", F: 'z', B: "z'" })[named(like, turns)];
  return move.endsWith('2') ? out[0] + '2' : move.endsWith("'") ? inverse(out) : out;
}
/** The other way: a move of the cube, as the reader sees it. */
export const asSeen = (move, turns) => asCube(move, (4 - turns) % 4);
