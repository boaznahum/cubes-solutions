// The guide's recipes as they were when its words were last read, each with the name of its mark. The app reads them from the page (page.js); this copy is for the tests, and test/page.mjs compares the two.
export const RECIPES = {
  'up right': "R L' R' L", 'up left': "L' R L R'", out: "R L' R' L",            // 1b: from the front right, the front left, up to the top front; out of a wrong place
  'middle front right': "L R L' R'", 'middle front left': "R' L' R L",          // 2b: from the top front down to the front right, the front left
  'middle left right': "L R L' R'", 'middle right left': "R' L' R L",           //     twice: from the top left to the front right, from the top right to the front left
  'middle along right': "R L' R' L", 'middle along left': "L' R L R'",          //     in the middle layer, to the next place
  'middle out': "L R L' R'",                                                    //     its place is opposite: first to the top
  'last right': "L R' L' R", 'last left': "R' L R L'", 'last four': "L R' L' R",       // 3: the edge in front goes to the right; to the left; four wrong
  'last two': "D' R L R' L' D", 'last opposite': "R' L R L'",                   //     two swapped: neighbours; opposite each other
};
/** The guide's words that engine.js follows as code. If those of a step change, someone must read them, change engine.js and the sentences if needed, and put the new number here (test/page.mjs prints it). */
export const KNOWN = { 'first-layer': '3681f244', 'middle-layer': 'd335f150', 'last-layer': 'bcec3cef' };
export const mark = text => { let h = 2166136261; for (const c of text) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return h.toString(16); };
/** The steps whose words are not the known ones. */
export const changed = words => Object.keys(words).filter(s => mark(words[s]) !== KNOWN[s]);
