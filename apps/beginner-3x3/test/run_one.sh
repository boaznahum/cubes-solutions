#!/bin/bash
# Runs one test of the app in a copy of the repository and writes its result, so that many can run beside each other while the work goes on.
#   DIR/wt: the copy (git checkout-index -a --prefix=DIR/wt/; cp -r .git DIR/wt/.git), DIR/t: an empty folder for NAME.log and RESULT, DIR/jobs: lines "NAME|COMMAND"
#   TEST_DIR=DIR bash test/run_one.sh NAME "COMMAND"
#   three at a time:  export TEST_DIR=DIR; xargs -P3 -d '\n' -I{} sh -c 'bash test/run_one.sh "${1%%|*}" "${1#*|}"' _ {} < DIR/jobs
dir=$(cd "${TEST_DIR:-$(dirname "$0")}" && pwd); cd "$dir/wt/apps/beginner-3x3" || exit 1
export NODE_PATH=$(npm root -g); t=$(date +%s)
timeout 900 sh -c "$2" > "$dir/t/$1.log" 2>&1; echo "$1 exit $? $(($(date +%s)-t))s" >> "$dir/t/RESULT"
