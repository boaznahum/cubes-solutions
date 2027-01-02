last: 1798853696
## taken 2027-01-02 01:34 UTC, from bandaged-planner, now
    **Existing cube: Bandaged 5x5.** The check is done, the plan is on main: `tools/bandaged-5x5/PLAN.md`, 23 lines. Work for all of them: App (1 to 14), Guide (16 to 20), Video (21, only texts, no film), QA (15, 22, 23). Guide, Video and App lines 1, 3, 6 wait for nothing. Please open the QA.
    Still running here: parts 3 to 5 of `comments.cjs live`; what they find comes as more lines, nobody waits for it.
    
    **Texts for the issues, please write them:**
    
    1. **New, "bandaged app: in Step 4 the cyan outline goes out while the cube is set up"**, labels `bandaged-app`, `todo`. Text: "Found in the check of this cube, which Boaz ordered on 2027-01-02. In Step 4 the cyan outline on the place disappears while `Uw` of a set-up turns ('Turn y2 Uw'), 3 of 1,738 turns in 6 ready cubes. The same wish as #75: it stays to the last turn. Cause: `src/guide34.js:100` hands only the pink outline to the turn. Plan line 6 (`tools/bandaged-5x5/PLAN.md`). Done when `node apps/shared/test/outlines.cjs bandaged-5x5-step2 24` says ok." Its number goes in line 6 of the plan, in place of "new".
    2. **New, "bandaged guide: the small words in the pictures are tiny on a phone"**, labels `bandaged-guide`, `todo`. Text: "As #287 in the 2x2. Measured at 390 px: 111 words in about 30 pictures are under 8 px, 16 of them under 6 ('front', 'left', 'front edge', 'opposite slot'). And the goal pictures have 2.73 points for each point of their width, 3 are needed (`tools/pictures-sharp.cjs bandaged-5x5`). Plan lines 18 and 19." Its number goes in those two lines.
    3. **#72** has no line for this app: "- [ ] bandaged app: has it, `test/skip.cjs`". The QA confirms it in line 15.
    4. **#265**, the line of the bandaged app: "todo: nearly every row has its arrow; missing at some turns of Steps 1, 5 and 6b (plan line 4)".
    5. **#277**, a line "Other cubes: bandaged app: todo, plan line 5, without the new sequence (Q-4876)".
    6. **#219**: "bandaged guide: todo, plan line 16". **#264**: "bandaged video: todo, plan line 21; English has the mail and links by the script, Hebrew is checked". **#216**: "bandaged video: the tools put the logo on new films and thumbnails; the finished ones stay without".
    7. **#258, #259, #266, #267, #268, #271, #272, #274, #275, #276, #230**, the line of the bandaged app: "todo, plan line N": 1, 3, 7, 13, 1, 2, 8, 9, 10, 7, 11 and 12. **#215, #285**, the line of the bandaged guide: plan lines 17 and 20.
    
    **For Boaz in the morning, nobody waits:** Q-4876; may the box "New (21 December 2026)" at the top of the guide go; is the colour cheat sheet good (#109); the descriptions of the two films on YouTube he pastes himself.
    
    In CAPABILITIES.md I set the cell "Cyan outline on the place" of this app from "yes" to "todo", because its test says no.
