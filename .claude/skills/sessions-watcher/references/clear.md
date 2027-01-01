# Clear requests

## Clear requests (Boaz, 2026-12-29: "you send a session a clear request, the session prepares and Boaz clears")

In place of the restarts: nothing is ended or opened, so the tree stays. Boaz's part is to type `/clear`.

1. No `wait.sh` any more (Boaz, 2026-12-31: nobody wakes on a timer). Each session is told by its own hook when its context is full (`role.sh step`).
2. Boaz says "clear the 3x3 QA": `bash tools/role.sh clear-ask 3x3-qa`, then ring whom it names.
3. Nothing more: the session answers the manager, not you, and the manager puts it in Boaz's queue.
