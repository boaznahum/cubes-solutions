// The look of the drawn barrel: the plastic of Boaz's own one, in the colours of the guide's pictures (guides/redi-barrel/figures.py). [flat end, side]: the flat side of a piece is a little lighter.
export const LOOK = {
  colours: { red: ['#e65d6b', '#bf2638'], blue: ['#74b4e0', '#3279ad'], yellow: ['#fff685', '#ecd612'], green: ['#90d85c', '#4fa023'], grey: ['#dedcd6', '#aaa89f'] },
  black: '#17171a', rim: '#77746c',          // inside the barrel; the fine line round everything
  seam: .011, round: .05,                    // the dark line between two pieces, and how far from it the plastic is round: in parts of the radius
  eye: [0, 32],                              // the one point of view of the guide: straight at the front, 32 degrees from above
};
