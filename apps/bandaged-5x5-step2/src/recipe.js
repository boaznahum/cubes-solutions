// The recipe's words, as engine.js (step 2) and engine34.js (steps 3 and 4) follow them. The cases are read from the page, so they always follow it; the recipe is code.
// If its words change, someone must read them, change engine.js if needed, and put the new number here (test/page.mjs prints it).
export const KNOWN = '25d9c11d', KNOWN34 = { 3: '6cf00ab0', 4: '3a11625' };
export const mark = text => { let h = 2166136261; for (const c of text) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return h.toString(16); };
