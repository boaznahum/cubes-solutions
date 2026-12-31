// The solved cube, with its long tiles: from the guide, which is the only place where it stands. (guides/bandaged-3x3-tiles/model.py writes it.)
import { CELLS, Cube } from './cube.js';
export const FILE = '../../guides/bandaged-3x3-tiles/cube.json';
/** {colours: {name: letter}, tiles: [[name, name], ...]} -> the cube. An error if it isn't a whole one. */
export function solvedFrom({ colours, tiles }) {
  if (!CELLS.every(id => 'WBOYGR'.includes(colours?.[id] || '-')) || tiles?.length !== 20 || !tiles.every(([a, b]) => CELLS.includes(a) && CELLS.includes(b) && a[0] === b[0] && Math.abs(a[1] - b[1]) + Math.abs(a[2] - b[2]) === 1)) throw new Error('no solved cube');
  return new Cube(colours, tiles);
}
