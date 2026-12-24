// The recipe's words, as engine.js follows them. The cases are read from the page, so they always follow it; the recipe is code.
// If its words change, someone must read them, change engine.js if needed, and put the new number here (test/page.mjs prints it).
export const KNOWN = '1d24df95';
export const mark = text => { let h = 2166136261; for (const c of text) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return h.toString(16); };
