"""The logo on new videos and thumbnails: one place for its size and where it stands, for every guide (Boaz, 2026-12-29, #216).

    import logo_on
    logo_on.video(im, SS)           # a picture of a video, 1280 x 720 drawn SS times bigger, before it is made smaller: a circle of 88 px, top left
    x = logo_on.thumbnail(im)       # a thumbnail, 1280 x 720: a circle of 76 px, top left. x: where the orange label begins, to the right of it

Boaz: small and modest, a circle, at the top left; his own logo, C4, the photos with the shelf behind, never the plain-colour B. In Hebrew too. A finished video or thumbnail is made again only after his yes,
and no name beside the logo until he confirms it. The older words of a thumbnail are where they were, only the first line moves to the right.
"""
import functools
import os

from PIL import Image, ImageChops, ImageStat

LOGO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "guides", "assets", "logo", "logo-round.png")
ON_VIDEO = (16, 14, 88)                   # left, top, size (Boaz, 2026-12-29: "too small, 200% is ok"; 44 before)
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
    """Has this finished thumbnail the logo? Then it looks the same after the logo is put on it once more; the older ones have the orange label there."""
    x, y, size = ON_THUMBNAIL
    old = im.convert("RGB").crop((x, y, x + size, y + size))
    new = old.copy()
    put(new, 0, 0, size)
    return ImageStat.Stat(ImageChops.difference(old, new).convert("L")).mean[0] < 10
