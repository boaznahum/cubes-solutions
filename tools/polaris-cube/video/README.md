# The Polaris Cube videos

Everything for the videos of the Polaris Cube. The rules: `how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md`. Videos never go in git; they are in Google Drive.

## The whole video: the story, Steps 1 to 3, and all joined

| File | What |
| --- | --- |
| `part1-story.txt`, `part2-step1.txt`, `part3-step2.txt`, `part4-step3.txt` | The texts. Lines with `text` are what the voice says; change them freely |
| `hebrew.txt` | The same sentences in Hebrew |
| `solve.py`, `solve.txt` | The one solve that goes through all parts, by the guide's rules. `python3 solve.py --texts` checks every move in the texts |
| `film.py` | Text -> pictures -> film. `python3 film.py all` checks all parts and draws nothing |
| `film_voice.py` | Both voices, `voice_lengths.json` (the pictures wait for the longer voice), subtitles |
| `film_youtube.py` | Titles, descriptions, chapters, subtitles, Hebrew sound, thumbnails |

After a change:

1. A text: the same sentence in `hebrew.txt` too, then `python3 film_voice.py` (speaks only what is new), `python3 film.py all`.
2. `python3 film.py all draw FOLDER 540 8 --stills`, then `python3 film.py PART sheet FOLDER 540 OUT.jpg`: a still of every scene, to look at.
3. On Boaz's computer: `CUBE_GPU=1 python film.py all draw FILM 1080 64 --part k/3`, three at once. A picture is named by what it shows, so only new ones are drawn.
4. `python film.py PART join FILM 1080 "1 silent.mp4" 18`; `all` joins the full video.
5. `python3 film_youtube.py OUT` and `python3 film_youtube.py thumbs FOLDER OUT`. The sound goes on with `ffmpeg -i SILENT -i SOUND -map 0:v -map 1:a -c copy`.

## The short clips

`move_voice.py`: the order of lines changed, no sentence did: the same recorded voice at its new times.

`revoice.py`: a clip of `clips.py` drawn again, its times and sentences unchanged: the voice of the old clip on the new one, its sound copied as it is.

`check_film.py`: a finished film against its script: voice, rest and movement, stills, and what is outlined while it is named.

`intro.py`: all moves. `clips.py`, `clips-script.md`, `speak_clips.py`: a corner turn, the star moves, the elevator. `check_intro.py`: a finished clip against its stills. `listen.py`: does a speech recogniser hear the sentences? `moves.py`, `speak.py`: the older clips; the app builds its clips from `moves.py`.
