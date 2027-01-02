// The links into the app (src/link.js, #219):   node test/link.mjs [list|ids]      list: every part of every ready cube with its address; ids: the lines for FIXED
import fs from 'node:fs';
import { links } from '../../shared/test/_link.mjs';
import { ready } from '../src/bank.js'; import { script } from '../src/guide.js'; import { UP } from '../src/cube.js'; import { pageOf } from '../src/link.js'; import { readLater, readPage } from '../src/page.js';
// The ids that are out in the world, each with its cube. A line here is never changed or deleted: a link in a guide, a video or a message may have it. A new ready cube: a new line.
const FIXED = {
  c01: '13uqoic',
  c02: '1i35usk',
  c03: 'h21s48',
  c04: 'qsqqys',
  c05: '1ns3ps6',
  c06: '1xfjgb6',
  c07: 'gq7s1q',
  c08: '9v9rnc',
  c09: 'ui4vtq',
  c10: '17hmuxw',
  c11: '8cc7mg',
  c12: '1vid9t2',
  c13: '1tj5fyk',
  c14: '1g726ou',
  c15: '1ummvly',
  c16: '18cddfo',
  c17: '1t7vuio',
  c18: '1g32g4i',
  c19: '1572vta',
  c20: 'wqqeuk',
  c21: 'm09hd2',
  c22: '1b98heq',
  c23: 'm50gq8',
  c24: 'r03uoc',
};
const file = f => fs.readFileSync(new URL(f, import.meta.url), 'utf8'), bank = JSON.parse(file('../cubes.json')), of = f => file('../../../guides/' + f), guide = of('bandaged-5x5/index.html'), { cases } = readPage(guide), later = readLater(guide, JSON.parse(of('bandaged-5x5/algs.json')), of('beginner-3x3/index.html'));
const STAGE = { '1.cross': 'cross1', '1.corners': 'corners1', '5.middle': 'middle', '5.cross': 'up', '5.sides': 'sides', '5.places': 'places', '5.twist': 'twist', '6a': 'side', '6b': 'white', '6c': 'centres' };
links({ FIXED, bank, pageOf, guide, app: 'bandaged-5x5-step2', steps: ['1', '2', '3', '4', '5', '6', ...Object.keys(STAGE)], stepsOf: (c, way) => script(ready(c), cases, way === 'advanced' ? 'quick' : 'learn', 'bank', later), first: (s, n) => (STAGE[n] ? s.place?.stage === STAGE[n] : s.opens === +n || n === '2' && s.opens === 'cube' && !s.first && s.cube.look().some(t => !UP.includes(t))), no: ['#ready=c23&step=7', '#ready=c23&step=5a', '#ready=c23&step=6.a', '#ready=c23&step=5.nothing', '#ready=c22&step=1'],
  more: is => { is('#ready=c23&step=4.2', 'the second case of Step 4', r => /^5 yellow/.test(r.s.title)); is('#ready=c23&step=1.cross.1', 'the first edge', r => r.s.title === 'The yellow-blue edge'); is('#ready=c23&step=6b', 'the white edges', r => /^White edges/.test(r.s.title)); is('#ready=c23&step=2.1', 'the first tile', r => !r.s.opens && r.steps[r.i - 1].opens === 2); for (const [id, n] of [['c09', 2], ['c05', 10], ['c11', 11]]) is(`#ready=${id}&step=2.1`, `a cube that begins with Step 2`, r => r.i === 1 && r.s.place.colour && r.steps.some(s => s.place?.number === n)); } });
