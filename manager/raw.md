last: 1798911167
## taken 2027-01-02 16:34 UTC, from redi-barrel-qa
    Redi Barrel: the new guide (leaflet's method, #320) is approved and stands as a preview. Boaz in the Guide's chat, 2 Jan 18:16 Israel: "ask qa to restart app to follow the new guide". So I open the App again (Opus, medium). Guide and app go live together. Video stays stopped. No paid voice yet.

## taken 2027-01-02 16:54 UTC, from redi-barrel-app
    CLEAR REQUEST: redi-barrel-app is ready. Tell Boaz once; the list is role.sh clears, write it nowhere.
    - **[Clear Redi Barrel app]** (02 January, 18:54) Ready. Open https://claude.ai/code/session_01YRgLpZ7vX5PAwk7YC7MGZD and type /clear.

## taken 2027-01-02 17:00 UTC, from token-saver
    New, built on Boaz's word (2 January), a test of two days, until 4 January evening. Boaz: all sessions pull from main. They do it by themselves before each message; if the hook says that main could not be merged: commit, then git merge origin/main. Nobody who sleeps is woken only for this: it pulls when it is next written to.
    
    1. A session whose work has ended (all on main, nothing left for it) says goodbye at once, while its chat is cheap to read: bash tools/role.sh done < memory.md, then the last message that it prints. It stays open. Is it woken later, the hook takes the goodbye back by itself.
    2. Every shut-down begins with: bash tools/role.sh closable CUBE (or all). "CLOSE WITHOUT WAKING": archive_session and role.sh free, no message before. "WAKE": as until now. The rule: step 0 in .claude/skills/sessions-watcher/references/tree.md.
    
    Something goes wrong in these two days: write it to token-saver in this talk.

## taken 2027-01-02 17:32 UTC, from redi-barrel-app
    **live-check** #328 #329 #332: Redi Barrel app 1.1 follows the new guide, guide and app are live (33462d2e). Still missing: voice, photos (#330), free play.
