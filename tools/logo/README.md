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
| `logo-wide.png` | The logo and the name "Cube Solutions" in dark letters, transparent: light pages and documents |
| `logo-wide-white.png` | The same with white letters: dark pages and videos |
| `logo-192.webp`, `logo-192-gray.webp` | Small copies of `logo-documents.png` for the pages: beside the title, at most 64 px. The gray one is for the black-and-white cheat sheets |
| `logo.svg` | The source picture, square, for any other size |

At very small sizes (a browser tab) the photos blur: the site's `guides/assets/favicon.svg` stays for that.

## To draw it again

    python3 tools/logo/make_logo.py guides/assets/logo final
    node tools/logo/render.cjs guides/assets/logo
    python3 tools/logo/small.py          # the small copies

On a page it stands in the `<h1>`, before the title, and leads to the list of puzzles; the line to copy is in `guides/assets/style.css`, "the logo". It takes no extra line on a printed cheat sheet.

`make_logo.py` also holds the ideas that were not chosen (rounds 1 to 3). `photos/` holds the small cuts of Boaz's photos that the logo uses. The name is set in Heebo (`tools/fonts/Heebo.ttf`).

## Not done yet

- The name beside the logo, "Cube Solutions", is the site's name: Boaz has not confirmed it as the text of the logo.
- The logo is on the 3x3 guide and its cheat sheets. Not yet on the other pages, the videos and the thumbnails.
