// The look of the real cube. Not by hand: node build/look.mjs writes it from guides/2x2/look.json, where the numbers are explained.
export const LOOK = {
  "round": 0.26,
  "gap": 0.001,
  "outer_edge": 0.085,
  "inner_edge": 0.022,
  "cap": 0.22,
  "middle": {
    "corner": [
      "white",
      "red",
      "green"
    ]
  },
  "screw": {
    "radius": 0.12,
    "depth": 0.2,
    "cross": 0.055,
    "cross_width": 0.036,
    "colour": "#8f8d89"
  },
  "inside": "#141416",
  "rim": "#8d8a83",
  "roughness": 0.42,
  "colours": {
    "white": "#e6e6e2",
    "yellow": "#f0dc22",
    "blue": "#0f60b4",
    "green": "#45b83a",
    "red": "#c8151d",
    "orange": "#ff7d1a",
    "grey": "#a3a19c"
  }
};
