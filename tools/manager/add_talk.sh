#!/bin/bash
# Give a role one more talk to listen to (roles/ID.md on the inbox branch), when a session doesn't hear a cube's talk.
# A talk that is there already is not added twice. The session then starts its listener again.
#     bash tools/manager/add_talk.sh infra orange-green-242:infra
[[ $1 =~ ^[a-z0-9-]+$ && $2 =~ ^[a-z0-9-]+:[a-z0-9-]+$ ]] || { echo "bash tools/manager/add_talk.sh ID TALK:ME"; exit 2; }
id=$1 talk=$2
. "$(dirname "$0")/../talk.sh"
get; git cat-file -e "$ref:roles/$id.md" 2>/dev/null || { echo "no such role: $id"; exit 1; }
line() { printf '%s\n' "$old" | grep -qx "talk: $talk" && { printf '%s\n' "$old"; return; }; printf '%s\n' "$old" | awk -v t="talk: $talk" '{print} /^talk: / && !d {print t; d=1}'; }
put "roles/$id.md" "Role $id: also hears $talk" line
