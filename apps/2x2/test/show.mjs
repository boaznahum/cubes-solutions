// The steps of one cube, as text.   node test/show.mjs beginner|advanced ["R U F2" | 7]      the cube as in solve.mjs
import { Cube, SOLVED } from '../src/cube.js';
import { script } from '../src/guide.js';
import { CASES, scramble } from './solve.mjs';
const [way = 'beginner', a = '1'] = process.argv.slice(2);
for (const s of script(new Cube(SOLVED).turn(/^\d+$/.test(a) ? scramble(+a) : a), CASES, way, { from: 'scramble' })) console.log(`${s.stage} ${s.round} ${s.count ?? '-'} [${s.name ? s.name + ': ' : ''}${s.title}] ${s.sum || ''} ${s.acts.map(a => (a.move ? `«${a.say}»` : (a.say || (a.rest ? '(rest)' : a)) + (a.marks ? ' {' + a.marks.map(m => m.colour + ' ' + (m.at || m.ids)) + '}' : ''))).join(' | ')} -> {${s.marks.map(m => m.colour + ' ' + (m.at || m.ids))}}${s.wait ? ' WAIT' : ''}`);
