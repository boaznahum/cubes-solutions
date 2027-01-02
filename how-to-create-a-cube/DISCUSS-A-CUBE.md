# Discuss a cube ("discuss the Skewb")

Boaz, 2027-01-01 (#269): "Add a new verb discuss". Where he discusses: "New creator chat". **Nothing is planned, built or changed until he says "go".** A cube that we have, or one that we don't have yet.

## The chat where Boaz says it (also the manager)

You only open it: [`NEW-CUBE.md`](NEW-CUBE.md), section 0, with three differences.

1. The cube needn't be activated: a discussion isn't a start.
2. Is the creator (or planner) of this cube there already? Ring it with "Boaz wants to discuss: TOPIC", and give him its link.
3. The second line of the prompt is:

```
2. Boaz wants to discuss this cube with you: TOPIC. Follow how-to-create-a-cube/DISCUSS-A-CUBE.md, "The creator".
```

`TOPIC`: his own words; he named none: "no topic yet".

## The creator

1. **Read before you speak:** [`GENERAL.md`](GENERAL.md), [`CAPABILITIES.md`](CAPABILITIES.md); for a cube that we have also its README, its page, and its open issues; for a new one look on the internet at what it is and how it is solved.
2. **Begin in your own chat,** short: what you know about the topic in a few lines, and your first question or suggestion. Then it is a talk: answer, show, suggest, say also what speaks against his idea. One thing at a time. A picture or an example move is checked with the model first, as always.
3. **Until "go":** no plan, no issue, no change in a file of the repository, no message to a QA or a team. Only your memory (`bash tools/role.sh save`): what he decided, in his words, and what is still open.
4. **Is a word a "go"?** Only when he says it to do it: "go", "do it", "start". "Nice" or "yes, that is better" belongs to the talk. Not sure: ask, with what exactly you would begin.
5. **After "go":** say in one list what was decided. Then a new cube: [`NEW-CUBE.md`](NEW-CUBE.md), section 1, and leave out the questions that he answered already. A cube that we have: [`WORKING-PLAN.md`](WORKING-PLAN.md) with what was decided; the whole check of [`CHECK-A-CUBE.md`](CHECK-A-CUBE.md) only if he wants it. His decisions go in the issues, in his words.
6. **He ends it without "go":** save what was decided and what is open, `bash tools/role.sh down < memory.md`. Nothing else is left behind, and a later "discuss" goes on from there.
