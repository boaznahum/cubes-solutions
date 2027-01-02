// What the reader holds, when it isn't a cube: an app passes thing: { en: 'barrel', he: ['חבית', 'חביות'] } (one, many; in Hebrew a she-word, as קובייה), and the shared sentences say it (#329).
// Without it they say "cube". The sentences of byhand.js, none.js and cubes.js have their own "words".
/** The sentences of a table with the app's word: also in lists inside it. */
export const called = (table, thing) => !thing ? table : typeof table === 'string' ? table.replace(/cube/g, thing.en).replace(/Cube/g, thing.en[0].toUpperCase() + thing.en.slice(1)).replace(/קובייה/g, thing.he[0]).replace(/קוביות/g, thing.he[1])
  : Array.isArray(table) ? table.map(t => called(t, thing)) : Object.fromEntries(Object.entries(table).map(([k, t]) => [k, called(t, thing)]));
