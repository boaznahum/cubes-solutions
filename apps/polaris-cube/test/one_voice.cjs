// The voice: only one is ever heard, and never while Pause is on.   node test/one_voice.cjs
// The app has no voice yet (#154, after the steps and their words). Until then this only looks that none has come in without its test: then take the one of apps/skewb/test/one_voice.cjs.
const fs = require('fs'), path = require('path'), app = path.join(__dirname, '..'), src = path.join(app, 'src');
const found = [...fs.readdirSync(src).filter(f => /new Audio\b|<audio|AudioContext|speechSynthesis/.test(fs.readFileSync(path.join(src, f), 'utf8'))).map(f => `src/${f}`), ...(fs.existsSync(path.join(app, 'voice')) ? ['voice/'] : []), ...(/<audio/.test(fs.readFileSync(path.join(app, 'index.html'), 'utf8')) ? ['index.html'] : [])];
console.log(found.length ? `WRONG: the app has a voice now (${found.join(', ')}), and this test doesn't listen to it yet` : 'no voice in the app yet, so nothing to test'); process.exit(found.length ? 1 : 0);
