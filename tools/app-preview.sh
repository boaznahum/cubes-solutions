#!/bin/bash
# Puts the preview of an app into a checkout of main: https://boaznahum.github.io/cubes-solutions/preview/APP-app/ (no page links to it).
#   bash tools/app-preview.sh APP FOLDER        FOLDER: a worktree of origin/main. Then look at it, commit and push there.
# It copies the app and the shared files of HEAD. The guide is its own preview, preview/APP, when there is one; the rest is the site's.
# When the app itself is live, delete preview/APP-app.
set -e
app=$1 to=$2/preview/$1-app; cd "$(git rev-parse --show-toplevel)"
rm -rf "$to"; mkdir -p "$to"
git archive HEAD "apps/$app" apps/shared | tar -x -C "$to" --exclude=test --exclude=build --exclude='*.md'
up=../../../..; guide="$up/guides/$app/"; [ -d "$2/preview/$app" ] && guide="../../../$app/"
grep -rlE '\.\./\.\./guides/' "$to" | xargs sed -i "s#\.\./\.\./guides/$app/#$guide#g; s#\.\./\.\./guides/#$up/guides/#g"
sed -i 's#<head>#<head>\n<meta name="robots" content="noindex">#' "$to/apps/$app/index.html"
echo "<!doctype html><meta charset=\"utf-8\"><meta name=\"robots\" content=\"noindex\"><title>Preview</title><script>location.replace('apps/$app/' + location.hash)</script><a href=\"apps/$app/\">Open the preview</a>" > "$to/index.html"
