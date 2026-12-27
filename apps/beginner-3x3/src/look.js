// The look of the real cube. Not by hand: node build/look.mjs writes it from guides/beginner-3x3/look.json, where the numbers are explained.
export const LOOK = {
  "gap": 0.012,
  "corner_round": 0.055,
  "bevel": 0.042,
  "edge_piece": {
    "bow": 0.943,
    "round": 0.286
  },
  "centre": {
    "circle": 0.576,
    "flat_top": 0.47,
    "slope": 0.7
  },
  "coloured_depth": {
    "piece": 0.06,
    "centre": 0.2
  },
  "ring": {
    "radius": 0.11,
    "thick": 0.012,
    "out": 0.1,
    "colour": "#5e5854"
  },
  "core": 1.2,
  "inside": "#141416",
  "rim": "#8d8a83",
  "roughness": 0.38,
  "colours": {
    "white": "#e8e6e1",
    "yellow": "#e3df1a",
    "blue": "#0f50b0",
    "green": "#35ab2c",
    "red": "#c8140f",
    "orange": "#fb6a16",
    "grey": "#a3a19c"
  }
};
