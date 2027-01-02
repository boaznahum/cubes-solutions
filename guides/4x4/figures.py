"""The pictures of the 4x4 guide. Run: python3 figures.py   (writes img/)

Now: the icon, a solved 4x4 with the top front pair flipped, which a 3x3 can never show. The drawing is the one of the big cubes guide, and the
colours come from the model, so it can't show a wrong cube."""
import importlib.util, os, sys
from model import FLIPPED_LONG, HERE, big


def load_big_figures():
    """guides/big-cubes/figures.py says "from model import Cube" and means its own model, not the one of this folder."""
    path = os.path.join(HERE, '../big-cubes/figures.py'); mine = sys.modules['model']; sys.modules['model'] = big
    try:
        spec = importlib.util.spec_from_file_location('big_cubes_figures', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    finally: sys.modules['model'] = mine
    return m


if __name__ == '__main__':
    os.makedirs(os.path.join(HERE, 'img'), exist_ok=True)
    with open(os.path.join(HERE, 'img', 'icon.svg'), 'w') as f: f.write(load_big_figures().icon(4, FLIPPED_LONG))
    print('img/icon.svg')
