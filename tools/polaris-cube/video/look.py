"""Single pictures from any side, to compare the puzzle with the photos: python3 look.py OUT.png YAW PITCH TWIST TURN WIDE [size]

YAW 0 and PITCH 0 look straight at the yellow star; YAW -28 PITCH 24 is the clip's kind of view.
"""
import sys

import clip as C

out, yaw, pitch, twist, turn, wide = sys.argv[1], *map(float, sys.argv[2:7])
size = int(sys.argv[7]) if len(sys.argv) > 7 else 900
C.VIEW, C.WIDE = (yaw, pitch), wide
C.scene(size, 32)
C.bpy.context.scene.render.resolution_y = size
C.draw(out, twist, turn)
