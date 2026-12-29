"""The logo on new videos and thumbnails: one place for its size and where it stands, for every guide (Boaz, 2026-12-29, #214).

    import logo_on
    logo_on.video(im, SS)         # a picture of a video, 1280 x 720 drawn SS times bigger: small, top left (the address is bottom right)
    logo_on.thumbnail(im)         # a thumbnail, 1280 x 720: under the arrow, between the two cubes

A finished video or thumbnail is made again only after Boaz's yes. The logo without the name, until Boaz confirms the name.
Both places are free: checked on all seven 3x3 films and on the thumbnails of the 2x2, the 3x3 and the bandaged 5x5.
"""
import functools
import os

from PIL import Image

LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "guides", "assets", "logo", "logo-documents.png")
ON_VIDEO = (14, 14, 72)                   # left, top, size
ON_THUMBNAIL = (578, 570, 124)
THUMBNAIL_BOX = (578, 570, 702, 694)      # the same place as a box: tools/thumb_he.py copies it from the English thumbnail


@functools.lru_cache(4)
def small(px):
    return Image.open(LOGO).convert("RGBA").resize((px, px), Image.LANCZOS)


def put(im, x, y, size):
    logo = small(size)
    im.paste(logo, (x, y), logo)


def video(im, ss):
    put(im, *(v * ss for v in ON_VIDEO))


def thumbnail(im):
    put(im, *ON_THUMBNAIL)
