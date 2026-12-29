"""The small copies of the logo for the pages, from logo-documents.png (#214): 192 px, for a place of at most 64 px.
logo-192.webp in colour, logo-192-gray.webp for the black-and-white cheat sheets (no colours at all there).

    pip install pillow
    python3 tools/logo/small.py          # after every new logo-documents.png
"""
from pathlib import Path
from PIL import Image

LOGO = Path(__file__).resolve().parents[2] / "guides/assets/logo"
small = Image.open(LOGO / "logo-documents.png").convert("RGBA").resize((192, 192), Image.LANCZOS)
gray = small.convert("LA").convert("RGBA")
for name, picture in (("logo-192.webp", small), ("logo-192-gray.webp", gray)):
    picture.save(LOGO / name, quality=88, method=6)
    print(name, (LOGO / name).stat().st_size, "bytes")
