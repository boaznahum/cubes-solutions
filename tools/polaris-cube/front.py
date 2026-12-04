import solve_stars as S, model as M
S.moves = ["URF","ULF","DRF","DLF","URF'","ULF'","DRF'","DLF'"]
colour_home = {"orange": "U", "green": "R", "red": "D", "blue": "L", "yellow": "F", "white": "B"}
now_colour = {"U": "red", "R": "orange", "D": "yellow", "L": "green", "F": "blue", "B": "white"}
now = {f: colour_home[c] for f, c in now_colour.items()}
for d in (5, 6):
    b = S.pure(now, d); print(d, b, len(b.split()) if b else None)
    if b:
        s = M.run(b, S.current_state(now))
        print("solved corners+stars:", all(s[p] == M.START[p] for p in S.places))
        break
b = "DLF ULF' DLB ULB DLB ULF' URF ULF' DRF' DLB'"
s = M.run(b, S.current_state(now)); print("all-corner 10:", all(s[p] == M.START[p] for p in S.places))
