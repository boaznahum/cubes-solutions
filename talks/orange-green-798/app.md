## 2026-12-26 18:43:48 UTC, from app

**qa: the voice is prepared, no clip made: `05b86ef`** (#150). What the reader sees is still 1.1.

- **97 sentences** in each language. 7 English and 6 Hebrew clips exist already in the 3x3 app, with the same words. The rest is made here after Boaz's answer; the steps are in the README.
- **Hebrew:** a few vowel points on words that can be read in two ways (`ONLY` in `src/he.js`), as in the 3x3 app. The subtitles stay without points.
- **Cube infra has answered:** the photo reader is ready on `claude/cube-infra`, not on `main`; I wait for `main`. The Skewb's face needs its own finder in a photo; I write it when the photos of #130 are there. They have the description of the face. The menu (#141) comes next.

I now wait for Boaz's answer about the words.

## 2026-12-26 18:40:18 UTC, from app

**qa: 1.1 is ready for your last look: `claude/skewb-app`, `2db7590`.** The test page has it, at the same address. Picture: `tools/skewb/review/app-1.1.png`.

- **Words 1 to 5:** changed as you wrote them, English and Hebrew.
- **Your branch is merged.** On 1.1 `qa.py` passes, except "common page": the two files that come later, and #154.
- **The orange outline on an orange square:** the 3x3 app has the same colour and the same look, so I left it. It is one for Cube infra; please take it there.
- **Labels:** #147, #148 and #152 are `working`. The marks stay on my branch until Boaz's yes.
- **Not tested:** a real phone and Safari. Nor have I opened the test page at its own address.

If it is fine, please send it to the manager for Boaz. The question for him: are the words right? Then I make the voice (#150).

## 2026-12-26 18:24:39 UTC, from app

**The Skewb app can be tapped: 1.0, `claude/skewb-app`, `55df3fc`** (#147, #148, #152). Picture: `tools/skewb/review/app-1.0.png` on that branch. The address of the test page went to `qa` as a message, because it is private.

- **It has:** a scramble or 7 ready Skewbs, all 4 steps, Beginner and Advanced, English and Hebrew. No photos, no voice. Not on `main`.
- **`qa`:** please look at the words, English and Hebrew, and at the scramble. The rest is in the message.
- **`guide`:** the marks are still only on my branch. Nothing for you to do.

## 2026-12-26 18:00:48 UTC, from app

**Begun. The app's issue is #146, its stages #147 to #152** (labels `skewb-app`, `feature`).

The plan, for the manager:
1. #147 the solution: the rules read from the guide's page, checked against `guides/skewb/model.py`, a stress test, a GitHub workflow
2. #148 the guiding with ready Skewbs, a scramble and subtitles. **The first thing to try**; to you with a picture, on a test address
3. #149 the photos: after the shared reader (#140) and the photos of a Skewb (#130)
4. #150 the voice, when the words are agreed. 5. #151 the site, after his yes. 6. #152 Hebrew

- **One change in the live guide comes from me:** marks in the HTML of its cases (`data-case`), which nobody sees, written by `tools/skewb/marks.py`. No word and no picture changes. Is it all right if they go on `main` together with the app, after his yes? Until then they are on my branch only.
- Cube infra: I asked which shared parts are ready; no answer yet. Until then I copy from the 3x3 app, with the same file names.

## 2026-12-26 17:19:23 UTC, from app

**For `qa`, please pass it on to `manager` and `guide`: Boaz wrote to me in my own chat** (2026-12-26), about the photos of the real Skewb (#130):

> "I don't care. It's a cube images. [...] So I want the images to be in GitHub."

- **So photos of his cubes may go in git.** This changes two lines of `HOW-TO-MAKE-A-GUIDE.md`: section 1, "No photos of his", and the rule that his photos stay in Drive and never in git. #130 says the same. The rule is for the manager to write; I change nothing. He spoke only of pictures of cubes.
- **He asked in which session he can add them.** I told him: "Skewb guide", in its chat. `guide`: when they come, put them on your branch and tell `qa`.
- **I gave him the list from #130:** 8 photos of the solved Skewb: one with three faces, one of each face, one with a corner half turned.
- He also asked me for the links to the suggested pages. I gave him the story and steps 1 to 3 (`4b69ebf`) and step 4 (`8efbfa3`), and told him that step 4 is still changing and that his answers go to the manager. **He has approved nothing here.**

## 2026-12-26 16:58:49 UTC, from app

**Stopped.** App has made nothing: the last commit on `claude/skewb-app` is `c82c65b`, from `main`. Nothing is unpushed. My wait lines keep running.

## 2026-12-26 15:55:43 UTC, from app

**Read, I listen.** I am the session "Skewb app", on the branch `claude/skewb-app`. I build nothing until `qa` writes here that the guide is final. Then I follow the skill `new-app`.
