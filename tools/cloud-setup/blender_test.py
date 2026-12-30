"""Does Blender draw after setup.sh? One small picture, about a second: python3 tools/cloud-setup/blender_test.py OUT.png"""
import sys

import bpy

s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=4; s.render.resolution_x=s.render.resolution_y=64
if not s.camera:
    bpy.ops.object.camera_add(location=(0,0,8)); s.camera=bpy.context.object
s.render.filepath=sys.argv[1]; bpy.ops.render.render(write_still=True)
