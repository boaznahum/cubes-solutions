Saved 2026-12-27 14:00 UTC, commit b804548

# Memory of 2x2-video
- In work: #167. Tools, four scripts, sample script and stills are pushed on claude/role-2x2-video (d682dd6), sent to 2x2-qa to read. Nothing on main, no voice made, nothing ordered from hw.
- Waits for: the QA's yes to the scripts and to the sample's words (English, Hebrew in tools/2x2/video/hebrew.txt).
- Then: `make.py sample-step3.txt --sound` (Umbriel; the key is added on the way out), sample at most 25 s (else speed 0.8), commit sound/, order the 159 pictures from hw (talk white-white-324) with make_real_pc.py, Hebrew voice with tools/bandaged-5x5/video/voice_he.py (needs an .srt; the newer version with --turns is on claude/role-3x3-video). Then stop until Boaz's yes.
- How to test: tools/2x2/video/README.md; check.py, check.py --real SHEET.png, make.py SCRIPT --check, stills.py.
- hw has bpy, numpy, pillow, no scikit-image: nets.npz is there for that. make.py came from the 3x3's at 4b1ddf8 (not on main then); the QA wants shared parts called from the 3x3's folder once they are on main.
