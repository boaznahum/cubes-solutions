// Every sentence of the guiding, in English. The Hebrew ones: he.js. What the guide says in one sentence is taken from its page (GUIDE.says, build/from_guide.py), so it is the same here.
// Every sentence is one of a limited number, so that each can be a sound file.
import { GUIDE } from './guide.js';
export const NAMES = { W: 'white', Y: 'yellow', B: 'blue', G: 'green', R: 'red', O: 'orange' };
const says = GUIDE.says;
export const SAY = {
  ...says,
  goal: 'The goal: ' + says.goal.replace(/^Goal: /, ''),
  cube: { bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.' },
  hold: (top, front) => `Hold it with the ${NAMES[top]} star on top and the ${NAMES[front]} star in front.`,
  plan: 'We solve it in three steps: first the corners, then the stars, then the leaves.',
  start: 'Press Next to start.',
  way: 'Always anticlockwise, as you look straight at the corner.',
  grey: "Grey pieces don't matter yet.",
  step: { corners: 'Step 1: the corners.', stars: 'Step 2: the stars.' },
  already: { corners: 'The corners are in their places already.', stars: 'Every star is at home already.' },
  // the first corner
  any: 'We can take any corner with white.',
  take: { 2: 'This one is good: the next corner is at its right already.', 3: 'This one is good: the next two corners are in their places already.' },      // how many are in a row
  bring: 'Turn the whole puzzle: this corner goes to the bottom front right.',
  here: 'It is at the bottom front right already.',
  into: 'Every white corner goes in there: the place with the cyan outline.',
  // the next ones
  left: 'Turn the whole puzzle left: the right side comes to the front.',
  colour: c => `After white comes ${NAMES[c]}.`,
  piece: c => `So the next corner has white and ${NAMES[c]}: the one with the orange outline.`,
  now: c => `Now the corner with white and ${NAMES[c]}, with the orange outline.`,
  there: 'It is in its place already.',
  come: { 'right-down': 'It is on top, at the front left. Right down brings it to its place.', 'right-up': 'It is on top, at the back right. Right up brings it to its place.' },
  move: { "URF'": 'Right down: one click anticlockwise.', URF: 'Right up: one click clockwise.' },
  twisted: "It may be twisted. That doesn't matter now.",
  // the stars
  aim: 'The goal: every star on its own face.',
  face: 'The face of a star is the one whose 4 corners all have its colour.',
  four1: 'One run of moves brings a star home. It uses only two corners.',
  two: 'Right and Left: always the two top corners in front.',
  places: 'They are places, not pieces. Other corners come there while you turn.',
  down: 'Down: the top star goes to the front. Up: the front star goes to the top.',
  wrong: { 3: 'Three stars are not at home.', 4: 'Four stars are not at home.', 5: 'Five stars are not at home.', 6: 'No star is at home.' },
  opposite: 'Two of them are on opposite faces. So one run brings all three home.',
  meet: 'Their faces meet at a corner. That takes two runs.',
  star: c => `Take the ${NAMES[c]} star, with the orange outline.`,
  home: c => `All 4 corners here have ${NAMES[c]}: the cyan outline is its home.`,
  hidden: 'The small face beside the puzzle is a hidden one, as if you saw through the puzzle.',
  turnto: { 'beside-top': 'Turn the whole puzzle: its home on top, the star at the back.', 'at-a-corner': 'Turn the whole puzzle: its home on top, the star at the back.', 'beside-front': 'Turn the whole puzzle: its home in front, the star on top.', 'two-opposite': 'Turn the whole puzzle: its home in front, the star on top.', opposite: 'Turn the whole puzzle: the star in front, its home at the back.' },
  held: { 'beside-top': 'You hold it right: its home on top, the star at the back.', 'at-a-corner': 'You hold it right: its home on top, the star at the back.', 'beside-front': 'You hold it right: its home in front, the star on top.', 'two-opposite': 'You hold it right: its home in front, the star on top.', opposite: 'You hold it right: the star in front, its home at the back.' },
  go: { "URF'": 'Right down.', ULF: 'Left down.', URF: 'Right up.', "ULF'": 'Left up.' },
  halfround: 'Turn the whole puzzle half way round. The top stays on top.',
  again: 'Now the same four moves again.',
  athome: c => `The ${NAMES[c]} star is at home.`, all3: 'All three are at home.', leftHome: 'Another star had to leave its home. The next run brings it back too.',
  over: { corners: 'Step 1 is done.', stars: 'Step 2 is done.' },
  soon: 'The leaves come next. This app is not ready for them yet: go on with Step 3 in the guide.',
  no: 'The guide has no answer for this cube.',
};
