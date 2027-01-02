// The look of the drawn cube: black, with a sticker on each square, in the colours of the guide's pictures (guides/2x2x3/figures.py). When there are photos of Boaz's own puzzle (#309) its real look comes here.
export const LOOK = {
  edge: .05,             // how round the edges of a piece are, in parts of a piece
  sticker: { inset: .055, round: .11 },      // from the edge of the piece to the sticker; its round corners
  black: '#1d1d20', rim: '#8d8a83',          // the cube itself; the fine line round everything, so that black shows on a black page
  colours: { white: '#f4f4f0', yellow: '#f2d21b', blue: '#1f6fd0', green: '#239a50', red: '#cf1f22', orange: '#f5801f', grey: '#a9a7a0' },
};
