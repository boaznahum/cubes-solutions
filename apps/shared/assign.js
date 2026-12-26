// Which piece is where (#140): with it a reader finds the real cube that is nearest to the photos.
/** The cheapest way to give every row its own column (Hungarian method). cost[row][column] -> column of each row */
export function assign(cost) {
  const n = cost.length, u = Array(n + 1).fill(0), v = Array(n + 1).fill(0), p = Array(n + 1).fill(0), way = Array(n + 1).fill(0);
  for (let i = 1; i <= n; i++) {
    p[0] = i; let j0 = 0; const least = Array(n + 1).fill(1e9), used = Array(n + 1).fill(false);
    do {
      used[j0] = true; let d = 1e9, j1 = 0;
      for (let j = 1; j <= n; j++) if (!used[j]) { const c = cost[p[j0] - 1][j - 1] - u[p[j0]] - v[j]; if (c < least[j]) { least[j] = c; way[j] = j0; } if (least[j] < d) { d = least[j]; j1 = j; } }
      for (let j = 0; j <= n; j++) if (used[j]) { u[p[j]] += d; v[j] -= d; } else least[j] -= d;
      j0 = j1;
    } while (p[j0]);
    do { p[j0] = p[way[j0]]; j0 = way[j0]; } while (j0);
  }
  const out = []; for (let j = 1; j <= n; j++) out[p[j] - 1] = j - 1; return out;
}
