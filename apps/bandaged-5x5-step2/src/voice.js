// How the moves of this cube are said aloud, for build/voice_list.mjs. The voice itself: ../../shared/voice.js.
/** Written -> spoken: Fw' -> F W prime, r -> small R, Dw2 -> D W 2 */
export function spoken(text) {
  return text.replace(/\b(?:([UDFBLRMES])(w?)|([udfblr]|[yz]))(['2]?)(?=[\s.,:]|$)/g, (_, big, w, small, t) => (small ? ('yz'.includes(small) ? small.toUpperCase() : 'small ' + small.toUpperCase()) : big + (w ? ' W' : '')) + (t === "'" ? ' prime' : t ? ' 2' : '')).replace(/3x3/g, '3 by 3');
}
