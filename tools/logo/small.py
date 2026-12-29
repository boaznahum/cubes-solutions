"""The small copy of the logo for pages and apps (#214): guides/assets/logo/logo-small.webp, 144 px, for a place of up to 48 points.

python3 tools/logo/small.py        run it again when logo-documents.png has changed"""
import os
from PIL import Image

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../guides/assets/logo")
Image.open(os.path.join(HERE, "logo-documents.png")).resize((144, 144), Image.LANCZOS).save(os.path.join(HERE, "logo-small.webp"), quality=88, method=6)
