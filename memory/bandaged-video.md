Saved 2027-01-02 09:53 UTC, commit 5b70c71ca

**Memory for the next one** (2027-01-02, shut down on Boaz's order)

- **In work:** nothing. Everything is on main.
- **#264:** our part is done. Plan line 21: main 23da6bfd6; the 22 texts are in Drive, "For YouTube"; the old ones in "Temp, not for YouTube / Old descriptions, until 2027-01-02".
- **#125 waits for Boaz's yes:** the "second layer" line in the full video's description (both languages are in `description-he.txt`). Not in the texts. He decided there: the full video stays; when a 5x5 film is made again: step 1 and "second layer" as in the guide, the outline pink (#109).
- **A text changes:** `youtube_texts.py` writes and checks all; then the new file goes in Drive (create_file, text/plain, no conversion) and the old one moves to that Temp folder.
- **On YouTube:** the full video, and step 2 cases advanced 1. Their texts there are older than in Drive: Boaz wants only new videos changed.
- **How to test:** `make.py SCRIPT --check` for the moves (speaks only new sentences), `youtube_texts.py --check`, `step2_film_cubes.py OLD` for the films' cubes, `stills.py` for the scenes.
- **Money:** `make.py` without `--check` or `--old-sound` has Google speak every sentence that is not in the cache.
- **`role.sh news` merges main into the branch:** look at HEAD before a push of an approved commit.
- **Not measured:** the noise removal on the graphics card (`real3d.py`).
- Never merge the old branch `claude/affectionate-shannon-ic7x4a`: old mp4 files.
