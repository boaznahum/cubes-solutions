// The rolling text (#95) after the phone is turned (#312): the letters and the lines have another size then, and the last sentence would stay cut at the bottom. Here it gets its place again.
//   stays($('rolled'), $('subtitle'), () => !voice.on);      box: what rolls; last: the last sentence, when one that is longer than the box stands at its beginning; null: always the end; rolls(): does the text roll now
// It does nothing while the reader has scrolled back, and nothing while the text doesn't roll. The rolling itself is the app's own; one that goes on while the phone is turned ends first.
export function stays(box, last = null, rolls = () => true) {
  const size = () => `${box.clientWidth}x${box.clientHeight}`, to = () => (last && last.offsetHeight > box.clientHeight + 2 ? last.offsetTop - box.offsetTop : box.scrollHeight - box.clientHeight + 1);
  let was = size(), hand = false, back = false, due = 0;      // hand: the reader touched it since the last new sentence; back: and it stands above the end now; due: a place is still to be given
  const place = () => { if (!back && rolls()) box.scrollTop = to(); }, later = () => { clearTimeout(due); due = setTimeout(() => { due = 0; place(); }, 200); };
  for (const e of ['touchstart', 'wheel', 'pointerdown']) box.addEventListener(e, () => { hand = true; }, { passive: true });
  new MutationObserver(() => { hand = back = false; }).observe(box, { childList: true, subtree: true, characterData: true });
  box.addEventListener('scroll', () => { if (due) later(); if (hand && size() === was) back = box.scrollTop < to() - 4; }, { passive: true });
  new ResizeObserver(() => { if (size() === was) return; was = size(); place(); later(); }).observe(box);
}
