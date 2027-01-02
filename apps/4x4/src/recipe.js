// The guides' words that engine.js follows as code, part by part. The moves of the cases are read from the pages, so they always follow them.
// If the words of a part change, someone must read them, change engine.js if needed, and put the new number here (test/page.mjs prints it).
export const KNOWN = {
  '4x4#centres': '8b7aec49',
  '4x4#pairs': '19ed0f66',
  '4x4#like-3x3': 'de5e196f',
  '4x4#flipped-pair': 'ee017390',
  '4x4#flipped-see': '48773a3f',
  '4x4#flipped-do': 'd594e5d8',
  '4x4#flipped-advanced': 'a8d33b07',
  '4x4#corner-swap': 'f8b8178a',
  '4x4#swap-see': 'd5803032',
  '4x4#swap-do': 'd97df909',
  'big-cubes#centres': 'e40ac242',
  'big-cubes#colour-order': '5d69cb90',
  'big-cubes#centre-row': '93545703',
  'big-cubes#centre-one': '84181c5',
  'big-cubes#centre-side': 'ee7f214d',
  'big-cubes#edges': '29500702',
  'big-cubes#edge-right': '38cdbeae',
  'big-cubes#edge-pair': '5a3aa44b',
  'big-cubes#edge-flip': 'd9fdae9f',
  'big-cubes#last-edges': '65452fb5',
  'beginner-3x3#cross': '9daf696d',
  'beginner-3x3#corners': 'c07d1383',
  'beginner-3x3#middle': 'b1d61e',
  'beginner-3x3#yellow-cross': 'f5544a49',
  'beginner-3x3#corner-places': 'ef8b5212',
  'beginner-3x3#twist': '80baae2b',
};
export const mark = text => { let h = 2166136261; for (const c of text) h = Math.imul(h ^ c.codePointAt(0), 16777619) >>> 0; return h.toString(16); };
/** The parts whose words are not the known ones. */
export const changed = words => Object.keys(words).filter(s => mark(words[s]) !== KNOWN[s]);
