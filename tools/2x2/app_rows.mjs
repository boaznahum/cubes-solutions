// The cases that the app reads from the guide's page: name, where the piece is, what it shows, the parts of its row.   node tools/2x2/app_rows.mjs
import { CASES } from '../../apps/2x2/test/solve.mjs';
for (const c of CASES) console.log(c.case, '|', c.at, '|', c.shows, '|', JSON.stringify(c.parts));
