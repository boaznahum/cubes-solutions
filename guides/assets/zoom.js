// Tap or click a picture (any picture in <main> that is not a link or the logo) to see it full screen. Tap the picture again to zoom in (then pan),
// tap outside it, press Esc or the x to close. Our own script; pages work without it.
(function () {
  var box, img;
  function close() { if (box) { box.remove(); box = null; document.body.style.overflow = ''; } }
  function open(src, alt) {
    box = document.createElement('div');
    box.className = 'zoom-box';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-label', 'Picture, full screen');
    var x = document.createElement('button');
    x.type = 'button'; x.className = 'zoom-x'; x.textContent = '×'; x.setAttribute('aria-label', 'Close');
    img = document.createElement('img');
    img.src = src; img.alt = alt || '';
    // A tall picture (a chart) would be tiny if fitted to the screen height:
    // show it at full width and let the reader scroll instead.
    img.addEventListener('load', function () {
      if (img.naturalHeight / img.naturalWidth > 1.3 * innerHeight / innerWidth) box.classList.add('tall');
    });
    box.appendChild(x); box.appendChild(img);
    box.addEventListener('click', function (e) {
      if (e.target === img) { box.classList.toggle('zoom-in'); }
      else { close(); }
    });
    document.body.appendChild(box);
    document.body.style.overflow = 'hidden';
    x.focus();
  }
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') close(); });
  document.addEventListener('click', function (e) {
    var t = e.target;
    if (t.tagName === 'IMG' && t.closest('main') && !t.closest('.zoom-box') && !t.closest('a') && !t.classList.contains('logo')) {
      open(t.currentSrc || t.src, t.alt);
    }
  });
})();
