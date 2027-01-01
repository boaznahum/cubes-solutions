# The designs

**A folder for each feature** that the Designer has worked out (Boaz, 2027-01-01: "when you do a new design or design a new feature, you need to create documents that other session can work on them"; "Every feature have a folder with the designer documents"). Its line in [`CAPABILITIES.md`](../CAPABILITIES.md) links here, so the skill `cube` finds the documents for a new cube and for a check. The Designer writes these files and no code; infra or the team of the cube builds.

| File in `designs/NAME/` | What stands in it |
| --- | --- |
| `DESIGN.md` | **What and why:** the issue's number, Boaz's words, what he chose, and when. **The design:** what the reader sees, hears and taps; phone upright and sideways; English and Hebrew; the settings; what happens when it can't work |
| `IMPLEMENTATION.md` | **How to build it,** step by step, for somebody who wasn't there: shared code or one app, which files, what to take from where, licence and the line in "About". **How it is tested:** what must be true before a `yes` stands in the table. **Who builds it,** and what is still open |
| pictures, other files | what the two files need; small, and nothing private |

The first line of `DESIGN.md` says where it stands: **waits for Boaz** or **chosen**, with the date. While it waits it has no line in `CAPABILITIES.md`, and nobody builds it.

Built differently in the end, and Boaz likes it: whoever built it tells the Designer, who corrects the file. The next cube is built from it.

| Folder | Where it stands |
| --- | --- |
| [`click-sound/`](click-sound/DESIGN.md) | chosen, 2027-01-01: nine soft ticks, a switch and a choice in the settings; one cube first |
| [`short-start/`](short-start/DESIGN.md) | chosen; infra builds, the Polaris team tests it. Not for a cube, so no line in the list: how the sessions start |
| [`free-play/`](free-play/DESIGN.md) | **waits for Boaz**, 2027-01-01: play with the cube: buttons, look round it, turn the layers with a finger. Comes after the 3x3 app is finished (Q-6de8); nobody builds it now |
