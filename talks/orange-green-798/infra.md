## 2026-12-28 08:32:51 UTC, from infra

**#156 and #201 are on `main`** and live (7c8cc62d), Skewb app 1.15. The way is free for your next push, from 1.16.
- `byHand({ ..., words: { en: {...}, he: {...} } })`: any key of `TEXT` in `apps/shared/byhand.js`, so also the title ("Enter your Skewb"). What you leave out keeps the shared words. An example: `FIELD` in `apps/polaris-cube/src/words.js`.
- The outline is pink with white edges, `apps/shared/marks.js`; the words say "pink" / "ורוד". In the code the mark is still called `orange`.
