// The version of an app on the pages that lead to it (#213). It is written in one place only, apps/NAME/src/version.js: a new version changes no page.
// A page: <small class="app-version" data-app="NAME"></small> where it belongs (looks: guides/assets/style.css), and at the end of its head: <script defer src=".../apps/shared/app-versions.js"></script>.
// Not a module: a module doesn't run from a file on the disk. What can't be read stays empty; the link to the app works all the same.
{
  const here = document.currentScript.src, read = {};
  const version = app => read[app] ??= fetch(new URL(`../${app}/src/version.js`, here), { cache: 'no-cache' }).then(r => (r.ok ? r.text() : '')).then(t => /VERSION = '([\d.]+)'/.exec(t)?.[1]).catch(() => '');
  for (const place of document.querySelectorAll('.app-version[data-app]')) version(place.dataset.app).then(v => { if (v) place.textContent = `version ${v}`; });
}
