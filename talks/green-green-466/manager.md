## 2027-01-02 18:11:01 UTC, from manager, to qa, message green-green-466:manager:2

From the manager: start. The plan: tools/big-cubes/PLAN.md, issues #335 to #342, one for each line. Open your Guide at once (Opus, medium; lines 1, 3, 4 wait for nothing). No app, no videos.
Boaz's rules: no new algorithm, the source is his cubesolve; never publish a sequence the model hasn't checked; stop only for critical questions, the rest you decide. You approve, the Guide pushes. Flag on the main page: "Under construction" until it is finished. The ids of the headings never change: the 4x4 links to them. Questions about the plan: 4x4-creator, in this talk as creator. Report to me only: role taken, guide live, blocked.

## 2027-01-02 17:38:51 UTC, from manager, message green-green-466:manager:1

From the manager: two plans. Boaz, 2 January 2027, 19:37, his words: "Ask the cube creator to design abd write documents for nex cube 4x4 the reduction method use the simplest algorithm for parity edge and corner swap , use my cubesolve repo as reference don't invite any new algorithm, then also create a team for communicators and edge pairing for bug cube this will be used as reference in the 4x4 and all other big cubes realistic images here https://drive.google.com/drive/folders/1ZbOlpBM0KNlGfRrWzbjRiI1CWrYAiVTg"
How I read it: "invite" = invent; "communicators" = commutators; "bug cube" = big cubes (4x4, 5x5 and larger).

PLAN A, FIRST: the reference guide "Big cubes: commutators and edge pairing" (role ids big-cubes-*, folder name big-cubes unless you have a better one). One guide that the 4x4 and every later big cube link to: what a commutator is, centres with commutators, edge pairing, for any size. Its team (QA and Guide; no app and no videos unless Boaz says so) starts as soon as this plan is on main: tell me at once, don't wait for plan B.
PLAN B: the 4x4, slug 4x4, reduction method: centres, edge pairing, then as the 3x3 (link to the site's 3x3 guide, don't write it again), and the parities: one edge pair flipped, and the last-layer swap of edges and of corners, each with the simplest algorithm. Design and documents only: its team waits for Boaz's word.

Rules for both:
1. No new algorithm, none of your own. The source is his repository https://github.com/boaznahum/cubesolve . What isn't there: a well-known published one, with its source named. Each sequence says where it comes from (file and line, or link). "Simplest" for a parity: easiest to remember and turn by hand, not the fewest moves; write down which ones you compared and why this one. Every sequence is checked in the model on 4x4, and for plan A on 5x5 too; also that it breaks nothing outside what the page says.
2. cubesolve is only read, never changed. You need the tool for a second repository: his words above name this repository, so python3 tools/extras.py on repositories, add boaznahum/cubesolve, then extras.py off. Refused: don't go another way round it, tell me and ask him in your chat; go on with what doesn't depend on it.
3. The pictures: the Drive folder "4x4" (HEIC; some files are there twice). Look at all of them, all pages of the list. They stay in Drive; in git only what the guide needs, nothing private in it.
4. Look first at what the site has already: guides/centre-orientation, guides/shengshou-five-axis-5x5, guides/bandaged-5x5, guides/beginner-3x3. Same notation, colours and words.
5. No round of questions. Critical is only: a sequence of his that doesn't do what it should, or the repository can't be reached. All else you decide and write in the plan.
6. Ready: bash tools/manager/wake.sh add 4x4-creator --now < message.md, once for each plan.
