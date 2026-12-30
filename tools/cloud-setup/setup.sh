#!/bin/bash
# Setup script for the cloud environment "cubes-solutions": paste it in its settings, Setup script.
# To try it: from the folder above the repository, bash cubes-solutions/tools/cloud-setup/setup.sh
# Then: python3 tools/cloud-setup/blender_test.py OUT.png
set -euo pipefail
# Blender as a Python package, and the picture and voice-check libraries of cubes-solutions
if [ -d cubes-solutions ]; then
  python3 -m pip install -q --root-user-action=ignore \
    bpy==5.3.1 shapely==2.2.0 pillow numpy scipy scikit-image \
    opencv-python-headless pillow-heif pocketsphinx onnxruntime
  python3 -c "import bpy, shapely, scipy, skimage, cv2, pillow_heif, pocketsphinx, onnxruntime"
fi
