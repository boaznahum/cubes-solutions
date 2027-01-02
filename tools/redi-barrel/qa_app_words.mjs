// The sentences of the app for N random barrels, both ways, as JSON for qa_app_words.py (line 13, #329).   node tools/redi-barrel/qa_app_words.mjs [N]
import { Barrel } from '../../apps/redi-barrel/src/barrel.js';
import { RECIPES } from '../../apps/redi-barrel/src/recipe.js';
import { script } from '../../apps/redi-barrel/src/guide.js';
const N = +process.argv[2] || 300, out = [], pick = l => l[Math.floor(Math.random() * l.length)];
for (let k = 0; k < N; k++) {
  const mix = Array.from({ length: 1 + Math.floor(Math.random() * 50) }, () => pick(['1', '1i', '2', '2i', '3', '3i', '4', '4i', 'y', 'flip'])), b = new Barrel(); b.turn(mix.join(' '));
  for (const way of ['beginner', 'advanced']) out.push({ mix, way, pages: script(b, RECIPES, way).map(p => ({ stage: p.stage, title: p.title, said: p.acts.map(a => a.say ?? a) })) });
}
console.log(JSON.stringify(out));
