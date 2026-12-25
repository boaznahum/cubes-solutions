// The language. Every text of the app is written in English in the code; T gives it in the language of the reader. Nothing else depends on the language.
import { EXACT, PATTERNS } from './he.js';

export let lang = 'en';
export const setLang = l => { lang = l === 'he' ? 'he' : 'en'; };
export const missing = new Set();          // texts without Hebrew: shown in English (test/hebrew.mjs and test/browser.cjs look here)

export function hebrew(text) {
  if (Object.hasOwn(EXACT, text)) return EXACT[text];
  for (const [r, f] of PATTERNS) { const m = r.exec(text); if (m) return f.length && /^\(t/.test(f.toString()) ? f(hebrew, ...m) : f(...m); }
  missing.add(text);
  return text;
}
/** The text as it is said. */
export const T = text => (lang === 'he' ? hebrew(text) : text);
/** The text as it is shown: in Hebrew the moves keep their own direction, so that Dw' does not become 'Dw. */
export const show = text => (lang === 'he' && text ? T(text).replace(/(?<![A-Za-z\d])(?:[UDFBLR]w?|[MESudfblry])['2]?(?: (?:[UDFBLR]w?|[MESudfblry])['2]?)*(?![A-Za-z\d])/g, m => `\u2066${m}\u2069`) : text);
