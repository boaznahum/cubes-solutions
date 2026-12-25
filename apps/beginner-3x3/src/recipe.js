// The guide's words that engine.js follows as code, step by step. The cases are read from the page, so they always follow it.
// If the words of a step change, someone must read them, change engine.js if needed, and put the new number here (test/page.mjs prints it).
export const KNOWN = { cross: '792f65ba', corners: '25e559a5', middle: '9c22b432', 'yellow-cross': '75d00449', 'corner-places': 'd6373773', twist: '9e41309' };
export const mark = text => { let h = 2166136261; for (const c of text) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return h.toString(16); };
/** The steps whose words are not the known ones. */
export const changed = words => Object.keys(words).filter(s => mark(words[s]) !== KNOWN[s]);
