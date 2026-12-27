"""A sheet of pictures from a film of webkit-film.py:   python3 tools/skewb/film-sheet.py FILMDIR OUT.png FROM TO [N, 6]   (seconds)"""
import json, os, sys  # noqa: E401
from PIL import Image
film, out, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
n, times = int((sys.argv[5:] or [6])[0]), json.load(open(os.path.join(film, "times.json")))["times"]
pics = []
for k in range(n):
    i = min(range(len(times)), key=lambda i: abs(times[i] - a - (b - a) * k / (n - 1)))
    pics.append(Image.open(os.path.join(film, f"shot-{i + 1:05d}.png")).convert("RGB").crop((0, 110, 390, 640)))
cols = min(n, 3)
sheet = Image.new("RGB", (400 * cols - 10, 540 * ((n + cols - 1) // cols) - 10), "#888")
for k, p in enumerate(pics):
    sheet.paste(p, (k % cols * 400, k // cols * 540))
sheet.save(out)
