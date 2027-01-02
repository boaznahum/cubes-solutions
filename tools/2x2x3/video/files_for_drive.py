"""Everything that goes with the finished 2x2x3 films into Google Drive: a folder for each video, with the names that Boaz knows.

    python3 files_for_drive.py FILMS DEST       # FILMS: part1-story.mp4 ... and full.mp4 (make.py, full.py); DEST/<video>/ gets eight files

The work is done by ../../skewb/video/files_for_drive.py, with the youtube.py, voice.py and full.py of this folder. On Boaz's computer DEST
can be the folder itself: My-Videos-ai/2x2x3/For YouTube. Nothing is written over.
"""
import importlib.util
import os
import sys

import make as K                           # first: the Skewb's file then finds this folder's files, not its own

_spec = importlib.util.spec_from_file_location("drive_skewb", os.path.join(K.TOOLS, "skewb", "video", "files_for_drive.py"))
D = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(D)

if __name__ == "__main__":
    D.main(*sys.argv[1:3]) if len(sys.argv) == 3 else sys.exit(__doc__)
