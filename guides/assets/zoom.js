// Tap a picture to see it full screen. Tap the picture again to zoom in (then pan),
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
    if (t.tagName === 'IMG' && t.closest('figure') && !t.closest('.zoom-box') && !t.closest('a')) {
      open(t.currentSrc || t.src, t.alt);
    }
  });
})();
