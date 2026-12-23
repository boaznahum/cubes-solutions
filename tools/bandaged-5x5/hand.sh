#!/bin/sh
# One step with the cube in the hand, then its picture (hand_cube.py): DIR/look.png.
#   sh tools/bandaged-5x5/hand.sh DIR "y Dw"      (no turns: only look; "undo": take the last turns back; "new SEED"; "photo")
cd "$(dirname "$0")/../.." || exit 1
case "$2" in
  "") ;;
  undo) python3 tools/bandaged-5x5/hand_cube.py "$1" undo ;;
  new*) python3 tools/bandaged-5x5/hand_cube.py "$1" new "${2#new }" ;;
  photo) python3 tools/bandaged-5x5/hand_cube.py "$1" photo ;;
  *) python3 tools/bandaged-5x5/hand_cube.py "$1" turn "$2" ;;
esac
python3 tools/bandaged-5x5/hand_cube.py "$1" look > /dev/null
IMG_DIR="$1" NODE_PATH=$(npm root -g) node tools/bandaged-5x5/shot.js "$1" look
