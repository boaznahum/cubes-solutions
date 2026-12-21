/* Each sequence's id (data-alg) as a small button after it: a click or tap copies the id, so a
   reader can name a sequence in a message (Boaz, 2026-12-21). Without JavaScript, style.css
   shows the id as plain text instead. */
(function () {
  var codes = document.querySelectorAll("code[data-alg]");
  if (!codes.length) return;
  document.documentElement.classList.add("alg-ids-js");
  function copy(text, done) {
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(done, function () { fallback(text, done); });
    } else fallback(text, done);
  }
  function fallback(text, done) {
    var t = document.createElement("textarea");
    t.value = text; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.opacity = "0";
    document.body.appendChild(t); t.select();
    try { document.execCommand("copy"); done(); } catch (e) { /* the id stays visible to copy by hand */ }
    document.body.removeChild(t);
  }
  codes.forEach(function (c) {
    var id = c.getAttribute("data-alg");
    var b = document.createElement("button");
    b.type = "button"; b.className = "alg-id"; b.textContent = id;
    b.title = "Copy this sequence's id"; b.setAttribute("aria-label", "Copy id " + id);
    b.addEventListener("click", function () {
      copy(id, function () {
        b.textContent = "copied";
        b.classList.add("done");
        setTimeout(function () { b.textContent = id; b.classList.remove("done"); }, 1200);
      });
    });
    c.insertAdjacentElement("afterend", b);
  });
})();
