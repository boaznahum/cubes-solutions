// The guide's words that engine.js follows as code, step by step. The cases are read from the page, so they always follow it.
// If the words of a step change, someone must read them, change engine.js if needed, and put the new number here (test/page.mjs prints it).
export const KNOWN = { step1: '3c49239b', step2: 'dfb0e2e4', step3: 'b191e85', step4: 'd46ec04a' };
export const mark = text => { let h = 2166136261; for (const c of text) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return h.toString(16); };
/** The steps whose words are not the known ones. */
export const changed = words => Object.keys(words).filter(s => mark(words[s]) !== KNOWN[s]);
