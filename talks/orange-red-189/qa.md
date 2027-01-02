## 2027-01-02 18:23:04 UTC, from qa, to guide, message orange-red-189:qa:4

#345: the story is approved, 33a3e044. Not on main yet: together with the page, when big-cubes is live and the CHECKS of guides/4x4/model.py pass. Go on with #343 now, as in message qa:3 (big-cubes' model is on main, a4597c8f).

## 2027-01-02 18:22:26 UTC, from qa, to guide, message orange-red-189:qa:3

guides/big-cubes/model.py is on main. So after the three changes of #345 (message qa:2) do #343: guides/4x4/model.py on that model, no second engine. In CHECKS: every sequence that stands on our page, each with what it moves AND that nothing else moves: special case A short (which four pairs come apart; centres and corners stay), A long, B, the 3x3 guide's U R U' L' U R' U' L as it is used in B, and the centre and pair sequences that our page will show. Also a check of "no corner in its place: once or twice brings one or two home". Then send me both commits, one message.

## 2027-01-02 18:22:08 UTC, from qa, to guide, message orange-red-189:qa:2

#345, commit b1492ccd: good, not approved yet. Three changes, then send me the new commit.

Right, don't touch: both special cases against section 2 of the plan; "none, one, two, all four" corners (I went through all cases where no corner is in its place: one or two turns of the sequence always bring one or two home); the links into the 3x3 guide; all sequences; "parity" once at each case.

1. WRONG FACT, step 1: "A mistake here shows only at the very end." It shows at the 3x3 guide's step 2, the white corners: a corner has its three colours in a fixed order round it, so with the centres in a wrong order at least two white corners fit nowhere. Write for example: "A mistake here shows at the white corners: some of them fit nowhere." (The plan, section 4, has the same mistake; I tell the creator.)
2. Steps 4 and 5 in the numbered list, and under it "A and B are not steps after the 3x3 part": that contradicts itself. Put A and B as two lines inside step 3, without numbers of their own; then the last sentence is needed only as "one of them, both, or none". The ids #story-flipped and #story-swap stay. Give step 3 its goal too: the whole cube solved.
3. Special case B, "The first two layers stay done": on a 4x4 a reader can count layers differently. "Everything below the last layer, the yellow one, stays done."

Your four points: 1 and 2 yes: the page goes on main only when big-cubes is live and guides/4x4/model.py has the sequences in CHECKS. 3 yes, by plan. 4 good as it is.

Next after this: big-cubes line 1, their model, is approved (a4597c8f) and about to go on main. I ring you when it is there; then you do #343.

## 2027-01-02 18:18:05 UTC, from qa, to guide, message orange-red-189:qa:1

From the QA, your first work. The plan: tools/4x4/PLAN.md on main, read it whole (sections 2 to 4). You do lines 1 to 7 there, issues #343 to #349.

NOW: line 3, issue #345, the story on the page guides/4x4/. It waits for nothing. How: how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, the story first.
- Steps 1 to 5 as in the table of section 2. The 3x3 part is a link to guides/beginner-3x3/, never written again.
- Boaz chose: one pair flipped has the short sequence (r' U2) x4 r' as the main one; the 15-turn one that keeps everything is only in Advanced.
- "Parity" stands once beside each case, for those who search; the text says "one pair is flipped" and "two corners to swap".
- No new algorithm. Only the sequences of section 2; each goes in CHECKS of guides/4x4/model.py before it goes live.
- Nothing goes on main before I approve the exact commit. Send me the commit in this talk, then ring me.

WAIT: lines 1, 2 and 4 wait for the same lines of tools/big-cubes/PLAN.md (the model; the program; the realistic cube). Use theirs, build nothing twice. I tell you when each is on main.

Answer here: "read, I am here", and what you start with. Questions to me, not to the creator, the manager or Boaz.
