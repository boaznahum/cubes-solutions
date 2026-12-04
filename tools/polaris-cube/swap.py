import solve_stars as S, model as M
S.moves = ["URF","ULF","DRF","DLF","URF'","ULF'","DRF'","DLF'"]
for now in ({"U": "F", "F": "U", "D": "B", "B": "D"}, {"U": "F", "F": "U", "L": "R", "R": "L"}):
    b = S.pure(now, 5)
    print(now, "->", b, len(b.split()) if b else None)
