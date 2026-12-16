// Animation player for puzzle pages. Plain script, no libraries.
// A page puts <div class="player" data-anim="NAME"></div> where it wants a player, then loads its
// own generated data (window.ANIM, from figures.py) and this file.
// Two kinds of data:
// - two six-piece layers seen from the front (Star Square-1): each step gives the state after one
//   move, and the player animates the pieces between states;
// - a picture drawn by figures.py (data.base, an SVG): each step gives the colour of every sticker
//   after the move (data.keys names them) and which pieces to outline. The player shows the move's
//   turn arrow, then fades the stickers to their new colours (Void Cube Pyraminx).
// Either way the model gives every state, so it stays the truth.
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  var R = 66, CY = 100, HEX = [{ x: 105, label: "front" }, { x: 305, label: "back, seen from the front" }];
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function el(name, attrs, parent) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }
  function pt(cx, cy, r, deg) {
    var a = deg * Math.PI / 180;
    return [cx + r * Math.sin(a), cy - r * Math.cos(a)];
  }
  function slot(i) { return { layer: i < 6 ? 0 : 1, ang: 30 + 60 * (i % 6) }; }
  function ease(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function shortest(a, b) { var d = ((b - a) % 360 + 540) % 360 - 180; return d; }

  function Player(box, data) {
    this.box = box; this.data = data; this.i = 0; this.playing = false; this.anim = null;
    this.speed = 1;
    var self = this;
    box.innerHTML = "";
    if (data.base) { this.initPaint(box, data); } else { this.initHex(box, data); }
    var bar = document.createElement("div"); bar.className = "pl-bar"; box.appendChild(bar);
    function btn(label, title, fn) {
      var b = document.createElement("button"); b.type = "button"; b.textContent = label;
      b.title = title; b.setAttribute("aria-label", title); b.onclick = fn; bar.appendChild(b); return b;
    }
    btn("⏮", "Start again", function () { self.stop(); self.jump(0); });
    btn("◀", "One move back", function () { self.stop(); self.jump(Math.max(0, self.i - 1)); });
    this.playBtn = btn("▶ Play", "Play", function () { self.playing ? self.stop() : self.play(); });
    btn("▶|", "One move forward", function () { self.stop(); self.next(); });
    var sp = document.createElement("select"); sp.setAttribute("aria-label", "Speed");
    [["0.5", "slow"], ["1", "normal"], ["2", "fast"]].forEach(function (o) {
      var opt = document.createElement("option"); opt.value = o[0]; opt.textContent = o[1];
      if (o[0] === "1") opt.selected = true; sp.appendChild(opt);
    });
    sp.onchange = function () { self.speed = parseFloat(sp.value); };
    bar.appendChild(sp);
    var seq = document.createElement("div"); seq.className = "pl-seq"; box.appendChild(seq);
    this.tok = [];
    var n = 0;
    data.groups.forEach(function (gr) {
      var line = document.createElement("div");
      var open = false;
      gr.moves.forEach(function (mv) {
        if (mv[1] && !open) { line.appendChild(document.createTextNode(" [A:")); open = true; }
        if (!mv[1] && open) { line.appendChild(document.createTextNode(" ]")); open = false; }
        var s = document.createElement("span"); s.textContent = mv[0]; s.className = mv[1] ? "pl-ina" : "";
        line.appendChild(document.createTextNode(" ")); line.appendChild(s);
        self.tok.push(s); n++;
      });
      if (open) line.appendChild(document.createTextNode(" ]"));
      seq.appendChild(line);
    });
    this.cap = document.createElement("p"); this.cap.className = "pl-cap"; this.cap.setAttribute("aria-live", "polite");
    box.appendChild(this.cap);
    this.jump(0);
  }

  Player.prototype.initHex = function (box, data) {
    var self = this;
    var svg = el("svg", { viewBox: "0 0 410 210", "class": "pl-hex", role: "img", "aria-label": "Animation of the puzzle, both layers seen from the front" }, box);
    HEX.forEach(function (h) {
      var t = el("text", { x: h.x, y: 200, "text-anchor": "middle", "class": "pl-quiet" }, svg);
      t.textContent = h.label;
    });
    this.pieces = [];
    for (var p = 0; p < 12; p++) {
      var g = el("g", {}, svg);
      var path = el("path", { "class": (p < 6 ? "pl-top" : "pl-bot") + (data.marks.indexOf(p) >= 0 ? " pl-mark" : "") }, g);
      // the piece's side colour, a strip on its outer edge (if the data gives side colours)
      var strip = data.side ? el("path", { "class": "pl-side" + (data.marks.indexOf(p) >= 0 ? " pl-mark" : ""),
                                           fill: data.side[p % 6] }, g) : null;
      var txt = el("text", { "text-anchor": "middle", "class": "pl-num" }, g);
      txt.textContent = String(p % 6 + 1);
      this.pieces.push({ g: g, path: path, txt: txt, strip: strip });
    }
    this.cuts = null;
    HEX.forEach(function (h) {
      var ln = el("line", { x1: h.x, y1: CY - R - 8, x2: h.x, y2: CY + R + 8, "class": "pl-cut" }, svg);
      if (!self.cuts) self.cuts = ln;
    });
  };

  Player.prototype.initPaint = function (box, data) {
    var pic = document.createElement("div"); pic.className = "pl-paint"; pic.innerHTML = data.base;
    box.appendChild(pic);
    var idx = {};
    data.keys.forEach(function (k, n) { idx[k] = n; });
    this.stk = [];                                   // [element, colour index, recolour the stroke too]
    var self = this;
    pic.querySelectorAll("[data-k],[data-ks]").forEach(function (e) {
      var k = e.getAttribute("data-k") || e.getAttribute("data-ks");
      self.stk.push([e, idx[k], e.hasAttribute("data-ks")]);
    });
    function groups(attr) {
      var m = {};
      pic.querySelectorAll("[" + attr + "]").forEach(function (e) { m[e.getAttribute(attr)] = e; });
      return m;
    }
    this.hotG = groups("data-hot"); this.trkG = groups("data-trk"); this.mvG = groups("data-mv");
    this.shown = null;
  };

  // Paint mode: show state i (its colours and outlines), and the turn arrow of move `arrow` (or none).
  Player.prototype.paint = function (i, arrow) {
    var key = i + "|" + arrow;
    if (this.shown === key) return;
    this.shown = key;
    var s = i === 0 ? this.data.start : this.data.steps[i - 1];
    this.stk.forEach(function (x) {
      x[0].setAttribute("fill", s.c[x[1]]);
      if (x[2]) x[0].setAttribute("stroke", s.c[x[1]]);
    });
    function show(m, on) { for (var k in m) m[k].style.display = on.indexOf(k) >= 0 ? "" : "none"; }
    show(this.hotG, s.hot); show(this.trkG, s.trk); show(this.mvG, arrow ? [arrow] : []);
  };

  Player.prototype.state = function (i) { return i === 0 ? this.data.start : this.data.steps[i - 1].s; };

  Player.prototype.drawPiece = function (pc, cx, cy, ang, sx, lift) {
    var c = [cx, cy - lift], p = pt(c[0], c[1], R, ang - 30), q = pt(c[0], c[1], R, ang + 30);
    function x(v) { return c[0] + (v - c[0]) * sx; }
    pc.path.setAttribute("d", "M" + c[0] + " " + c[1] + "L" + x(p[0]).toFixed(1) + " " + p[1].toFixed(1) +
      "L" + x(q[0]).toFixed(1) + " " + q[1].toFixed(1) + "Z");
    if (pc.strip) {
      var r1 = R + 1.5, r2 = R + 13, a1 = pt(c[0], c[1], r1, ang - 30), a2 = pt(c[0], c[1], r1, ang + 30),
          b2 = pt(c[0], c[1], r2, ang + 30), b1 = pt(c[0], c[1], r2, ang - 30);
      pc.strip.setAttribute("d", "M" + x(a1[0]).toFixed(1) + " " + a1[1].toFixed(1) + "L" + x(a2[0]).toFixed(1) + " " +
        a2[1].toFixed(1) + "L" + x(b2[0]).toFixed(1) + " " + b2[1].toFixed(1) + "L" + x(b1[0]).toFixed(1) + " " +
        b1[1].toFixed(1) + "Z");
    }
    var m = pt(c[0], c[1], 0.62 * R, ang);
    pc.txt.setAttribute("x", x(m[0]).toFixed(1)); pc.txt.setAttribute("y", (m[1] + 6).toFixed(1));
    pc.txt.style.opacity = sx < 0.35 ? 0 : 1;
  };

  // Draw the move from state i-1 to state i, t in [0, 1].
  Player.prototype.frame = function (i, t) {
    if (this.data.base) {                            // arrow on the state before, then the new colours
      var st0 = i > 0 ? this.data.steps[i - 1] : null;
      if (st0 && t < 0.55) this.paint(i - 1, st0.a); else this.paint(i, null);
      return;
    }
    var a = this.state(i - 1 < 0 ? 0 : i - 1), b = this.state(i), st = i > 0 ? this.data.steps[i - 1] : null;
    var e = ease(t);
    for (var p = 0; p < 12; p++) {
      var s0 = slot(a.indexOf(p)), s1 = slot(b.indexOf(p)), pc = this.pieces[p];
      var cx = HEX[s1.layer].x, ang = s1.ang, sx = 1, lift = 0;
      if (st && t < 1) {
        if (st.k !== "X") {
          if ((st.k === "F" && s0.layer === 0) || ((st.k === "H" || st.k === "B") && s0.layer === 1)) {
            cx = HEX[s0.layer].x; ang = s0.ang + 60 * st.d * e;
          } else { cx = HEX[s0.layer].x; ang = s0.ang; }
        } else if (s0.layer !== s1.layer) {
          cx = HEX[s0.layer].x + (HEX[s1.layer].x - HEX[s0.layer].x) * e;
          ang = s0.ang + shortest(s0.ang, s1.ang) * e;
          sx = Math.max(0.04, Math.abs(Math.cos(Math.PI * e)));
          lift = 28 * Math.sin(Math.PI * e);
          pc.g.parentNode.insertBefore(pc.g, this.cuts);   // moving pieces on top, under the slice lines
        } else { cx = HEX[s0.layer].x; ang = s0.ang; }
      }
      this.drawPiece(pc, cx, CY, ang, sx, lift);
    }
  };

  Player.prototype.mark = function () {
    var i = this.i, steps = this.data.steps;
    this.tok.forEach(function (s, k) { s.classList.toggle("pl-now", k === i - 1); s.classList.toggle("pl-done", k < i - 1); });
    var g = i === 0 ? -1 : steps[i - 1].g, done = i === steps.length || (i > 0 && steps[i] && steps[i].g !== g);
    var gr = this.data.groups;
    this.cap.textContent = i === 0 ? "Press Play, or step one move at a time." :
      (done ? gr[g].label + ": " + gr[g].cap : gr[g].label + " …");
  };

  Player.prototype.jump = function (i) {
    if (this.anim) cancelAnimationFrame(this.anim);
    this.i = i; this.frame(i, 1); this.mark();
  };

  Player.prototype.next = function (then) {
    var self = this;
    if (this.i >= this.data.steps.length) { if (then) then(false); return; }
    var i = this.i + 1, dur = (reduce ? 60 : (this.data.dur || 650)) / this.speed, t0 = null;
    this.i = i; this.mark();
    function tick(now) {
      if (t0 === null) t0 = now;
      var t = Math.min(1, (now - t0) / dur);
      self.frame(i, t);
      if (t < 1) self.anim = requestAnimationFrame(tick);
      else { self.anim = null; if (then) then(true); }
    }
    if (this.anim) cancelAnimationFrame(this.anim);
    this.anim = requestAnimationFrame(tick);
  };

  Player.prototype.play = function () {
    var self = this;
    if (this.i >= this.data.steps.length) this.jump(0);
    this.playing = true; this.playBtn.textContent = "❚❚ Pause"; this.playBtn.title = "Pause";
    (function go() {
      if (!self.playing) return;
      self.next(function (moved) {
        if (!moved || self.i >= self.data.steps.length) { self.stop(); return; }
        var endOfRound = self.data.steps[self.i].g !== self.data.steps[self.i - 1].g;
        self.wait = setTimeout(go, (endOfRound ? 900 : 120) / self.speed);
      });
    })();
  };

  Player.prototype.stop = function () {
    this.playing = false; clearTimeout(this.wait);
    this.playBtn.textContent = "▶ Play"; this.playBtn.title = "Play";
  };

  function init() {
    if (!window.ANIM) return;
    var boxes = document.querySelectorAll(".player[data-anim]");
    for (var k = 0; k < boxes.length; k++) {
      var d = window.ANIM[boxes[k].getAttribute("data-anim")];
      if (d) new Player(boxes[k], d);
    }
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
