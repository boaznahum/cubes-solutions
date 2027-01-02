"""When each alg on the page is used: its conditions (ALG-RULES.md, rule 2).

One entry per case id of algs.json. The design session that owns the step owns its entries
(step 2: the step 2 session; 1, 3, 4, 5: the other session). The watcher owns the format.
algs.py puts each entry into algs.json and into the case's secret id: change a condition and
the id changes, like a change of moves.

Format (hold, turns, setup and when are required; check is required for the test to call a
step's results "the guide", see below):
  hold    "yellow up" or "white up" (white up = the cube turned over, as in 5b-5d)
  turns   whole-cube turns the reader may make first, and undo after: [] or ["y"] (any y, y', y2)
  setup   turns the reader may make after the hold and before the moves, not undone: a list of
          families, each meaning any one of its quarter, inverse or half turns, made in that
          order, e.g. ["Dw"], ["Uw"], ["U"], ["Dw", "D"]. [] = none.
  when    the page's words: what the cube must look like (the tile or piece, where it is, which
          places must be empty or full), as on the page's text and picture.
  check   the same as data the test applies: a list of tests, all of which must hold on the cube
          as the reader holds it after the hold (y) and the set-up turns. A cell is face, row,
          column as model.facelet() reads it (rows 1-5 from the top, columns 1-5 from the left,
          each face seen from outside; U with F at the bottom, D with F at the top), e.g. F52.
            "F52 = U"         the sticker at F52 has the colour of the U centre
            "U42 != U"        ... does not have it
            "tile F52 F42"    one long tile covers these two cells
            "empty F R"       the tile place on face F, right of centre, holds no tile
            "full B L"        ... holds a tile (any)
            "home F11"        every sticker of the piece at F11 shows the colour of its face's centre
            "place U55"       the piece at U55 has the colours of the centres of the faces it touches, in any twist
            "not <test>"      the test does not hold, e.g. "not home R21"
          check is a list of tests (all must hold), or a list of such lists (any one of them is
          enough), for a page that says "or": [["F12 = L"], ["L12 = F"]].
          A case without check is used wherever it helps, and the test names it: the results
          for its step are then "model", not "the guide".

First draft by the watcher session (2026-12-21) from the page's text, for the owners to check.
"""

YU, WU = "yellow up", "white up"


def c(hold, turns, setup, when, check=None):
    d = {"hold": hold, "turns": turns, "setup": setup, "when": when}
    if check:
        d["check"] = check
    return d


CONDITIONS = {
    # step 2 on the page: the cases (model.STEP2_LIST), from the picture: the free slot (cyan), the tile (orange),
    # the purple slot or the opposite one (free or occupied), and "not tile" for each red outline. R = the picture named
    # "Moves", L = "Mirror". Written by tools/bandaged-5x5/step2_to_guide.py conditions.
    "s2-standing-R": c(YU, ["y"], ["Dw"], "Case 2: standing, the opposite is free or occupied. The tile stands in the bottom two rows of the front, on the other side of the centre from the cyan slot. A tile in the opposite slot stays up.",
        ["empty F R", "tile F52 F42", "not tile D41 D42", "not tile D21 D22", "not tile B45 B44", "not tile D45 D44", "not tile D25 D24", "not tile B41 B42", "not tile F45 F44", "not tile U25 U24", "not tile U45 U44"]),
    "s2-standing-L": c(YU, ["y"], ["Dw"], "Case 2, mirror: standing, the opposite is free or occupied. The tile stands in the bottom two rows of the front, on the other side of the centre from the cyan slot. A tile in the opposite slot stays up.",
        ["empty F L", "tile F54 F44", "not tile D41 D42", "not tile D21 D22", "not tile B45 B44", "not tile F41 F42", "not tile U21 U22", "not tile U41 U42", "not tile D45 D44", "not tile D25 D24", "not tile B41 B42"]),
    "s2-p1-standing-R": c(YU, ["y"], ["Dw"], "Case 1: standing, both are free. The tile stands in the bottom two rows of the front, on the other side of the centre from the cyan slot.",
        ["empty F R", "tile F52 F42", "empty B L", "not tile D41 D42", "not tile D21 D22", "not tile B45 B44", "not tile U25 U24", "not tile U45 U44"]),
    "s2-p1-standing-L": c(YU, ["y"], ["Dw"], "Case 1, mirror: standing, both are free. The tile stands in the bottom two rows of the front, on the other side of the centre from the cyan slot.",
        ["empty F L", "tile F54 F44", "empty B R", "not tile U21 U22", "not tile U41 U42", "not tile D45 D44", "not tile D25 D24", "not tile B41 B42"]),
    "s2-flat-R": c(YU, ["y"], ["Dw"], "Case 4: flat on white, the opposite is free or occupied. The tile lies flat on white. Its end shows in the bottom row of the front, right under the cyan slot. A tile in the opposite slot stays up.",
        ["empty F R", "tile D14 D24", "not tile L52 L42", "not tile B54 B44", "not tile B52 B42", "not tile R54 R44", "not tile F45 F44", "not tile U45 U44"]),
    "s2-flat-L": c(YU, ["y"], ["Dw"], "Case 4, mirror: flat on white, the opposite is free or occupied. The tile lies flat on white. Its end shows in the bottom row of the front, right under the cyan slot. A tile in the opposite slot stays up.",
        ["empty F L", "tile D12 D22", "not tile L52 L42", "not tile F41 F42", "not tile U41 U42", "not tile B54 B44", "not tile B52 B42", "not tile R54 R44"]),
    "s2-p1-flat-R": c(YU, ["y"], ["Dw"], "Case 3: flat on white, both are free. The tile lies flat on white. Its end shows in the bottom row of the front, right under the cyan slot.",
        ["empty F R", "tile D14 D24", "empty B L", "not tile D45 D44", "not tile B41 B42", "not tile F45 F44", "not tile U25 U24", "not tile U45 U44"]),
    "s2-p1-flat-L": c(YU, ["y"], ["Dw"], "Case 3, mirror: flat on white, both are free. The tile lies flat on white. Its end shows in the bottom row of the front, right under the cyan slot.",
        ["empty F L", "tile D12 D22", "empty B R", "not tile D41 D42", "not tile B45 B44", "not tile F41 F42", "not tile U21 U22", "not tile U41 U42"]),
    "s2-flat-other-R": c(YU, ["y"], ["Dw"], "Case 5: flat on white, another back slot is free. The tile lies flat on white. Its end shows in the bottom row of the front, right under the cyan slot. The purple slot is not the opposite one: it is the other slot on the back.",
        ["empty F R", "tile D14 D24", "empty B R", "not tile D41 D42", "not tile B45 B44", "not tile U21 U22", "not tile F45 F44", "not tile U45 U44"]),
    "s2-flat-other-L": c(YU, ["y"], ["Dw"], "Case 5, mirror: flat on white, another back slot is free. The tile lies flat on white. Its end shows in the bottom row of the front, right under the cyan slot. The purple slot is not the opposite one: it is the other slot on the back.",
        ["empty F L", "tile D12 D22", "empty B L", "not tile F41 F42", "not tile U41 U42", "not tile D45 D44", "not tile B41 B42", "not tile U25 U24"]),
    "s2-unblock-lying-R": c(YU, ["y"], ["Dw"], "Case 6: lying across, the opposite is free or occupied. The tile lies across the front, in the second row from the bottom, at one edge. The cyan slot is round the corner of the other edge.",
        ["empty L R", "tile F45 F44", "not tile L45 L44", "not tile D12 D22", "not tile U52 U42", "not tile B52 B42", "not tile R54 R44", "not tile R52 R42"]),
    "s2-unblock-lying-L": c(YU, ["y"], ["Dw"], "Case 6, mirror: lying across, the opposite is free or occupied. The tile lies across the front, in the second row from the bottom, at one edge. The cyan slot is round the corner of the other edge.",
        ["empty R L", "tile F41 F42", "not tile L52 L42", "not tile L54 L44", "not tile B54 B44", "not tile D14 D24", "not tile U54 U44", "not tile R41 R42"]),
    "s2-unblock-wide-R": c(YU, ["y"], ["Dw"], "Case 7: lying across, the back slot is free. The tile lies across the front, in the second row from the bottom, at one edge. The cyan slot is round the corner of the other edge. The purple slot is on the back.",
        ["empty L R", "tile F45 F44", "empty B L", "not tile U52 U42", "not tile D45 D44", "not tile R52 R42", "not tile B41 B42", "not tile U25 U24"]),
    "s2-unblock-wide-L": c(YU, ["y"], ["Dw"], "Case 7, mirror: lying across, the back slot is free. The tile lies across the front, in the second row from the bottom, at one edge. The cyan slot is round the corner of the other edge. The purple slot is on the back.",
        ["empty R L", "tile F41 F42", "empty B R", "not tile D41 D42", "not tile L54 L44", "not tile B45 B44", "not tile U21 U22", "not tile U54 U44"]),
    "s2-yellow-over-R": c(YU, ["y"], ["Dw"], "Case 8: flat on yellow, the opposite is free. The tile lies flat on yellow, its end at the front. It goes over to the opposite slot, on the back.",
        ["tile U54 U44", "empty B L", "not tile D45 D44", "not tile D25 D24", "not tile B41 B42", "not tile F45 F44", "not tile U25 U24"]),
    "s2-yellow-over-L": c(YU, ["y"], ["Dw"], "Case 8, mirror: flat on yellow, the opposite is free. The tile lies flat on yellow, its end at the front. It goes over to the opposite slot, on the back.",
        ["tile U52 U42", "empty B R", "not tile D41 D42", "not tile D21 D22", "not tile B45 B44", "not tile F41 F42", "not tile U21 U22"]),
    "s2-turn-standing-R": c(YU, ["y"], ["Dw"], "Case 9: standing. The tile stands in the bottom two rows of the front. Changes: the orange tile turns and lies flat on white. Some other tiles that are not in place yet move too. Stays: every tile that is up. Check: nothing. Next: start again with green. Most often the orange tile goes up, now flat on white. If it can't, look at the other tiles.",
        ["tile F52 F42"]),
    "s2-turn-standing-L": c(YU, ["y"], ["Dw"], "Case 9, mirror: standing. The tile stands in the bottom two rows of the front. Changes: the orange tile turns and lies flat on white. Some other tiles that are not in place yet move too. Stays: every tile that is up. Check: nothing. Next: start again with green. Most often the orange tile goes up, now flat on white. If it can't, look at the other tiles.",
        ["tile F54 F44"]),
    "s2-yellow-swap-R": c(YU, ["y"], ["Dw"], "Case 10: flat on yellow, the opposite is occupied. The tile lies flat on yellow, its end at the front. Changes: the orange tile goes up, to the opposite slot on the back. The purple tile there comes down and lies flat on white. Stays: every other tile that is up. Check: every red outline is empty. Next: the purple tile goes up with case 4. Look for it, flat on white: turn Dw, then try the next side.",
        ["tile U54 U44", "full B L", "not tile D45 D44", "not tile D25 D24", "not tile B41 B42", "not tile F45 F44", "not tile U25 U24"]),
    "s2-yellow-swap-L": c(YU, ["y"], ["Dw"], "Case 10, mirror: flat on yellow, the opposite is occupied. The tile lies flat on yellow, its end at the front. Changes: the orange tile goes up, to the opposite slot on the back. The purple tile there comes down and lies flat on white. Stays: every other tile that is up. Check: every red outline is empty. Next: the purple tile goes up with case 4. Look for it, flat on white: turn Dw, then try the next side.",
        ["tile U52 U42", "full B R", "not tile D41 D42", "not tile D21 D22", "not tile B45 B44", "not tile F41 F42", "not tile U21 U22"]),
    "s2-turn-lying-R": c(YU, ["y"], ["Dw"], "Case 11: lying across. The tile lies across the front, in the second row from the bottom, at one edge. Changes: the orange tile turns and lies flat on white. Some other tiles that are not in place yet move too. Stays: every tile that is up. Check: nothing. Next: the orange tile goes up with case 3, 4 or 5. Look for it, flat on white: turn Dw, then try the next side.",
        ["tile F41 F42"]),
    "s2-turn-lying-L": c(YU, ["y"], ["Dw"], "Case 11, mirror: lying across. The tile lies across the front, in the second row from the bottom, at one edge. Changes: the orange tile turns and lies flat on white. Some other tiles that are not in place yet move too. Stays: every tile that is up. Check: nothing. Next: the orange tile goes up with case 3, 4 or 5. Look for it, flat on white: turn Dw, then try the next side.",
        ["tile F45 F44"]),

    # older step 2 cases, off the page (kept in algs.json)
    # step 2, one tile down (the page's "Phase 2: one tile at a time")
    "s2-lying-R": c(YU, ["y"], ["Dw"], "Phase 2: empty place in front, right of centre; its tile lying across row 4 of the front, right half",
                       ['empty F R', 'tile F44 F45']),
    "s2-lying-L": c(YU, ["y"], ["Dw"], "Phase 2: empty place in front, left of centre; its tile lying across row 4 of the front, left half",
                       ['empty F L', 'tile F41 F42']),
    "s2-two": c(YU, ["y"], ["Dw"], "Two tiles down as in Boaz's photo: empty place in front, left of centre; one tile standing in the front's bottom two rows, right of centre; one flat on white across the left edge",
                       ['empty F L', 'tile F44 F54', 'tile D21 D22']),
    # step 2, phase 1 (an empty place in front and the place behind it empty too)
    "s2-p1-flat-yellow-R": c(YU, ["y"], [], "Phase 1: empty place in front, right of centre, the place behind it empty; a tile flat on yellow in the place's column, its end at the back edge (no Dw)",
                       ['empty F R', 'empty B L', 'tile U14 U24']),
    "s2-p1-flat-yellow-L": c(YU, ["y"], [], "Phase 1: empty place in front, left of centre, the place behind it empty; a tile flat on yellow in the place's column, its end at the back edge (no Dw)",
                       ['empty F L', 'empty B R', 'tile U12 U22']),
    "s2-p1-lying-R": c(YU, ["y"], ["Dw"], "Phase 1: empty place in front, right of centre, the place behind it empty; a tile lying across row 4 of the right face, touching the back edge",
                       ['empty F R', 'empty B L', 'tile R44 R45']),
    "s2-p1-lying-L": c(YU, ["y"], ["Dw"], "Phase 1: empty place in front, left of centre, the place behind it empty; a tile lying across row 4 of the left face, touching the back edge",
                       ['empty F L', 'empty B R', 'tile L41 L42']),
    # step 2, a turn blocked (the page's "When a turn is blocked"): unblock, then a one-tile case
    "s2-unblock-flat-L": c(YU, ["y"], ["Dw"], "Turn blocked: empty place in front, left of centre; a tile flat on white, its end at the front edge under the place (l column). Makes it stand",
                       ['empty F L', 'tile D12 D22']),
    "s2-unblock-flat-R": c(YU, ["y"], ["Dw"], "Turn blocked: empty place in front, right of centre; a tile flat on white, its end at the front edge under the place (r column). Makes it stand",
                       ['empty F R', 'tile D14 D24']),
    "s2-unblock-flip-L": c(YU, ["y"], ["Dw"], "Turn blocked: a tile lying across row 4 of the front at the left edge (it blocks l), the right face's place full. Turns l2 round it",
                       ['tile F41 F42']),
    "s2-unblock-flip-R": c(YU, ["y"], ["Dw"], "Turn blocked: a tile lying across row 4 of the front at the right edge (it blocks r), the left face's place full. Turns r2 round it",
                       ['tile F44 F45']),
    "s2-unblock-turn-L": c(YU, ["y"], ["Dw"], "Turn blocked: Fw2 l' Fw2 turns l' with the front half turned round; the front-right place and the back place behind the left one empty (their tiles would go down)",
                       ['empty F R', 'empty B R']),
    "s2-unblock-turn-R": c(YU, ["y"], ["Dw"], "Turn blocked: Fw2 r Fw2 turns r with the front half turned round; the front-left place and the back place behind the right one empty (their tiles would go down)",
                       ['empty F L', 'empty B L']),
    "s2-unblock-stand-L": c(YU, ["y"], ["Dw"], "Picture 7: empty place in front, left of centre; a tile standing in the front's bottom two rows right under the place (it blocks d; it moves aside). Not when three more tiles lie where the moves take it: flat on yellow from the top of the place, across row 4 of the back on that side, across row 4 of the right face at the back (the moves would only swap the four round)",
                       [['empty F L', 'tile F42 F52', 'not tile U42 U52'], ['empty F L', 'tile F42 F52', 'not tile B44 B45'],
                        ['empty F L', 'tile F42 F52', 'not tile R44 R45']]),   # the lying case (old Picture 7a) left the page 2026-12-22; the "not" rule: the watcher's loop full:2:3771 (2026-12-22)
    "s2-unblock-stand-R": c(YU, ["y"], ["Dw"], "Picture 7: empty place in front, right of centre; a tile standing in the front's bottom two rows right under the place (it blocks d; it moves aside). Not when three more tiles lie where the moves take it: flat on yellow from the top of the place, across row 4 of the back on that side, across row 4 of the left face at the back (the moves would only swap the four round)",
                       [['empty F R', 'tile F44 F54', 'not tile U44 U54'], ['empty F R', 'tile F44 F54', 'not tile B41 B42'],
                        ['empty F R', 'tile F44 F54', 'not tile L41 L42']]),
    "s2-yellow-L": c(YU, ["y"], [], "Phase 2: a tile flat on yellow in the column of the front place left of centre, its end at the back edge; that front place full, the place behind it empty. The tile goes up, the front tile drops flat on white",
                       ['full F L', 'empty B R', 'tile U12 U22', 'not tile B44 B54']),   # no tile standing under the back place: else l cycles 4 tiles round (2026-12-21)
    "s2-yellow-R": c(YU, ["y"], [], "Phase 2: a tile flat on yellow in the column of the front place right of centre, its end at the back edge; that front place full, the place behind it empty. The tile goes up, the front tile drops flat on white",
                       ['full F R', 'empty B L', 'tile U14 U24', 'not tile B42 B52']),
    # the list's gaps (2026-12-21): Pictures 3 and 5 with the place behind full; two tiles flat on yellow
    "s2-full-standing-R": c(YU, ["y"], ["Dw"], "Empty place in front, right of centre, the place behind it full; a tile standing in the front's bottom two rows, left of centre, and none right under the place. It goes up; the tile behind comes down",
                       ['empty F R', 'full B L', 'tile F42 F52', 'not tile F44 F54']),   # none standing right under the place (Picture 7's): else l2 / r2 swapped back and forth (watcher, 3 in 15000)
    "s2-full-standing-L": c(YU, ["y"], ["Dw"], "Empty place in front, left of centre, the place behind it full; a tile standing in the front's bottom two rows, right of centre, and none right under the place. It goes up; the tile behind comes down",
                       ['empty F L', 'full B R', 'tile F44 F54', 'not tile F42 F52']),
    "s2-full-flat-R": c(YU, ["y"], ["Dw"], "Empty place in front, right of centre, the place behind it full; a tile flat on white, its end in the front's bottom row under the place. It goes up; the tile behind comes down",
                       ['empty F R', 'full B L', 'tile D14 D24']),
    "s2-full-flat-L": c(YU, ["y"], ["Dw"], "Empty place in front, left of centre, the place behind it full; a tile flat on white, its end in the front's bottom row under the place. It goes up; the tile behind comes down",
                       ['empty F L', 'full B R', 'tile D12 D22']),
    "s2-two-yellow-L": c(YU, ["y"], [], "Two tiles flat on yellow in the column left of centre, one at each end; the front place left of centre and the place behind it empty. The one at the front edge goes up into the back place; the one at the back edge comes down",
                       ['empty F L', 'empty B R', 'tile U12 U22', 'tile U42 U52']),
    "s2-two-yellow-R": c(YU, ["y"], [], "Two tiles flat on yellow in the column right of centre, one at each end; the front place right of centre and the place behind it empty. The one at the front edge goes up into the back place; the one at the back edge comes down",
                       ['empty F R', 'empty B L', 'tile U14 U24', 'tile U44 U54']),
    # step 4 (page order since 2026-12-21): the beginner guide's steps 3 to 6, two-layer; set-up turns as there (Uw for U, Dw for D)
    "s5-middle-layer-edge-to-the-right": c(WU, ["y"], ["Uw"], "Middle layer: the edge in the top front, its side colour matching the front centre, going right. Or no top edge free of white and a wrong or flipped edge in the front-right slot: lifts it out",
                       [['F13 = F', 'U53 = R'], ['not home F35', 'U53 = U'], ['not home F35', 'F13 = U']]),
    "s5-middle-layer-edge-to-the-left": c(WU, ["y"], ["Uw"], "Middle layer: the edge in the top front, its side colour matching the front centre, going left",
                       ['F13 = F', 'U53 = L']),
    "s5-white-cross-line": c(WU, ["y"], ["Uw"], "Top cross: a line, held left to right",
                       ['U31 = U', 'U35 = U', 'U13 != U', 'U53 != U']),
    "s5-white-cross-dot-or": c(WU, ["y"], ["Uw"], "Top cross: a dot, or an L held at the back left. Beginner: also a line held left to right, it becomes an L",
                       [['U13 = U', 'U31 = U', 'U35 != U', 'U53 != U'], ['U13 != U', 'U31 != U', 'U35 != U', 'U53 != U'], ['U31 = U', 'U35 = U', 'U13 != U', 'U53 != U']]),
    "s5-white-cross-swap-two-edges": c(WU, ["y"], ["Uw"], "Top cross side colours: the cross made, its side colours not all lined up; swaps the front and left edges (with Uw turns, as the beginner guide says)",
                       [['U13 = U', 'U31 = U', 'U35 = U', 'U53 = U', 'F13 != F'], ['U13 = U', 'U31 = U', 'U35 = U', 'U53 = U', 'R13 != R'], ['U13 = U', 'U31 = U', 'U35 = U', 'U53 = U', 'B13 != B'], ['U13 = U', 'U31 = U', 'U35 = U', 'U53 = U', 'L13 != L']]),
    "s5-white-corners-three-round": c(WU, ["y"], ["Uw"], "Top corners to their places: a corner in its place turned (y) to the top front right; the other three go round anticlockwise, seen from above (none in place: do it once from any side)",
                       [['place U55', 'not place U51'], ['not place U55', 'not place U51', 'not place U11', 'not place U15']]),
    "s5-white-corners-three-round-the-other-way": c(WU, ["y"], ["Uw"], "Top corners to their places: a corner in its place turned (y) to the top front right; the other three go round clockwise, seen from above",
                       ['place U55', 'not place U51']),
    "s5-twist-a-white-corner": c(WU, [], ["Uw"], "Turn a top corner: Uw' until a corner whose white doesn't face up is at the top front right; white on its right side: once, in front: twice. No whole-cube turns until the last corner",
                       ['U55 != U']),
    # step 3 (page order since 2026-12-21): swaps (yellow up), turn the cube so the two places are as named
    "s3-two-swaps": c(YU, ["y"], [], "Two swaps at once: a left-of-centre tile goes between the front and the right face (the tile in one belongs in the other), and a right-of-centre tile between the back and the left face",
                       [['F12 = R', 'B14 = L'], ['F12 = R', 'L14 = B'], ['R12 = F', 'B14 = L'], ['R12 = F', 'L14 = B']]),
    "s3-left-front-and-back": c(YU, ["y"], [], "Left of centre: the tiles on the front and the back are swapped (one place in front, turned there with y)",
                       ['F12 = B']),
    "s3-left-front-and-left-face": c(YU, ["y"], [], "Left of centre: the tile in front belongs on the left face, or the left face's tile belongs in front",
                       [['F12 = L'], ['L12 = F']]),
    "s3-right-front-and-back": c(YU, ["y"], [], "Right of centre: the tiles on the front and the back are swapped (one place in front, turned there with y)",
                       ['F14 = B']),
    "s3-right-front-and-right-face": c(YU, ["y"], [], "Right of centre: the tile in front belongs on the right face, or the right face's tile belongs in front",
                       [['F14 = R'], ['R14 = F']]),
    # step 5a: a yellow centre on the front at the case's spot; Uw until the top spot isn't yellow
    "s4-x-row4-R": c(YU, ["y"], ["Uw"], "A yellow X-centre in row 4 of the front, right of centre; the top X-centre nearest the front-right corner not yellow",
                       ['F44 = U', 'U44 != U']),
    "s4-x-row4-L": c(YU, ["y"], ["Uw"], "A yellow X-centre in row 4 of the front, left of centre; the top X-centre nearest the front-right corner not yellow",
                       ['F42 = U', 'U44 != U']),
    "s4-x-white": c(YU, ["y"], ["Uw"], "A yellow X-centre on white nearest the front-left corner; the top X-centre nearest the front-right corner not yellow",
                       ['D22 = U', 'U44 != U']),
    "s4-t-row4": c(YU, ["y"], ["Uw"], "A yellow T-centre in row 4 of the front, in the middle; the top T-centre next to the front edge not yellow",
                       ['F43 = U', 'U43 != U']),
    "s4-t-row3-R": c(YU, ["y"], ["Uw"], "A yellow T-centre in row 3 of the front, right of centre; the top T-centre next to the front edge not yellow",
                       ['F34 = U', 'U43 != U']),
    "s4-t-row3-L": c(YU, ["y"], ["Uw"], "A yellow T-centre in row 3 of the front, left of centre; the top T-centre next to the front edge not yellow",
                       ['F32 = U', 'U43 != U']),
    "s4-t-white": c(YU, ["y"], ["Uw"], "A yellow T-centre on white next to the front edge; the top T-centre next to the front edge not yellow",
                       ['D23 = U', 'U43 != U']),
    # step 5b: white up; U until the half's side colour matches the centre below, the cube turned to that face
    "s6a-right": c(WU, ["y"], ["U"], "An edge half with no white in the top edge in front, left half, its front colour matching the front centre (U to line it up); its top colour is the right face's. Or none on top: a side edge with a wrong upper half turned to the front right",
                       [['F12 = F', 'U52 = R'], ['not home F25', 'U52 = U'], ['not home F25', 'F12 = U']]),
    "s6a-left": c(WU, ["y"], ["U"], "An edge half with no white in the top edge in front, right half, its front colour matching the front centre (U to line it up); its top colour is the left face's",
                       ['F14 = F', 'U54 = L']),
    # step 5c: white up; part 1 the front and back edges (y2 for the back), part 2 after y
    "s6b-A": c(WU, ["y"], [], "Part 1: a half of the front edge in the left edge, front half, white on top; goes to the front edge's right half. Or none in the store and the front edge's right half wrong",
                       [['U41 = U', 'L14 = F'], ['not home U54']]),
    "s6b-A2": c(WU, ["y"], [], "Part 1: a half of the front edge in the right edge, front half, white on the side; goes to the front edge's right half. Or none in the store and the front edge's right half wrong",
                       [['R12 = U', 'U45 = F'], ['not home U54']]),
    "s6b-B": c(WU, ["y"], [], "Part 1: a half of the front edge in the right edge, back half, white on top; goes to the front edge's right half. Or none in the store and the front edge's right half wrong",
                       [['U25 = U', 'R14 = F'], ['not home U54']]),
    "s6b-B2": c(WU, ["y"], [], "Part 1: a half of the front edge in the left edge, back half, white on the side; goes to the front edge's right half. Or none in the store and the front edge's right half wrong",
                       [['L12 = U', 'U21 = F'], ['not home U54']]),
    "s6b-Am": c(WU, ["y"], [], "Part 1: a half of the front edge in the right edge, front half, white on top; goes to the front edge's left half. Or none in the store and the front edge's left half wrong",
                       [['U45 = U', 'R12 = F'], ['not home U52']]),
    "s6b-Am2": c(WU, ["y"], [], "Part 1: a half of the front edge in the left edge, front half, white on the side; goes to the front edge's left half. Or none in the store and the front edge's left half wrong",
                       [['L14 = U', 'U41 = F'], ['not home U52']]),
    "s6b-Bm": c(WU, ["y"], [], "Part 1: a half of the front edge in the left edge, back half, white on top; goes to the front edge's left half. Or none in the store and the front edge's left half wrong",
                       [['U21 = U', 'L12 = F'], ['not home U52']]),
    "s6b-Bm2": c(WU, ["y"], [], "Part 1: a half of the front edge in the right edge, back half, white on the side; goes to the front edge's left half. Or none in the store and the front edge's left half wrong",
                       [['R14 = U', 'U25 = F'], ['not home U52']]),
    "s6b-S": c(WU, ["y"], [], "Part 2: last two edges in front and behind; good half at the back right; the half for the front's right half in the back edge, left half, white on top. Or all 4 wrong: once",
                       [['U12 = U', 'B14 = F', 'U14 = U', 'B12 = B', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R'], ['not home U54', 'not home U52', 'not home U14', 'not home U12', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R']]),
    "s6b-S2": c(WU, ["y"], [], "Part 2: good half at the back right; the half for the front's right half in the front edge, left half, white on the side. Or all 4 wrong: once",
                       [['F12 = U', 'U52 = F', 'U14 = U', 'B12 = B', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R'], ['not home U54', 'not home U52', 'not home U14', 'not home U12', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R']]),
    "s6b-Sm": c(WU, ["y"], [], "Part 2: good half at the back left; the half for the front's left half in the back edge, right half, white on top. Or all 4 wrong: once",
                       [['U14 = U', 'B12 = F', 'U12 = U', 'B14 = B', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R'], ['not home U54', 'not home U52', 'not home U14', 'not home U12', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R']]),
    "s6b-Sm2": c(WU, ["y"], [], "Part 2: good half at the back left; the half for the front's left half in the front edge, right half, white on the side. Or all 4 wrong: once",
                       [['F14 = U', 'U54 = F', 'U12 = U', 'B14 = B', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R'], ['not home U54', 'not home U52', 'not home U14', 'not home U12', 'U41 = U', 'L14 = L', 'U21 = U', 'L12 = L', 'U45 = U', 'R12 = R', 'U25 = U', 'R14 = R']]),
    "s6b-parity": c(WU, [], [], "Parity: at the end of 5c two halves are left swapped (in one edge, or in two); then 5b and 5c again",
                       [['not home U54', 'not home U52', 'home U45', 'home U25', 'home U14', 'home U12', 'home U41', 'home U21'], ['not home U54', 'not home U45', 'home U52', 'home U25', 'home U14', 'home U12', 'home U41', 'home U21'], ['not home U54', 'not home U25', 'home U52', 'home U45', 'home U14', 'home U12', 'home U41', 'home U21'], ['not home U54', 'not home U14', 'home U52', 'home U45', 'home U25', 'home U12', 'home U41', 'home U21'], ['not home U54', 'not home U12', 'home U52', 'home U45', 'home U25', 'home U14', 'home U41', 'home U21'], ['not home U54', 'not home U41', 'home U52', 'home U45', 'home U25', 'home U14', 'home U12', 'home U21'], ['not home U54', 'not home U21', 'home U52', 'home U45', 'home U25', 'home U14', 'home U12', 'home U41'], ['not home U52', 'not home U45', 'home U54', 'home U25', 'home U14', 'home U12', 'home U41', 'home U21'], ['not home U52', 'not home U25', 'home U54', 'home U45', 'home U14', 'home U12', 'home U41', 'home U21'], ['not home U52', 'not home U14', 'home U54', 'home U45', 'home U25', 'home U12', 'home U41', 'home U21'], ['not home U52', 'not home U12', 'home U54', 'home U45', 'home U25', 'home U14', 'home U41', 'home U21'], ['not home U52', 'not home U41', 'home U54', 'home U45', 'home U25', 'home U14', 'home U12', 'home U21'], ['not home U52', 'not home U21', 'home U54', 'home U45', 'home U25', 'home U14', 'home U12', 'home U41'], ['not home U45', 'not home U25', 'home U54', 'home U52', 'home U14', 'home U12', 'home U41', 'home U21'], ['not home U45', 'not home U14', 'home U54', 'home U52', 'home U25', 'home U12', 'home U41', 'home U21'], ['not home U45', 'not home U12', 'home U54', 'home U52', 'home U25', 'home U14', 'home U41', 'home U21'], ['not home U45', 'not home U41', 'home U54', 'home U52', 'home U25', 'home U14', 'home U12', 'home U21'], ['not home U45', 'not home U21', 'home U54', 'home U52', 'home U25', 'home U14', 'home U12', 'home U41'], ['not home U25', 'not home U14', 'home U54', 'home U52', 'home U45', 'home U12', 'home U41', 'home U21'], ['not home U25', 'not home U12', 'home U54', 'home U52', 'home U45', 'home U14', 'home U41', 'home U21'], ['not home U25', 'not home U41', 'home U54', 'home U52', 'home U45', 'home U14', 'home U12', 'home U21'], ['not home U25', 'not home U21', 'home U54', 'home U52', 'home U45', 'home U14', 'home U12', 'home U41'], ['not home U14', 'not home U12', 'home U54', 'home U52', 'home U45', 'home U25', 'home U41', 'home U21'], ['not home U14', 'not home U41', 'home U54', 'home U52', 'home U45', 'home U25', 'home U12', 'home U21'], ['not home U14', 'not home U21', 'home U54', 'home U52', 'home U45', 'home U25', 'home U12', 'home U41'], ['not home U12', 'not home U41', 'home U54', 'home U52', 'home U45', 'home U25', 'home U14', 'home U21'], ['not home U12', 'not home U21', 'home U54', 'home U52', 'home U45', 'home U25', 'home U14', 'home U41'], ['not home U41', 'not home U21', 'home U54', 'home U52', 'home U45', 'home U25', 'home U14', 'home U12']]),
    # step 5d: white up; per face, U until a top centre of the front's colour sits at the case's source spot
    "s6c-x": c(WU, ["y"], ["U"], "A wrong X-centre in row 2 of the front, left; a top centre of the front's colour at the top's X next to the front edge, left. Or none of the front's colour on top: done on the face that has one, it goes up",
                       [['F22 != F', 'U42 = F'], ['F22 != F']]),
    "s6c-x-mirror": c(WU, ["y"], ["U"], "A wrong X-centre in row 2 of the front, right; a top centre of the front's colour at the top's X next to the front edge, right. Or none of the front's colour on top: done on the face that has one, it goes up",
                       [['F24 != F', 'U44 = F'], ['F24 != F']]),
    "s6c-t-row-2": c(WU, ["y"], ["U"], "A wrong T-centre in row 2 of the front, middle; a top T of the front's colour at the top's left T. Or none of the front's colour on top: done on the face that has one, it goes up",
                       [['F23 != F', 'U32 = F'], ['F23 != F']]),
    "s6c-t-row-3": c(WU, ["y"], ["U"], "A wrong T-centre in row 3 of the front, left; a top T of the front's colour next to the front edge. Or none of the front's colour on top: done on the face that has one, it goes up",
                       [['F32 != F', 'U43 = F'], ['F32 != F']]),
    "s6c-t-row-3-mirror": c(WU, ["y"], ["U"], "A wrong T-centre in row 3 of the front, right; a top T of the front's colour next to the front edge. Or none of the front's colour on top: done on the face that has one, it goes up",
                       [['F34 != F', 'U43 = F'], ['F34 != F']]),
}
