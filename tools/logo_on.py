"""The logo on new videos and thumbnails: one place for its size and where it stands, for every guide (Boaz, 2026-12-29, #216).

    import logo_on
    logo_on.video(im, SS)           # a picture of a video, 1280 x 720 drawn SS times bigger, before it is made smaller: a circle of 44 px, top left
    x = logo_on.thumbnail(im)       # a thumbnail, 1280 x 720: a circle of 76 px, top left. x: where the orange label begins, to the right of it

Boaz: small and modest, a circle, at the top left; plain colours. In Hebrew too. A finished video or thumbnail is made again only after his yes,
and no name beside the logo until he confirms it. The older words of a thumbnail are where they were, only the first line moves to the right.
"""
import functools
import os

from PIL import Image

LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "guides", "assets", "logo", "letter-colours-round.png")
ON_VIDEO = (16, 14, 44)                   # left, top, size
ON_THUMBNAIL = (50, 52, 76)               # in the middle of the first line, whose label is 34 to 146
LABEL = 50 + 76 + 16                      # the label begins here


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
    return LABEL


def there(im):
    """Has this finished thumbnail the logo? Its dark ground is where the older ones have the orange label."""
    r, g, b = im.convert("RGB").getpixel((ON_THUMBNAIL[0] + 8, ON_THUMBNAIL[1] + ON_THUMBNAIL[2] // 2))
    return max(r, g, b) < 60
