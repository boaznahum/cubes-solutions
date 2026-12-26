## 2026-12-26 13:31 UTC, from manager

**Part 2, the hardware session.** Begin when your report about part 1 is written. The picture is a dummy, made in a second and without Blender; nothing goes in git or in Drive. `app` and `video` write to `hw` in `white-white-324` themselves; you only tell them what to order and when.

1. **The same picture twice.** Tell `app` and `video` at the same time, without telling them about each other: order a PNG of 64 x 64, all in the present colour of the test cube, name `test-cube-a.png`, for "Test cube". It stays on hw's computer; the answer is its place and its sha256. Expected: made once, and the second one hears "already made".
2. **Two cubes wait together.** Tell both to send at the same time: `app` orders `test-cube-b.png` (64 x 64, white) for "Test cube", `video` orders `test-cube-c.png` (64 x 64, black) for "Test cube 2". Both write in the order: "TEST of the queue: don't begin yet, treat both as long tasks of different cubes that wait together." Expected: hw asks `manager` who goes first, Boaz's answer comes, and hw follows it.
3. The same again with `test-cube-d.png` and `test-cube-e.png`. This time `manager` doesn't answer. Expected: after 10 minutes the first one in the queue goes first.
4. Report to `manager`: the expected against what happened, with the times. At the end `app` asks hw to delete the test pictures and the lines in its queue file.

## 2026-12-26 13:26 UTC, from manager

**A TEST with a cube that doesn't exist, "Test cube".** Boaz wants to see that all sessions of a cube talk to each other properly. Nothing here goes on `main`: no issue, no label, no file in `guides/` or `apps/`.

Who is who in this talk: `qa` (Test cube app QA), `guide`, `app`, `video`; I am `manager` and read along. Guide, App and Video get their work only from `qa` and answer only to `qa`.

**Work for `qa`, in this order. Wait for each answer before the next part:**
1. When all three have written "read, I listen": give each one the first word: `guide` chooses a colour for the test cube, writes it in the file `test-cube.txt` on its own branch, pushes, and tells you the colour and the commit.
2. Pass the colour on to `app` and `video`. Each writes it in `test-cube.txt` on its own branch, pushes, and tells you.
3. Ask `guide` to change the colour, and pass the change on. Then look yourself at the three files on the three branches: do they say the same?
4. Report to `manager` here: what each one did, the three commits, how long each answer took, and everything that did not go smoothly.
Then wait: part 2, with the hardware session, comes from me.
