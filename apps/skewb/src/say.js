// Every sentence of the guiding, in English. The Hebrew ones: he.js.
import { NAMES } from './legal.js';
export const Big = t => t[0].toUpperCase() + t.slice(1);
const NUMBER = ['no', 'one', 'two', 'three', 'four'], ORDER = 'WYBGRO';
const list = l => (l.length > 2 ? `${l.slice(0, -1).join(', ')} and ${l[l.length - 1]}` : l.join(' and '));
/** A piece as it is named, white first. */
export const names = piece => [...piece].sort((a, b) => ORDER.indexOf(a) - ORDER.indexOf(b)).map(c => NAMES[c]);

// Every sentence is one of a limited number, so that each can be a sound file.
export const SAY = {
  cube: { photos: 'This is your Skewb.', hand: 'This is your Skewb.', bank: 'This is the Skewb you chose.', scramble: 'This is the scrambled Skewb.' },
  facing: (down, front) => `Hold it with the ${down} centre at the bottom and the ${front} centre in front.`,
  from: { white: 'The white face is done already. We start from there.', yellow: 'All the corners are done already. We start with the centres.', top: 'The corners and the yellow centre are done already. We start from there.' },      // only Advanced
  plan: 'We solve it in four steps: first the corners, then the centres.',
  two: 'Only two corners turn: the two top corners of the front face, the Left one and the Right one.',
  start: 'Press Next to start.',
  ready: 'This Skewb is solved already.',
  // a step begins
  step: { white: 'Step 1: the white face.', yellow: 'Step 2: the yellow corners.', top: 'Step 3: the yellow centre.', sides: 'Step 4: the last centres.' },
  goal: { white: 'The goal: four white corners round the white centre, and on each side the two bottom corners show the same colour.', yellow: 'The goal: all four top corners show yellow on top.', top: 'The goal: the yellow centre on top.', sides: 'The goal: every centre has the colour of its face. Then the Skewb is solved.' },
  grey: "Grey pieces don't matter yet.",
  inPlace: 'They are in their places already. They can only be twisted.',
  over: { white: 'The white face is done.', yellow: 'Every corner is done.' },
  already: { white: 'The white face is done already.', yellow: 'All four show yellow on top already.', top: 'The yellow centre is on top already.' },
  some: n => (n === 1 ? 'One white corner is done already.' : `${Big(NUMBER[n])} white corners are done already.`),
  // turning the whole Skewb: said each time what it does
  turnTo: { y: 'Turn left: the right face comes to the front.', "y'": 'Turn right: the left face comes to the front.', y2: 'Turn half round: the back comes to the front.', side: 'Lay it on its side: the top goes to the right, the bottom to the left.' },
  stand: 'Stand it up, white at the bottom: again the top goes to the right.',
  move: { "R'": 'Right down.', R: 'Right up.', L: 'Left down.', "L'": 'Left up.' },
  moves: 'Now do the moves.',
  signs: 'Small signs: a tick is right, a cross is not right yet, a lock is finished.',
  same: 'You know these moves.',
  // step 1
  any: names => `We can take any white corner. This one, highlighted in pink, is ${list(names)}.`,
  now: names => `Now the ${list(names)} corner, highlighted in pink.`,
  place: 'Its place, highlighted in cyan, is at the bottom, front right.',
  left: 'The corner that is done goes to the bottom front left. The next empty place comes to the front right.',
  too: 'The corner after it is done too.',
  finds: colour => `The corner that goes there has white and ${colour}, the front colour of the corner beside it.`,
  bring: { ULF: 'It is on top, at the front left: Right down brings it to its place.', URB: 'It is on top, at the back right: Right up brings it to its place.' },
  back: 'It is at the bottom, at the back left. First it must go to the top.',
  there: 'It is in its place already.',
  white: { F: 'White faces the front.', R: 'White faces the right.' },
  twist: 'These four moves twist it, until white faces down.',
  good: 'White faces down: this corner is done.',
  // step 2
  many: 'Look at the four top corners. How many show yellow on top?',
  up: { 0: 'None shows yellow on top.', 2: 'Two show yellow on top.' },
  pair: 'The two corners highlighted in pink show yellow on the same side. That side must be on the right.',
  twisted: 'One of the other two, highlighted in pink, must be at the top front right, and its yellow must face the front.',
  sledge: { first: 'These four moves are called the sledgehammer.', again: 'Do the sledgehammer.' },
  none: 'Now none shows yellow on top. That is the next case.',
  all: 'All four show yellow on top.',
  // steps 3 and 4
  here: 'The yellow centre, highlighted in pink, is here.',
  toBack: 'It must be at the back.',
  star: 'Do the sledgehammer, turn half round, and do the sledgehammer again. This is the star algorithm.',
  starAgain: 'Do the star algorithm.',
  three: 'It moves three centres: from the back to the top, from the top to the front, from the front to the back. No corner moves.',
  half: 'The second part: half round.',
  second: 'And the sledgehammer again.',
  onTop: 'The yellow centre is on top.',
  match: 'A centre matches when it has the colour of the corners round it. Look at the four side centres.',
  fits: { 0: 'None matches.', 1: 'One matches, highlighted in pink.' },
  once: 'We do the star algorithm once, and then one matches.',
  right: 'It must be on the right.',
  rest: 'White and yellow are at the sides now. There they stay.',
  down: 'The centre that matches goes to the bottom, and stays there.',
  look: 'Look at the top centre, highlighted in pink.',
  front: 'It has the colour of the front.',
  behind: 'It has the colour of the back. After half round it has the colour of the front.',
  last: 'Now the star algorithm solves it.',
  solved: 'The Skewb is solved. Well done!',
  no: 'The guide has no answer for this Skewb.',
};
