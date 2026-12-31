// "Scramble a cube" (#76): moves for a solved cube, white on top and blue in front, that its long tiles let through. Red and yellow never turn.
const TURNS = [...'UFRB'].flatMap(f => [f, f + "'", f + '2']), TWIN = { F: 'B', B: 'F' };
/** {moves: [...], cube}. random: 0 up to 1, as Math.random. Never the same side twice, nor front, back, front. Often the only side that can turn is the one just turned: then a step back, and another way. */
export function scramble(solved, random = Math.random, long = 24) {
  const way = [{ cube: solved, left: null }];                       // left: the moves from here that were not tried yet
  while (way.length <= long) {
    const here = way[way.length - 1], [a, b] = [way[way.length - 2]?.move?.[0], here.move?.[0]];
    here.left ||= TURNS.filter(m => m[0] !== b && !(b && TWIN[b] === a && a === m[0]) && !here.cube.blocked(m));
    if (!here.left.length) { if (way.length === 1) throw new Error('no scramble'); way.pop(); continue; }
    const [move] = here.left.splice(Math.floor(random() * here.left.length), 1); way.push({ move, cube: here.cube.copy().turn(move), left: null });
  }
  const at = way[long].cube.colours, away = Object.keys(at).filter(id => at[id] !== at[id[0] + '22']).length; if (away < 30) return scramble(solved, random, long);      // too much of it still solved
  return { moves: way.slice(1).map(w => w.move), cube: way[long].cube };
}
