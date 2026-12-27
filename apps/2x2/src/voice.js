// How the moves of this cube are said aloud, for build/voice_list.mjs. The voice itself: ../../shared/voice.js.
/** Written -> spoken: R' -> R prime, U2 -> U 2, y' -> Y prime, x2 -> X 2 */
export function spoken(text) {
  return text.replace(/\b([UDFBLRE]|[xyz])(['2]?)(?=[\s.,:]|$)/g, (_, m, t) => m.toUpperCase() + (t === "'" ? ' prime' : t ? ' 2' : ''));
}
