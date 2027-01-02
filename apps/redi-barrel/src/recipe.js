// The guide's recipes as they were when its words were last read, each with the name of its mark. The app reads them from the page (page.js); this copy is for the tests, and test/page.mjs compares the two.
export const RECIPES = {
  lift: '4i 2i 4 2',                                                 // 1b: from the long place at the front left up to the top left
  'left/UR': '2i 1i 2 1', 'left/UF': '1i 2i 1 2',                     // 2b: the goal is at the front left, the edge is there
  'right/UL': '1 2 1i 2i', 'right/UF': '2 1 2i 1i',                   //     ... at the front right
  'last right': '2 1i 2i 1', 'last left': '1i 2 1 2i',                // 3: the edge in front goes to the right; to the left
  'lift out': '4i 2i 4 2', 'long out': '2i 1i 2 1', 'last four': '2 1i 2i 1',      // a wrong edge out of its place; four wrong: once, from any side
};
/** The guide's words that engine.js follows as code. If those of a step change, someone must read them, change engine.js and the sentences if needed, and put the new number here (test/page.mjs prints it). */
export const KNOWN = { 'first-end': '6e1c7866', 'long-edges': '1cdb5bfe', 'last-end': '80304e96' };
export const mark = text => { let h = 2166136261; for (const c of text) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return h.toString(16); };
/** The steps whose words are not the known ones. */
export const changed = words => Object.keys(words).filter(s => mark(words[s]) !== KNOWN[s]);
