// A tap on the small logo of a guide page or a cheat sheet shows it big; a tap anywhere, or Esc, closes it (#215). Not on paper. In a page, after zoom.js: <script src="../assets/logo.js" defer></script>
{
  const he = document.documentElement.lang === 'he', big = new URL('logo/logo-round-big.webp', document.currentScript.src).href;
  const start = () => { for (const small of document.querySelectorAll('img.logo')) {
    small.style.cursor = 'pointer'; small.tabIndex = 0; small.setAttribute('role', 'button'); small.setAttribute('aria-label', he ? 'הלוגו, בגדול' : 'The logo, big');
    const open = () => {
      const d = document.createElement('dialog'), i = new Image(); i.src = big; i.alt = he ? 'הלוגו' : 'The logo'; i.style.cssText = 'display:block;width:min(84vw,84vh,520px);aspect-ratio:1;border-radius:50%;background:#222';
      const s = document.createElement('style'); s.textContent = 'dialog.big-logo::backdrop{background:rgb(0 0 0/.72)} @media print{dialog.big-logo{display:none}}';
      d.className = 'big-logo'; d.style.cssText = 'border:0;padding:0;margin:auto;background:none;max-width:none;max-height:none;overflow:visible;outline:0'; d.append(s, i); document.body.append(d);
      d.addEventListener('click', () => d.close()); d.addEventListener('close', () => { d.remove(); small.focus({ preventScroll: true }); }); d.showModal();
    };
    small.addEventListener('click', open); small.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); open(); } });
  } };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
}
