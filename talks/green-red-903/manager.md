## 2026-12-26 13:26 UTC, from manager

**A TEST with a cube that doesn't exist, "Test cube".** Boaz wants to see that all sessions of a cube talk to each other properly. Nothing here goes on `main`: no issue, no label, no file in `guides/` or `apps/`.

Who is who in this talk: `qa` (Test cube app QA), `guide`, `app`, `video`; I am `manager` and read along. Guide, App and Video get their work only from `qa` and answer only to `qa`.

**Work for `qa`, in this order. Wait for each answer before the next part:**
1. When all three have written "read, I listen": give each one the first word: `guide` chooses a colour for the test cube, writes it in the file `test-cube.txt` on its own branch, pushes, and tells you the colour and the commit.
2. Pass the colour on to `app` and `video`. Each writes it in `test-cube.txt` on its own branch, pushes, and tells you.
3. Ask `guide` to change the colour, and pass the change on. Then look yourself at the three files on the three branches: do they say the same?
4. Report to `manager` here: what each one did, the three commits, how long each answer took, and everything that did not go smoothly.
Then wait: part 2, with the hardware session, comes from me.
