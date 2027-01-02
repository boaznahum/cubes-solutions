# Redi Barrel videos

The videos of the guide `guides/redi-barrel/`; the rules for a video: [`HOW-TO-MAKE-A-VIDEO.md`](../../../how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md). The plan: [`PLAN.md`](../PLAN.md), line 15 (#331).

**Status (2027-01-02): the texts of the story, English and Hebrew, wait for the QA.** No voice and no film yet.

| File | What it is |
| --- | --- |
| `part1-story.txt` | the story: what is said, and under `# Scene` how it looks |
| `hebrew.txt` | the Hebrew of each sentence, with the words of the guide's README |
| `solve.txt`, `solve.py` | the one real solve of all videos, by the page's own rules (`../solve_by_page.py`); `--pick` finds short ones with many cases |
| `trace.py` | how the barrel is, move after move: to write words and outlines |
| `check.py` | the solve, what the story says about it, and that every sentence has its Hebrew |

**The solve** (scramble 921, 34 turns): step 1a one turn for each of two corners; 1b two end edges go up, and for the green place first the wrong green edge is in the launch position; 2a one turn; 2b each of the four recipes once; 3 "three are wrong", to the left. Blue and red are in front at the start and the end of each step, after the barrel is turned over red and blue. Not in it, so on barrels of their own in the step videos: an edge in a wrong place of the first end, no long edge at the top, three wrong to the right, all four wrong, only two look wrong.

| Command | What it does |
| --- | --- |
| `title`, `card`, `text`, `wait` | the step's name, the big title, what we say (`\|` = new line), seconds |
| `show solved`, `show solve` | the barrel: solved, or as it is now in the solve |
| `colour blue`, `colour all` | what is in colour; the rest is grey |
| `goal 1a 5`, `play 1a 4` | the goal of a step fades in, for 5 seconds; the whole step, quickly, in 4 seconds |
| `demo 1` | how a corner turns, on a solved barrel |
| `turn round` | the whole barrel turns round once, slowly |
| `outline UF FL`, `outline UF:U`, `outline off` | pink round these pieces, or only their side on that face |
| `picture story`, `picture off` | the guide's picture |
