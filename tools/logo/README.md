# The logo

Boaz chose it on 2026-12-29: the letter B made of joined tiles, a photo of one of his cubes in every tile, his shelf of cubes dimmed behind it (idea "C4").

## What Boaz asked for

- One logo for everything: his Gmail profile picture, and the logo in all documents, videos and thumbnails.
- Made from his own photos of his cubes.

## The files (`guides/assets/logo/`)

| File | Use |
|---|---|
| `logo-gmail.png` | Profile picture (Gmail, YouTube channel): square, 1024 px, colour to the edges, so a round crop is full |
| `logo-documents.png` | Documents, videos, thumbnails: the same square with round corners, transparent outside, 1024 px |
| `logo-small.webp` | Web pages and apps: `logo-documents.png`, 256 px, 15 KB. For up to about 128 px on the page |
| `logo-wide.png` | The logo and the name "Cube Solutions" in dark letters, transparent: light pages and documents |
| `logo-wide-white.png` | The same with white letters: dark pages and videos |
| `logo.svg` | The source picture, square, for any other size |

**The one that is used everywhere** (Boaz, 2026-12-29): the B in plain colours in a circle. On the web `letter-colours-round.svg` (1 KB, sharp at every size), in a video or thumbnail `letter-colours-round.png`.

**Every kind, on one picture: `all-logos.png`** (Boaz, 2026-12-29: "a directory with all kind of logos"). The names are made of:

| Part | Means |
|---|---|
| `google-profile-` | for the Google profile: square, 1024 px, colour to the edges, the B inside the round crop. The same pictures as `logo-gmail`, `letter-square`, `letter-colours-square` |
| `logo-` | the whole logo, the shelf behind the B |
| `letter-` | only the B with the photos; `letter-colours-` in plain colours, the clearest one when very small; `letter-black`, `letter-white` in one colour |
| `square`, `rounded`, `round` | the shape. The whole logo in colour: `logo-gmail` is the square, `logo-documents` the one with round corners. No shape: the letter alone, transparent behind it |
| `gray` | for black-and-white printing |
| `wide` | with the name beside it, `-white` for a dark page |
| `-256` | 256 px. Without it 1024 px |

At very small sizes (a browser tab) the photos blur: the site's `guides/assets/favicon.svg` stays for that.

## To draw it again

    python3 tools/logo/make_logo.py guides/assets/logo final
    node tools/logo/render.cjs guides/assets/logo
    python3 -c "from PIL import Image; Image.open('guides/assets/logo/logo-documents.png').resize((256, 256), Image.LANCZOS).save('guides/assets/logo/logo-small.webp', quality=88)"

    python3 tools/logo/kinds.py                    # all the other kinds, and all-logos.png

`make_logo.py` also holds the ideas that were not chosen (rounds 1 to 3). `photos/` holds the small cuts of Boaz's photos that the logo uses. The name is set in Heebo (`tools/fonts/Heebo.ttf`).

## Not done yet

- The name beside the logo, "Cube Solutions", is the site's name: Boaz has not confirmed it as the text of the logo.
