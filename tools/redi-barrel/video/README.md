# Redi Barrel videos

**Suspended** (Boaz, 2 January 2027; `tools/manager/GOAL.md`, point 8): nothing more is made before his word. Next, when it starts again: in `part2-step1.txt`, "The next places", `outline off` after the `hold y` of "Another quarter turn"; look at the other sheets of `stills.py`; run `draw.py` alone once more (not run since it draws the hidden sides); the drawn steps, without voice; then the whole drawn story, after Boaz's yes to its sample.

The videos of the guide `guides/redi-barrel/`; the rules for a video: [`HOW-TO-MAKE-A-VIDEO.md`](../../../how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md). The plan: [`PLAN.md`](../PLAN.md), line 15 (#331).

**Status (2027-01-02): all texts, English and Hebrew, are approved by the QA; the drawn story has a sample.** No voice yet.

| File | What it is |
| --- | --- |
| `part1-story.txt` | the story: what is said, and under `# Scene` how it looks |
| `part2-step1.txt`, `part3-step2.txt`, `part4-step3.txt` | the same solve, slowly, one step each; then the cases that it doesn't have |
| `hebrew.txt` | the Hebrew of each sentence, with the words of the guide's README |
| `solve.txt`, `solve.py` | the one real solve of all videos, by the page's own rules (`../solve_by_page.py`); `--pick` finds short ones with many cases |
| `cases.txt`, `cases.py` | a barrel for each case that our solve doesn't have: its set-up, and the page's moves for it, by the page's own reader |
| `trace.py` | how the barrel is, move after move: to write words and outlines |
| `make.py` | script to film, silent until there are voices; `--check`: the times, in a second; `--parts "0-5 24-36"`: only these seconds |
| `draw.py` | the barrel as a picture, 50 times faster than the guide's `barrel.py`; run alone it proves that the shape is the same |
| `stills.py` | every scene on sheets, in half a minute; `--turns`: the turns too. Look at them before a film |
| `at.py` | one picture of a film at a given second: `at.py SCRIPT OUTDIR SECOND ...` |
| `check.py` | the solve, what the story says about it, that the steps together make exactly this solve, every `see`, every recipe that is said, and that every sentence has its Hebrew |

**The solve** (scramble 921, 34 turns): step 1a one turn for each of two corners; 1b two end edges go up, and for the green place first the wrong green edge is in the launch position; 2a one turn; 2b each of the four recipes once; 3 "three are wrong", to the left. Blue and red are in front at the start and the end of each step, after the barrel is turned over red and blue. Not in it, so on barrels of their own in the step videos (`cases.txt`): a corner that needs two turns, an edge that doesn't touch corner 4, one at the back, one in a wrong place of the first end, no long edge at the top, three wrong to the right, all four wrong, only two look wrong.

| Command | What it does |
| --- | --- |
| `title`, `card`, `text`, `wait` | the step's name, the big title, what we say (`\|` = new line), seconds |
| `show solved`, `show solve`, `show solve 1b`, `show case out` | the barrel: solved, mixed, after that step of `solve.txt`, or that barrel of `cases.txt` |
| `colour 1a`, `colour 1b blue`, `colour blue`, `colour corners`, `long`, `ends`, `all` | what is in colour: of that step, of one colour, of one kind, and the end edges at the bottom of this colour too; the rest is grey |
| `goal 1a 5`, `play 1a 4` | the goal of a step fades in, for 5 seconds; the whole step, quickly, in 4 seconds |
| `demo 1` | how a corner turns, on a solved barrel |
| `do 4i 2i 4 2` | corners turn slowly, the recipe stands under the barrel |
| `hold y y`, `hold flip` | the whole barrel turns (`y` = the left side comes to the front, `flip` = over), nothing is written |
| `see UL blue up` | not shown: the check stops if the piece there has another colour, or its flat side looks elsewhere (`long` = a long edge) |
| `same 1b`, `same case` | not shown: the check stops if the barrel isn't as after that step, or the case wasn't made by the page |
| `numbers on`, `shadows back bottom`, `look left` | the numbers of the corners; the hidden sides beside the barrel, seen through it; the eye goes a little to the left |
| `cyan UL`, `tick UB`, `arrow UF UL` | cyan round a place; a tick on a piece in its place; an arrow from place to place |
| `turn round` | the whole barrel turns round once, slowly |
| `outline UF FL`, `outline UF:U`, `outline off` | pink round these pieces, or only their side on that face |
| `picture story`, `picture off` | the guide's picture |
