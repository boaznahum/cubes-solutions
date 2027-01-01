// The small signs on pieces (#266), as in the Polaris guide: "yes" a green tick, in place; "no" a red cross, not in place; "safe" a lock, it does not move. On which pieces they stand is each app's own; the reader can turn them off (settings.js, #272).
// They fade like the outlines: a mark { badge, ids, alpha } in the list of marks, ids: how fade() of drawing.js knows it.
/** One sign in the canvas g, its middle at [x, y], so large (r: its radius; the 3x3 takes .13 of a piece, the Polaris .19 of half an edge). */
export function badge(g, [x, y], kind, r, alpha = 1) {
  const ink = { safe: '#1a1a1a', yes: '#14833b', no: '#c4161c' }[kind], line = l => { g.beginPath(); l.forEach(([a, b], i) => g[i ? 'lineTo' : 'moveTo'](a * r, b * r)); g.stroke(); };
  g.save(); g.globalAlpha *= alpha; g.translate(x, y); g.beginPath(); g.arc(0, 0, 1.14 * r, 0, 7); g.fillStyle = '#fff'; g.fill(); g.beginPath(); g.arc(0, 0, .93 * r, 0, 7); g.fillStyle = kind === 'safe' ? '#fff' : ink; g.fill(); g.strokeStyle = ink; g.lineWidth = .14 * r; g.stroke();
  if (kind === 'safe') { g.lineWidth = .18 * r; g.beginPath(); g.moveTo(-.25 * r, 0); g.lineTo(-.25 * r, -.3 * r); g.arc(0, -.3 * r, .25 * r, Math.PI, 0); g.lineTo(.25 * r, 0); g.stroke(); g.fillStyle = ink; g.fillRect(-.47 * r, -.1 * r, .94 * r, .66 * r); }
  else { g.strokeStyle = '#fff'; g.lineWidth = .3 * r; g.lineJoin = 'round'; if (kind === 'yes') line([[-.45, .02], [-.12, .36], [.46, -.34]]); else { line([[-.36, -.36], [.36, .36]]); line([[-.36, .36], [.36, -.36]]); } }
  g.restore();
}
