#!/bin/bash
# The tests of the links into the apps (#219): link.cjs in the 2x2, Skewb and bandaged 5x5, _link_way.cjs in the Polaris and Bandaged 3x3. Two at a time, about three minutes: run it in the background.
#   bash tools/cube-infra/link_tests.sh [ROOT: another checkout]        exit 1: something is wrong
cd "${1:-$(dirname "$0")/../..}" || exit 2; export NODE_PATH=$(npm root -g)
printf '%s\n' "link.cjs 2x2" "link.cjs skewb" "link.cjs bandaged-5x5-step2" "_link_way.cjs polaris-cube" "_link_way.cjs bandaged-3x3-tiles" |
  xargs -P 2 -I{} bash -c 'out=$(timeout 200 node apps/shared/test/{} 2>&1); code=$?; echo "{}: $out"; exit $((code > 0))' || exit 1
