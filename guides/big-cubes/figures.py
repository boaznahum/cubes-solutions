"""The pictures of the big cubes guide. Run: python3 figures.py   (writes img/)

Now: the icon, a 4x4 after the eight turns of part 1. Its colours come from the model, so it can't show a wrong cube."""
import os
from model import Cube

HERE = os.path.dirname(os.path.abspath(__file__))
COLOUR = {'U': '#e2dc26', 'D': '#e6e3dd', 'F': '#0b6cc6', 'B': '#3fa51f', 'R': '#cb0d07', 'L': '#f4762a'}     # as in look.json


def iso(x, y, z):
    """A point (right, up, front) on the paper, seen from the top right front"""
    return (x - z) * 0.866, (x + z) * 0.5 - y


def icon(n=4, moves="l' F r F' l F r' F'"):
    c, scale, gap = Cube(n).play(moves), 48 / (2 * n), 0.06
    out = []
    for (p, (axis, sign)), colour in zip(c.places, c.colours()):
        if sign < 0: continue
        u, v = [k for k in range(3) if k != axis]; pts = []
        for du, dv in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            q = [x / 2 for x in p]; q[axis] = n / 2; q[u] += du * (0.5 - gap); q[v] += dv * (0.5 - gap)
            x, y = iso(*q); pts.append(f'{32 + x * scale * 1.2:.1f},{32 + y * scale * 1.2:.1f}')
        out.append(f'<polygon points="{" ".join(pts)}" fill="{COLOUR[colour]}"/>')
    body = ' '.join(f'{32 + x * scale * 1.2:.1f},{32 + y * scale * 1.2:.1f}' for x, y in
                    (iso(*(k * n / 2 for k in q)) for q in ((-1, 1, -1), (1, 1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1), (-1, 1, 1))))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><polygon points="{body}" fill="#222" stroke="#222" stroke-width="1.5" stroke-linejoin="round"/>{"".join(out)}</svg>\n'


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'img'), exist_ok=True)
    with open(os.path.join(HERE, 'img', 'icon.svg'), 'w') as f: f.write(icon())
    print('img/icon.svg')
