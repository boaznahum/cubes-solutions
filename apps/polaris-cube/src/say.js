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
  step: { corners: 'Step 1: the corners.' },
  already: { corners: 'The corners are in their places already.' },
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
  over: { corners: 'Step 1 is done.' },
  soon: 'The stars come next. This app is not ready for them yet: go on with Step 2 in the guide.',
  no: 'The guide has no answer for this cube.',
};
