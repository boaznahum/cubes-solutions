// The recipes, read from the guide's page itself: its text (HTML) in, moves out. Nothing is added here. A recipe is a marked word (<code data-case="up right">); its moves are the text that the reader sees.
const plain = s => s.replace(/<[^>]+>/g, '').replace(/&#x27;|&#39;|&rsquo;|\u2019/g, "'").replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim();
/** The three steps of the guide, and the recipes that engine.js asks for in each. One that is missing or new on the page: an error, and nobody is led wrong. */
export const CASES = {
  'first-layer': ['up right', 'up left', 'out'], 'last-layer': ['last right', 'last left', 'last two', 'last opposite', 'last four'],
  'middle-layer': ['middle front right', 'middle front left', 'middle left right', 'middle right left', 'middle along right', 'middle along left', 'middle out'],
};
const MOVES = /^[RLD]'?(?: [RLD]'?)*$/;

/** {recipes: {name: moves}, words: {step: its text, which engine.js follows as code}} */
export function readPage(html) {
  const recipes = {}, words = {};
  for (const [step, names] of Object.entries(CASES)) {
    const a = html.indexOf(`<h2 id="${step}">`), b = html.indexOf('<h2 ', a + 5); if (a < 0 || b < 0) throw new Error(`the step "${step}" is not on the page`);
    const part = html.slice(a, b);
    for (const [, name, text] of part.matchAll(/<code data-case="([^"]*)">(.*?)<\/code>/gs)) {
      if (!names.includes(name) || recipes[name]) throw new Error(`the page has a new recipe, or one twice: ${name}`);
      if (!MOVES.test(recipes[name] = plain(text))) throw new Error('these are no moves: ' + text);
    }
    for (const n of names) if (!recipes[n]) throw new Error(`the page has no moves for "${n}"`);
    // the moves may change: the app follows by itself. All other words are followed by engine.js
    words[step] = plain(part.replace(/<figure.*?<\/figure>/gs, '').replace(/<code data-case[^>]*>.*?<\/code>/gs, '…'));
  }
  if ((html.match(/data-case=/g) || []).length !== Object.keys(recipes).length) throw new Error('a recipe stands outside its step');
  return { recipes, words };
}
