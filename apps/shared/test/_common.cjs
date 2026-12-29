// The issues of all apps whose test is one shared script: comments.cjs of every app takes them from here, so that a new one is written in one place.
//   Object.assign(TESTS, require('../../shared/test/_common.cjs')('2x2'))
const { execFile } = require('child_process'), path = require('path'), root = path.join(__dirname, '../../..');
const run = (says, script, ...args) => ({ says, test: () => new Promise(r => execFile('node', [path.join(root, script), ...args], { timeout: 170000 }, (e, out, err) => r([!e, (out + err).trim().split('\n').slice(0, 3).join('; ').slice(0, 400) || String(e)]))) });
module.exports = app => ({
  213: run('the pages that lead to an app show its version', 'tools/app-versions-test.cjs'),
  214: run('the logo, a small circle at the top left', 'apps/shared/test/logo.cjs', app),
});
