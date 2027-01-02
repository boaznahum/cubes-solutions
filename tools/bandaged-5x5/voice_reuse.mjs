// Before new clips of the Bandaged 5x5 app are made: takes over those that another app has already (the same sentence is the same file), and lists what is still missing.
//   node tools/bandaged-5x5/voice_reuse.mjs OUTDIR      writes OUTDIR/need_en.txt (for video/voice_clips.py) and OUTDIR/need_he.txt (for the app's build/voice_he_clips.py)
// Hebrew: the 3x3 app writes some words with vowel points or with one yod more, so there the sentences are compared without them.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
const out = process.argv[2]; if (!out) { console.log('node tools/bandaged-5x5/voice_reuse.mjs OUTDIR'); process.exit(1); }
const apps = new URL('../../apps/', import.meta.url).pathname, app = apps + 'bandaged-5x5-step2/', others = ['beginner-3x3', '2x2', 'skewb', 'bandaged-3x3-tiles'];
const plain = t => t.replace(/[\u0591-\u05c7]/g, '').replace(/יי/g, 'י').replace(/וו/g, 'ו'), three = new Map(Object.entries(JSON.parse(fs.readFileSync(apps + 'beginner-3x3/voice/he/index.json', 'utf8'))).map(([t, f]) => [plain(t), apps + 'beginner-3x3/voice/he/' + f]));
for (const lang of ['en', 'he']) {
  const he = lang === 'he', dir = app + (he ? 'voice/he/' : 'voice/'), need = []; let took = 0;
  for (const line of execFileSync('node', ['build/voice_list.mjs', ...(he ? ['he'] : [])], { cwd: app, encoding: 'utf8' }).trim().split('\n')) {
    const [file, text, spoken] = line.split('\t'); if (fs.existsSync(dir + file)) continue;
    const from = he ? three.get(plain(text)) : others.map(a => `${apps}${a}/voice/${file}`).find(f => fs.existsSync(f));
    if (from && fs.existsSync(from)) { fs.copyFileSync(from, dir + file); took++; } else need.push(he ? `${file}|${spoken}` : line);
  }
  fs.writeFileSync(path.join(out, `need_${lang}.txt`), need.map(x => x + '\n').join('')); console.log(`${lang}: ${took} taken over, ${need.length} still missing`);
}
