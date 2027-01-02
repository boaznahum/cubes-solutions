// The cube that is entered by hand in the tests: a mixed one that only one cube fits, and whose first square isn't green (the tests try green there first).   require('./hand_cube.cjs').real(): { name of a square: colour }
const { Cube, SOLVED } = require('../src/cube.js'), { cubes } = require('../src/hand.js'), { scramble } = require('./solve.mjs');
exports.real = () => { for (let k = 1; ; k++) { const c = new Cube(SOLVED).turn(scramble(k)).colours; if (cubes(c).cubes.length === 1 && c.F11 !== 'G') return c; } };
