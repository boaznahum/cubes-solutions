// Is an issue live for this cube? For the comments.cjs of the apps (rules/issues.md, "Live, for each cube", Boaz, 2026-12-28).
// labels: the names of its labels; cube: 2x2, 3x3, skewb, bandaged, polaris. An "All apps" issue is live for a cube by the label "<cube>-live" alone; an issue of one cube by "live-check".
exports.mark = (labels, cube) => labels.includes('all-apps') ? `${cube}-live` : 'live-check';
exports.live = (labels, cube) => labels.includes(exports.mark(labels, cube));
