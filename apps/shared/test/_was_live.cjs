// The version of an app that readers have now, for update.cjs: the last one on the site with another src/app.js than this checkout's.
//   require('../../shared/test/_was_live.cjs')('2x2')      a commit
const { execFileSync } = require('child_process'), path = require('path'), root = path.join(__dirname, '../../..');
/** What was on the site, from GitHub's successful builds, the newest first. Not from git log: a commit of a branch never was live, and may not even start; --first-parent finds such ones too, because the merges are made on the branches. */
module.exports = name => {
  const git = (...a) => execFileSync('git', ['-C', root, ...a], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }), app = `apps/${name}/src/app.js`, now = git('hash-object', path.join(root, app)).trim();
  git('fetch', '-q', 'origin', 'main');
  for (let page = 1; page <= 10; page++) {
    const live = execFileSync('gh', ['api', `repos/boaznahum/cubes-solutions/actions/runs?branch=main&status=success&event=dynamic&per_page=100&page=${page}`, '--jq', '.workflow_runs[] | select(.name == "pages build and deployment") | .head_sha'], { encoding: 'utf8' }).split('\n').filter(Boolean); if (!live.length) break;
    for (const c of live) { let is = now; try { is = git('rev-parse', `${c}:${app}`).trim(); } catch { /* not in this clone */ } if (is !== now) return c; }
  }
  throw new Error('no older version found on the site: give the COMMIT');
};
