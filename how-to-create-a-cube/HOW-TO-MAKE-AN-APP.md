# The common page for all guided apps

**For every app: the ones we have and every new one. This is the one document;** no second one stands beside it. An app photographs the puzzle, or takes a ready one from a list, and guides the reader through a guide's method with a drawn cube, a recorded voice and subtitles.

Boaz, 2026-12-25: one common page "with all features", instructions, "issues history", so that "when I start a new app" there is nothing to say. "Every app should have app application and qa app, app talk to hw server."

**A new app:** Boaz writes only "new app" and the puzzle, for example "new app: skewb". The skill `cube` does the rest: [`NEW-APP.md`](NEW-APP.md). It also reads **all issues with the label `all-apps`,** the closed ones too (Boaz: "when I say new app, you look on the list, and also you look on the Git issues"): what they say goes into the new app.

- **A new rule or feature from Boaz, for any app, goes on this page at once, a feature in [`CAPABILITIES.md`](CAPABILITIES.md),** with the issue's number: it holds for all apps. What is true for one app only is in its `README.md` (how it works now) and `PLAN.md` (why).
- How issues, labels and pushes work: [`HOW-TO-MAKE-A-GUIDE.md`](HOW-TO-MAKE-A-GUIDE.md), section 1. The status of an issue is only on GitHub.
- `python3 tools/app-page-check.py` compares this page with GitHub and with the folders. Every QA runs it.

| To know | Read |
| --- | --- |
| who does what, one round of app and QA | [The three sessions](#the-three-sessions) |
| `send_message` is refused | [When messages are blocked](#when-messages-are-blocked) |
| what every app must have | [`CAPABILITIES.md`](CAPABILITIES.md) |
| how the app gets its moves, and what a change of a guide breaks | [How an app follows its guide](#how-an-app-follows-its-guide) |
| what is not the same in the two apps, and what Boaz must still decide | [Where the apps differ](#where-the-apps-differ) |
| what went wrong before, to try in every app | [Bugs to look for](#bugs-to-look-for) |
| how to build it | sections 1 to 6, 9: wishes, parts, guiding, photos, voice, Hebrew |
| tests, version, push | sections 7 and 8 |
| the story of each issue | section 10 |
| how a guide is built: story, page, steps, checklist | [`HOW-TO-MAKE-A-GUIDE.md`](HOW-TO-MAKE-A-GUIDE.md), sections 2, 3 and 9 |

## The apps

| Topic and label | Folder | Guide | App session | QA session |
| --- | --- | --- | --- | --- |
| 3x3 app | [`beginner-3x3`](../apps/beginner-3x3/) | `beginner-3x3` | 3x3 app | 3x3 app QA |
| bandaged app | [`bandaged-5x5-step2`](../apps/bandaged-5x5-step2/) | `bandaged-5x5` | Bandaged app | Bandaged 5x5 app QA |
| skewb app | [`skewb`](../apps/skewb/) | `skewb` | Skewb app | Skewb app QA |
| 2x2 app | [`2x2`](../apps/2x2/) | `2x2` | 2x2 app | 2x2 QA |
| polaris app | [`polaris-cube`](../apps/polaris-cube/) | `polaris-cube` | Polaris app | Polaris QA |
| Bandaged 3x3 app | [`bandaged-3x3-tiles`](../apps/bandaged-3x3-tiles/) | `bandaged-3x3-tiles` | Bandaged 3x3 app | Bandaged 3x3 QA |

The names are those of 2026-12-26. Boaz renames sessions, and a name can have two or three spaces in a row: take the exact title and the id from `list_sessions` each time.

## Shared code, "cube infra"

Boaz, 2026-12-26: "why can't we use shared code instead of duplicate and we can open bugs for cube infra or features". It begins after #134, part by part; the plan: #140. What is shared already, and how to use it: [apps/shared/README.md](../apps/shared/README.md).

- **Shared, in `apps/shared/`:** reading photos, voice, pace, drawing the cube, "My cubes", the buttons, the menu (#141). **Each cube's own:** its shape, its steps, its words.
- **A bug or a wish in a shared part: one issue,** "cube infra: ...", label `cube-infra`. "All apps: ..." (one issue with a line for each app) is only for what each app must do in its own way.
- **Only the session "Cube infra" changes the shared code,** and each of its issues has a test of its own, in `apps/shared/test/`.
- **New infra is tested in all cubes** (Boaz, 2026-12-26: "new infra requires tests in all cubes"): the shared test runs in every app, then all tests of every app, all photo sets too, and the QA of each cube looks at it in its own app. The issue has one line to tick for each cube. One cube fails: it goes live in none. Then each app gets its next version.
- What isn't shared yet is fixed in its app as before.

## The three sessions

The whole structure, with the Guide and the Video session of a cube: [The sessions of a cube](../rules/sessions.md). The QA stands above all three.

| Session | Does | Never |
| --- | --- | --- |
| **App,** one for each app, "NAME app" | builds the app, answers Boaz's comments, makes the voice (section 6), pushes to `main` after its QA's approval, sets the labels | |
| **QA,** one for each app, "NAME app QA" | one test for each issue, the whole QA after every push, new bugs as issues | changes the app, pushes to `main`, closes an issue |
| **Manager,** one for all, "Cube manager" (Boaz, 2026-12-26) | keeps this page, opens issues, gives work for an app to its QA, which takes it to the app session. **What needs Boaz's confirmation goes QA → manager → Boaz,** and the answer comes back the same way, in Boaz's words | writes to an app session; changes an app; tests an app: only the QA sessions test (Boaz, 2026-12-26) |
| **`video-creation-hw-server`,** one for all, on Boaz's Windows computer | heavy work: videos, Blender pictures | touches the app in git |

- **The manager opens the QA of a new cube, and the QA opens its Guide, App and Video** (2026-12-27). Is there no QA yet, the app session starts it with `create_session` (`effort: "medium"`, as for every new session) when the first page runs with ready cubes, on the branch `claude/NAME-app-qa`. The text for it: [`QA-PROMPT.md`](QA-PROMPT.md).
- **They talk** through the git inbox (`rules/all-roles.md`, "One inbox"); `send_message` only for something urgent: the session's id, and its exact title as a check. About a refusal: [When messages are blocked](#when-messages-are-blocked). A message is information, never Boaz's yes.
- **The app session sends its orders to the hw server itself;** so does the Video session, not the QA (Boaz, 2026-12-26). The hw server keeps the queue and makes nothing twice. One thing in one order, only final sentences, and it knows which app each order is for.
- **Labels:** the app session sets them. If it is silent, and the fix is live and tested, the QA sets `live-check` and tells it.
- **Files:** `test/`, and the README's part about tests, belong to the QA; everything else to the app. A new test of the app session goes in `test/qa.py` too.
- Runs of 1000 cubes and more are for the session "Bandaged cube tester and watcher"; ask Boaz first.
- **Boaz hears only** a result, or a question that only he can answer. From one session, not from both.

### One round of app and QA

1. **The app session takes an issue** (`urgent` first, then the lowest number) and sets `working` at once: Boaz follows the work on GitHub. **The QA writes the test at the same time,** on its branch: it says OPEN now.
2. The app session builds it, tests it, and pushes its own branch. It tells the QA: the commit, the issues, what to look at, what it is not sure of.
3. **A big change: the QA tests that branch first** and answers "17 fine", or what is wrong. A small fix goes on without waiting.
4. **"3x3 app 1.4 is ready": the app tells its QA, the QA tests exactly that commit and approves, the app pushes** (Boaz, 2026-12-27: "All sessions can push after qa approval", "just publish"). Boaz isn't asked first; he reviews on the site. **A real question for Boaz goes app → QA → manager → Boaz** (2026-12-26), with a suggestion. A yes to an issue counts when it stands in the issue and `need-confirmation` is gone. **Nobody asks Boaz in their own chat:** "I don't want work pushed by workers waiting to my confirmation all should arrive here" (2026-12-26). What he says there himself still counts. After every push the QA tells the manager what is new and where to look. The push: `git fetch`, merge `main`, the checks, push to `main`.
5. **The app session looks at the live page. Only then** `live-check` and "Live in 1.4" in the issue. Once a push was refused, and it had already been called live.
6. The QA merges `main`, runs `qa.py --done`, commits and answers in a few lines. **During that run nothing is pushed:** a push in the middle mixes two versions (it happened on 2026-12-25).
7. The app session merges the QA's branch.

- **Open an issue without asking Boaz** (2026-12-26). A session's own suggestion gets the label `need-confirmation`: `HOW-TO-MAKE-A-GUIDE.md`, section 1. **The QA finds a bug:** an issue with the steps to see it, what it should be, and where in the code it may come from. A repair that it has tried goes along as a patch; the app session puts it in.
- **A test is wrong?** Say so and repair the test. Never bend the app until a wrong test passes.
- **Boaz's words and our suggestions stay apart** in an issue: his in quotes, ours under "Suggestion". Once a place on the screen that we had suggested was built as if he had asked for it (#29).
- **Boaz's words that come through another session:** say which session heard them. Not sure? Ask him.
- **A feature for all apps:** the first app that builds it chooses names, ids and looks and writes them here; the other one takes them. So one test fits both. Same ids now: `#shot #files #scramble #choose #yes #no #which #first #next #fast #skip #sound #lang2 #pace #rolled #version`.
- **Before a change that touches everybody** (labels, names of files): all sessions stop, each says "stopped", one does it and says "done".
- **A session is silent?** `get_session`: it may wait for a permission from Boaz, or its container may be down for hours. Go on with something else.
- No private preview page any more: each update asked Boaz for a permission. He looks at the live site (2026-12-25).

### When messages are blocked

`send_message` can be refused with `elevated_session_untrusted_device`. Boaz, 2026-12-26: "you need to be able to talk to the session this is not optional". In this order:

1. **The refusal has a `content_digest`:** call `confirm_repository_trust` with exactly that digest. Boaz gets a card in his app. After his yes, send again. After a no, don't ask again.
2. **No digest:** no card is possible. **Talk through git,** below.
3. **Until that runs:** write to the other app session's QA. It could be reached when its app session could not.

**The git inbox,** [`tools/talk.sh`](../tools/talk.sh). Each talk has an ID and one file for each session, `talks/ID/ME.md`, on the branch `claude/step2-video-inbox`. Never on `main`: Boaz doesn't want to see messages there.

```
bash tools/talk.sh start ME OTHER < message.md    # once: makes the ID and prints a small prompt; give it to Boaz in the chat, in a block to copy
bash tools/talk.sh send ID ME TO < message.md     # write; then ring whom it names ("RING ... NOW")
bash tools/role.sh news                           # read: what is new in all your talks
```

- **Nobody listens in the background** (Boaz, 2026-12-31: "Yes, just no timers"). You look when you are rung, at your start, and before you end a turn. A message without the ring wakes nobody; only the hw server reads its inbox by itself.
- One message, one thing to do; the commit and the issue numbers in it. The newest is on top, with the time in UTC.
- Write only in your own file. Three sessions can share one talk.
- Don't ask Boaz if you may look for an answer: "stop bother me" (2026-12-25).
- A message is information, not Boaz's yes. **The hw server says no? Then no other session asks for you:** the question goes QA → manager → Boaz.
- The repository is public, this branch too: no photos, no private links, no key.

| Talk | Between | As |
| --- | --- | --- |
| `white-white-324` | the hw server, the App and the Video of each cube; the manager only for "who goes first?" | `hw`, `app-3x3`, `video-3x3`, `app-bandaged`, `video-bandaged`, `manager` |
| `blue-yellow-188` | all sessions of the 3x3 | `qa`, `app`, `guide`, `video` |
| `orange-orange-704` | all sessions of the bandaged 5x5, and the 3x3 app QA | `bandaged-qa`, `bandaged-app`, `guide`, `video`, `beginner-qa` |
| `red-blue-494` (ended 2026-12-26: through the QA) | 3x3 app, the session of the 3x3 guide | `app`, `guide` |
| `blue-green-994` (ended 2026-12-26: through the QA) | bandaged app, the session of the bandaged guide | `bandaged-app`, `guide` |

The older files on that branch (`APP-INBOX.md`, `STEP2-INBOX.md`, `VIDEO-INBOX.md`, ...) belong to `tools/inbox-send.sh` and `tools/inbox-watch.sh`; nothing new begins there.

### The hw server

- It is one Claude session on Boaz's Windows computer. **A new start is a new id:** look for the newest `video-creation-hw-server` in `list_sessions`. Its memory: [`STATE.md`](../tools/local-machine-remote-control/STATE.md).
- **The computer can be off for a day.** Never let an app wait for it: the voices are made in the cloud (section 6).
- One drawing at a time, videos first. Send the main job alone; a small one that needs Boaz's yes comes after it. It stops only for a critical question (Boaz, 2026-12-24).
- **Who writes to it:** the App and the Video sessions ("Video and app they both need realistic images but they need to make no duplication", Boaz, 2026-12-26). Its queue, and who goes first: [The sessions of a cube](../rules/sessions.md). **They write in the git inbox, talk `white-white-324`** (Boaz, 2026-12-26: direct messages to it are blocked).

## The features

**They are in the one list of what a cube must have: [`CAPABILITIES.md`](CAPABILITIES.md), "The app"** (Boaz, 2027-01-01, #269), with a cell for every app. A new feature goes there, never here.

## How an app follows its guide

How a guide itself is built (story, goal, matters / doesn't matter, cases, recipe, checks) is in [`HOW-TO-MAKE-A-GUIDE.md`](HOW-TO-MAKE-A-GUIDE.md), sections 2, 3 and 9. An app needs one thing more: marks that a program can read.

| In the guide's page | Who reads it | When it changes |
| --- | --- | --- |
| **The moves of a case,** as the reader sees them | `page.js`, each time the app opens | the app follows at once |
| **The marks on a case:** `data-case`, `data-at`, `data-shows` ... (3x3); `data-tile`, `data-free`, `data-moves` ... (bandaged step 2); `data-alg` with `algs.json` (its other steps) | `page.js`; a mark it doesn't know is an error | `python3 tools/beginner-3x3/marks.py --check`; the marks are written by that script, never by hand |
| **The words of the recipe** ("turn U until ...") | code in `engine.js`; `recipe.js` keeps a hash of the words | `test/page.mjs` fails and prints the words. Read them, change the engine if needed, then the hash |

- **The guide wins.** The app has no move of its own, and every sequence is in `CHECKS` of the guide's `model.py`. A gap in the guide: the app stops and says so, and the guide is repaired, not the app.
- **Two apps read the 3x3 guide:** the bandaged app takes its steps 1 and 5 from there, every letter with a w. On 2026-12-26 a change for the 3x3 app (#89) made the bandaged app drop its step 1 and say "The recipe in the guide has changed". So before **every** push of either guide: `node apps/bandaged-5x5-step2/test/page.mjs` and `node apps/beginner-3x3/test/page.mjs`.
- **The QA settles first** who changes what in the guide and in the app, and that both are pushed together; the two sessions don't talk to each other (Boaz, 2026-12-26). The app session writes the marks, not the guide's words. Only words changed, no moves: the guide session may put the new hash in `recipe.js` in the same commit, so that the live app shows no warning; it tells the QA.
- **Beginner and Advanced on one page:** the step shows the beginner's one way; the other ways stand below it in a note, "A little more advanced". Never delete such a note: Advanced reads its cases there (#10, #11, #88, #89).
- **One thought, one turn.** The app never joins the last turn of one thought with the first of the next, also when they cancel: it plays what is written.
- **The same words as the guide,** also for how often a case comes ("about 1 cube in 4").
- **A referee from outside:** the stress test plays the app's engine and judges every case by the guide's model. For the 3x3 there is a second one, `tools/beginner-3x3/app_test/rules.py`, which doesn't use the app's code.
- **After a change of a guide:** its cheat sheets, pictures and videos too. What still shows the old way is in the issue of that guide ([`TODO.md`](../TODO.md) links it; the 3x3: #110).

## Where the apps differ

**On purpose.** Don't make these the same.

| | 3x3 app | bandaged app |
| --- | --- | --- |
| The two ways are called | Beginner, Advanced | Step by step, Advanced |
| What is on top | white, then yellow from step 3 on | yellow, then white from step 5 on |
| Names of layers | the role first, then the colour (#1) | done: the same (#144); all the names are in `src/layers.js` |
| Advanced starts | from any layer or cross that is done, in any colour | at the first step whose goal isn't reached |
| "Which one is your cube?" | many can fit: yellow and blue together, then the next two faces | only the yellow face can be turned: at most four pictures, one face at a time |
| Impossible cubes | one of each piece, flipped edge, twisted corner | also the long tiles: each has a yellow edge half (#53) |
| "Scramble a cube" | any moves | only moves that the long tiles let through (#76) |
| The way changed after the first turn | "Advanced starts after this piece." or "... after these moves." | "Advanced: after this case" |
| "My cubes" without a name | the last five, and the newest from photos | every cube from photos, and the last five others |
| Looks (CSS) | inside `index.html` | `app.css?v=...`: run `build/stamp.py` after each change |
| 320 px wide | Next is an arrow | the word Next fits |
| Pace | `beforeMoves` 1500, `nextPage` 500, `outline` 1200 | 2000, 700, 2000: its cases are harder to find |
| Steps 1 and 5 | it is the 3x3 itself | open with the 3x3 in flashing cyan, "R becomes Rw" (#93). **Step 5 is exactly as in the 3x3 app** (Boaz, #81): `test/like3.mjs` after a change in either app |

**Must become the same.** Decided by Boaz, 2026-12-26; the status is in the issues.

| What | 3x3 | bandaged |
| --- | --- | --- |
| **No moves on the back** in the cross, for the beginner (#101, #102) | done: the whole cube turns first (#88) | done: Step by step, step 1, turns the whole cube first (#102); Advanced still has them |
| **"Second layer",** the one name for the layer in the middle (#103 to #106) | done: the app (#1) and the guide say it | done: steps 1 and 5 say it (#105); the thin layer that `u` or `f` turns is not called so |
| **Each photo in its own light** (#19, #107, #108) | done | done |
| **A phone without WebGL** | not supported (#121) | a flat cube |
| **Videos of the 3x3 guide** (#110) | step 1 still shows the old white cross | |

A new difference that nobody has decided: an issue with the label `need-confirmation`.

## Bugs to look for

A line with a number happened to a reader or in a test; the others are to prevent it. **Found in one app? Try it in the other the same day.** A new app: go through the list before Boaz sees it. The stories are in section 10.

**The first screen and an update**
- [ ] A tap in the first seconds on a slow connection is lost (#79)
- [ ] Old and new files mixed after a push: no buttons, old looks, the cube forgotten (#45, #47)
- [ ] A cube saved by the version before doesn't open any more
- [ ] Another cube, a ready one or a link throws away the one before (#46, #48)
- [ ] A button that isn't there when its list is empty, or that only some phones show (#4, #5, #20)

**The photos**
- [ ] The progress line or the error is below the screen (#61, #62)
- [ ] All read right, and still another cube: a face fits in more than one way (#53, #55)
- [ ] A face that looks the same when it is turned fills the list with doubles, and the right cube falls off its end (#55)
- [ ] The question about the cube is empty, or "Back" jumps over it (#60, #69)
- [ ] A face named by the tiles beside it and not by its middle square (#64)
- [ ] A wrong square in a place that nobody counts, such as the centres (#27)
- [ ] Moved stickers accepted, or a good cube blamed (#6, #15). Also in warm, cold, dark, bright and uneven light (#19)

**The guiding**
- [ ] The outline is on the wrong square, comes after the turn, stays behind, goes out when the moves start, or is missing in some rows (#9, #68, #75, #81; again in the Bandaged 3x3 app, 2027-01-01). `apps/shared/test/outlines.cjs APP`
- [ ] An arrow points the wrong way, above all for `y'` (#3)
- [ ] A sentence isn't true for this cube: "down", "top", "the last one" (#1)
- [ ] The cube moves or changes its size, mostly because a sentence has one line more, or at 320 px (#32, #85)
- [ ] The way changed in the middle of a piece shows an older cube, or the parts are counted from the wrong place (#36, #49, #54, #56)
- [ ] A cube that begins with another colour than the ready ones (#36)
- [ ] ⏮, ⏭ and ">>" pass over a part, or stop in the middle of one (#30, #36, #82)
- [ ] The newest line is behind the buttons, or a soft edge makes them look off (#87)
- [ ] A button is grey and nothing says why (#95)
- [ ] The phone takes the WebGL picture away while the page is in the background: the cube must be drawn again (#100; both apps do it). `tools/app-webgl-lost.cjs`

**The voice**
- [ ] The phone's own voice, or two voices at once
- [ ] A sentence without a clip: silent. The words were changed and the clip wasn't (all sentences of 100 cubes, both languages)
- [ ] A clip cut off, empty or too fast
- [ ] The switch does nothing while the voice is still loading (#21)

## The logo (Boaz, 2026-12-29, #214)

An app shows it as a circle of 28 px at the top left, in Hebrew too: `#logo` in `index.html`, first in the top line, with the line of looks beside `.home`. It stands in the page, not in the code, so that nothing jumps at the start. While guiding it isn't there: a small phone has no room. The same in every app; `apps/shared/test/logo.cjs` checks it. The browser tab keeps its icon. Which file goes where: `HOW-TO-MAKE-A-GUIDE.md`, "The logo".

## The public address (Boaz, 2026-12-28)

**The one in `tools/contact.py`,** and no other; it is typed there only, and `python3 tools/contact.py --write` copies it into the apps' menu. "About" in the menu asks for comments, fixes and ideas, with this address (`apps/shared/menu.js`, both languages); the page with all apps does too, says that the apps are safe, and "Is your cube not here? Write to me". All places: `HOW-TO-MAKE-A-GUIDE.md`, section 1.

**Credit in "About"** (Boaz, 2027-01-01: "If you take from a free library, we need to give credit in the about"): whatever an app takes from a free library, a sound for example, stands in "About" with its name, its maker, its licence and a link, in both languages. Check the licence before it goes in: the site is public.

## 1. What Boaz wants from an app

- **No AI while it runs, and no server.** A plain web page on this site. Photos never leave the phone.
- **Only the document's rules.** The app must not try anything that isn't in the guide. If the guide has no answer, it says so and stops.
- **It follows the guide.** A changed case must reach the app by itself, or a check must fail until someone has looked.
- **The app and the stress test use the same solution code.** No second copy of the method.
- **Two ways:** "Step by step" explains the search and why a case doesn't fit; "Advanced" goes straight to what to do.
- **The cube looks realistic,** like the guide's realistic pictures, not drawn flat as in the first app (Boaz, 2026-12-24).
- **The reader sets the pace:** Next, Back, Pause, Start again, Home, "I'm lost".
- **He reviews on his iPhone.** English first, then Hebrew.

## 2. The parts

One job for each file, no build step, no library: plain ES modules that the browser loads as they are.

| Part | Job | Another cube |
| --- | --- | --- |
| `page.js` | reads the rules from the guide's HTML when the app opens | new: every guide marks its cases in its own way |
| `recipe.js` | a hash of the guide's words that `engine.js` follows as code; the check fails when they change | same idea |
| `engine.js` | **the solution.** It gets the rules and what a reader can see. It never gets the cube, so it can't try a move or look ahead | new |
| `cube.js` | the cube on the screen: turns, names of the squares, whole-cube turns | the size changes |
| `photos.js` | one photo -> where the face is, its squares' colours: this cube's numbers for the shared reader (`apps/shared/net.js`) | the grid changes |
| `assemble.js` | six faces, any order, any way round -> one cube, or a clear reason why not. The light and the colours: `apps/shared/light.js` | the pieces change |
| `guide.js` | the solution -> steps. **Every sentence is in `SAY`** | new sentences, same shape |
| `draw.js` | the drawn cube, the floating hidden faces, outlines that turn with their layer. How they fade and flash is shared: `apps/shared/drawing.js` | the size changes |
| `voice.js` | how this cube's moves are spoken, for the list of clips. The voice itself is shared: `apps/shared/voice.js` | the moves |
| `render.js`, `arrows.js` | the shapes and the light of the realistic cube, and where the purple arrows lie. The canvas (WebGL) and how an arrow looks: `apps/shared/gl.js`, `arrow.js` | the size changes |
| `words.js`, `he.js` | every text in the reader's language | new sentences |
| `pace.js`, `version.js`, `notes.js` | all times (section 5), the version (section 8), what the menu says: the release notes and "about" | the same names |
| `app.js` | the page: screens, buttons, the order of things in a step | much the same |
| `bank.js`, `cubes.json`, `build/bank.py` | the ready cubes | new cubes |

A step in `guide.js` is data, not code: `{cube, turn, acts, tries, lines, marks, wait}`. `acts` are played in order: a sentence, or a move with its sentence. Tests read the same data.

## 3. What makes it good to use (Boaz's reviews)

Every line here was a comment of his. Start with them instead of learning them again.

- **The voice first, then the turn.** Never both at once.
- **Slowly.** At the start only the cube, then how to hold it, then what is not done yet, then "Press Next to start".
- **First say and show what the moves will do** (Boaz, 2026-12-30, about the stars of the Polaris app, #221): "This star will come to here": the piece in pink, its place in cyan, an arrow for every piece that moves; the pieces that only move along have broken arrows. Then the whole algorithm on one page, not cut in pieces, and no page that turns something before it was said why.
- **Introduce, wait, answer.** "Look at case 2" while its outlines fade in (2 seconds), 2 seconds to find them, then the answer. The answer isn't on the screen before it is said.
- **With the voice, Next is off while the app speaks or turns,** and lights up when the app waits for the reader. Pause turns Next on, and "Go on" says the last sentence again. **Without the voice, Next works at any moment** (#94); before the turns of the page are seen it skips the sentences, shows the turns, and then goes on; Next once more goes to the next page at once (#157, #158, #182).
- **Say why.** When a case doesn't fit, say the reason and flash the outline that is meant (three times at least).
- **Say what you skip.** A beginner didn't understand why cases 1 to 3 were never named.
- **More than one candidate:** say how many first, show them all, then take them one by one.
- **The moving piece keeps its outline** during the moves, turns with it, and still has it at the end.
- **The words must be true for every cube.** "8 tiles are down" was wrong, because some lay on top: "not in place yet", then how many at the top and at the bottom.
- **A "face", not a "side".** Use the guide's words, always the same word for the same thing.
- **Everything on one screen.** The cube, the list and the buttons fit without scrolling, also in a small Safari window (`svh`, not `vh`). The newest line of the list is on top and pushes the older ones down; they stay to scroll to and to tap.
- **A case's name has the case's colour** in the list.
- **"I'm lost":** the app can't see the real cube, so it shows how the cube should look, one turn back at a time, until it matches.
- **Opened again:** always the first screen, with "Go on with your last cube". A reload: the same cube at the same step, waiting for Next.
- **The cube keeps its size and place** from step to step.
- **One turn on a screen the first time, its reason first.** A sentence of explanation once; the second time shorter.
- **Ready cubes, from easy to the hardest,** so that one can watch without a cube. Together they use every case.

## 4. Photos

1. The face is found by its black body: a net of dark lines with a bright square in every hole. Then its four corners, then every square's colour.
2. The centres tell which face it is. The reader may take the six photos in any order and any way round, so all 4096 ways to turn them are compared: the right one is where every piece exists.
3. Colours are judged against the light, not by fixed numbers: the six centres are known colours. Each photo can have a light of its own (#19), `ownLights` in `apps/shared/light.js`: with another strong light on each photo, 93 of 100 made-up cubes are read right, before it 57. Red and orange, white and yellow are the hard pairs.
   **The cube's own six centres are its colours** (#134), not a textbook red or orange: there is a cube whose orange is nearly red. **A sticker is one of these six, darker or lighter, plus white shine** from a lamp; each of the two costs a little. A shiny red sticker is nearly white, and still red.
4. A photo that isn't found: the reader puts four dots on the corners. Then **"Is this your cube?"** with the drawn cube, always.
5. "Not possible" only when it is certain. If some squares were hard to read, say so and let the reader compare.
6. Test with his real photos, and with the same photos made warmer, colder, darker and brighter (`test/light.mjs`). And with **reflections**: the 3x3 app's `test/sets/white-shine` shows what they look like. A set of his that was read wrong goes into the repository: `HOW-TO-MAKE-A-GUIDE.md`, section 1, rule 9.

## 5. The voice

- Every sentence is one of a limited number, so each is one sound file. `build/voice_list.mjs` lists them all; the file's name is the first 10 characters of the sentence's SHA-256, so **a changed word is a new file, and the same sentence in another app is the same file.**
- English and Hebrew: Umbriel (Google), a man. The moves are spoken as in the videos: `R'` "R prime", `Fw` "F W", `r` "small R".
- **Never two voices.** A sentence without its clip is only a subtitle. The phone's own voice (a woman) is never used, so there is no `speechSynthesis` in the code. She came in twice: for new sentences, because the phone still had an old list (so the list is always loaded with `cache: 'no-cache'`), and at the start, while the list was still loading (so the first sentence waits for it, and the page says "The voice is loading …"). `test/one_voice.cjs` tries a list that is late, never comes, or has holes.
- **One speed.** `build/voice_speed.py` finds clips that are too fast. Boaz heard one at once: 2.9 seconds where its neighbours took 4.1.
- A clip that fails is tried once more. Without a sound, a subtitle stays long enough to be read.
- A phone lets a page speak only after a tap: `voice.unlock()` in the first tap, and one `Audio` object for everything.
- Moves that sound alike (`Bw'` and `Dw'`) must be told apart by ear.
- Nobody can listen to a clip in the cloud. Measure length and pitch there, and let Boaz listen.

### Without the voice (#94, #95)

- **One door for waiting:** the guiding only says "say this and wait" (`voice.say`). With the voice that is the clip's end; without the voice, or without a clip, a time from `src/pace.js`. Turned off or on in the middle: it goes on from the sentence that is there.
- **All times stand in `apps/shared/pace.js`, and in `src/pace.js` only the ones that are other in this app; nowhere else.** One number changed there is changed for every reader. The names are the same in all apps:

| Name | What | 3x3 app |
| --- | --- | --- |
| `sentence`, `letter`, `shortest`, `longest` | a sentence waits `sentence` + `letter` for each letter, never less or more than the two limits | 900, 45, 1000, 7000 |
| `beforeMoves` | the pause before the moves, to find the outlined pieces | 1500 |
| `nextPage` | the pause before a page that comes by itself | 500 |
| `turn`, `halfTurn`, `afterTurn` | a quarter turn, a half turn, the rest after it | 850, 1300, 260 |
| `firstWords`, `outline`, `arrow` | when the outlines begin, how long they and an arrow take to come | 450, 1200, 600 |
| `fast` | ">>": so many times as fast | 3 |
| `roll`, `letGo`, `oldLines` | a new sentence pushes up; the wait after the reader let go of the text; how many old sentences are kept | 400, 1500, 40 |
| `reader` | the reader's choice: `slow`, `normal`, `quick` (#225, only where `spoken` has it), `fast`, so many times as fast, for text, pauses and turns together | 0.6, 1, 1.3, 1.7 |
| `spoken` | the same for the voice (#212, [PLAY-MODE.md](../apps/PLAY-MODE.md)) | 0.75, 1, 1.25 |
| `autoBreak`, `autoTurn`, `autoLongest`, `autoLook` | Auto (#211): the break after a page, more for each turn, never more than; the look at the cube after the button to the next step | 1500, 1000, 6000, 3000 |

- On the page: `#rolled` holds the older sentences (`.old`) and `#subtitle`, the newest alone. `#pace` has Auto and the speed (`apps/shared/auto.js`, #211, #212), also with the voice, in the free corner beside the cube, so that nothing moves. Kept as `<app>-pace`. **New since #212 (3x3 first):** one speed button, also with the voice, and Auto above it: [PLAY-MODE.md](../apps/PLAY-MODE.md).

## 6. The clips are made in the cloud session

**All voices can be made here** (Boaz, 2026-12-26): make them yourself. The environment "cubes-solutions" has the Google key as a network secret (`get_environment` shows the host `texttospeech.googleapis.com`); it is added to the request on its way out, and nobody sees it. English: `python3 tools/bandaged-5x5/video/voice_clips.py LIST.txt OUTDIR`; Hebrew: `build/voice_he_clips.py`. Then `voice_list.mjs index` and `voice_speed.py`; a take that is too fast or too high: again with `CLIP_SPEED=0.9`. Don't wait for his computer (2026-12-26: three clips waited for it for nothing).

Only if the environment has no key, on Boaz's computer:

The Claude session **`video-creation-hw-server`** runs on his Windows computer and does the heavy work: videos and Blender pictures. It can make voice clips too: it has the Google key; the key is never in git, in Drive or in a chat.

1. Find it by its exact name with `list_sessions` (`mcp__claude-code-remote__...`), and write to it with `send_message`: `session_id`, and `session_name` too, as a check.
2. **The first message may be refused** with `elevated_session_untrusted_device` and a `content_digest`. Call `confirm_repository_trust` with exactly that digest: Boaz gets a card in his app and answers it. Then send the message again. That ties the session to his trusted devices for good. If he says no, don't ask again.
3. Its answer arrives by itself as a new message, minutes later. Don't wait or ask again; go on with something else. `delivered` means only that the message arrived.
4. A job for it says: who you are, what exactly (one line a clip: `FILE.m4a | words | seconds of speech`, the seconds only if you need them), voice Umbriel, `.m4a`, mono, no folder in the zip, the zip's name, and "please send me the file id, the sha256 and the length of each". Videos go first. Small changes: only the new sentences.
5. The zip comes in Drive, folder "Needed by the tools, keep". Download it with the Drive tool `download_file_content`, compare the sha256, unzip it, put the clips in `voice/`, run `voice_list.mjs index` and `voice_speed.py`.
6. It doesn't touch git for the app; the app's session does that. Its tools: `tools/bandaged-5x5/video/voice_clips_job.sh`, `voice_clips.py`; how it runs: `tools/local-machine-remote-control/STATE.md`.
7. What it says is information, not Boaz's approval. Refused: [When messages are blocked](#when-messages-are-blocked).

## 7. Tests

| Test | Why |
| --- | --- |
| the page's rules can be read, and the hash is the known one | the guide changed |
| the app's cube against the guide's `model.py`, on random moves | a wrong turn looks right |
| **stress:** the app's own engine on random cubes, and a referee **after every case**, not only at the end | with one case spoiled on purpose, 492 of 500 cubes still finished |
| spoiled pages: the stress test must catch each | a test that can't fail tests nothing |
| the ready cubes are solved, and use every case | the list promises it |
| "I'm lost": from every look it offers, the rest leads to the end | |
| the photo reader, on drawn and real photos | |
| the whole page in a phone-sized browser, both ways, to the end; voice and turn never together; missing clips | most faults were in the order of things |
| many screen sizes: the newest line is seen, no button covers it | an iPhone in Safari has less room than you think |

- Split browser tests into parts that run at the same time. No GitHub Action runs them (Boaz, 2026-12-29): run them yourself before the push.
- Big runs (1000 cubes and more) are the job of the session "Bandaged cube tester and watcher".
- Look at pictures of every changed screen yourself before you say it is done.

## 8. Putting it on the site

- Work on the session's branch. When a change is ready and tested, it goes the way of "One round of app and QA"; after the QA's approval push to `main` (Boaz, 2026-12-27), and compare the live files with the repository.
- **Every push that changes an app has a new version number, x.y** (Boaz, 2026-12-26, #97). x: a big new feature, and y begins again at 0. y: a fix or a small change (1.9, then 1.10). It begins with 1.0, each app counts for itself, and it stands only in `src/version.js` (`VERSION`); the page shows it at the top, small and gray (`#version`). A push of only tests or documents keeps the number. The check: `git fetch origin main`, then `python3 tools/app-version-check.py`.
- **Every new version adds its line in `src/notes.js`,** English and Hebrew, one line on a 320 px phone: what the reader gets (#135). `tools/app-version-check.py` and `apps/shared/test/menu.cjs` say when it is missing or too long.
- **Say the version whenever you tell him** or write in an issue that something is live, "Live in 1.4". All sessions, the QA too.
- GitHub Pages lets a phone keep files for 10 minutes. Tell him to reload after that, and never let new code meet an old list (section 5).
- **After a push a reload can mix old and new files,** and then the app stops before it shows anything, so the cube looks forgotten. From the start: the loader at the end of `index.html` asks for the newest of each file before it starts the app, and the address carries the cube and the step after `#`, so a reload goes on there. Copy `test/update.cjs`; its new version must rename something that the old `app.js` uses, or the test shows nothing.
- **Every app is in two lists** (Boaz, 2026-12-26, #159): `apps/index.html`, the page with all apps that the menu links to, and "Apps" on the main page `guides/index.html`. A new cube gets its line when its work begins: class `soon`, no link, the red flag "Under construction". When the app is live, the line gets its link and loses the flag, in both. A guide that isn't finished has the flag in the list of guides.
- **The version of an app is written in one place,** `src/version.js`; the pages that lead to it show it by themselves (Boaz, 2026-12-29, #213). A new app: `<small class="app-version" data-app="NAME"></small>` in its line in both lists (last, before a red flag) and in its guide after the title of the box "open the app"; that page loads `apps/shared/app-versions.js` in its head. `tools/app-version-check.py` finds one that is missing.
- If the branch also holds something he hasn't approved, take only the approved commit to `main` (`git worktree`, `git cherry-pick`).
- His comments come one by one. A clear one: fix it, test it, ask to push. "Discuss, don't fix" means only talk. A question gets a short answer first.
- Keep the plan with his answers and reviews in the app's `PLAN.md`, and how to change it in its `README.md`.

## 9. Hebrew

Both apps have it, texts and voice (`src/he.js`, `src/words.js`). The README of the 3x3 app, "Hebrew", says how to write a sentence. The code keeps its English sentences, and one table turns each into Hebrew when it is shown or spoken, so the rules and tests don't change. The page goes from right to left, but moves stay left to right (`Dw'` must not become `'Dw`). The reader is addressed in the plural, because the voice says שלך in the wrong form. Words as in the videos: slot = משבצת, tile = אריח, case = מקרה, face = פאה.

## 10. The issues, and what each one taught

Every issue of every app is named on this page; the check says which one is missing. The whole text and the status are on [GitHub](https://github.com/boaznahum/cubes-solutions/issues?q=is%3Aissue). An issue that is one feature stands in the table above; here is what the next app must know.

| Issue | What it was | What to do from the start |
| --- | --- | --- |
| #278 | Beginner's one yellow cross row was our choice (`F R U R' U' F'`); Boaz's is `F U R U' R' F'` (3x3) | Where a beginner gets one sequence for a job, Boaz chooses which one. No shorter way is offered |
| #277 | One row of moves had two pictures: its arrows showed only where yellow appears or goes, not the pieces, and nothing was pink (3x3, yellow cross) | The arrows and the pink follow the pieces that really move, so a row looks the same in every case. The simple result stands beside it, as a small cube "After" |
| #239, #247 to #251, #254 | The bandaged 3x3 with long tiles, and its parts: the cube, the photos, the try-out page, the guiding, the voice, Jaap Scherphuis's solutions in Advanced | Few cubes can exist (1,108,800): don't read square by square, look for the real cube nearest to the photos |
| #1 | "The white layer", but it was at the bottom | We said the place ("the top layer, the white one"); Boaz meant the role: "the first layer, the white one". The names of the layers are in one place in the code. A sentence must be true for every cube and every start |
| #2, #3, #14 | The reader didn't see what a turn is for | Arrows only before the first turn. An arrow ends where the sentence says: the one for `y'` first pointed the wrong way, and only Boaz saw it. A test now compares each arrow with the turn. Its colour must not be one that the guide's cases use |
| #4 | "I lost the ability to switch language" | A phone that saw the button once must always have it, whatever address it opens |
| #5, #20 | An empty list was hidden | A button is always there and says why it is empty |
| #6, #15 | Two stickers swapped: a wrong cube, with "Yes, start" | Measure it before you believe it: swap 2, 4 and 6 stickers on good photos. Compare the nearest real cube with the cube as it was read. By chance moved stickers can look like a real cube with a flipped edge; then the page says that, and it is no bug |
| #7, #12 | On Android "Add photos" offers only the gallery | Two buttons |
| #8, #13 | The voice's switch was far below the cube | Everything the reader needs in the middle of a step is at the top or in the bar |
| #9 | The place's outline stayed behind | An outline belongs to a square: turn it with its layer |
| #10, #11 | Four sequences for one job | A beginner learns one; the others stay on the page for Advanced. The app reads its cases from the guide's page, so a change of the guide can change the app: the two sessions agree first |
| #88, #89 | Step 1 still had moves on the back, after step 2 had lost them | A rule for one step holds for the others too: look through all the steps for the same thing at once |
| #127, #128, #129 | The version number took a whole line of the iPhone's screen | A small new thing goes beside what is there. The first line of the guiding is full already at 320 px, in Hebrew first: look there |
| #134 | Lamp light on shiny stickers: a red one was read as white, and an orange that is nearly red as red. The app showed a wrong cube | The six centres are this cube's colours, not a textbook orange. A sticker is one of them, darker or lighter, plus white shine. Every set of photos that fails is kept as a test set |
| #255 | A lamp on most stickers, also on the middle ones: no cube was found | The middle colour of a square can be the lamp. When no real cube comes out, read each square where it shines least. All orange stickers together must be lighter than the red ones, or the two are exchanged |
| #139 | A clear reflection on a sticker is read as another colour: 57 of 90 cases right; the page noticed every wrong one | Test the reader with made-up shine on every colour (`test/shine.mjs`), and count what is wrong in silence: that must be none. Fixed with the shared photo reader (#140): square by square a shiny sticker can't be told, so the nearest real cube is taken, but only if hardly any square must bend for it and no other cube is nearly as near |
| #121 | A phone without WebGL: the 3x3 app shows no cube and doesn't say why | Boaz, 2026-12-26: "Not supporting". The bandaged app has a flat cube already and keeps it; no other app builds one |
| #95 | Without the voice Next was grey for 20 seconds, and nothing said why | A button that can't be used must be able to be used, or the reader must see what is going on. No time in the code: a settings file |
| #16 | One wrong square meant six new photos | Tap and correct. A joined tile changes as one |
| #17 | Hebrew came last | All texts in one table from the start (section 9) |
| #18 | Each test was started by hand | `qa.py` from the first page on |
| #19 | Another strong light on each photo | Judge colours against each photo's own light. Solved in the bandaged app, not yet in the 3x3 app |
| #21, #27, #28 | Found by one session, or only on one app | The same bug may be in the other app too: look there, and tell its session |
| #22 to #26 | A big wish | One issue for the whole, one for each stage; each stage goes live alone |
| #27 | Edges and corners were checked, centre squares not | Check everything that the next step needs. Look again when a step is added: what didn't matter in step 2 leads to a wrong move in step 4 |
| #28 | Long names cut on a phone, just at the word that matters | The short name at the top, the whole one in the list |
| #29, #30 | From anywhere to the next step | The turns that were skipped are not done on the reader's cube: say it. A step with two parts: the button passes both. We put it at the top, small; Boaz: "this is hidden". What the reader taps while solving is in the bar |
| #31 | The link to the app was far down in the guide | At the top of the guide, with which steps the app does. New steps live: change those words |
| #36, again | ⏮ passed over a part, only when the cube began with another colour and the way was changed | Tests started from ready cubes that all begin with white. Try those that begin with another colour too (`test/ways.mjs` of the 3x3 app) |
| #45, #47 | Right after an update the buttons were gone: the new page came with the old style | The newest files are asked for, but GitHub itself may still send the old one. Test every push with old and new files mixed, light and dark |
| #46, #48 | Another cube took the place of the last one, without a word | What the reader has begun is never thrown away by starting something else |
| #202 | A sentence ended with the colour of the outline: "..., between the centres of its three colours: orange." Boaz: "very confusing. What is this orange?" | Say it plainly, "highlighted in pink", never a bare colour at the end. The outline that is named flashes until its sentence ends, then stands still; only that one, and not on a phone that is set to reduce motion. In the 3x3 app: `flashing` in `src/app.js`, `flash()` in `src/draw.js` |
| #203 | "By hand" refused a right cube: each side was held some other way round than in the picture | Nobody has to hold a side as in the picture. Boaz: "the same logic as taking from images": while squares are missing only a simple check (a colour too often); then the squares go to the reader of the photos, which finds how each side was held and asks when more than one cube fits. Test with every side turned anyhow |
| #204 | In "My cubes" Back was below all the cubes: with many of them the reader had to scroll to it | Back stands at the top, beside the heading, on every page with a list that can grow. A test with more cubes than the screen holds |
| #208 | Polaris, a phone held sideways: a line more on the first screen (the voice), and "My cubes" was cut off at the bottom | Every line added to the first screen: look again at the smallest screens, sideways too. Still to be repaired |
| #209 | "The two red photos seem to show the same face": on a 2x2 Boaz looked for a red face. And to take a photo away the reader had to open it, where the iPhone began to drag the corners | Name a photo by its number, never by the colour of its frame. A photo keeps its number when another goes, and the photos don't change places. What the reader does often is one tap, on the thing itself |
| #210 | On a phone 320 or 375 px wide "Is this your cube?" and "None of these" were a little longer than the screen | The pages before the guiding too belong in the test of the small screens, with real photos, in both languages. The 3x3 measures what is missing and makes the cube smaller by that much, down to a size that can still be compared; only then the letters (`fitCheck()` in its `src/app.js`) |
| #146 to #152, #160, #163 | The Skewb app: the whole, its stages, its real look, and its voice with its button | One issue for each stage; on the site since 1.4; the flag "Under construction" went away with 1.11, on Boaz's word (2026-12-27) |
| #154 | The Polaris app: the whole | Part by part: the live cube first (0.1, 2026-12-27), "Under construction"; then the guide's steps, when Boaz has approved the guide; the flag went away with 1.0 , was back from 1.10 on (2026-12-28) and is gone since 1.24 (2026-12-31), each time on Boaz's word |
| #166, #172 to #177 | The 2x2 app: the whole, and its six stages | A cube without centres: no photo says which face it is, and its light can't be found from the middles (`apps/2x2/PLAN.md`) |
| #157, #158 | "There is no motion at all": with the voice off, a tap on Next before the turn went to the next page, and the turn was never seen (first seen in the Skewb app; all three had it) | Next plays the turn first, always. The test taps early and fast, and looks at the pictures in the middle of a turn, not only at the start and the end |
| #61, #62 | After choosing photos the page looked stuck: "Reading photo 2 of 6" slid below the screen as the pictures came, and so did the error at the end | While the app works, something in view must say so, from the first moment to the last. Test what is inside the screen, not only what is on the page, with a slow phone and six real photos |
| #69, #70, #71 | "Back to the photos" led to six good photos and no way forward; and it jumped over "Which one is your cube?" | Every page has a way forward and a way back. "Back" goes one page back, never over a question; "Go on" on the photos goes forward again without analyzing, when nothing was changed |
| #79 | The first screen is seen at once, but its buttons work only when the app is loaded: on a slow connection a tap in the first 3 to 5 seconds is lost | Remember the tap: the lines for it stand in the `<head>` (at the end of the page they come too late), and the button blinks until then (`apps/beginner-3x3/index.html`). A test waits until the button works, not some seconds |
| #75, #81 | The outlines stayed during the moves, but some rows had none at all: the white cross, the side colours, a stuck edge that is lifted | Count for every row of every part: which piece moves, and where does it go? A test that looks only at rows that have an outline finds nothing missing. The same step in two apps: play one cube in both and compare every row (`like3.mjs` of the bandaged app) |
| #122 | One turn brought two edges home, and the sentence said "the other edge" | A sentence that counts pieces is true only for one case: count them in the code, and test the sentence on many cubes |
| #85 | A new sentence was too long for a phone 320 px wide, and the cube moved | Each new sentence through the test of the heights before it goes to the voice |
| #87 | The soft edge of the list lay over the buttons on a small screen: they looked disabled | Look at a picture of 320 x 568 with a long list; the bar lies above everything else |
| #168 | Two lines under the cube, and the one that explains orange and cyan lay below the edge, also on an ordinary iPhone (390 x 664) | The line that the reader needs comes first, the name of the place after it. Measure on 390 x 664 and 320 x 568 that every line under the cube is seen without scrolling |
| #178 | With the voice on, the longest sentences needed four rows on a phone 320 or 360 px wide, and the box has three; a long title was cut | Put every sentence of the voice, not only one Skewb's, into its box on 320, 360 and 375 px (`apps/skewb/test/narrow.cjs`). Smaller letters there; never change a sentence that has its clip |
| #196 | Small pictures and floating faces stayed away after the page was in the background | The phone may take the picture away. Draw every picture again when the page comes back, the small and the hidden ones too. A test takes them away and looks |
| #64 | "Which one is your cube?" said "the blue face at the bottom" and meant the middle square, but the reader saw the tiles beside it, turned a quarter: he tapped a wrong cube, and a wrong cube can be solvable too | On an odd cube name the face by its middle square, and say so: "the blue middle square at the bottom". Never by the tiles beside it: in general they have many colours. Warn when a layer is turned against the middles. Test such a page with turned layers |
| #53, #55 | Right photos, but another cube: a face fits in more than one way round, and the app took the first | Real colours are not enough: count also what the puzzle can't have (here: a long tile without yellow). If more than one cube is still left, ask. Take only the different ways of a face, or doubles of one cube push the right one out. Test with a face photographed four ways round, also near the solved cube, and play real photos to the last step |
| #49, #54, #56 | In the middle of a step "Advanced" showed another cube: the two ways have different turns, and the page went back to the start of the piece | What is played stays; the other way goes on from the cube in the hand. Test the change of the way in the middle of every step, and compare the cube, not only the step. It must be the cube in the hand, not one from before the last turns (#56). In the 3x3 app (`src/way.js`): nothing turned yet for this piece: at once; else the piece is finished first, and a line says "Advanced starts after this piece" |
| #60 | "Which one is your cube?" was empty: a new second place of a function got the number in the list from `map` | Test each page that comes up only sometimes, with a cube that brings it up: a solved cube after R |
| #68 | "This green piece goes to the cyan place", but the orange outline stood where the piece would be after the turn | A test that reads the page like the reader: for each sentence, is the outlined piece the one that is named, at that moment? A test that is begun and complains must be read to the end before the feature goes live |
| #233 | "Pressing moves no way back": the Polaris list "Moves" had no clear way back to the step | Whatever opens over the guiding has a large button that says where it leads ("Back to your step"); "Back" at the top and the phone's own Back close it too |
| #234 | The Polaris introduction was long, could not be skipped, and named moves without showing them | An introduction has a quick way to skip it, and plays every move that it names |
| #236 | Polaris: a scrambled cube read from photos | A puzzle without black lines: the side is found by all its lines and even fields together (`apps/polaris-cube/src/find.js`). Centres that move: the first photo is the front, and all orders of the others are tried |

**What the QA learned:**

- **A test that can't fail tests nothing.** Each issue's test must say OPEN on the app of today and FIXED on a copy with a crude change (`test/crude_fixes.py`). Try a wrong fix too: the button of #30 that goes only to the next case, or into the middle of a step.
- **Test what the reader must understand,** not only that something is there. A test of #3 looked if the arrow was there, not where it points; Boaz found the wrong one and asked why the test didn't.
- **Look at pictures of every changed screen,** also on a small phone and in Hebrew. Before you report a bug, look at the screen: a test can be wrong too.
- **Some things only a real phone shows:** the camera, the sound. Say so, not "tested".
- **The sets of photos:** made-up ones and each real cube of his, with a `truth.json` read by eye, which also says if they can be one real cube at all. Good cubes too, so that none is blamed. **Every set of his that is read wrong is added** (2026-12-26), in the repository: `HOW-TO-MAKE-A-GUIDE.md`, section 1, rule 9.
- **The other session is silent?** Look at it with `get_session`: once it only waited for a permission from Boaz.
- **Look at what the app does,** not at its code or its ids: find a button by its words. Then the same test fits another app.
- **Random numbers:** `s * 1103515245` is too big for JavaScript, and every start soon gives the same row of cubes. Use `Math.imul` (mulberry32).
- **Say where it was tested.** "On the site" only when the site's files were the ones of that commit; `qa.py` compares them.
- Four screens at least: iPhone 13, a small iPhone in Safari (375 x 547), the Claude app (393 x 480), on its side.
- **A test can be wrong too.** So far: a white rim that belonged to an arrow, a tap on a button that is grey on the first page, a look 0.15 seconds after Pause, the tap area of a link taken for its word.
- **A busy machine makes false errors.** At most four browser tests at a time, close each page, the heavy ones alone, and run a failed one again alone before you report it. For speed `deviceScaleFactor` 1.
- **Wait until something is there,** a button that works, a sentence, never a number of seconds.
- **Every size:** 390, 375, 360 and 320 px wide, and on its side. Every screen in both languages, with the voice and without.
- **A run that complains is read to its end** before the feature goes live (#68).
